---
description: Create a comprehensive Product Requirements Document (PRD) using the BMAD methodology.
---

# BMAD PRD Command

이 커맨드는 **BMAD (Agile AI-Driven Development)** 방법론을 사용하여 신규 프로젝트나 기능에 대한 **PRD (제품 요구사항 문서)**를 작성합니다.

## 기능 (Features)
1. **Context Analysis**: 프로젝트 배경 및 비전 분석
2. **User Stories**: 상세 사용자 스토리 및 수용 기준 정의
3. **Functional Requirements**: 기능적 요구사항 상세화
4. **Technical Constraints**: 기술적 제약 사항 및 스택 정의
5. **Success Metrics**: 성공 지표 및 마일스톤 설정

## 사용 시점
- 새로운 대규모 기능을 기획할 때
- 프로젝트의 전체적인 방향성과 요구사항을 문서화하고 싶을 때
- 이해관계자와 기술적 스펙을 합의해야 할 때

## 작동 방식
이 커맨드는 `.claude/skills/bmad-create-prd` 스킬을 활성화하여 작동합니다.
에이전트가 단계를 하나씩 안내하며 사용자로부터 필요한 정보를 수집하고 문서를 점진적으로 구축합니다.

## 실행 예시
```
User: /bmad:prd "AI 기반 비디오 요약 서비스"
```

## 참고
이 워크플로우는 BMAD 방법론의 **Phase 1 (Analysis)**과 **Phase 2 (Planning)**를 결합하여 수행합니다.
결과물은 `_bmad-output/planning-artifacts/prd.md`에 저장됩니다.
