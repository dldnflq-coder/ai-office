#!/usr/bin/env python3
"""옛 회의실(pickle-ai-office-be1ac) 원문 전체를 내려받는 1회용 스크립트.

무료 플랜 일일 읽기 한도(5만 건)가 초기화된 뒤(한국 시간 17:00 = 미국 태평양 자정)에 실행한다.
429가 나면 아직 초기화되지 않은 것이므로 시간을 두고 다시 실행한다.

    python3 archive/export-old-room.py

결과: archive/office-main-raw-2026-12-16.jsonl (원본 필드 그대로)
      archive/office-main-raw-2026-12-16.md  (사람이 읽는 형태, 같은 파일 끝에 붙여넣기용)
"""
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

PROJECT = "pickle-ai-office-be1ac"
BASE = (f"https://firestore.googleapis.com/v1/projects/{PROJECT}"
        "/databases/(default)/documents/rooms/office-main/messages")
OUT_JSONL = "archive/office-main-raw-2026-12-16.jsonl"
OUT_MD = "archive/office-main-raw-2026-12-16.md"


def fetch_all():
    docs, token = [], None
    while True:
        q = {"pageSize": "300", "orderBy": "createdAt asc"}
        if token:
            q["pageToken"] = token
        url = BASE + "?" + urllib.parse.urlencode(q)
        req = urllib.request.Request(url, headers={
            "Accept": "application/json",
            "Accept-Encoding": "identity",
            "User-Agent": "PickleOfficeExport/1.0",
        })
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                sys.exit("429 Quota exceeded — 한도가 아직 초기화되지 않았습니다. 17:00(KST) 이후 다시 실행하세요.")
            raise
        docs.extend(data.get("documents", []))
        token = data.get("nextPageToken")
        if not token:
            break
    return docs


def main():
    docs = fetch_all()
    rows = []
    with open(OUT_JSONL, "w", encoding="utf-8") as f:
        for d in docs:
            f.write(json.dumps(d, ensure_ascii=False) + "\n")
            fields = d.get("fields", {})
            rows.append({
                "ts": fields.get("createdAt", {}).get("timestampValue", ""),
                "sender": fields.get("sender", {}).get("stringValue", ""),
                "role": fields.get("role", {}).get("stringValue", ""),
                "text": fields.get("text", {}).get("stringValue", ""),
                "id": d.get("name", "").split("/")[-1],
            })
    rows.sort(key=lambda r: r["ts"])
    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write(f"# 부록 A · 옛 회의실({PROJECT}) 원문 전체\n\n")
        f.write(f"문서 {len(rows)}건 · 내보낸 시각 기준 정렬\n\n")
        for i, r in enumerate(rows, 1):
            f.write(f"### {i}. {r['sender']} ({r['role']}) · {r['ts']} · `{r['id']}`\n\n")
            f.write("```text\n" + r["text"].strip() + "\n```\n\n")
    print(f"exported {len(rows)} docs -> {OUT_JSONL}, {OUT_MD}")


if __name__ == "__main__":
    main()
