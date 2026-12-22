"""味の性格の散布図（figs/character.pdf）を描く．

横軸に焙煎度との関連 U_R，縦軸に産地との関連 U_C をとり，分析した51の味を
味の性格ごとの色と形で置く．値は pickcup（vdslab/theme2026-suimin）の
src/data/flavorCharacter.json を使う．

使い方（このリポジトリのルートで）:
    python3 scripts/plot-character/plot_character.py [theme2026-suimin のパス]
"""

import json
import re
import sys
from pathlib import Path

import matplotlib

# 文字は LuaLaTeX で組む（本文と同じ原ノ味フォントと TeX の数式になる）．
# matplotlib の PDF 出力は CFF の OTF や TTC の和文フォントを正しく埋め込めない．
matplotlib.use("pgf")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
THEME = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "theme2026-suimin"
OUT = ROOT / "figs" / "character.pdf"

# 味の性格：表示名，色，印の形（白黒で印刷しても形で区別できるように）
# 色はアプリの外周の帯（産地＝緑，焙煎度＝茶，弱い＝灰）に合わせ，
# 印刷で読めるよう彩度を上げた（dataviz の validate_palette で確認）．
KINDS = {
    "origin": ("産地との関連が強い", "#2b8a6a", "o"),
    "roast": ("焙煎度との関連が強い", "#a0522d", "s"),
    "both": ("どちらが強いとも言えない", "#6a5acd", "D"),
    "weak": ("どちらとも関連が弱い", "#a39a8e", "^"),
}

# 本文（4.3節）で触れる味にだけ名前を付ける．
# 値は文字の位置：("off", dx, dy) は点からのずれ（ポイント），
# ("at", x, y) は図中の位置（データ座標）で，点まで引き出し線を引く．
LABELS = {
    ("Nutty/Cocoa", "Cocoa", "Dark Chocolate"): ("off", -6, 7, "right"),
    ("Nutty/Cocoa", "Cocoa", "Chocolate"): ("off", 6, -6, "left"),
    ("Nutty/Cocoa", "Cocoa"): ("off", 6, 3, "left"),
    ("Nutty/Cocoa",): ("off", 6, 3, "left"),
    ("Fruity", "Citrus Fruit", "Bergamot"): ("at", 4.9, 10.4, "left"),
    ("Floral", "Floral", "Jasmine"): ("at", 4.9, 9.6, "left"),
    ("Nutty/Cocoa", "Nutty", "Hazelnut"): ("at", 4.9, 8.8, "left"),
    ("Fruity", "Berry", "Blueberry"): ("at", 4.9, 8.0, "left"),
    ("Spices", "Spices", "Black Tea"): ("at", 4.9, 7.2, "left"),
    ("Fruity", "Citrus Fruit", "Grapefruit"): ("off", 6, 0, "left"),
}


def load_japanese(theme: Path) -> tuple[dict, dict]:
    """アプリの表示名（flavorJapanese.js）を読む．"""
    js = (theme / "src/lib/flavorJapanese.js").read_text()
    names = {}
    for m in re.finditer(r'^\s*(?:"([^"]+)"|(\w+)):\s*"([^"]+)",', js, re.M):
        names[m.group(1) or m.group(2)] = m.group(3)
    pairs = {
        (a, b): ja
        for a, b, ja in re.findall(r'\[\["([^"]+)", "([^"]+)"\], "([^"]+)"\]', js)
    }
    return names, pairs


def ja_name(path, names, pairs):
    if len(path) >= 2 and tuple(path[-2:]) in pairs:
        return pairs[tuple(path[-2:])]
    return names.get(path[-1], path[-1])


def main():
    data = json.loads((THEME / "src/data/flavorCharacter.json").read_text())
    names, pairs = load_japanese(THEME)

    plt.rcParams.update(
        {
            "pgf.texsystem": "lualatex",
            "pgf.rcfonts": False,
            "pgf.preamble": "\n".join(
                [
                    r"\usepackage[haranoaji]{luatexja-preset}",
                    r"\renewcommand{\familydefault}{\sfdefault}",  # 図の中は欧文も
                    r"\renewcommand{\kanjifamilydefault}{\gtdefault}",  # 和文もゴシック
                ]
            ),
            "font.family": "sans-serif",
            "font.size": 8,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": "#555555",
            "axes.linewidth": 0.6,
            "xtick.color": "#555555",
            "ytick.color": "#555555",
            "xtick.major.width": 0.6,
            "ytick.major.width": 0.6,
        }
    )
    fig, ax = plt.subplots(figsize=(5.6, 3.6))

    xmax, ymax = 28, 11.5
    # 分類の目安：U_R = U_C（s = 0.5）と U_R + U_C = 3%
    ax.plot([0, ymax], [0, ymax], ls="--", lw=0.7, color="#888888", zorder=1)
    ax.text(
        ymax - 0.2, ymax - 0.9, r"$U_R = U_C$", ha="left", va="center",
        fontsize=7, color="#666666",
    )
    ax.fill_between([0, 3], [3, 0], 0, color="#eeeeee", lw=0, zorder=0)
    ax.plot([0, 3], [3, 0], lw=0.7, color="#aaaaaa", zorder=1)
    ax.annotate(
        r"$U_R + U_C = 3\%$", xy=(2.2, 0.8), xytext=(5.0, 0.55),
        fontsize=7, color="#666666", va="center",
        arrowprops={"arrowstyle": "-", "lw": 0.5, "color": "#aaaaaa"},
    )

    for kind, (label, color, marker) in KINDS.items():
        pts = [d for d in data if d["kind"] == kind]
        hollow = kind == "weak"
        ax.scatter(
            [d["roast"] for d in pts],
            [d["origin"] for d in pts],
            s=22,
            marker=marker,
            facecolors="white" if hollow else color,
            edgecolors=color if hollow else "white",
            linewidths=0.9 if hollow else 0.5,
            label=f"{label}（{len(pts)}）",
            zorder=3,
            clip_on=False,
        )

    for d in data:
        key = tuple(d["path"])
        if key not in LABELS:
            continue
        mode, tx, ty, ha = LABELS[key]
        ax.annotate(
            ja_name(d["path"], names, pairs),
            xy=(d["roast"], d["origin"]),
            xytext=(tx, ty),
            textcoords="offset points" if mode == "off" else "data",
            ha=ha,
            va="center",
            fontsize=7,
            color="#222222",
            bbox={"fc": "white", "ec": "none", "pad": 0.6},
            arrowprops=(
                {"arrowstyle": "-", "lw": 0.4, "color": "#999999", "shrinkA": 1, "shrinkB": 3}
                if mode == "at"
                else None
            ),
            zorder=4,
        )

    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.set_xlabel(r"焙煎度との関連 $U_R$（%）")
    ax.set_ylabel(r"産地との関連 $U_C$（%）")
    ax.legend(
        loc="upper right", frameon=False, fontsize=7, handletextpad=0.3,
        borderaxespad=0.2,
    )
    fig.tight_layout(pad=0.3)
    OUT.parent.mkdir(exist_ok=True)
    fig.savefig(OUT)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
