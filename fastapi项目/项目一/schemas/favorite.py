from pydantic import BaseModel, Field, ConfigDict

from 项目一.schemas.base import NewsItemBase


class FavoriteCheckResponse(BaseModel):
    is_favorite: bool = Field(...,alias="is_favorite")



class FavoriteAddRequest(BaseModel):
    news_id: str = Field(...,alias="newId")

#一个新闻模型类+ 一个收藏模型类
class FavoriteNewsItemRequest(NewsItemBase):
    favorite_id : int = Field(alias="favoriteId")
    favorite_time : int = Field(alias="favoriteTime")

    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True
    )



#收藏接口类模型
class FavoriteListRequest(BaseModel):
    list :list[FavoriteNewsItemRequest]
    total:int
    has_more:bool = Field(...,alias="hasMore")

    model_config = ConfigDict(
        populate_by_name= True,
        from_attributes = True
    )