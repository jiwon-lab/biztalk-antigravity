# STEP 1. 환경 준비 실행 계획 (`docs/plans/step1_plan.md`)

> **상위 문서**: `PRD_업무말투변환기.md` (§8 STEP 1), `docs/plans/plan.md`, `AGENTS.md`  
> **작성일**: 2026-12-03  
> **현재 상태**: STEP 1 완료 (검증 통과)

---

## 1. 목표 및 완료 기준

백엔드·프론트엔드 구현(STEP 2~3)에 앞서 로컬 개발 환경, 디렉토리 구조, Git 보안 설정, Python 가상환경(`.venv`) 및 최신 의존성 구성을 완료합니다.

### 완료 기준
- [x] GitHub 원격 저장소 연결 확인 (`origin: https://github.com/jiwon-lab/biztalk-antigravity.git`)
- [x] 프로젝트 목표 디렉토리 생성 (`backend/`, `frontend/` 하위 폴더)
- [x] `.gitignore`에 민감·불필요 파일 제외 규칙 반영 (`.env`, `__pycache__/`, `*.pyc`, `.DS_Store`, `node_modules/`, `.venv/`)
- [x] `.env` 파일 존재 확인 *(내용 열람·출력·커밋 금지)*
- [x] `context7` MCP 및 PyPI 기준 최신 버전 조사 후 `backend/requirements.txt` 작성
- [x] Python 3.12.16 기반 `.venv` 가상환경 생성
- [x] `.venv`에 `backend/requirements.txt` 의존성 설치 *(사용자 `'yes'` 승인 후 실행 완료)*
- [x] 설치 검증 (`.venv/bin/python --version` `Python 3.12.16`, 핵심 모듈 `import` 확인, `.venv/bin/pip check` 통과)

---

## 2. 사전 조사 결과 (`context7` MCP)

- **Upstage 모델명 확인**: `/websites/console_upstage_ai` 문서 기준 최신 플래그십 모델은 `solar-pro4-260806` (별칭 `solar-pro4`, 소문자)입니다.
- **LangChain 연동 방식**: `langchain_upstage.ChatUpstage` 클래스를 사용하며 환경 변수 `UPSTAGE_API_KEY`를 참조합니다.
- **패키지 확정 버전 (`backend/requirements.txt`)**:
  - `fastapi==0.165.0`
  - `uvicorn==0.55.0`
  - `langchain==1.5.2`
  - `langchain-upstage==0.7.7`
  - `python-dotenv==1.2.4`
  - `pydantic==2.14.4`

---

## 3. 남은 실행 작업 및 검증 명령

사용자 승인(`yes`) 후 아래 명령을 실행합니다.

```bash
# 1) 가상환경에 의존성 설치
.venv/bin/pip install -r backend/requirements.txt

# 2) 설치 결과 검증
.venv/bin/python --version
.venv/bin/pip list
```

### 예상 결과
- `fastapi`, `uvicorn`, `langchain`, `langchain-upstage`, `python-dotenv`, `pydantic`이 `.venv/`에 정상 설치됨
- STEP 1 완료 후 `PRD_업무말투변환기.md` §8의 `[ ] STEP 1. 환경 준비`를 완료 상태로 갱신하고 STEP 2(백엔드 구현)로 진행
