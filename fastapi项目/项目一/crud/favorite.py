from sqlalchemy import select, delete, func
from sqlalchemy.ext.asyncio import AsyncSession

from 项目一.models.favorite import Favorite
from 项目一.models.news import News


async def is_news_favorite(
        db: AsyncSession,
        user_id : int,
        news_id : int
):
    query=select(Favorite).where(Favorite.user_id == user_id, Favorite.news_id == news_id)
    result = await db.execute(query)
    return result.scalar_one_or_none() is not None


async def add_favorite(
        db: AsyncSession,
        user_id : int,
        news_id : int
):
    favorite = Favorite(user_id=user_id,news_id = news_id)
    db.add(favorite)
    await db.commit()
    await db.refresh(favorite)
    return favorite


async def remove_favorite(
        db: AsyncSession,
        user_id : int,
        news_id : int
):
    stmt=delete(Favorite).where(Favorite.user_id == user_id, Favorite.news_id == news_id)
    result=await db.execute(stmt)
    await db.commit()
    return result.rowcount > 0

#获取收藏信息
async def get_favorites_list(
        db: AsyncSession,
        user_id : int,
        page:int = 1,
        page_size:int = 10
):
    #总量+收藏的新闻列表
    count_query=select(func.count()).where(Favorite.user_id==user_id)
    count_result = await db.execute(count_query)
    total = count_result.scalar_one()
    #收藏列表 使用联表查询join()+ 分页limit()+offset()
    offset = (page - 1) * page_size
    query=(select(News,Favorite.created_at.label("Favorite_time"),Favorite.id.label("Favorite_id"))
           .join(Favorite,Favorite.news_id==News.id)
           .where(Favorite.user_id == user_id)
           .order_by(Favorite.created_id.desc())
           .offset(offset).limit(page_size)

            )
    result = await db.execute(query)
    row = result.all()
    return row,total


#删除收藏的数量
async def remove_all_favorites(
        db: AsyncSession,
        user_id : int,
):
    stmt = delete(Favorite).where(Favorite.user_id==user_id)
    result = await db.execute(stmt)
    await db.commit()

    return result.rowcount or 0

