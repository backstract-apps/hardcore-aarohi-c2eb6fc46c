from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Students(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    grade_level: Optional[str]=None
    classes_taken: Optional[str]=None


class ReadStudents(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    grade_level: Optional[str]=None
    classes_taken: Optional[str]=None
    class Config:
        from_attributes = True


class Class(BaseModel):
    class_name: Optional[str]=None
    teacher: Optional[str]=None


class ReadClass(BaseModel):
    class_name: Optional[str]=None
    teacher: Optional[str]=None
    class Config:
        from_attributes = True




class PutStudentsStudentId(BaseModel):
    student_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    grade_level: Optional[str]=None
    classes_taken: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    grade_level: Optional[str]=None
    classes_taken: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    grade_level: Optional[str]=None
    classes_taken: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    grade_level: Optional[str]=None
    classes_taken: Optional[str]=None

    class Config:
        from_attributes = True



class PostClass(BaseModel):
    class_name: str = Field(..., max_length=100)
    teacher: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostClass(BaseModel):
    class_name: str = Field(..., max_length=100)
    teacher: str = Field(..., max_length=100)

    class Config:
        from_attributes = True

