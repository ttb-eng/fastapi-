from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict
from 项目一.schemas.base import NewsItemBase

class HistoryAddRequest(BaseModel):
    news_id: str = Field(...,alias="newsId")




#浏览历史中的新闻响应页
class HistoryNewsItemResponse(NewsItemBase):
    history_id  : int = Field(...,alias="historyId")
    view_time : datetime = Field(...,alias="viewTime")
    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True)





class HistoryListResponse(BaseModel):
    list: list[HistoryNewsItemResponse]
    total: int
    has_more: bool = Field(alias="hasMore")

    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True
    )



