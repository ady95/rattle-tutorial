# 작업 규칙 — rattle-tutorial

「AI 에이전트 시대의 Rattle 따라하기」의 예제 저장소다. Rattle은 Rust도 Lean도 아니다. 코드를 쓰기 전에 `.claude/skills/rattle/SKILL.md`를, AnTT 파일을 쓰기 전에 `.claude/skills/antt/SKILL.md`를 읽는다.

## 구조

- Rattle 저장소는 `../rattle`에 있고 컴파일러는 이미 빌드되어 있다 (`../rattle/rattle/build/rattle`). 다시 빌드하지 않는다.
- 예제는 `chNN/크레이트이름/` 아래에 둔다. 크레이트마다 `BUILD.bazel`, `src/`, `specs/`, `proofs/`를 가진다.
- 빌드와 검증: 저장소 루트에서 `bazel build //chNN/크레이트이름`. 빌드가 성공해야 검증된 것이다.

## 수정해도 되는 파일

| 파일 | 수정 |
|---|---|
| `src/`의 함수 본문 | 가능 |
| `proofs/` | 가능 |
| `specs/`, `src/`의 `requires`·`ensures` | **승인된 뒤에는 불가.** 아래 절차를 따른다 |
| `BUILD.bazel` | 크레이트를 새로 만들 때만. `proved = False`, `unproved`, `axioms`를 추가하지 않는다 |
| `../rattle` 아래의 모든 것 | 불가 |

## 명세 변경 절차

명세(`specs/`)와 계약(`requires`, `ensures`)은 사람이 검토해 승인한다.

1. 새 크레이트를 만들 때는 명세와 계약 초안을 쓰되, 보고서에 "검토 필요"로 표시한다.
2. 이미 있는 명세나 계약을 바꿔야 증명이 된다고 판단하면 **바꾸지 말고 멈춘다.** 어떤 목표가 왜 증명되지 않는지, 반례가 있는지를 보고한다.
3. 통과시키기 위해 계약을 약하게 하거나, 사전조건을 강하게 하거나, 증명을 건너뛰게 하지 않는다.
4. `tools/spec_lock.py lock`은 사람만 실행한다. `spec.lock.json`을 만들거나 고치지 않는다.

## 끝내기 전에

- `bazel build`가 종료 코드 0으로 끝나는지 확인한다.
- 계약이 너무 약하지 않은지 확인한다: 본문을 일부러 틀리게 바꿔 빌드가 거부하는지 본 뒤 되돌린다.
- 보고서에 적는다: 만든 파일, 빌드 결과, 망가뜨려 본 결과, 증명된 속성, 증명되지 않은 속성.
