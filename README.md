# seisou-pdf

[English](README.en.md) · [MIT](LICENSE)

日本語の清掃仕様書PDFから、同じ行にある面積と年間回数の候補をCSVに書き出す小さなPythonツールです。処理はローカルで完結します。

**出力には合計行や同名の行も含まれます。** そのまま足すと二重計上になる場合があります。必ず原本の見出し・注記と各行を照合してください。

[自分の仕様書で使えるか確認する](GUIDE.md)　｜　[ZIPをダウンロード](https://github.com/t-oho-byte/seisou-pdf/archive/refs/heads/main.zip)

## インストール前に試す

[架空の仕様書を開く](examples/sample.pdf) → [抽出した5行を確認する](examples/sample.csv)

1ページ目の「東館① 床洗浄」は面積 1200.5㎡、年2回です。2ページ目の「合計」も抽出されます。ページ番号と行番号を手掛かりに原本と見比べてください。

[架空の例で抽出の問題を報告する](https://github.com/t-oho-byte/seisou-pdf/issues/new?template=extraction.md)

## 使い方

Python 3.10以上。macOS・Linuxでは展開したフォルダで次を実行します。初回の依存パッケージ取得にはネット接続が必要です。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
seisou-pdf examples/sample.pdf output.csv
python -m unittest -v
```

架空のサンプルでは5行が出力されます。出力先には毎回新しいファイル名を指定してください。

| page | line | label | area_m2 | times_per_year |
|---|---|---|---|---|
| 1 | 3 | 東館① 床洗浄 | 1200.5 | 2 |
| 1 | 4 | 西館 ガラス清掃 | 45.8 | 6 |

page はPDFの先頭を1としたページ、line はそのページの抽出テキストの行番号です。

## 対応範囲

「東館 床洗浄 120㎡ 年2回」「西館 年6回 45.8m²」のように、名称・面積・年間回数を空白で区切った行が対象です。月・週単位の換算、OCR、表の復元、集計には対応しません。画像や複数行に分かれた情報は欠落し、数値が別の列に結び付く場合があります。

信頼できるPDFのみ使用してください。不具合の報告には架空の入力例と期待する結果を添え、顧客資料や実際の出力ファイルは掲載しないでください。
