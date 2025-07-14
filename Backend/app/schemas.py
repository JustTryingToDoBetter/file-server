'''
pydantic to validate:
usercreate
userlogin
filerespone

'''

from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List   
from datetime import datetime


class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

    class Config:
        from_attributes = True

class FileResponse(BaseModel):
    id : int
    filename: str
    created_at : datetime

class FolderCreate(BaseModel):
    name: str
    parent_id: Optional[int] = Field( description="ID of the parent folder, if any")


class FolderResponse(BaseModel):
    id: int
    name: str
    created_at: datetime
    parent_id: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)

class ShareCreate(BaseModel):
    user_id: int
    file_id : Optional[int] = Field(None, description="ID of the file to share")
    folder_id: Optional[int] = Field(None, description="ID of the folder to share")

class ShareResponse(BaseModel):
    user_id: int
    file_id: Optional[int] = None
    folder_id: Optional[int] = None
    shared_at: datetime

    model_config = ConfigDict(from_attributes=True)
