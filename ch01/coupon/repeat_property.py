"""속성 기반 테스트를 50번 되풀이해 오류를 몇 번 찾는지 센다.

Hypothesis는 한 번 찾은 반례를 저장해 두었다가 다음 실행에서 먼저 넣는다.
매번 처음부터 찾게 하려고 저장 기능을 끈다(database=None).
입력은 무작위이므로 횟수는 실행할 때마다 달라진다.
"""
from hypothesis import given, settings, strategies as st

from coupon import discount


@settings(database=None)
@given(st.integers(min_value=0, max_value=1_000_000))
def check(price):
    assert (discount(price) == 5000) == (price >= 30000)


found = 0
for _ in range(50):
    try:
        check()
    except AssertionError:
        found += 1
print(f"50번 중 {found}번 찾음")
