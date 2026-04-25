# Broke Shopping (거지쇼핑) - AI Video Service MVP

거지쇼핑 앱 프로젝트입니다.

## 아키텍처 (Architecture)
- **Frontend**: Flutter
- **Backend (BaaS)**: Supabase (Auth, DB, Storage)
- **AI Logic Server**: FastAPI (Google Cloud Run)
- **AI Model**: OpenAI API

## 프로젝트 구조 (Project Structure)
- `/broke_app`: Flutter 프로젝트 (준비 중)
- `/broke_server`: AI 엔진 및 비즈니스 로직 서버
- `/supabase`: 데이터베이스 스키마 및 RLS 설정
- `/docs`: 기획 및 설계 문서

## 시작하기
### AI Server 실행
```bash
cd broke_server
pip install -r requirements.txt
uvicorn main:app --reload
```
