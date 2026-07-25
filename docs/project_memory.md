---
tags:
  - ai-agent/memory
  - project/broke-shopping
  - dashboard
last_updated: 2026-05-20
---

# 🧠 Broke Shopping AI Agent Long-Term Memory

이 문서는 AI 에이전트가 개발 세션을 거치며 학습한 사용자 취향, 아키텍처 결정 사항, 버그 예방 패턴을 지속적으로 기록하고 동기화하는 장기 기억 보관소입니다. 
옵시디언(Obsidian) 볼트 내에서 시각화 및 양방향 링크(`[[링크]]`) 조회가 가능합니다.

---

## 👤 User Preferences (사용자 개발 스타일 & 취향)
- **언어 및 프레임워크:** 글로벌 룰에 Java/Spring Boot + React(TypeScript)가 선언되어 있으나, 현재 "거지쇼핑(Broke Shopping)" 프로젝트는 구체적 ADR에 의거하여 **Python 3.10+ 및 FastAPI 백엔드**로 구성되어 있습니다. 에이전트는 향후 코딩 시 이 구조에 맞추어 기여해야 합니다.
- **코드 품질:** TDD를 강제하며, 비즈니스 로직에 대해 80% 이상의 테스트 커버리지를 준수할 것을 지향합니다.
- **소통 스타일:** 간결하고 전문적이며 군더더기 없는 한국어를 사용합니다. (Caveman & technical-first 결합)

## 🛡️ Avoided Issues & Anti-Patterns (방지해야 할 오류 및 패턴)
- **BeautifulSoup 파싱 오류:** `BeautifulSoup` 객체에는 `select_first` 메서드가 존재하지 않습니다. 항상 표준 `select_one` 또는 `find` 계열을 활용해야 합니다.
- **OpenAI SDK 버전 호환성:** 레거시 구버전 `openai` API 호출 문법(`Embedding.acreate` 등)을 금지하고, 최신 v1.x 표준인 `AsyncOpenAI` 클라이언트를 사용하여 비동기 코드를 구현해야 합니다.
- **Gemini 임베딩 차원 매칭:** Gemini `text-embedding-004` 모델은 768차원 임베딩을 제공하므로 예외 시 반환하는 더미 임베딩 차원도 `768`로 일치시켜 데이터베이스 pgvector 스키마 충돌을 방지합니다.
- **터미널 한글 깨짐:** Windows PowerShell 출력 시 한글이 깨지는 것을 방지하기 위해 명령어 체인 앞에 `[Console]::OutputEncoding = [System.Text.Encoding]::UTF8;`을 접두사로 사용하거나, 사용자 프로필 파일 설정을 활용합니다.

## 🏗️ Core Architectural Decisions (주요 설계 결정)
- **Backend:** Python 3.10+, FastAPI, 비동기(`async`/`await`) 및 `httpx.AsyncClient` 싱글톤 패턴 활용.
- **Database:** Supabase BaaS (PostgreSQL) + pgvector. 대규모 검색 정확도를 위해 `hnsw` 벡터 인덱스 최적화 적용. (참조: `[[docs/db_schema.sql|DB DDL 스키마 가이드]]`)

---

## 📅 Session Logs (대화 및 세션 기록 인덱스)
- `[[docs/session_notes/session_2026-05-20|Session 2026-05-20]]` : 파이프라인 버그 해결, DDL 문서 작성 및 pytest TDD 셋업, 옵시디언 기반 장기 기억 시스템 셋업.
