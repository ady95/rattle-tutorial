import pytest

from night import night_minutes


@pytest.mark.parametrize(
    "start, end, expected",
    [
        ("09:00", "18:00", 0),  # 주간 근무
        ("22:00", "06:00", 480),  # 야간 전체
        ("21:00", "07:00", 480),  # 야간을 모두 포함
        ("23:00", "02:00", 180),  # 자정을 넘김
        ("18:00", "23:30", 90),  # 저녁에 야간 진입
        ("04:00", "09:00", 120),  # 새벽에 출근
        ("00:00", "06:00", 360),
        ("21:59", "22:01", 1),  # 야간 시작 경계
        ("05:59", "06:01", 1),  # 야간 종료 경계
        ("06:00", "22:00", 0),  # 주간 전체
        ("05:00", "23:00", 120),  # 새벽과 밤 두 구간
        ("09:00", "09:00", 0),  # 출근과 퇴근이 같음
        ("23:00", "22:30", 450),  # 다음 날 밤까지 이어짐
        ("05:00", "04:59", 479),  # 거의 하루 전체: 60분 + 419분
    ],
)
def test_night_minutes(start, end, expected):
    assert night_minutes(start, end) == expected


def _clock(minute):
    return f"{minute // 60:02d}:{minute % 60:02d}"


def test_matches_minute_by_minute_count():
    """15분 간격의 모든 출퇴근 조합을 1분씩 센 결과와 비교한다."""
    for begin in range(0, 1440, 15):
        for finish in range(0, 1440, 15):
            worked = (finish - begin) % 1440
            expected = sum(
                1
                for minute in range(begin, begin + worked)
                if minute % 1440 >= 22 * 60 or minute % 1440 < 6 * 60
            )
            start, end = _clock(begin), _clock(finish)
            assert night_minutes(start, end) == expected, (start, end)
