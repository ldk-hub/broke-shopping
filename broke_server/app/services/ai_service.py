from openai import AsyncOpenAI
import os
import logging
from dotenv import load_dotenv

logger = logging.getLogger(__name__)
load_dotenv()

class AIService:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        if self.api_key:
            self.client = AsyncOpenAI(api_key=self.api_key)
        else:
            self.client = None
            logger.warning("OPENAI_API_KEY is not set. AIService client is uninitialized.")

    async def get_embedding(self, text: str) -> list[float]:
        """텍스트의 임베딩 벡터를 추출합니다."""
        if not self.client:
            logger.warning("AIService client is not initialized. Returning empty list.")
            return []
        try:
            response = await self.client.embeddings.create(
                input=text,
                model="text-embedding-3-small"
            )
            return response.data[0].embedding
        except Exception as e:
            logger.error(f"OpenAI embedding error: {e}")
            return []

    async def analyze_video_content(self, transcription: str) -> str:
        """비디오의 내용을 분석하고 카테고리를 분류합니다."""
        if not self.client:
            logger.warning("AIService client is not initialized. Cannot analyze video.")
            return "OpenAI API client is uninitialized."
        try:
            response = await self.client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": "당신은 비디오 콘텐츠 분석 전문가입니다."},
                    {"role": "user", "content": f"다음 텍스트를 분석해서 요약과 카테고리를 추출해줘: {transcription}"}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"OpenAI chat completion error: {e}")
            return f"Error analyzing content: {e}"
