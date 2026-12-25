"""구매 금액이 30,000원 이상이면 5,000원을 할인한다. 경계에 오류가 있는 예제다."""


def discount(price: int) -> int:
    if price > 30000:
        return 5000
    return 0
