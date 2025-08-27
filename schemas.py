from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Roles(BaseModel):
    role_name: str


class ReadRoles(BaseModel):
    role_name: str
    class Config:
        from_attributes = True


class Users(BaseModel):
    username: str
    email: str
    role_id: Optional[int]=None
    password: Optional[str]=None


class ReadUsers(BaseModel):
    username: str
    email: str
    role_id: Optional[int]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True




class PostRoles(BaseModel):
    role_name: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesRoleId(BaseModel):
    role_id: Optional[int]=None
    role_name: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    role_id: Optional[int]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    role_id: Optional[int]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True

