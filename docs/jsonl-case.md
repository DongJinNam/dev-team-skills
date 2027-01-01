# 테스트 58개가 모두 통과했는데 왜 수정이 필요했나

[English summary](#english-summary) · [실험 기록](decisions/2026-11-07-four-arm-results.md) · [면접 발표 예시](interview-story.ko.md)

주문 한 건을 한 줄로 저장한다고 하자. 주문 ID에 유니코드 줄 구분 문자 U+2028이 들어 있다.
JSON 문자열 안에 들어갈 수 있는 문자지만 Python의 `splitlines()`는 여기서도 줄을 자른다.
그래서 집계기는 정상 주문 하나를 깨진 두 조각으로 읽는다. 주문은 이해를 돕기 위한 예시이며 실제 장애 기록은 없다.

## 로컬에서 확인하기

저장소 루트에서 Python 3.10 이상으로 실행한다. Windows에서는 `python3` 대신 `py -3`을 사용할 수 있다.

```sh
python3 -IB evals/replay_jsonl.py
```

이 명령은 저장된 네 구현을 실행한다. 원본 코드를 확인한 체크아웃에서만 실행한다.
Python 격리 옵션은 보안 샌드박스를 제공하지 않는다. 모델 호출, API 키, 추가 패키지는 필요 없다.

| 관찰 | 기본 Codex | dev-team-skills | Superpowers | ECC |
|---|---:|---:|---:|---:|
| 전체 세 과제의 기존 자동 검사 | 58/58 | 58/58 | 58/58 | 58/58 |
| 독립 검토까지 통과한 과제 | 2/3 | 3/3 | 3/3 | 3/3 |
| JSONL의 사후 검사만 재실행 | 0/5 | 5/5 | 5/5 | 5/5 |

독립 검토자가 기본 구현에서 문제를 찾은 뒤 다섯 검사를 추가했다.
앞의 두 행은 당시 기록이고 명령이 재현하는 것은 마지막 행이다.
[기본 구현](../evals/runs/2026-11-07-four-arm/bugfix-basic/app.py)과
[스킬 적용 구현](../evals/runs/2026-11-07-four-arm/bugfix-dev_team/app.py)을 비교해 보자.

- U+2028과 U+0085가 들어간 ID 두 개는 그대로 유지해야 한다. 스킬 적용 구현은 LF로만 행을 나눈다.
- 추가 필드의 NaN, Infinity, -Infinity는 잘못된 JSON이다. Python 기본 디코더는 이를 허용하므로 스킬 적용 구현은 `parse_constant`에서 거부한다.

## 다음 PR에서 써 보기

예를 들어 문구 한 줄 수정은 기본 모델로 끝낸다. 파서처럼 입력 규칙이 중요한 변경은 아래 요청을 써 본다.

> engineering-squad로 이 PR의 입력 규칙을 검토해 줘. 변경 전후의 실행 결과가 다른 최소 입력 하나를 찾아 줘.
> 어떤 입력을 받아야 하는지 명세에서 근거를 찾아 코드 위치와 함께 적어 줘.
> 실행하지 못했다면 그 이유를 적고, 독립 검토를 받지 못한 경우 미검토로 표시해 줘.

팀에서 실제로 쓸지는 동일한 과제와 모델 설정에서 기본 요청, 위와 같이 구체화한 요청만 사용한 경우,
같은 요청에 스킬을 추가한 경우를 비교해 결정한다. 스킬을 빼는 조건에서는 첫 문장의 스킬 이름만 뺀다.
평가 전에 정답과 허용 시간을 정하고, 조건명을 가린 채 누락된 결함 수와 사람이 수정한 시간, 처리 토큰을 각각 기록한다.
같은 결과를 더 적은 노력으로 얻으면 단순한 방법을 쓴다. 이 세 조건 비교는 아직 진행하지 않았다.

## English summary

Run the command above in a reviewed checkout. It executes four archived Python implementations.
Two valid IDs contain Unicode line separators. Three invalid records include non-finite constants.
Independent review exposed both issues after all four conditions passed 58 original checks across three tasks.
Only the last row is replayed. It is a retrospective diagnostic, not a fresh model evaluation.
The Codex pilot used one run per task and condition. The skill layer took 17.5% more time and
processed 68.3% more tokens than defaults, including cached input. Monetary cost was not measured.
The other two skill sets passed all five probes too. This pilot cannot tell us whether a better prompt alone would suffice,
or how Claude, Gemini or ChatGPT's web interface would perform.
