from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class HotdealBase(BaseModel):
    title: str
    original_url: str
    price: Optional[int] = 0
    content: Optional[str] = ""

class HotdealCreate(HotdealBase):
    pass

class HotdealResponse(HotdealBase):
    id: int
    posted_at: datetime
    
    class Config:
        from_attributes = True
