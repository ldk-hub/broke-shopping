# AI Development Instructions (BMAD + ECC + Antigravity)

이 프로젝트는 **BMAD (Agile AI-Driven Development)** 방법론과 **Everything Claude Code (ECC)** 시스템을 기반으로 구성되었습니다.

## 🚀 시작하기
무엇을 해야 할지 모르겠다면 다음 명령을 사용하세요:
- `bmad-help`: 다음 단계 가이드 및 현재 상태 체크
- `/ecc:plan`: 새로운 기능 구현을 위한 정밀 계획 수립
- `/tdd`: 테스트 주도 개발 워크플로우 시작

## 🛠 구성 요소
- **BMAD Skills**: `.claude/skills/` - 애자일 프로세스 및 의사결정 가이드
- **ECC Agents & Rules**: `.agent/` - 전문화된 서브에이전트 및 언어별 심화 규칙
- **Antigravity Rules**: `.gemini/rules.md` - 프로젝트 전용 컨벤션 (Python, FastAPI, pgvector)

## 📌 핵심 원칙 (Core Rules)
1. **Plan Before Code**: 복잡한 변경 전 반드시 계획(`planner`)을 수립하고 브리핑합니다.
2. **TDD First**: 모든 비즈니스 로직은 테스트를 먼저 작성(`tdd-guide`)하고 구현합니다. (Coverage 80%+)
3. **Strict Architecture**:
   - **Backend**: Python 3.10+, FastAPI, 비동기(`async`) 필수.
   - **Frontend**: Flutter (Broke App), TanStack Query, Rich Aesthetics.
   - **Database**: PostgreSQL (pgvector), `hnsw`/`ivfflat` 인덱스 전략 필수.
4. **Security First**: 하드코딩된 비밀번호 금지, 입력값 검증 필수.
5. **Non-Destructive**: 기존 코드의 주석과 스타일을 존중하며 비파괴적으로 업데이트합니다.

## 🤖 사용 가능한 에이전트 (ECC)
- `planner`, `architect`, `tdd-guide`, `code-reviewer`, `security-reviewer`, `database-reviewer`, `java-reviewer`, `typescript-reviewer` 등

---
*이 문서는 Antigravity AI에 의해 자동으로 구성되었습니다.*
