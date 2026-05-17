import httpx
from bs4 import BeautifulSoup
import logging
from datetime import datetime
from app.schemas.hotdeal import HotdealCreate
from app.services.embedding_service import EmbeddingService
from app.services.supabase_service import SupabaseService

logger = logging.getLogger(__name__)

class HotdealCrawlerService:
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        self.embedding_service = EmbeddingService()
        self.db_service = SupabaseService()

    async def crawl_ppomppu(self):
        url = "https://www.ppomppu.co.kr/zboard/zboard.php?id=ppomppu"
        hotdeals = []
        saved_count = 0
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, headers=self.headers)
                response.raise_for_status()
                
            soup = BeautifulSoup(response.text, 'html.parser')
            rows = soup.select("tr.list1, tr.list0")
            
            for row in rows:
                title_elem = row.select_first("font.list_title")
                if not title_elem:
                    continue
                    
                title = title_elem.text.strip()
                link_elem = row.select_first("a")
                link = "https://www.ppomppu.co.kr/zboard/" + link_elem['href'] if link_elem else ""
                
                # 상세 페이지 내용을 임의로 조합하여 임베딩 소스로 활용
                content_for_embedding = f"타이틀: {title}, 출처: 뽐뿌"
                
                deal = HotdealCreate(
                    title=title,
                    original_url=link,
                    price=0,
                    content="상세 파싱 로직 추가 필요"
                )
                hotdeals.append(deal)
                
                # 1. 문맥 임베딩 추출 (Gemini)
                embedding_vector = self.embedding_service.generate_embedding(content_for_embedding)
                
                # 2. Supabase(PostgreSQL) 적재 
                deal_payload = {
                    "title": deal.title,
                    "original_url": deal.original_url,
                    "price": deal.price,
                    "content": deal.content,
                    "embedding": embedding_vector,
                    "posted_at": datetime.now().isoformat()
                }
                
                result = self.db_service.insert_hotdeal(deal_payload)
                if result:
                    saved_count += 1
                
            logger.info(f"파싱 완료: {len(hotdeals)}개 / DB 저장 성공: {saved_count}개")
            return hotdeals
            
        except Exception as e:
            logger.error(f"크롤링 및 파이프라인 에러 발생: {str(e)}")
            return []
