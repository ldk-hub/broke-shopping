from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.services.ai_service import AIService

app = FastAPI(
    title="BMAD AI Service API",
    description="FastAPI server for AI logic and video classification",
    version="0.1.0"
)

# CORS 설정 (Flutter 앱 연동을 위함)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 실제 운영 시에는 특정 도메인으로 제한 필요
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to BMAD AI Service API", "status": "online"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# 추가적인 라우터와 로직은 여기에 구현 예정
