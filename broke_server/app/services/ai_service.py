import openai
import os
from dotenv import load_dotenv

load_dotenv()

class AIService:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        if self.api_key:
            openai.api_key = self.api_key

    async def get_embedding(self, text: str):
        """텍스트의 임베딩 벡터를 추출합니다."""
        response = await openai.Embedding.acreate(
            input=text,
            model="text-embedding-3-small"
        )
        return response['data'][0]['embedding']

    async def analyze_video_content(self, transcription: str):
        """비디오의 내용을 분석하고 카테고리를 분류합니다."""
        response = await openai.ChatCompletion.acreate(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "당신은 비디오 콘텐츠 분석 전문가입니다."},
                {"role": "user", "content": f"다음 텍스트를 분석해서 요약과 카테고리를 추출해줘: {transcription}"}
            ]
        )
        return response.choices[0].message.content
