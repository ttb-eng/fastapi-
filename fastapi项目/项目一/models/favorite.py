from datetime import datetime

from pydantic import BaseModel
from sqlalchemy import UniqueConstraint, Index, Integer, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from 项目一.models.users import User


class Base(BaseModel):
    pass

class Favorite(Base):

    __tablename__ = "favorite"
    #创建索引 UniqueConstraint 唯一约束
    __table_args__ = (
        UniqueConstraint('user_id','new_id',name = 'user_new_name'),
        Index("fk_favorite_user_id","user_id"),
        Index("fk_favorite_new_id","new_id")



    )
    id : Mapped[int]= mapped_column(Integer,primary_key=True,autoincrement=True,comment="收藏ID")
    user_id : Mapped[int] = mapped_column(Integer,ForeignKey(User.id),nullable=False,comment="用户ID")
    news_id : Mapped[int] =mapped_column(Integer,nullable=False,comment="新闻ID")
    created_id : Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow,nullable=False,comment="收藏时间")

    def __repr__(self):
        return f"Favorite(id={self.id},user_id={self.user_id}, new_id={self.news_id}, created_id={self.created_id})"