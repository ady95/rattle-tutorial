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

| 경로 | 내용 | 결과 |
|---|---|---|
| `ch02/clamp` | Claude Code가 요구사항에서 생성한 크레이트 (02-4) | 통과 |
| `ch03/hello` | Hello World (Rust 방언) | 통과, 실행 |
| `ch03/basics` | 변수, 타입, 함수 (Rust 방언) | 통과, 실행 |
| `ch03/overflow` | 넘칠 수 있는 덧셈, 증명 포함 빌드 | 실패 (오버플로 목표) |
| `ch03/overflow_unproved` | 같은 소스, 증명을 건너뛴 빌드 | 빌드 성공, 44 출력 |
| `ch03/add_requires` | 사전조건으로 오버플로를 막은 덧셈 | 통과 |
| `ch03/max_weak` | 약한 계약(결과가 두 입력 이상) + 올바른 구현 | 통과 |
| `ch03/max_weak_wrong` | 약한 계약 + 항상 255를 반환하는 구현 | 통과 (계약의 빈틈) |
| `ch03/max_strong` | 강한 계약(결과가 둘 중 큰 값과 같음) + 올바른 구현 | 통과 |
| `ch03/max_strong_wrong` | 강한 계약 + 항상 255를 반환하는 구현 | 실패 (반례 x = 0, y = 0) |
| `ch03/max_oneof` | 보완한 계약(두 입력 이상이고 둘 중 하나) + 올바른 구현 | 통과 |
| `ch03/max_oneof_wrong` | 보완한 계약 + 항상 255를 반환하는 구현 | 실패 (반례 x = 0, y = 0) |
| `ch04/antt_intro` | AnTT 단독 프로젝트: 정의, 정리, 귀납법 (04-3). `antt check src`로 검사 | 5개 선언 통과 |
| `ch04/caller` | 사전조건을 어기는 호출 (04-1) | 실패 (clamp-requires) |
| `ch04/percent` | 불변조건을 가진 타입 (04-2) | 통과 |
| `ch04/count` | while 반복문: 불변조건과 측도 (04-4) | 통과 |
| `ch04/count_nomeasure` | 측도 없음 | 실패 (측도 누락) |
| `ch04/count_partial` | total 표시 없음, 측도 없음 | 통과 (부분 정확성) |
| `ch04/sum` | 배열 합계: 불변조건 포함 완성본 (04-5) | 통과 |
| `ch04/sum_noinv` | 불변조건 없음 | 실패 (overflow, returns) |
| `ch04/sum_wrong` | 누적값을 1에서 시작 | 실패 (loop-x-init) |
| `ch04/sum_norequires` | 사전조건 없음 | 실패 (overflow) |
| `ch04/sum_weakinv` | 약한 불변조건 | 실패 (overflow, preserved, returns) |
| `ch06/clamp_buggy` | 승인된 계약 + 버그가 있는 구현. 자동 수정 실습의 출발점 | 실패 (목표 4개) |

실패가 정상인 예제에는 `manual` 태그를 붙여 `bazel build //...`에서 빠지게 했습니다.

결과는 기준 커밋에서 직접 실행해 확인한 것입니다. 예제는 장별 폴더로 계속 추가합니다.

## Claude Code로 작업하기

공식 Skill 두 개를 Rattle 저장소에서 복사해 둡니다. 작업 규칙은 이 저장소의 `CLAUDE.md`에 있습니다.

```sh
mkdir -p .claude/skills
cp -r ../rattle/skills/rattle ../rattle/skills/antt .claude/skills/
```

## 주의

Rattle은 연구용 프리뷰입니다. 유지보수가 보장되지 않고 알려진 결함이 있으므로, 이 저장소의 코드는 학습용으로만 사용하세요. 본문의 요금과 업무 정책은 교육용 가정입니다.

## 라이선스

예제 코드는 Apache License 2.0을 따릅니다.
