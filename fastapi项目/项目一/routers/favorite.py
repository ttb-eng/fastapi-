from fastapi import APIRouter, Query, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from 项目一.config.db_conf import get_db
from 项目一.crud import favorite
from 项目一.models.users import User
from 项目一.schemas.favorite import FavoriteCheckResponse, FavoriteAddRequest, FavoriteListRequest
from 项目一.utils.auth import get_current_user
from 项目一.utils.response import success_response


router=APIRouter(prefix="/api/favorite",tags=["favorite"])

@router.get("/check")
async def favorite_check(
        new_id : int=Query(...,alias="newId"),
        user : User=Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    is_favorite=await favorite.is_news_favorite(db,user.id,new_id)
    return success_response(message="检查收藏成功", data=FavoriteCheckResponse(is_favorite=is_favorite))



@router.post("/add")
async def favorite_add(
        data: FavoriteAddRequest,
        user : User=Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    result=await favorite.add_favorite(db,user.id,data.new_id)
    return success_response(message="收藏成功",data=result)


@router.delete("/remove")
async def favorite_remove(
        data: FavoriteAddRequest,
        user : User=Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    result = await favorite.remove_favorite(db,user.id,data.new_id)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="收藏记录不存在")
    return success_response(message='取消收藏')



@router.get("list")
async def get_favorite_list(
        page: int=Query(1,ge=1),
        page_size: int=Query(10,ge=1,le=100,alias="pageSize"),
        user : User=Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    row,total=await favorite.get_favorites_list(db,user.id,page,page_size)
    favorite_list=[{
        **news.__dict__,
        "favorite_time" : favorite_time,
        "favorite_id" : favorite_id
    }for news,favorite_time,favorite_id in row]
    has_more= total> page*page_size

    data = FavoriteListRequest(list =favorite_list,total= total,hasMore=has_more)

    return success_response(message='获取收藏列表成功',data=data)


@router.delete("/remove")
async def favorite_remove(
        user : User=Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    count = await favorite.remove_all_favorites(db,user.id)

    return success_response(message=f'删除了{count}收藏')

