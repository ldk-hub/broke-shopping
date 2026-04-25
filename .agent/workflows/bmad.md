---
description: Entry point for all BMAD methodology commands.
argument-hint: "[help | prd | plan | stories]"
---

# BMAD Command Dispatcher

이 커맨드는 **BMAD (Agile AI-Driven Development)** 방법론의 다양한 워크플로우를 실행합니다.

## 사용법
- `/bmad help`: BMAD 가이드 및 프로젝트 상태 확인
- `/bmad prd`: 새 제품 요구사항 문서(PRD) 작성 시작
- `/bmad plan`: 아키텍처 및 상세 구현 계획 수립
- `/bmad stories`: 사용자 스토리 및 수용 기준 생성

## 각 명령어 상세
- **PRD**: `.claude/skills/bmad-create-prd` 스킬 사용
- **Help**: `.claude/skills/bmad-help` 스킬 사용
- **Plan**: `.claude/skills/bmad-create-architecture` 및 `bmad-create-epics-and-stories` 연계

## 실행 예시
```
User: /bmad prd "신규 배달 앱 서비스"
```

---
*BMAD Methodology integrated by Antigravity*
