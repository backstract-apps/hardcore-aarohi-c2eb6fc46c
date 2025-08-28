from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def get_students_student_id(db: Session, student_id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def put_students_student_id(db: Session, raw_data: schemas.PutStudentsStudentId):
    student_id: int = raw_data.student_id
    name: str = raw_data.name
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    grade_level: str = raw_data.grade_level
    classes_taken: str = raw_data.classes_taken

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "name": name,
            "email": email,
            "student_id": student_id,
            "grade_level": grade_level,
            "phone_number": phone_number,
            "classes_taken": classes_taken,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()
        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def delete_students_student_id(db: Session, student_id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    query = db.query(models.Class)
    query = query.filter(and_(models.Class.class_name == students_all[0]["name"]))

    gnfjgkjf = query.first()

    gnfjgkjf = (
        (gnfjgkjf.to_dict() if hasattr(gnfjgkjf, "to_dict") else vars(gnfjgkjf))
        if gnfjgkjf
        else gnfjgkjf
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"kgjhdkfjhgd": gnfjgkjf, "students_all": students_all},
    }
    return res


async def post_students(db: Session, raw_data: schemas.PostStudents):
    name: str = raw_data.name
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    grade_level: str = raw_data.grade_level
    classes_taken: str = raw_data.classes_taken

    record_to_be_added = {
        "name": name,
        "email": email,
        "grade_level": grade_level,
        "phone_number": phone_number,
        "classes_taken": classes_taken,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    query = db.query(models.Students)
    query = query.filter(
        and_(models.Students.student_id == students_inserted_record["student_id"])
    )

    djhfsjd = query.first()

    djhfsjd = (
        (djhfsjd.to_dict() if hasattr(djhfsjd, "to_dict") else vars(djhfsjd))
        if djhfsjd
        else djhfsjd
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "vkjdhsgkdf": djhfsjd,
            "students_inserted_record": students_inserted_record,
        },
    }
    return res


async def post_students(db: Session, raw_data: schemas.PostStudents):
    name: str = raw_data.name
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    grade_level: str = raw_data.grade_level
    classes_taken: str = raw_data.classes_taken

    record_to_be_added = {
        "name": name,
        "email": email,
        "grade_level": grade_level,
        "phone_number": phone_number,
        "classes_taken": classes_taken,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_inserted_record": students_inserted_record},
    }
    return res


async def post_students(db: Session, raw_data: schemas.PostStudents):
    name: str = raw_data.name
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    grade_level: str = raw_data.grade_level
    classes_taken: str = raw_data.classes_taken

    record_to_be_added = {
        "name": name,
        "email": email,
        "grade_level": grade_level,
        "phone_number": phone_number,
        "classes_taken": classes_taken,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    query = db.query(models.Students)
    query = query.filter(
        and_(models.Students.student_id == students_inserted_record["student_id"])
    )

    djhfsjd = query.first()

    djhfsjd = (
        (djhfsjd.to_dict() if hasattr(djhfsjd, "to_dict") else vars(djhfsjd))
        if djhfsjd
        else djhfsjd
    )

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.name == name))

    fkjhkgd = query.first()

    fkjhkgd = (
        (fkjhkgd.to_dict() if hasattr(fkjhkgd, "to_dict") else vars(fkjhkgd))
        if fkjhkgd
        else fkjhkgd
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "fgdfg": fkjhkgd,
            "vkjdhsgkdf": djhfsjd,
            "students_inserted_record": students_inserted_record,
        },
    }
    return res


async def post_class(db: Session, raw_data: schemas.PostClass):
    class_name: str = raw_data.class_name
    teacher: str = raw_data.teacher

    record_to_be_added = {"teacher": teacher, "class_name": class_name}
    new_class = models.Class(**record_to_be_added)
    db.add(new_class)
    db.commit()
    db.refresh(new_class)
    add_a_record = new_class.to_dict()

    query = db.query(models.Class)
    query = query.filter(and_(models.Class.id == add_a_record["id"]))

    get_record = query.first()

    get_record = (
        (get_record.to_dict() if hasattr(get_record, "to_dict") else vars(get_record))
        if get_record
        else get_record
    )

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"get_record": get_record, "add_a_record": add_a_record},
    }
    return res


async def get_test(db: Session):

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def post_class(db: Session, raw_data: schemas.PostClass):
    class_name: str = raw_data.class_name
    teacher: str = raw_data.teacher

    record_to_be_added = {"teacher": teacher, "class_name": class_name}
    new_class = models.Class(**record_to_be_added)
    db.add(new_class)
    db.commit()
    db.refresh(new_class)
    add_a_record = new_class.to_dict()

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"add_a_record": add_a_record},
    }
    return res
