# TeslaMHSeriesStructure

チェコスロバキアの TESLA 製 MH シリーズを、内部の出力段とパッケージの論理に分けて読める回路資料です。[TeslaMHSeriesCollection](https://github.com/radiann-kswg/TeslaMHSeriesCollection) の `structures/` からも参照できます。

![型番から parts/ に入り、出力段の families/ と、ゲートと端子の patterns/ へ分かれる。資料・外形・入手は TeslaMHSeriesCollection で読む。はじめは MH74ALS00、MH74ALS02、families/ttl_als/ の順に見る](docs/design/images/repo_map.png)

| 調べたいこと | 入口 |
|---|---|
| 出力が電流を引き込む経路 | [ALS のオープンコレクタ出力段](families/ttl_als/README.md) |
| DIL-14 の信号端子と論理 | [7種類のゲート図と資料ページ](patterns/README.md) |
| MH102・MH103・MHB192 と型番の読み分け | [型番索引](parts/README.md) |
| 検証の範囲と出典 | [記録](docs/DECISIONS.md) |

## 読み比べる

MH74ALS00 の第1ゲートは1・2番入力、3番出力です。MH74ALS02 では1番が出力、2・3番が入力に変わります。図の P はパッケージ端子番号です。電源・未接続端子を省いています。

![MH74ALS00 と MH74ALS02 を上から見た端子の並び。00 は 1・2 番が入力で 3 番が出力、02 は 2・3 番が入力で 1 番が出力](docs/design/images/pin_compare.png)

回路図では、同じ MH74ALS00 を次のように描きます。

![MH74ALS00 の4つの NAND と端子番号](patterns/02_nand_and_gates/svg/mh74als00.svg)

図で使う記号は次の 6 つです。

![回路図の記号 6 つ。NPN トランジスタ、ダイオードと抵抗、オープンコレクタの Y、P と 2 桁の端子番号、反転を表す先の丸、図に描かない電源と未接続の端子](docs/design/images/reading_guide.png)

## 再生成と検査

![図の作り方。scripts/ の図の定義と lib/ のシンボルから gen_sch.py が .kicad_sch を作り、export_svg.py が SVG に書き出す。verify_logic.py は、KiCad が読み取った接続を照合表や真理値と比べ、ERC をかける](docs/design/images/figure_pipeline.png)

Python 3.10 以上と KiCad 10（標準シンボルを含む）を使用します。必要に応じて `KICAD_CLI` と `KICAD_SYMBOL_DIR` を指定します。既存図の検査だけなら最後の行を実行します。

```sh
python scripts/gen_lib.py
python scripts/gen_sch.py
python scripts/export_svg.py
python scripts/verify_logic.py
```

生成器は [K155SeriesStructure](https://github.com/radiann-kswg/K155SeriesStructure/tree/a9fc325b2339306cb531cdedb869bde17b3a50bb/scripts) を基にしています。[MIT](LICENSE) と [SOUL.md の利用条件](ROLEPLAY-LICENSE.md)を参照してください。
