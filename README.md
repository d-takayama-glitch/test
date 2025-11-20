# 会議音声を文字起こしするシンプルなツール

`transcribe.py` は OpenAI Whisper を使って音声ファイルを文字起こしする簡易 CLI です。ローカルに保存した会議録音をテキスト化したり、タイムスタンプ付きのセグメント JSON を保存できます。

## セットアップ
1. Python 3.10 以降を用意します。
2. 依存関係をインストールします。
   ```bash
   pip install -r requirements.txt
   ```
   > Whisper は重めのモデルをダウンロードします。GPU がある環境だと高速に動作します。

## 使い方
```bash
python transcribe.py <audio_file> --model small --language ja \
  --text-output output/transcript.txt --segments-output output/segments.json
```

- `<audio_file>`: mp3 / wav / m4a などの音声ファイルパス。
- `--model`: Whisper のモデルサイズ（`tiny` `base` `small` `medium` `large` など）。デフォルトは `small`。
- `--language`: 言語コード。未指定なら自動判別。
- `--text-output`: テキストを書き出すパス。省略時は標準出力に表示。
- `--segments-output`: タイムスタンプや確信度を含むセグメント JSON の保存先。

### 出力例
- `transcript.txt`: 文字起こし結果のみ。
- `segments.json`: Whisper のセグメント配列。必要に応じて会議メモや字幕に加工できます。

## よくある質問
- **長時間の音声でも使えますか？** 可能ですが、モデルサイズを小さめにしたり GPU を利用すると処理が安定します。
- **日本語以外にも対応していますか？** `--language` を `en` などに指定するか、未指定のまま自動検出に任せてください。
