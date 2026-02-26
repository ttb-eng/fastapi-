from datetime import datetime

from pydantic import BaseModel
from sqlalchemy import UniqueConstraint, Index, Integer, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from 项目一.models.users import User
from 项目一.models.news import News


class Base(BaseModel):
    pass

class History(Base):
    #浏览历史表
    __tablename__ = 'history'



    #创建索引
    __table_args__ = (

        Index("fk_favorite_user_id", "user_id"),
        Index("fk_favorite_news_id", "news_id"),
        Index("fk_favorite_view_time", "view_time"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, comment="浏览ID")
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey(User.id), nullable=False, comment="用户ID")
    news_id: Mapped[int] = mapped_column(Integer, nullable=False, comment="新闻ID")
    view_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, nullable=False, comment="浏览时间")

    def __repr__(self):
        return f"History(id={self.id},user_id={self.user_id}, new_id={self.news_id}, view_time={self.view_time})"



