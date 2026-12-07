#!/usr/bin/env python3
"""questions.csv の内容を atomic_physics.html に埋め込む。

使い方:  python3 embed_questions.py
CSV の列: 問題管理番号,問題文,図ファイル名,正答,誤答1,誤答2,誤答3
図ファイル名が「なし」の場合は文章のみの問題になる。図は images/ フォルダに置く。
"""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "questions.csv"
HTML_PATH = ROOT / "atomic_physics.html"


def load_questions():
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    questions = []
    for row in rows[1:]:
        if not row or not row[0].strip():
            continue
        qid, text, image, answer, *wrong = [c.strip() for c in row]
        if len(wrong) != 3:
            raise ValueError(f"問題 {qid}: 誤答は3つ必要です")
        if len({answer, *wrong}) != 4:
            raise ValueError(f"問題 {qid}: 選択肢が重複しています")
        image = "" if image in ("", "なし") else image
        if image and not (ROOT / "images" / image).exists():
            raise FileNotFoundError(f"問題 {qid}: images/{image} がありません")
        questions.append({"id": int(qid), "text": text, "image": image,
                          "answer": answer, "wrong": wrong})
    ids = [q["id"] for q in questions]
    if len(set(ids)) != len(ids):
        raise ValueError("問題管理番号が重複しています")
    return questions


def main():
    questions = load_questions()
    data = json.dumps(questions, ensure_ascii=False, indent=1)
    html = HTML_PATH.read_text(encoding="utf-8")
    pattern = re.compile(r"/\*QUESTIONS_START\*/.*?/\*QUESTIONS_END\*/", re.S)
    if not pattern.search(html):
        raise RuntimeError("埋め込み位置のマーカーが見つかりません")
    html = pattern.sub(lambda _: f"/*QUESTIONS_START*/{data}/*QUESTIONS_END*/", html)
    HTML_PATH.write_text(html, encoding="utf-8")
    print(f"{len(questions)} 問を {HTML_PATH.name} に埋め込みました")


if __name__ == "__main__":
    main()
