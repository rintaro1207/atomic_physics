# 高校物理 原子分野 80問チャレンジ

スマートフォン向けのクイズアプリ。`atomic_physics.html` をブラウザで開く。

## ファイル構成

| ファイル | 内容 |
|---|---|
| `atomic_physics.html` | アプリ本体（問題データを埋め込み済み） |
| `questions.csv` | 全80問（`sample.csv` と同じ列構成） |
| `images/` | 問題の図（`1.pdf`・`2.pdf` からトリミング） |
| `embed_questions.py` | `questions.csv` を `atomic_physics.html` に埋め込むスクリプト |

`atomic_physics.html` と `images/` は同じ場所に置くこと。

## 問題を編集するとき

1. `questions.csv` を編集する（図を使わない問題は図ファイル名を「なし」にする）
2. `python3 embed_questions.py` を実行する

## メモ

- 回答記録はブラウザの localStorage に保存される（端末・ブラウザごと）。
- 管理者モード：「全80問」を10秒間長押しすると、ロック中でも全80問を出題する。
