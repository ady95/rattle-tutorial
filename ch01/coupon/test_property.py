"""속성 기반 테스트. 요구사항을 문장 그대로 성질로 적는다."""
from hypothesis import given, strategies as st

from coupon import discount


@given(st.integers(min_value=0, max_value=1_000_000))
def test_discount_from_30000(price):
    assert (discount(price) == 5000) == (price >= 30000)
