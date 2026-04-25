---
description: Generate user stories and acceptance criteria from a PRD using BMAD methodology.
argument-hint: "[path to prd.md]"
---

# BMAD User Stories Command

이 커맨드는 작성된 **PRD**를 분석하여 구현에 필요한 **사용자 스토리(User Stories)**와 **수용 기준(Acceptance Criteria)**을 생성합니다.

## 기능
1. **Epic Identification**: 주요 기능 단위를 에픽으로 분리
2. **Story Mapping**: 사용자 흐름에 따른 스토리 매핑
3. **Acceptance Criteria**: 각 스토리별 상세 수용 기준(Given-When-Then) 작성
4. **Task Breakdown**: 개발을 위한 원자적 작업 단위 분할

## 사용 시점
- PRD 작성이 완료되어 실제 개발 태스크로 쪼개야 할 때
- 구현 전에 구체적인 테스트 케이스와 요구사항을 확정하고 싶을 때

## 실행 예시
```
User: /bmad:stories "_bmad-output/planning-artifacts/prd.md"
```

## 참고
이 커맨드는 `.claude/skills/bmad-create-epics-and-stories` 및 `bmad-create-story` 스킬을 사용합니다.
결과물은 `_bmad-output/planning-artifacts/stories.md`에 저장됩니다.
