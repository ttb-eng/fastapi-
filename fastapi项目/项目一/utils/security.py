# from passlib.context import CryptContext
#
# #创建密码上下文
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
#
#
# #密码加密
# def get_hash_password(password:str):
#     return pwd_context.hash(password)


from passlib.context import CryptContext

# 关键更改：将算法从 "bcrypt" 改为 "argon2"
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

def get_hash_password(password: str) -> str:
    """
    使用 Argon2 对明文密码进行哈希处理。
    Argon2 是获奖算法，无72字节限制，更抗GPU破解。
    """
    # 无需截断，直接哈希
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    使用 Argon2 验证密码。
    """
    return pwd_context.verify(plain_password, hashed_password)


