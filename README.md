# ビルド

```shell-session
latexmk thesis -pdfdvi
```

# 執筆ファイル

- thesis.tex：タイトル・氏名はここに書く
- chapter/\*.tex：本文
- reference.bib：参考文献の bibtex
- figs/：図用だが入れても特別なことは何もない

# 図の撮り直し

`figs/` の画面の図は，pickcup（[theme2026-suimin](https://github.com/vdslab/theme2026-suimin)）から [scripts/capture-figs](scripts/capture-figs) で撮っている．

図のスクリプトは，theme2026-suimin がこのリポジトリの隣に clone してあることを前提にしている．

```
repositories/
├── thesis2026-suimin/   ← このリポジトリ
└── theme2026-suimin/    ← git clone https://github.com/vdslab/theme2026-suimin.git
```

別の場所にある場合は，散布図のスクリプトには theme2026-suimin のパスを引数で渡す（`python3 scripts/plot-character/plot_character.py <パス>`）．
撮影のスクリプトは dev サーバーを見に行くだけなので場所は問わないが，ポートを変えたときは `PICKCUP_URL=http://localhost:<ポート>/ node shoot.cjs` のように指定する．

```shell-session
# theme2026-suimin で
npx vite --port 5199 --strictPort
# このリポジトリで
cd scripts/capture-figs
npm i --no-save playwright && npx playwright install chromium
node shoot.cjs && python3 stack.py && cp out/*.png ../../figs/
```

味の性格の散布図（`figs/character.pdf`）は，theme2026-suimin の `src/data/flavorCharacter.json` から描く（matplotlib と LuaLaTeX が必要）．

```shell-session
python3 scripts/plot-character/plot_character.py
```

# textlint

```shell-session
npm run lint
```

# 書き方のルール（esa #9473 より）

- 句読点は「，」「．」
- 文献の書式は TVCG に従う
- `@@@` は未確定・要確認のところ（`grep -rn @@@ chapter` で探して潰す）
- 論点メモ：esa「ゼミ/2026/suimin/論文/卒業演習レポート 目次と論点メモ」（#9473）
- 一次資料：[theme2026-suimin](https://github.com/vdslab/theme2026-suimin) の `docs/research.md`
