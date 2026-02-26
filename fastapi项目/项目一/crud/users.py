from datetime import datetime, timedelta

from fastapi import HTTPException
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from 项目一.models.users import User, UserToken
from 项目一.schemas.users import UserRequest
from 项目一.utils import security
import uuid

#根据用户名查询数据库
async def get_user_by_username(db:AsyncSession,username: str):
    query = select(User).where(User.username == username)
    result = await db.execute(query)
    result = result.scalar_one_or_none()

#创建用户
async def create_user(db:AsyncSession,user_data : UserRequest) :
    #先密码加密，再add
    hashed_password = security.get_hash_password(user_data.password)
    user = User(username = user_data.username,password = hashed_password)

    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

#生成token
async def create_token(db:AsyncSession,user_id:int) :
    #生成token,设置过期时间，查询是否有，有更新，没有添加
    token = str(uuid.uuid4())
    expires_at = datetime.now() + timedelta(days=7)
    query=select(UserToken).where(UserToken.user_id == user_id)
    result = await db.execute(query)
    user_token = result.scalar_one_or_none()

    if user_token :
        user_token.token= token
        user_token.expires = expires_at

    else:
        user_token = UserToken(user_id=user_id,token=token,expires_at=expires_at)
        db.add(user_token)
        await db.commit()
    return token

async def authenticate_user(db : AsyncSession,username : str,password : str):
    user = await get_user_by_username(db,username)
    if not user:
        return None

    if not security.verify_password(password,user.password):
        return None

    return user

#使用Token查询用户 ： 先验证是否有token
async def get_user_by_token(db:AsyncSession,token:str):
    query = select(UserToken).where(UserToken.token == token)
    result = await db.execute(query)
    db_token = result.scalar_one_or_none()
    if not db_token or db_token.expires_at < datetime.now():
        return None

    query = select(User).where(User.id == db_token.user_id)
    result = await db.execute(query)
    return result.scalar_one_or_none()

#更新用户



async def update_user(db:AsyncSession,username : str,user_data :UserRequest):

    # 1. 先调用 model_dump() 获取更新数据的字典
    update_data = user_data.model_dump(exclude_unset=True, exclude_none=True)
    # 2. 然后将字典解包传入 values()
    query = update(User).where(User.username == username).values(**update_data)

    result = await db.execute(query)
    await db.commit()

    #检查更新
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="用户不存在")

    #获取一下更新后的用户
    updated_user = await get_user_by_username(db,username)
    return updated_user

#修改密码
async def change_password(db:AsyncSession,user: User,old_password : str,new_password : str):
    if not security.verify_password(old_password,user.password):
        return False
    hashed_password = security.get_hash_password(new_password)
    user.password = hashed_password
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return True
