-- pgvector 확장 활성화
create extension if not exists vector;

-- 비디오 메타데이터 및 벡터 저장용 테이블
create table if not exists public.videos (
    id uuid default gen_random_uuid() primary key,
    created_at timestamp with time zone default timezone('utc'::text, now()) not null,
    owner_id uuid references auth.users(id) on delete cascade,
    title text not null,
    description text,
    video_url text not null,
    thumbnail_url text,
    
    -- AI 분석 결과
    ai_category text,
    ai_summary text,
    
    -- pgvector (OpenAI text-embedding-3-small 기준 1536 차원)
    embedding vector(1536)
);

-- RLS (Row Level Security) 설정
alter table public.videos enable row level security;

-- 소유자만 자신의 비디오 데이터를 볼 수 있도록 정책 설정
create policy "Users can view their own videos"
    on public.videos for select
    using ( auth.uid() = owner_id );

create policy "Users can insert their own videos"
    on public.videos for insert
    with check ( auth.uid() = owner_id );

-- 벡터 유사도 검색용 인덱스 (HNSW)
-- 데이터가 쌓인 후 성능 최적화를 위해 필요
create index on public.videos using hnsw (embedding vector_cosine_ops);
