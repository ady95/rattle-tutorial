"""예시 기반 테스트. 두 개 모두 통과한다."""
from coupon import discount


def test_below():
    assert discount(29999) == 0


def test_above():
    assert discount(30001) == 5000
