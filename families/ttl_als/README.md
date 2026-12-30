# ALS のオープンコレクタ出力段

[TESLA Katalog 5（1989）印刷・PDF 157頁右下](https://teslakatalog.cz/download/tesla_katalog_5_1989_bw.pdf#page=157) の共通回路を [KiCad](open_collector.kicad_sch) で描き起こしました。参照番号はこの図で付けたものです。

![ALS オープンコレクタの出力段](svg/open_collector.svg)

IN は内部の駆動点です。Q1 のコレクタが R1 を介して VCC につながり、エミッタが Q3 のベースを駆動します。同じ点から R2 と R3 を通じて Q2 のベースとコレクタにつながります。Q3 が導通すると Y から GND に電流が流れます。D1 はアノードが GND、カソードが Y のクランプです。

Y を高レベルにする外部プルアップは省略しています。定数や許容電流は図から推定できません。[ゲート図](../../patterns/README.md)の全品にこの段が入っているとは限りません。
