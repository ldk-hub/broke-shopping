# Task Cycle (Obsidian Sync) Workflow

이 워크플로우는 새로운 태스크나 티켓을 발행하고, 이를 옵시디언에 기록한 뒤 참조하며 개발을 진행하는 일련의 순환(Cycle) 구조를 정의합니다.

## Trigger
명령어: `/task-cycle [태스크 설명 또는 티켓 내용]`

## Steps

### Step 1: 태스크 명세 및 옵시디언 노트 생성 (Planner & Obsidian Operator)
1. 사용자가 워크플로우를 트리거하면, `@planner`가 태스크의 목표, 세부 요구사항, 체크리스트를 구조화합니다.
2. 분석된 명세를 `@obsidian-operator`에게 전달합니다.
3. `@obsidian-operator`는 옵시디언 볼트 내 해당 프로젝트 폴더(예: `[Vault]/ai-video-service/Tasks/`)에 `[Task-Name].md` 파일을 생성하고 YAML Frontmatter (Status: Todo, Tags 등)를 삽입합니다.

### Step 2: 컨텍스트 로딩 및 구현 (Implementation)
1. 코드 구현을 시작하기 전, 에이전트는 생성된 옵시디언 노트를 참조하여 컨텍스트를 메모리에 고정합니다.
2. (TDD 원칙 적용 시) 옵시디언에 명시된 요구사항을 바탕으로 테스트 코드를 먼저 작성합니다.
3. 에이전트가 코드를 구현하고 테스트를 통과시킵니다.

### Step 3: 교차 검증 (Cross Review)
1. 구현이 완료되면 `@gemini-cross-reviewer` 등을 호출하여 코드 품질, 보안, 옵시디언의 원래 요구사항과 일치하는지 교차 검증합니다.

### Step 4: 완료 처리 및 옵시디언 업데이트 (Closure)
1. 모든 검증이 완료되고 변경 사항이 커밋(Commit)되면, `@obsidian-operator`가 다시 호출됩니다.
2. 해당 태스크 노트의 메타데이터를 업데이트합니다.
   - `status`: "Done"
   - `updated_at`: 오늘 날짜
   - 노트 하단에 커밋 해시(Commit Hash) 또는 관련 PR 정보를 링크로 기록합니다.

## Usage
- "새로운 로그인 폼 구현 태스크 시작해줘 `/task-cycle` 적용해서"
- "버그 티켓 #12 해결할게, `/task-cycle` 실행해"
