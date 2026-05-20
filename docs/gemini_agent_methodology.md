# Gemini 에이전틱 개발 방법론 가이드라인 (Agentic Design Patterns)

이 문서는 최신 Google Gen AI SDK(`google-genai`)를 활용하여 안정적이고 강력한 AI 에이전트 서비스를 구축하기 위한 6대 디자인 패턴과 구현 템플릿을 정의합니다.

---

## 1. Prompt Chaining (프롬프트 체이닝)
복잡한 단일 태스크를 여러 개의 순차적인 LLM 호출 단계로 분할하여 추론 품질과 안정성을 향상시키는 패턴입니다. 이전 단계의 출력이 다음 단계의 입력이 됩니다.

```python
from google import genai
from google.genai import types

client = genai.Client()

def extract_and_summarize_hotdeal(raw_html: str) -> str:
    # 1단계: HTML에서 원시 상품 텍스트 정보만 정제하여 추출
    step1_response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=f"다음 HTML에서 상품명, 가격, 쇼핑몰 정보만 추출하세요:\n{raw_html}"
    )
    extracted_text = step1_response.text
    
    # 2단계: 추출된 정보를 정해진 형식에 맞춰 1줄 요약본 생성
    step2_response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=f"다음 텍스트를 한 줄 핫딜 정보로 요약하세요:\n{extracted_text}"
    )
    return step2_response.text
```
*   **적용 예시 (거지쇼핑):** 뽐뿌 등 커뮤니티에서 크롤링한 원시 HTML 파싱 ➡️ AI 상품 카테고리 추출 ➡️ 임베딩 소스 텍스트 가공 파이프라인.

---

## 2. Routing (라우팅)
사용자의 입력(Intent)을 분석하여 가장 특화된 전용 LLM 프롬프트나 에이전트, 혹은 별도의 함수로 동적 라우팅하는 패턴입니다.

```python
def route_user_query(query: str) -> str:
    # 사용자 쿼리 분류
    classification = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=f"사용자 입력을 [SPEND, RECOMMEND, QNA] 중 하나로 분류하세요. 입력: {query}"
    ).text.strip()
    
    # 분류에 따른 분기 처리
    if "SPEND" in classification:
        return handle_spend_tracker(query)
    elif "RECOMMEND" in classification:
        return handle_hotdeal_recommendation(query)
    else:
        return handle_general_qna(query)
```
*   **적용 예시 (거지쇼핑):** 사용자 쿼리 분석 ➡️ 단순 가격 비교인지, 카테고리별 추천인지, 혹은 소비 분석 질문인지 판별하여 특화된 API 처리 라우터 분기.

---

## 3. Parallelization (병렬화)
하나의 큰 태스크를 독립적인 서브 태스크로 분할하여 동시에 실행하는 패턴입니다. 크게 **Sectioning**(서로 다른 구획을 독립 병렬 처리)과 **Voting**(동일 태스크를 다수 실행 후 합의)으로 구분됩니다.

```python
import asyncio

async def parallel_video_chunk_analysis(chunks: list[str]):
    async def analyze_chunk(chunk: str):
        # 비동기로 각 비디오 조각 내용 요약
        response = await client.aio.models.generate_content(
            model='gemini-2.5-flash',
            contents=f"비디오 텍스트 조각을 요약하세요:\n{chunk}"
        )
        return response.text

    # 태스크 동시 실행 (Sectioning)
    summaries = await asyncio.gather(*(analyze_chunk(c) for c in chunks))
    return summaries
```
*   **적용 예시 (거지쇼핑):** 길이가 긴 비디오 스트립트나 10개 이상의 핫딜 게시판을 병렬로 분류 및 스캔하여 처리 속도 극대화.

---

## 4. Orchestrator-Workers (오케스트레이터-워커)
중앙의 오케스트레이터 LLM이 전체 목표를 분석하여 동적으로 실행 계획(Plan)을 수립하고, 이를 하위 워커(Worker)들에게 할당한 뒤, 결과를 최종 취합(Synthesize)하는 구조입니다.

```python
def orchestrate_shopping_analysis(user_profile: str) -> str:
    # 1단계: 오케스트레이터가 프로필을 바탕으로 분석 과제 분할
    plan_response = client.models.generate_content(
        model='gemini-2.5-pro',
        contents=f"사용자의 소비 데이터 [{user_profile}]를 분석하기 위해 필요한 핵심 3대 조사 주제를 도출하세요."
    )
    topics = plan_response.text.split("\n")
    
    # 2단계: 워커 에이전트들이 각 주제에 맞게 개별 심층 분석
    worker_reports = []
    for topic in topics:
        report = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=f"소비 분석 서브 주제 [{topic}]에 대한 인사이트를 도출하세요."
        )
        worker_reports.append(report.text)
        
    # 3단계: 오케스트레이터가 최종 보고서로 병합 및 작성
    final_synthesis = client.models.generate_content(
        model='gemini-2.5-pro',
        contents=f"다음 분석 보고서들을 종합하여 최종 소비 컨설팅 요약을 작성하세요:\n" + "\n".join(worker_reports)
    )
    return final_synthesis.text
```
*   **적용 예시 (거지쇼핑):** 사용자의 월간 쇼핑 리스트를 인풋으로 받아 [식비 절약 워커], [의류 소비 워커], [IT 장비 워커]가 개별 평가한 뒤 오케스트레이터가 종합 거지탈출 가이드를 피드백하는 시스템.

---

## 5. Evaluator-Optimizer (평가자-최적화자)
하나의 LLM(Generator)이 결과물을 생성하면, 다른 LLM(Evaluator)이 검수 및 피드백을 제공하여 결과물이 수용 기준(Acceptance Criteria)에 충족할 때까지 루프를 도는 정밀 제어 패턴입니다.

```python
def generate_refined_ad_copy(product_info: str) -> str:
    copy = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=f"상품 정보를 바탕으로 핫딜 홍보 문구를 작성하세요: {product_info}"
    ).text
    
    # 최대 3회 최적화 루프
    for _ in range(3):
        evaluation = client.models.generate_content(
            model='gemini-2.5-pro',
            contents=f"다음 홍보 문구가 '과장 광고'나 '비속어'를 포함하는지 검수하고 피드백을 작성하세요. 통과 시 'PASS'만 출력: {copy}"
        ).text.strip()
        
        if "PASS" in evaluation:
            break
            
        # 피드백을 받아 재작성 (Optimizer)
        copy = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=f"피드백 [{evaluation}]을 반영하여 홍보 문구를 정정하세요:\n{copy}"
        ).text
        
    return copy
```
*   **적용 예시 (거지쇼핑):** 크롤링된 가짜/낚시성 핫딜 광고 필터링 및 자연스러운 추천 알림 멘트 검증 피드백 루프.

---

## 6. Simple Agents (ReAct & Tool Use)
에이전트가 주어진 도구(Tool / Function Calling)들을 활용하여 사용자가 요청한 목표가 완수될 때까지 자율적으로 생각(Reasoning)하고 행동(Acting)하는 완전 자율형 패턴입니다.

```python
# 1. 에이전트가 활용할 도구 정의
def search_local_hotdeals(keyword: str) -> list:
    """데이터베이스에서 키워드로 핫딜 상품을 검색합니다."""
    # DB 쿼리 동작 모킹
    return [{"title": f"{keyword} 특가 상품", "price": 45000}]

# 2. 제미나이에 함수를 도구로 연결하여 에이전트 구동
agent_response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents="우리 데이터베이스에서 '맥북' 핫딜 정보를 조회해줘.",
    config=types.GenerateContentConfig(
        tools=[search_local_hotdeals],
        temperature=0.0
    )
)

# 함수 호출 요청 감지 시 실행
if agent_response.function_calls:
    for call in agent_response.function_calls:
        if call.name == "search_local_hotdeals":
            args = call.args
            result = search_local_hotdeals(keyword=args['keyword'])
            # 도구 실행 결과를 다시 제미나이에 입력하여 최종 답변 도출
            final_response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=[
                    types.Content(role="user", parts=[types.Part.from_text(text="우리 데이터베이스에서 '맥북' 핫딜 정보를 조회해줘.")]),
                    agent_response.candidates[0].content,
                    types.Content(role="user", parts=[
                        types.Part.from_function_response(
                            name="search_local_hotdeals",
                            response={"result": result}
                        )
                    ])
                ]
            )
            print(final_response.text)
```
*   **적용 예시 (거지쇼핑):** 사용자가 "예산 3만 원 이하로 선물할 만한 핫딜을 추천하고 DB에 기록해줘"라고 입력 시, 검색 API 활용 및 등록 API를 스스로 유기적으로 골라 호출하는 자율 핫딜 큐레이터.

---

## 🎯 요약 및 모범 사례 (Best Practices)
1.  **시작은 무조건 단순하게 (Start Simple):** 복잡한 오케스트레이터나 에이전트 루프는 디버깅이 어렵고 토큰 소모가 큽니다. 단순 단발성 프롬프트로 불충분할 때 체이닝이나 라우팅을 차례로 접목하세요.
2.  **구조화된 출력 강제 (Structured Outputs):** 라우터나 체이닝 단계 사이에서 데이터를 신뢰성 있게 파싱하려면 Pydantic 스키마를 사용하여 결과를 JSON 객체 형식으로 강제 제한해야 합니다 (`response_mime_type="application/json"`).
3.  **철저한 에러 격리:** 도구 실행이나 병렬 호출 실패 시 전체 에이전트가 크래시 나지 않도록 개별 태스크에 예외 처리(try-catch)와 타임아웃/재시도 정책을 내장하십시오.
