from supabase import create_client, Client
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

class SupabaseService:
    def __init__(self):
        try:
            self.supabase: Client = create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)
        except Exception as e:
            logger.error(f"Failed to initialize Supabase client: {e}")
            self.supabase = None

    def insert_hotdeal(self, deal_data: dict):
        """
        Supabase 'hotdeals' 테이블에 크롤링된 데이터를 적재합니다.
        """
        if not self.supabase:
            logger.warning("Supabase client not connected. Skipping insert.")
            return None
            
        try:
            # deal_data 안에는 title, content, original_url, price, embedding 데이터가 포함됨
            response = self.supabase.table("hotdeals").insert(deal_data).execute()
            return response
        except Exception as e:
            logger.error(f"Supabase DB Insert Error: {e}")
            return None
