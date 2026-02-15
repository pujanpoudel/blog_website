import asyncio
from app.database import AsyncSessionLocal
from app.models.blog import Blog
from sqlalchemy import select

async def check():
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(Blog))
        blogs = result.scalars().all()
        print(f"Total Blogs in DB: {len(blogs)}")
        for b in blogs:
            print(f"- ID: {b.id}, Title: {b.title}, Status: {b.status}, Author: {b.author_id}")

if __name__ == "__main__":
    asyncio.run(check())
