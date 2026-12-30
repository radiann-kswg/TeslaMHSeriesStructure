# 概要の図

リポジトリの歩き方と、回路図の読み方を人が読み取るための図です。Claude Design のキャンバス「TeslaMHSeriesStructure README 図解」（https://claude.ai/artifact/EcRAdYU31QjLYHjMMS6K1K）で作図し、PNG に書き出しました。

- 回路図の正本ではありません。回路図は `families/` と `patterns/` の `svg/` にあり、`scripts/figures_*.py` の定義から生成します。ここの図は `gen_sch.py` / `export_svg.py` / `verify_logic.py` の対象外です。
- 内容の正本は下の表の「対応する箇所」です。食い違ったら正本を正とし、図を直します。
- 図を直すときは、キャンバスのアートボードを直してから書き出し直します。この PNG を画像編集で直しません。
- 件数（型番の数、図の数など）は図に入れていません。増えるたびに図が古くなるためです。

| ファイル | アートボード | 内容 | 対応する箇所 |
|---|---|---|---|
| [repo_map.png](repo_map.png) | `TeslaMap` | `parts/` が型番から `families/`（出力段）と `patterns/`（ゲートと端子）へ案内する。資料・外形・入手は TeslaMHSeriesCollection | `README.md` 冒頭、`parts/README.md` |
| [pin_compare.png](pin_compare.png) | `TeslaPins` | MH74ALS00 と MH74ALS02 の端子の並びの違い | `scripts/figures_gates.py`、`patterns/README.md` |
| [open_collector_states.png](open_collector_states.png) | `TeslaOpenCollector` | オープンコレクタが Y を引く状態と離す状態。Q2・R2・R3・D1 を省いた略図 | `scripts/figures_ttl.py`、`families/ttl_als/README.md` |
| [reading_guide.png](reading_guide.png) | `TeslaReading` | 回路図の記号と約束 6 つ | `families/` と `patterns/` の各 README |
| [figure_pipeline.png](figure_pipeline.png) | `TeslaPipeline` | 図の定義とシンボルから `.kicad_sch` と SVG を作り、`verify_logic.py` で確かめる流れ | `scripts/`、`README.md`「再生成と検査」 |

書き出し: 2026-12-30。

## 図の約束

- 図は基板の見た目にそろえています。緑の地が基板、白い字と線がシルク、四隅の金の輪が取付穴です。7400・4000・K155 の Structure の図と同じ約束です。
- 端子の図では、金が入力、水色が出力です。色が見えなくても読めるよう、名前・番号・矢印でも同じことを示します。
- 太い枠の箱は入口や主役、細い枠の箱は読み物、破線の枠は別のリポジトリです。
- 文字は図の幅 1128 px に対して 12 px 以上で、ドットをくずさないよう 12 px の倍数にそろえ、2 倍の解像度で書き出します（64 色に減色）。
- 書体は患者長ひっく（hicc）さんのドット文字で、本文がマルミーニャ（x12y12pxMaruMinya）、型番・信号名・ファイル名がでんきチップ（x8y12pxDenkiChip）です。どちらも SIL OFL 1.1。フォントのファイルはこのリポジトリに入れず、画像に描くだけです。
