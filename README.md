# rattle-tutorial

위키독스 책 「AI 에이전트 시대의 Rattle 따라하기」의 예제 코드 저장소입니다.

<a href="https://wikidocs.net/book/22694">
  <img src="assets/book-cover.png" alt="「AI 에이전트 시대의 Rattle 따라하기」 책 표지" width="300">
</a>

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
| `ch01/coupon` | "이상"을 "초과"로 옮긴 할인 코드. 예시 테스트, 속성 기반 테스트, 전수 시험 비교. `repeat_property.py`는 속성 기반 테스트를 50번 되풀이 (01-1, 01-2) | 파이썬으로 실행 |
| `ch01/night` | Claude Code가 쓴 야간 근무 계산과 테스트. 모두 통과하지만 24시간 당직을 0분으로 계산 (01-4) | 파이썬으로 실행 |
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
| `ch05/discount` | 할인 계산기: 정책 표를 정리로 넣은 명세 + 구현 (05-1) | 통과 |
| `ch05/discount_gt` | 쿠폰 조건의 이상을 초과로 바꿈 | 실패 (반례 price = 30000) |
| `ch05/discount_nocap` | 할인 상한 누락 | 실패 (exact, cap) |
| `ch05/discount_weak_wrong` | 범위만 약속한 계약 + 할인하지 않는 구현 | 통과 (계약의 빈틈) |
| `ch05/discount_strong_wrong` | 정확한 계약 + 할인하지 않는 구현 | 실패 (exact) |
| `ch05/divide` | 사전조건 없는 나눗셈 | 실패 (반례 people = 0) |
| `ch05/divide_requires`, `ch05/divide_option` | 사전조건 또는 Option으로 0을 처리 | 통과 |
| `ch05/index` | 안전한 배열 접근 두 가지 (05-2) | 통과 |
| `ch05/index_bad` | 확인 없이 첫 원소 접근 | 실패 (in_bounds) |
| `ch05/stack`, `ch05/queue` | 용량 불변조건을 가진 스택과 큐 | 통과 |
| `ch05/stack_bad` | 용량 확인을 지운 push | 실패 (불변조건, full) |
| `ch05/max_index` | 배열에서 가장 큰 원소의 위치 (05-3) | 통과 |
| `ch05/max_index_bad` | 비교 방향이 반대 | 실패 (loop-i-preserved) |
| `ch05/sort_order_only` | 순서만 약속한 계약 + 모두 0으로 덮어쓰는 구현 | 통과 (계약의 빈틈) |
| `ch05/sort_keep_only` | 원소 보존만 약속한 계약 + 아무것도 하지 않는 구현 | 통과 (계약의 빈틈) |
| `ch05/sort_std` | 두 속성을 모두 약속 + 표준 라이브러리 정렬 | 통과 |
| `ch05/insertion_sort` | 두 속성을 모두 약속 + 직접 구현한 삽입 정렬. 증명은 Claude Code가 작성 | 통과 |
| `ch05/insertion_sort_bad` | 비교 방향이 반대인 삽입 정렬 + 같은 증명 | 실패 (증명이 맞지 않음) |
| `ch05/search_linear`, `ch05/search_binary` | 같은 검색 계약, 두 구현 (05-4) | 통과 |
| `ch05/search_none` | 항상 None | 실패 (miss) |
| `ch05/search_binary_bad` | 구간이 줄지 않는 이진 탐색 | 실패 (측도) |
| `ch05/search_binary_skip` | 원소 하나를 건너뛰는 이진 탐색 | 실패 (overflow, preserved) |
| `ch05/search_binary_mid` | 중간 위치를 합의 절반으로 계산 | 통과 |
| `ch05/search_linear_unsorted` | 정렬 전제를 뺀 순차 탐색 | 통과 |
| `ch05/search_binary_unsorted` | 정렬 전제를 뺀 이진 탐색 | 실패 (preserved) |
| `ch05/search_demo` | 중복 원소에서 두 구현 비교. main은 증명을 건너뜀 | 실행 |
| `ch06/series_loop` | 1부터 n까지의 합: 반복문 (06-2) | 통과 |
| `ch06/series_formula` | 같은 계약, 공식으로 최적화. Claude Code가 작성 | 통과 |
| `ch06/series_formula_wrong` | 틀린 공식 | 실패 (반례 n = 2) |
| `ch06/bench_loop`, `ch06/bench_formula` | 두 구현의 실행 시간 비교. main은 증명을 건너뜀 | 실행 |
| `ch06/transfer_conflict` | 두 절이 서로 모순인 계약 (06-4) | 실패 (어떤 본문도 불가) |
| `ch06/transfer` | 계좌이체: 요구사항에서 시작한 워크플로의 결과 (06-6) | 통과 |
| `ch06/clamp_buggy` | 승인된 계약 + 버그가 있는 구현. 자동 수정 실습의 출발점 | 실패 (목표 4개) |
| `ch07/pattern_binds` | 패턴 안의 상수 이름이 새 변수가 되는 계약 (07-3) | 통과 (계약의 함정) |
| `ch07/pattern_fixed` | 등식으로 고친 계약 + 같은 본문 | 실패 (returns) |
| `ch07/minus_stops` | 계약의 뺄셈은 0에서 멈추고, 0으로 나누면 0 | 통과 (계약의 함정) |
| `ch07/vacuous` | 만족할 수 없는 사전조건 | 통과 (계약의 함정) |
| `ch07/aborts` | 결과를 내기 전에 언제나 메모리 부족으로 중단되는 본문 | 통과 (계약의 함정) |
| `ch07/aborts_run` | 위 함수를 실행. main은 증명을 건너뜀 | 실행 (start 출력 후 중단) |
| `ch08/ontology` | 가상 서점과 장비 대여의 온톨로지. OWL 추론기와 SHACL 검사기 비교 스크립트 (08-1) | 파이썬으로 실행 |
| `ch08/shop_model` | 온톨로지의 개념을 타입과 불변조건으로 | 통과 |
| `ch08/shop_model_bad` | 배송 확인을 빼고 반품 완료 | 실패 (불변조건) |
| `ch08/rules_literal` | 반품 규정을 문장 그대로 옮긴 계약 (08-2) | 실패 (조항 충돌, 목표 4개) |
| `ch08/rules_gap` | 누락이 있는 계약 + 다르게 판정하는 두 구현 | 통과 (계약의 빈틈) |
| `ch08/gap_probe` | 같은 계약에 두 번 물어 누락을 찾는 함수 | 실패 (반례 8일째) |
| `ch08/return_policy` | 충돌과 누락을 정리한 최종 계약 | 통과 |
| `ch08/lending` | 장비 대여 판정 (08-3). 계약 초안과 구현은 Claude Code가 작성 | 통과 |
| `ch09/approval` | 결재 문서: 승인 권한, 자기 승인 금지, 재승인 (09-1) | 통과 |
| `ch09/approval_gap` | "고치면 다시 승인"을 뺀 계약 + 승인을 남겨 두는 구현 | 통과 (계약의 빈틈) |
| `ch09/parking` | 주차 요금: 구간 요금, 상한, 할인, 단조성 (09-2) | 통과 |
| `ch09/parking_all` | 5,764건 전수 테스트. `check.py`로 비교하고 `test_check.py`는 그 비교기를 시험. main은 증명을 건너뜀 | 실행, 불일치 0건 |
| `ch09/parking_late` | 24시간 확인을 덧셈으로 바꿈 | 실패 (overflow). 전수 테스트는 통과 |
| `ch09/parking_misread` | 명세와 구현이 요금표를 똑같이 잘못 읽음 | 통과. 전수 테스트는 불일치 1,368건 |
| `ch09/billing` | 토큰 과금: 비용, 한도, 재전송의 이중 과금 방지 (09-3) | 통과 |

실패가 정상인 예제에는 `manual` 태그를 붙여 `bazel build //...`에서 빠지게 했습니다.

결과는 기준 커밋에서 직접 실행해 확인한 것입니다. 예제는 장별 폴더로 계속 추가합니다.

## 연습용 폴더

`chNN/` 아래에는 완성본이 들어 있습니다. 책을 따라 직접 만드는 크레이트는 `work/` 아래에 둡니다. 커밋되지 않는 폴더이므로 완성본을 건드리지 않고 연습할 수 있습니다.

```sh
mkdir -p work
cp -r ch06/series_loop work/    # 예: 06-2의 출발점을 복사
bazel build //work/series_loop
```

## 명세 잠금 도구

`tools/spec_lock.py`는 승인된 명세(specs, 계약, 타입, 빌드 설정)가 바뀌었는지 대조합니다. 함수 본문과 증명은 대상이 아닙니다.

```sh
python3 tools/spec_lock.py lock  ch06/transfer    # 승인할 때 사람이 실행
python3 tools/spec_lock.py check ch06/transfer    # 바뀌었으면 종료 코드 1
```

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
