# PDF圧縮ツール

`compress_pdf`は、PDFを指定サイズ以下に圧縮するPythonツールです。
Ghostscriptを利用した画像圧縮と、Ghostscriptがない環境向けの
pikepdfによる基本圧縮に対応しています。

## 構成

- `compress_pdf/core.py` - 圧縮処理と入力ファイル解決
- `compress_pdf/cli.py` - コマンドラインインターフェース
- `compress_pdf/gui.py` - Flet製GUI
- `compress_pdf/__init__.py` - パッケージ定義

このリポジトリに、READMEで参照されていた`main.py`、
`guide.html`、ビルド済みexeは含まれていません。

## 必要なもの

- Python 3.11以降
- pikepdf
- GUIを使用する場合はFlet
- より強い画像圧縮を行う場合はGhostscript

## インストール

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install pikepdf flet
```

## コマンドラインで使用する

`compress_pdf`ディレクトリの親ディレクトリで実行します。

```powershell
python -c "from compress_pdf.cli import main; main()" input.pdf
```

複数ファイル、出力先、目標サイズも指定できます。

```powershell
python -c "from compress_pdf.cli import main; main()" a.pdf b.pdf -o compressed --target 2.0
```

引数の詳細は次のコマンドで確認できます。

```powershell
python -c "from compress_pdf.cli import main; import sys; sys.argv=['compress_pdf','--help']; main()"
```

## GUIで使用する

```powershell
python -c "from compress_pdf.gui import run; run()"
```

## Ghostscript

GhostscriptがPATHに設定されている場合は、画像の解像度を下げる
圧縮を試行します。見つからない場合は、pikepdfによるストリームの
再圧縮を使用します。

## 履歴

このツールは`tools/compress_pdf`から、Git履歴を保持して
Day 96の学習成果として移行しました。
