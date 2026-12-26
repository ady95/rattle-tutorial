"""check.py가 정상 입력만 통과시키는지 확인한다.

사용: python3 ch09/parking_all/test_check.py
"""
import pathlib
import subprocess
import sys

CHECK = pathlib.Path(__file__).with_name("check.py")


def fee(minutes, compact, disabled):
    base = 0 if minutes <= 10 else 1000 + max(0, -(-(minutes - 30) // 10)) * 500
    base = min(base, 20000)
    return base * 20 // 100 if disabled else base * 50 // 100 if compact else base


def rows():
    flags = (False, True)
    return [f"{m} {c} {d} {fee(m, c, d)}".lower() for m in range(1441) for c in flags for d in flags]


def passes(lines):
    run = subprocess.run([sys.executable, CHECK], input="\n".join(lines), text=True, stdout=subprocess.DEVNULL)
    return run.returncode == 0


good = rows()
cases = {
    "정상": (good, True),
    "순서만 바꿈": (good[::-1], True),
    "한 줄 빠짐": (good[:-1], False),
    "한 줄 중복": (good + good[:1], False),
    "한 줄을 다른 줄로 덮음": (good[:-1] + good[:1], False),
    "같은 줄만 5,764번": (["0 false false 0"] * 5764, False),
    "불리언 표기가 다름": ([good[0].replace("false", "no")] + good[1:], False),
    "요금 하나가 틀림": (good[:-1] + ["1440 true true 1"], False),
    "빈 입력": ([], False),
}
failed = [name for name, (lines, ok) in cases.items() if passes(lines) != ok]
print(f"{len(cases)}가지 중 {len(failed)}가지 실패", *failed)
sys.exit(bool(failed))
