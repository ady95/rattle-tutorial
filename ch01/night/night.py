"""야간 근무 시간(22:00 ~ 다음 날 06:00) 계산."""

DAY = 24 * 60
NIGHT_START = 22 * 60
NIGHT_END = 6 * 60


def _to_minutes(time: str) -> int:
    hours, minutes = time.split(":")
    return int(hours) * 60 + int(minutes)


def night_minutes(start: str, end: str) -> int:
    """start부터 end까지의 근무 중 야간에 해당하는 분을 돌려준다.

    end가 start보다 이르면 다음 날 퇴근으로 본다. 두 시각이 같으면 0분이다.
    """
    begin = _to_minutes(start)
    finish = _to_minutes(end)
    if finish < begin:
        finish += DAY

    total = 0
    # 전날 밤, 당일 밤, 다음 날 밤. 늦게 출근하면 다음 날 밤까지 걸칠 수 있다.
    for day in (-1, 0, 1):
        night_begin = day * DAY + NIGHT_START
        night_finish = (day + 1) * DAY + NIGHT_END
        total += max(0, min(finish, night_finish) - max(begin, night_begin))
    return total
