import pytest
from unittest.mock import patch, MagicMock
from app.services.embedding_service import EmbeddingService
from app.core.config import settings

def test_generate_embedding_without_api_key():
    # GEMINI_API_KEY가 없을 경우 더미 벡터(768차원) 반환 검증
    with patch.object(settings, "GEMINI_API_KEY", ""):
        service = EmbeddingService()
        embedding = service.generate_embedding("임시 핫딜 정보")
        
        assert len(embedding) == 768
        assert all(val == 0.0 for val in embedding)

@patch("google.generativeai.embed_content")
def test_generate_embedding_with_api_key(mock_embed_content):
    # Gemini API 정상 응답 시 벡터 가공 반환 검증
    mock_embed_content.return_value = {
        'embedding': [0.25] * 768
    }
    
    with patch.object(settings, "GEMINI_API_KEY", "fake_gemini_key"):
        service = EmbeddingService()
        embedding = service.generate_embedding("아이폰 15 프로 특가")
        
        assert len(embedding) == 768
        assert all(val == 0.25 for val in embedding)
        mock_embed_content.assert_called_once_with(
            model="models/text-embedding-004",
            content="아이폰 15 프로 특가",
            task_type="retrieval_document"
        )
