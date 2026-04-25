---
description: Get help with the BMAD methodology, current status, and next steps for your project.
---

# BMAD Help Command

이 커맨드는 **BMAD (Agile AI-Driven Development)** 방법론에 대한 도움말을 제공하고, 현재 프로젝트 상태를 분석하여 다음 단계를 추천합니다.

## 기능
1. **Status Check**: 현재 프로젝트의 BMAD 단계(Phase) 진단
2. **Next Step Advice**: 다음에 수행해야 할 구체적인 작업 추천
3. **Skill Guidance**: 사용 가능한 BMAD 스킬 및 도구 설명
4. **Methodology FAQ**: BMAD 방법론에 대한 궁금증 해결

## 사용 시점
- 프로젝트를 시작할 때 무엇을 먼저 해야 할지 모를 때
- 한 단계를 마치고 다음 단계로 넘어가고 싶을 때
- BMAD 방법론의 특정 부분에 대해 배우고 싶을 때

## 실행 예시
```
User: /bmad:help "현재 프로젝트에서 무엇을 더 해야 할까요?"
```

## 참고
이 커맨드는 `.claude/skills/bmad-help` 스킬을 사용하여 작동합니다.
현재 워크스페이스의 `_bmad` 상태를 자동으로 스캔합니다.
