# 図の範囲と検証

2026-12-30 JST に [TESLA Katalog 5（1989）](https://teslakatalog.cz/download/tesla_katalog_5_1989_bw.pdf#page=157) の共通出力段と[個別7図](../patterns/README.md)を目視照合しました。読取確度は各図90%以上と判断しました。参照ファイル SHA-256 は `d9949396a102affee2ac64d31aa555b665f21bbbad514748f5a1082658dcc72c`。巻ごとの情報は[資料台帳](https://github.com/radiann-kswg/TeslaMHSeriesCollection/blob/main/datasheets/catalogs.json)にあります。

- 共通段は部品の種類と8ネットの接続を検証します。抵抗値や実素子モデルを仮定したアナログ解析は行いません。
- 個別図は保存した KiCad 回路図から XML を出力し、図の配置とは別に定義した端子表と真理値を全入力で照合します。74ALS10 が512通り、ほか6図が各256通りです。
- 実装用の基板、実測波形、実機動作は扱いません。
