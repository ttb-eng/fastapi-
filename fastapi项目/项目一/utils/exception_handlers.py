from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from fastapi import HTTPException

from 项目一.utils.exception import http_exception_handler, integrity_error_handler, sqlalchemy_error_handler, \
    general_exception_handler


def register_exception_handlers(app):
    #全局异常，子类在前，父类在后，具体的在前面，抽象的在后面
    app.add_exception_handler(HTTPException,http_exception_handler)  #业务层报错
    app.add_exception_handler(IntegrityError,integrity_error_handler) #数据完整性约束
    app.add_exception_handler(SQLAlchemyError,sqlalchemy_error_handler)  #数据库
    app.add_exception_handler(Exception,general_exception_handler)  #兜底






