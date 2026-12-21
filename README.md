# rattle-tutorial

위키독스 책 「AI 에이전트 시대의 Rattle 따라하기」의 예제 코드 저장소입니다.

- 책: [https://wikidocs.net/book/22694](https://wikidocs.net/book/22694)
- 기준: [anthropics/rattle](https://github.com/anthropics/rattle) 커밋 `3237c14` (2026-12-17)

## 사용 방법

이 저장소를 Rattle 저장소 옆에 클론합니다. 위치가 다르면 `MODULE.bazel`의 `path`를 고칩니다. Rattle 컴파일러는 먼저 [공식 안내](https://github.com/anthropics/rattle/blob/main/rattle/README.md)대로 빌드해 두어야 합니다.

```text
~/rattle           # anthropics/rattle 클론, rattle/build/rattle 빌드 완료
~/rattle-tutorial  # 이 저장소
```

```sh
bazel build //ch03/max_weak    # 빌드하면 증명 검사까지 수행한다
```

## 예제 목록

| 경로 | 내용 | 증명 검사 결과 |
|---|---|---|
| `ch03/max_weak` | 약한 계약(결과가 두 입력 이상) + 올바른 구현 | 통과 |
| `ch03/max_weak_wrong` | 약한 계약 + 항상 255를 반환하는 구현 | 통과 (계약의 빈틈) |
| `ch03/max_strong` | 강한 계약(결과가 둘 중 큰 값과 같음) + 올바른 구현 | 통과 |
| `ch03/max_strong_wrong` | 강한 계약 + 항상 255를 반환하는 구현 | 실패 (반례 x = 0, y = 0) |

결과는 기준 커밋에서 직접 실행해 확인한 것입니다. 예제는 장별 폴더로 계속 추가합니다.

## 주의

Rattle은 연구용 프리뷰입니다. 유지보수가 보장되지 않고 알려진 결함이 있으므로, 이 저장소의 코드는 학습용으로만 사용하세요. 본문의 요금과 업무 정책은 교육용 가정입니다.

## 라이선스

예제 코드는 Apache License 2.0을 따릅니다.
