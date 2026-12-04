# STEP 2. 백엔드 구현 계획 (`docs/plans/step2_plan.md`)

> **상위 문서**: `PRD_업무말투변환기.md` (§7, §8 STEP 2), `AGENTS.md`  
> **작성일**: 2026-12-03  
> **현재 상태**: STEP 2 완료 (검증 통과)

---

## 1. 사전 조사 결과 (원칙 2 적용)

`context7` MCP 및 `.venv` 내 설치 패키지를 직접 확인한 결과입니다.
1. **`ChatUpstage` (`langchain-upstage==0.7.7`)**:
   - `model_name` 필드의 별칭이 `model`이므로 `ChatUpstage(model="solar-pro4")`로 호출 가능
   - `upstage_api_key` 필드는 환경 변수 `UPSTAGE_API_KEY`를 기본 참조
   - `uvicorn`을 `backend/` 하위에서 실행(`cd backend && uvicorn main:app ...`)해도 루트 `.env`가 로드되도록 `load_dotenv(PROJECT_ROOT / ".env")`로 경로를 명시
2. **`FastAPI` (`0.165.0`) 정적 파일 서빙**:
   - `app.frontend("/", directory=FRONTEND_DIR)` 메서드를 기본 제공
   - FastAPI 경로 작업(`/health`, `/api/convert`, `/docs`, `/openapi.json`)이 먼저 매칭되고, 일치하는 API 라우트가 없을 때만 `frontend/` 정적 파일을 서빙함

---

## 2. 구현 대상 파일 및 상세 설계

PRD §6·§8의 구현 순서에 따라 아래 5개 모듈을 생성합니다. (제외 범위인 인증·DB·재시도 로직은 추가하지 않음)

1. **`backend/models/schemas.py`**
   - `TargetAudience = Literal["boss", "colleague", "client", "team"]`
   - `ConvertRequest(BaseModel)`:
     - `text: str = Field(..., min_length=1)` + 공백만 입력 시 422 검증 에러를 내는 validator
     - `target_audience: TargetAudience`
   - `ConvertResponse(BaseModel)`:
     - `converted_text: str`, `target_audience: TargetAudience`, `original_text: str`

2. **`backend/prompts/templates.py`**
   - `PROMPTS: dict[str, str]` — `boss`, `colleague`, `client`, `team` 4종 시스템 프롬프트 정의
   - 각 프롬프트에 "불필요한 설명·따옴표 없이 변환된 업무 메시지만 출력" 지침을 포함해 UI 결과창에 바로 사용할 수 있도록 구성

3. **`backend/services/tone_converter.py`**
   - 루트 `.env` 로드 (`python-dotenv`, 내용 출력 금지)
   - `ChatPromptTemplate.from_messages([("system", ...), ("human", "{text}")]) | ChatUpstage(model="solar-pro4")` 체인 구성
   - `convert_tone(text: str, target_audience: str) -> str` 구현 (`UPSTAGE_API_KEY` 미설정 시 명시적 예외 발생)

4. **`backend/routers/convert.py`**
   - `APIRouter(tags=["convert"])`
   - `POST /api/convert` (`main.py`에서 `prefix="/api"`로 마운트하여 `/api/convert` 경로 제공)
   - `ConvertRequest` → `convert_tone` 호출 → `ConvertResponse` 반환
   - LLM 호출/설정 오류 시 민감 정보 노출 없이 HTTP `500` (`{"detail": "LLM API 호출 중 오류가 발생했습니다."}`) 반환

5. **`backend/main.py`**
   - `FastAPI(title="업무 말투 변환기 API")` 앱 생성
   - `CORSMiddleware` 설정 (`allow_origins=["*"]`, `allow_methods=["*"]`, `allow_headers=["*"]`)
   - `GET /health` → `{"status": "ok"}`
   - `app.include_router(convert.router, prefix="/api")`
   - `app.frontend("/", directory=FRONTEND_DIR)`로 정적 파일 서빙 연결

---

## 3. 검증 계획

구현 완료 후 아래 항목을 순서대로 실행하여 검증합니다.

1. **서버 기동 (완료)**: `cd backend && ../.venv/bin/uvicorn main:app --host 127.0.0.1 --port 8000` 정상 기동 확인
2. **Health Check (완료)**: `TestClient`로 `GET /health` → `200 OK`, `{"status": "ok"}`, `Access-Control-Allow-Origin: *` 확인
3. **Swagger UI (완료)**: `TestClient`로 `GET /docs` → `200 OK` 확인
4. **유효성 검증 (완료)**: `TestClient`로 `POST /api/convert` 빈 문자열(`""`, `"   "`) 및 잘못된 `target_audience` → `422` 확인
5. **실제 변환 테스트 (완료)**: `POST /api/convert`로 4종(`boss`, `colleague`, `client`, `team`) 실제 `solar-pro4` 변환 응답(`200 OK`) 확인
6. **문서 동기화 (완료)**: `PRD_업무말투변환기.md` (§2, §6, §8), `AGENTS.md`, `docs/plans/step2_plan.md` 최신화 완료
