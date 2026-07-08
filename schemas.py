from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Checkins(BaseModel):
    habit_id: Optional[Union[int, float]]=None
    date_dt: Any
    done: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadCheckins(BaseModel):
    habit_id: Optional[Union[int, float]]=None
    date_dt: Any
    done: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Habits(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str
    emoji: Optional[str]=None
    colour: str
    archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadHabits(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str
    emoji: Optional[str]=None
    colour: str
    archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostHabits(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=255)
    emoji: Optional[str]=None
    colour: str = Field(..., max_length=20)
    archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutHabitsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=255)
    emoji: Optional[str]=None
    colour: str = Field(..., max_length=20)
    archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCheckins(BaseModel):
    habit_id: Optional[Union[int, float]]=None
    date_dt: str = Field(..., max_length=100)
    done: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCheckinsId(BaseModel):
    id: str = Field(..., max_length=100)
    habit_id: Optional[Union[int, float]]=None
    date_dt: str = Field(..., max_length=100)
    done: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetHabitsIdQueryParams(BaseModel):
    """Query parameter validation for get_habits_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCheckinsIdQueryParams(BaseModel):
    """Query parameter validation for get_checkins_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCheckinsIdQueryParams(BaseModel):
    """Query parameter validation for delete_checkins_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteHabitsIdQueryParams(BaseModel):
    """Query parameter validation for delete_habits_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
