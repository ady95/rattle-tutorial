"""같은 오류를 무작위 시험과 전수 시험으로 찾아 본다."""
import random
import time

from coupon import discount


def wrong(price):
    return (discount(price) == 5000) != (price >= 30000)


random.seed(1)
found = sum(any(wrong(random.randint(0, 1_000_000)) for _ in range(100)) for _ in range(1000))
print(f"무작위 100개씩 1,000번 시험: 오류를 찾은 횟수 {found}")

start = time.perf_counter()
bad = [price for price in range(1_000_001) if wrong(price)]
print(f"0원부터 1,000,000원까지 전수 시험: 틀린 금액 {bad}, {time.perf_counter() - start:.1f}초")
