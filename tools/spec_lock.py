#!/usr/bin/env python3
"""승인된 명세가 바뀌지 않았는지 확인한다.

  python3 tools/spec_lock.py lock  ch06/clamp_buggy   # 승인: 지금 상태를 기록
  python3 tools/spec_lock.py check ch06/clamp_buggy   # 대조: 바뀌었으면 종료 코드 1

잠그는 것: specs/ 전체, BUILD.bazel, src/에서 함수 본문을 뺀 나머지(서명, 계약, 타입, 속성).
잠그지 않는 것: 함수 본문, proofs/.
"""
import difflib
import json
import pathlib
import re
import sys

CLAUSE = re.compile(r"(requires|ensures|ghost)\*?(\s+\w+)?\s*:?\s*$")


def close(text, i):
    """i에 있는 여는 중괄호와 짝이 되는 닫는 중괄호의 위치."""
    depth = 0
    for j in range(i, len(text)):
        depth += {"{": 1, "}": -1}.get(text[j], 0)
        if depth == 0:
            return j
    raise SystemExit("중괄호의 짝이 맞지 않는다")


def without_bodies(text):
    out, at = [], 0
    for m in re.finditer(r"\bfn\s+\w+", text):
        if m.start() < at:
            continue
        i = m.end()
        while i < len(text):
            if text[i] == ";":  # 본문이 없는 선언
                break
            if text[i] == "{":
                if CLAUSE.search(text[m.end():i]):
                    i = close(text, i)  # 계약 절은 남긴다
                else:
                    out += [text[at:i], "{ ... }"]
                    at = close(text, i) + 1
                    break
            i += 1
    return "".join(out) + text[at:]


def snapshot(crate):
    files = [crate / "BUILD.bazel", *crate.glob("specs/**/*.antt"), *crate.glob("src/**/*.rt")]
    shot = {}
    for path in sorted(files):
        text = path.read_text(encoding="utf-8")
        shot[path.relative_to(crate).as_posix()] = without_bodies(text) if path.suffix == ".rt" else text
    return shot


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("lock", "check"):
        raise SystemExit(__doc__)
    crate = pathlib.Path(sys.argv[2])
    store = crate / "spec.lock.json"
    now = snapshot(crate)
    if sys.argv[1] == "lock":
        store.write_text(json.dumps(now, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"잠금: {store} ({len(now)}개 파일)")
        return
    old = json.loads(store.read_text(encoding="utf-8"))
    changed = [n for n in sorted(old.keys() | now.keys()) if old.get(n) != now.get(n)]
    for name in changed:
        a, b = old.get(name, "").splitlines(), now.get(name, "").splitlines()
        print("\n".join(difflib.unified_diff(a, b, "승인본/" + name, "현재/" + name, lineterm="", n=0)))
    if changed:
        raise SystemExit(f"명세가 바뀌었다: {', '.join(changed)}")
    print("명세가 승인본과 같다")


main()
