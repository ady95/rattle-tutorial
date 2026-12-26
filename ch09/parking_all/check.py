"""주차 요금 전수 테스트. 표준 입력으로 받은 요금을 다른 방식으로 계산한 값과 비교한다.

사용: bazel run //ch09/parking_all | python3 ch09/parking_all/check.py
"""
import sys


def expected(minutes, compact, disabled):
    # 공식 대신, 10분 단위가 새로 시작될 때마다 500원씩 더한다.
    if minutes <= 10:
        return 0
    base, end = 1000, 30
    while end < minutes:
        base, end = base + 500, end + 10
    base = min(base, 20000)
    if disabled:
        return base // 5
    return base // 2 if compact else base


flags = ("false", "true")
want = {(m, c, d) for m in range(1441) for c in flags for d in flags}

fees = {}
count = 0
problems = []  # 입력 자체의 문제: 중복, 범위 밖, 빠진 조합
for line in filter(str.strip, sys.stdin):
    minutes, compact, disabled, fee = line.split()
    key = (int(minutes), compact, disabled)
    count += 1
    if key not in want:
        problems.append(f"예상하지 않은 입력 {key}")
    elif key in fees:
        problems.append(f"중복된 입력 {key}")
    else:
        fees[key] = int(fee)
problems += [f"빠진 입력 {key}" for key in sorted(want - fees.keys())]

wrong = []
last = {}
for key in sorted(fees):
    minutes, compact, disabled = key
    fee = fees[key]
    if fee != expected(minutes, compact == "true", disabled == "true"):
        wrong.append(f"{key}: {fee}")
    if fee < last.get((compact, disabled), 0):
        problems.append(f"{key}: 더 짧게 주차한 요금보다 낮음")
    last[compact, disabled] = fee

print(f"{count}건 비교, 불일치 {len(wrong)}건")
if problems:
    print(f"그 밖의 문제 {len(problems)}건")
for line in wrong[:3] + problems[:3]:
    print(" ", line)
sys.exit(bool(wrong or problems))
