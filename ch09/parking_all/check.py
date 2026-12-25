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


rows = [line.split() for line in sys.stdin if line.strip()]
wrong = []
last = {}
for minutes, compact, disabled, fee in rows:
    minutes, fee, key = int(minutes), int(fee), (compact, disabled)
    if fee != expected(minutes, compact == "true", disabled == "true"):
        wrong.append(f"{minutes}분 {key}: {fee}")
    if fee < last.get(key, 0):
        wrong.append(f"{minutes}분 {key}: 요금이 내려감")
    last[key] = fee

print(f"{len(rows)}건 비교, 불일치 {len(wrong)}건")
for line in wrong[:3]:
    print(" ", line)
sys.exit(bool(wrong) or len(rows) != 1441 * 4)
