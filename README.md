# ビルド

```shell-session
latexmk thesis -pdfdvi
```

# 執筆ファイル

- thesis.tex：タイトル・氏名はここに書く
- chapter/\*.tex：本文
- reference.bib：参考文献の bibtex
- figs/：図用だが入れても特別なことは何もない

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
