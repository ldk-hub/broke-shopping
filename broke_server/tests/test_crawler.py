import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from app.services.crawler_service import HotdealCrawlerService

MOCK_PPOMPPU_HTML = """
<table>
  <tr class="list0">
    <td>
      <a href="view.php?id=ppomppu&no=12345">
        <font class="list_title">삼성 990 PRO 2TB 핫딜 특가</font>
      </a>
    </td>
  </tr>
  <tr class="list1">
    <td>
      <a href="view.php?id=ppomppu&no=67890">
        <font class="list_title">애플 아이패드 에어 11 M2 할인</font>
      </a>
    </td>
  </tr>
</table>
"""

@pytest.mark.asyncio
@patch("app.services.crawler_service.EmbeddingService")
@patch("app.services.crawler_service.SupabaseService")
@patch("httpx.AsyncClient")
async def test_crawl_ppomppu_success(mock_client, mock_supabase_class, mock_embedding_class):
    # Embedding Service Mock
    mock_embedding = mock_embedding_class.return_value
    mock_embedding.generate_embedding.return_value = [0.1] * 768
    
    # Supabase Service Mock
    mock_supabase = mock_supabase_class.return_value
    mock_supabase.insert_hotdeal.return_value = {"status": "inserted"}
    
    # HTTP AsyncClient Mock
    mock_response = MagicMock()
    mock_response.text = MOCK_PPOMPPU_HTML
    mock_response.raise_for_status = MagicMock()
    
    mock_client_instance = AsyncMock()
    mock_client_instance.get.return_value = mock_response
    mock_client.return_value.__aenter__.return_value = mock_client_instance

    # Run Crawler
    crawler = HotdealCrawlerService()
    results = await crawler.crawl_ppomppu()

    # Assertions
    assert len(results) == 2
    assert results[0].title == "삼성 990 PRO 2TB 핫딜 특가"
    assert results[0].original_url == "https://www.ppomppu.co.kr/zboard/view.php?id=ppomppu&no=12345"
    assert results[1].title == "애플 아이패드 에어 11 M2 할인"
    assert results[1].original_url == "https://www.ppomppu.co.kr/zboard/view.php?id=ppomppu&no=67890"
    
    # Check service invocations
    assert mock_embedding.generate_embedding.call_count == 2
    assert mock_supabase.insert_hotdeal.call_count == 2
