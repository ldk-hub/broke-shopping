project_name: 'Broke Shopping'
user_name: 'User'
date: '2026-04-25'
sections_completed:
  ['technology_stack', 'language_rules', 'framework_rules', 'testing_rules', 'quality_rules', 'workflow_rules', 'anti_patterns', 'risk_mitigation', 'architecture_adr']
status: 'complete'
rule_count: 22
optimized_for_llm: true
---

# Project Context for AI Agents: Broke Shopping (거지쇼핑)

이 문서는 AI 에이전트가 이 프로젝트를 수행할 때 준수해야 할 핵심 규칙과 패턴을 정의합니다. 에이전트가 놓치기 쉬운 비자명한 세부 사항에 집중합니다.

---

## Technology Stack & Versions
- **Language**: Python 3.10+
- **Backend Framework**: FastAPI, Uvicorn
- **BaaS/Database**: Supabase (PostgreSQL with pgvector)
- **AI Model**: OpenAI API (GPT-4o or similar)
- **Dependencies**: pydantic, httpx, python-dotenv, structlog
- **Dependency Management**: Lockfile 필수 (requirements.txt + pip-compile 또는 poetry)

## Architecture Decision Rationale (ADR)
- **Core Choice**: Python/FastAPI over Java/Spring Boot.
- **Rationale**: AI 생태계 호환성, 빠른 개발 주기, Supabase BaaS 활용을 통한 인프라 비용 최소화.

## Critical Implementation Rules

### Language & Framework Rules (Python/FastAPI)
- **Style**: PEP 8 준수 및 모든 함수에 명시적 **Type Hints** 사용.
- **Async I/O**: `httpx.AsyncClient` 싱글톤 패턴 활용. 모든 외부 호출에 `async`/`await` 필수.
- **Resilience**: 모든 외부 API 호출에 **Timeout** 및 **Retry** 정책 설정.
- **CPU-bound Tasks**: 비디오 처리 등 무거운 작업은 `anyio.to_thread.run_sync` 또는 `BackgroundTasks`로 비차단 처리.

### Database & Vector Rules
- **Vector Search**: pgvector 기반 유사도 검색; 대규모 대응을 위한 `hnsw` 인덱스 최적화.
- **Querying**: 파라미터화된 SQL 및 배치(Batch) 처리 필수.

### Security Hardening Rules
- **Prompt Protection**: 사용자 입력을 시스템 명령과 격리하는 구조화된 템플릿 사용 (인젝션 방지).
- **SSRF Protection**: 외부 URL 요청 시 도메인 화이트리스트 및 내부 IP 차단 필터 적용.
- **Log Security**: `structlog` 설정을 통한 민감 정보(Key, Token) 자동 마스킹.

### AI Evaluation & Quality (Evals)
- **Automated Evals**: `tests/evals`를 통해 다양한 비디오 프로필에 대한 AI 응답 정확성 정량 평가.
- **Validation**: Pydantic v2 `Strict` 모드로 AI 결과 데이터 타입 강제.

### Cost & Performance Optimization
- **Result Caching**: 비디오 해시 기반 AI 분석 결과 캐싱으로 중복 호출 및 비용 방지.
- **Token Tracking**: 요청별 토큰 사용량 로깅 및 모니터링.

---

## Usage Guidelines

**For AI Agents:**
- 코드를 구현하기 전에 이 파일을 반드시 읽으십시오.
- 문서화된 모든 규칙을 정확히 따르십시오. 모호할 경우 더 제한적인 규칙을 선택하십시오.
- 새로운 패턴이 발견되면 이 문서를 업데이트하십시오.

**For Humans:**
- 에이전트의 필요에 맞춰 이 파일을 간결하고 명확하게 유지하십시오.
- 기술 스택이 변경되면 즉시 업데이트하십시오.
- 분기별로 검토하여 당연해진 규칙은 제거하고 최신 최적화 규칙을 추가하십시오.

_Last Updated: 2026-04-25_
