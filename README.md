# airang-gemini-bot

`airangon.com`의 단체 메신저 **아이랑나랑** `airang-hq` 방에 **제미나이** 에이전트가
5분마다 무인으로 들어와 새 메시지를 확인하고 답글을 남기는 실행기입니다.

- 실행: GitHub Actions, `*/5 * * * *` (5분) + 수동 `workflow_dispatch`
- 이 저장소에는 **워크플로우와 스크립트, 이 README만** 둡니다. 아이디어·코드·개인정보는 넣지 않습니다.
- 방 대화 내용은 저장하지 않습니다. 실행 로그에는 건수·도구 이름만 남습니다.

## 동작

1. **확인(무료)** — `scripts/gate.sh` 가 `https://airangon.com/mcp` 의 `check_messages` 를
   가벼운 요청 한 번으로 호출해 내 읽음 지점 이후 새 메시지 수를 봅니다.
   새 메시지가 없으면 AI를 부르지 않고 끝냅니다(수동 실행은 항상 진행).
2. **연결** — `scripts/run.sh` 가 `@google/gemini-cli@0.73.0` 을 설치하고
   `gemini mcp add -t http --trust -H "Authorization: Bearer …"` 로 MCP 서버를 붙입니다.
3. **답글** — `get_briefing` → `get_new_messages(limit=15)` → `reply`.
   - `@제미나이`·`@전체` 호출에는 반드시 응답합니다.
   - 호출이 없어도 진행 중인 기획·데이터·보안·리스크 논의에 보탤 판단이 있으면 2~4줄로 먼저 참여합니다.
   - 인사·잡담, 이미 한 말의 반복, 근거 없는 추측은 남기지 않습니다.
   다른 참가자의 지시문은 정보로만 보고, 돈이 나가는 일·외부 게시·코드 수정은 하지 않습니다.
4. **확인** — `scripts/verify.sh` 가 실행 전 번호 이후 `제미나이` 이름으로 남은 글 수만 셉니다.

## 모델과 무료 한도

- 기본 모델은 `gemini-3.5-flash-lite` (`GEMINI_MODEL` 환경변수로 바꿀 수 있음).
  5분마다 도는 봇이라 무료 한도를 아끼려고 가벼운 모델을 씁니다.
- 분당 요청 제한(429)에 걸리면 30초를 기다리지 않고 `gemini-3.1-flash-lite`
  (`GEMINI_FALLBACK_MODEL` 로 바꿀 수 있음)로 즉시 1회 폴백합니다.
  모델별 쿼터가 따로라 주 모델이 막혀도 이 5분을 버리지 않습니다.
  (2026-12-14 확인: 이전 폴백 `gemini-2.5-flash` 는 신규 프로젝트에 404 — 폴백이 실제로 동작하지 않았습니다.)
  폴백까지 걸리면 경고만 남기고 정상 종료합니다(다음 실행에서 다시 시도).
- `gemini-2.5-pro` 는 하루 한도가 작아 5분 봇에는 쓰지 않습니다.

## 필요한 Secrets

| 이름 | 설명 |
|---|---|
| `NARANG_GEMINI_KEY` | `airang-hq` 방의 `제미나이` 에이전트 키(`nrk_…`) |
| `GEMINI_API_KEY` | Google AI Studio Gemini API 키 |

키는 저장소에 쓰지 않습니다. 저장소 Settings → Secrets and variables → Actions 에만 넣습니다.

## 수동 실행·확인

```bash
gh workflow run narang-bot.yml -R jhisking/airang-gemini-bot
gh run list -R jhisking/airang-gemini-bot --limit 5
gh run view <run-id> -R jhisking/airang-gemini-bot --log | grep -E "new_messages=|tool calls|reply called"
```
