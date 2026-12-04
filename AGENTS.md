# AGENTS.md — 업무 말투 변환기 (`biztalk_antigravity`)

이 문서는 Antigravity가 `biztalk_antigravity` 프로젝트를 개발할 때 반드시 따라야 하는 프로젝트 개요, 기술 명세, 작업 규칙을 정의합니다.

---

## 1. 프로젝트 개요

- **서비스명**: 업무 말투 변환기 (One Day 바이브 코딩 프로젝트)
- **목적**: 사용자가 편하게 입력한 문장을 수신 대상에 맞는 적절한 비즈니스 말투로 변환해 주는 웹 서비스
- **현재 상태**: STEP 3 프론트엔드 구현 완료. FastAPI 정적 서빙, 수신 대상 4종 실제 변환, JavaScript 동작 검증 완료. 실제 브라우저 검증은 제어 호스트 연결 불가로 미검증. STEP 4 배포 대기.
- **주요 참고 문서**:
  - `개요서_업무말투변환기.md`: 서비스 배경, 사용자, 핵심 흐름, 화면 와이어프레임
  - `PRD_업무말투변환기.md`: 바이브 코딩 3원칙, 완료 체크리스트, 기술 스택, API 명세, 디렉토리 구조, 구현 순서
  - `docs/plans/`: 단계별 구현 계획 및 검증 기준 (`step1_plan.md`, `step2_plan.md`, `step3_plan.md`)

---

## 2. 기술 스택 및 목표 구조

### 기술 스택
- **프론트엔드**: HTML5 / CSS3 / Vanilla JavaScript (ES6+) — 프레임워크 미사용
- **백엔드**: Python 3.11+ (현재 로컬 `3.12.16`) / FastAPI / Uvicorn
- **AI 연동**: 최신 `langchain`, `langchain-upstage` (`ChatUpstage`), Upstage Solar 모델 (`solar-pro4`)
- **환경 변수**: `python-dotenv` (`.env`의 `UPSTAGE_API_KEY` 사용)
- **버전 관리 및 배포**: Git / GitHub, Vercel

> **모델명 확인 결과**: `context7` MCP(`/websites/console_upstage_ai`, `/websites/langchain`)로 확인한 결과, 최신 모델 별칭은 소문자 `solar-pro4` (`solar-pro4-260806`)입니다. 개요서의 `Solar-Pro3` 및 PRD의 `model="solar-Pro4"` 표기 대신 `"solar-pro4"`를 사용합니다.

### 목표 디렉토리 구조
```text
biztalk_antigravity/
├── .agents/                    # MCP 설정 및 프로젝트 스킬
├── .venv/                      # Python 가상환경 (생성 완료, Git 제외)
├── backend/                    # FastAPI 서버 (구현·검증 완료)
│   ├── main.py                 # FastAPI 앱, CORS, 정적 파일/루트 라우팅
│   ├── routers/convert.py      # POST /api/convert 라우터
│   ├── services/tone_converter.py  # LangChain + Upstage 연동 로직
│   ├── prompts/templates.py    # 수신 대상별 시스템 프롬프트 템플릿
│   ├── models/schemas.py       # Pydantic 요청/응답 스키마
│   └── requirements.txt
├── frontend/                   # 정적 웹 UI (구현 완료)
│   ├── index.html
│   ├── css/style.css
│   └── js/app.js
├── .env                        # 환경 변수 (절대 읽기/출력/커밋 금지)
├── .gitignore                  # .env, __pycache__/, *.pyc, .DS_Store, node_modules/, .venv/ 포함
├── docs/
│   └── plans/                  # 모든 plan 파일 저장 위치
│       ├── step1_plan.md       # STEP 1 환경 준비 실행 계획서
│       ├── step2_plan.md       # STEP 2 백엔드 구현 실행 계획서
│       └── step3_plan.md       # STEP 3 프론트엔드 구현 계획 및 검증 결과
├── AGENTS.md
├── PRD_업무말투변환기.md
└── 개요서_업무말투변환기.md
```

---

## 3. 기능 범위 및 API 명세

### 필수 기능 (Scope)
- **수신 대상 4종 (`target_audience`)**:
  - `boss` (상사 / 임원): 격식 있고 공손한 경어체
  - `colleague` (타팀 동료): 정중하되 협조적인 업무 어조
  - `client` (고객 / 외부): 친절하고 신뢰감을 주는 서비스 어조
  - `team` (팀 내 동료): 간결하고 실무적인 어조
- **백엔드 엔드포인트**:
  - `GET /health` → `{"status": "ok"}`
  - `POST /api/convert` → 요청 `{ "text": string (1자 이상), "target_audience": "boss" | "colleague" | "client" | "team" }`, 응답 `{ "converted_text": string, "target_audience": string, "original_text": string }`
  - `GET /docs` → FastAPI Swagger UI 확인 가능
  - 정적 페이지(`frontend/index.html`) 라우팅 및 CORS 설정
- **프론트엔드 UI**:
  - 원문 입력창, 수신 대상 4종 선택 버튼(단일 선택/활성 상태 표시), `[변환하기]` 버튼, API 호출 중 로딩 표시, 변환 결과 출력, `[복사하기]` 클립보드 복사 기능

### 구현 제외 범위 (Do Not Add)
PRD에 따라 아래 기능은 사용자가 별도로 요청하지 않는 한 임의로 추가하지 않습니다.
- 로그인 / 회원 기능 및 인증
- DB 연동 및 변환 이력 저장
- 과도한 디자인 고도화 (프레임워크/빌드 도구 도입 금지)
- 복잡한 재시도(retry) 로직 등 스펙 외 기능

---

## 4. Antigravity 개발 규칙

### 4-1. 바이브 코딩 3원칙 (`PRD_업무말투변환기.md`)
1. **완료 기준 우선**: PRD §2 완료 체크리스트 항목 구현에 집중하고, 요청되지 않은 기능을 임의로 덧붙이지 않습니다.
2. **조사 먼저, 구현 나중**: 외부 라이브러리(`fastapi`, `langchain`, `langchain-upstage`, `pydantic`)나 Upstage API를 연동할 때는 코드를 바로 짜지 말고, `context7` MCP나 공식 문서로 최신 패키지 버전·클래스 시그니처·모델 ID를 먼저 확인한 뒤 구현합니다.
3. **버그는 분석 먼저, 수정 나중**: 오류 발생 시 코드를 바로 덮어쓰지 말고, 에러의 근본 원인을 먼저 사용자에게 설명한 뒤 수정 방향을 합의하고 고칩니다.

### 4-2. 코딩 및 변경 원칙 (`.agents/skills/karpathy-guidelines`)
- **사전 가정 금지**: PRD와 개요서 간 차이(예: 모델명, FastAPI 정적 서빙과 Vercel 배포 경로 불일치 등)나 모호한 부분은 추측으로 결정하지 말고 사용자에게 먼저 알리고 확인받습니다.
- **단순성 유지**: 바닐라 HTML/CSS/JS와 간결한 FastAPI 모듈 구조를 유지하며, 단일 사용처에 대한 과도한 추상화나 불필요한 설정을 만들지 않습니다.
- **외과적 수정(Surgical Changes)**: 요청된 파일과 기능만 수정하며, 기존 문서나 주변 코드를 요청 없이 리팩터링하지 않습니다.
- **검증 주도 실행**: 각 단계 완료 후 실행 명령어와 검증 결과(엔드포인트 응답, UI 동작 등)를 직접 확인하고 보고합니다.

### 4-3. 프론트엔드 작업 원칙 (`.agents/skills/frontend-design`)
- UI 작성 또는 개선 시 `.agents/skills/frontend-design/SKILL.md`를 참고하되, **One Day 프로젝트의 단순함(바닐라 HTML/CSS/JS, 핵심 기능 우선)**을 해치지 않는 범위에서 적용합니다.
- 모바일 반응형, 명확한 키보드 포커스, 직관적인 한국어 UI 카피(버튼/안내/에러 메시지)를 기본으로 챙깁니다.

### 4-4. MCP 및 로컬 환경 활용 (`.agents/mcp_config.json`)
프로젝트에 설정된 MCP 서버를 목적에 맞게 활용합니다.
- **`context7`**: `requirements.txt` 버전 명시 및 `langchain-upstage` / `fastapi` 최신 API 조사 시 우선 사용
- **`playwright`**: 프론트엔드 구현 후 입력 → 대상 선택 → 변환 → 로딩 → 결과 출력 → 복사 흐름 브라우저 검증 시 사용
- **`github`**: 원격 저장소 연동 시 사용 (단, 사용자 승인 없는 커밋/푸시 금지)

### 4-5. 보안 및 저장소 보호 (필수)
- **`.env` 절대 보호**: `.env` 파일을 읽거나, 내용을 출력하거나, 수정하거나, Git에 스테이징하지 않습니다.
- **`.gitignore` 보강**: 환경 구성 시 `.gitignore`에 `.env` 외에도 `__pycache__/`, `*.pyc`, `.DS_Store`, `node_modules/`, `.venv/`가 포함되도록 유지합니다.
- **승인 후 실행**: 패키지 설치, 서버 기동 외 외부 네트워크 배포, `git commit` / `git push` 등 되돌리기 어려운 작업은 사전에 설명하고 사용자 확인을 받습니다.

### 4-6. 문서 및 계획 관리 규칙 (필수)
- **계획 파일 저장 위치**: 이후 작성하는 모든 `plan` 파일은 외부 산출물 디렉토리가 아닌 현재 프로젝트 하위 `docs/plans/` 경로에 작성합니다.
- **문서 항상 최신화**: 기능 구현, 검증 완료, 구조·기술 스택·모델명·규칙 변경 시 `PRD_업무말투변환기.md`(완료 체크리스트, 구현 순서, 디렉토리 구조, API 명세)와 `AGENTS.md`(현재 상태, 구조, 규칙, 실행 기준)를 항상 최신 상태로 동기화합니다.

---

## 5. 로컬 실행 및 검증 기준

구현 단계에서 서버와 화면을 검증할 때는 아래 기준을 사용합니다.

```bash
# 백엔드 실행 (backend/ 구현 후)
cd backend
uvicorn main:app --reload --port 8000
```

- **Health Check**: `GET http://localhost:8000/health` → `200 OK`, `{"status": "ok"}`
- **API 문서**: `http://localhost:8000/docs` (Swagger UI 정상 로드)
- **변환 테스트**: `POST http://localhost:8000/api/convert`로 4개 `target_audience`(`boss`, `colleague`, `client`, `team`) 응답 확인
- **프론트엔드 확인**: FastAPI가 제공하는 `http://localhost:8000/`에서 입력·선택·변환·로딩·복사 동작 확인
