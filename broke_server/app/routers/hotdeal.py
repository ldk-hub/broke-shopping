from fastapi import APIRouter, Depends
from typing import List
from app.schemas.hotdeal import HotdealCreate
from app.services.crawler_service import HotdealCrawlerService

router = APIRouter()

def get_crawler_service():
    return HotdealCrawlerService()

@router.get("/crawl", response_model=List[HotdealCreate])
async def crawl_hotdeals(crawler: HotdealCrawlerService = Depends(get_crawler_service)):
    """
    온라인 핫딜 게시판(뽐뿌 등)에서 최신 데이터를 크롤링하여 파싱된 결과를 반환합니다.
    (현재는 DB 저장 없이 크롤링 결과만 응답)
    """
    results = await crawler.crawl_ppomppu()
    return results
