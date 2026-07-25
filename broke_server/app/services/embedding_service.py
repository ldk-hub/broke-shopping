import google.generativeai as genai
import logging
from app.core.config import settings

logger = logging.getLogger(__name__)
genai.configure(api_key=settings.GEMINI_API_KEY)

class EmbeddingService:
    def generate_embedding(self, text: str) -> list[float]:
        """
        Gemini 텍스트 임베딩 모델을 사용하여 문자열을 벡터 배열로 변환합니다.
        """
        try:
            if not text:
                return []
            
            # API 키가 없으면 로컬 테스트용 더미 벡터 반환
            if not settings.GEMINI_API_KEY:
                logger.warning("GEMINI_API_KEY is not set. Returning dummy embedding (768 dim).")
                return [0.0] * 768

            result = genai.embed_content(
                model="models/text-embedding-004",
                content=text,
                task_type="retrieval_document",
            )
            return result['embedding']
        except Exception as e:
            logger.error(f"Embedding error: {e}")
            return []
