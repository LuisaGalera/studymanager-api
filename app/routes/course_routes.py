from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.responses import success_response
from app.schemas.course_schema import CourseCreate, CourseUpdate, CourseResponse
from app.services.course_service import CourseService

router = APIRouter(prefix="/courses", tags=["Courses"])
service = CourseService()


@router.post("")
def create_course(course: CourseCreate, db: Session = Depends(get_db)):
    new_course = service.create_course(db, course.model_dump())
    return success_response(
        "Course created successfully",
        CourseResponse.model_validate(new_course).model_dump(mode="json"),
        201
    )


@router.get("")
def get_courses(db: Session = Depends(get_db)):
    courses = service.get_courses(db)
    data = [CourseResponse.model_validate(course).model_dump(mode="json") for course in courses]
    return success_response("Courses retrieved successfully", data)


@router.get("/{course_id}")
def get_course_by_id(course_id: int, db: Session = Depends(get_db)):
    course = service.get_course_by_id(db, course_id)
    return success_response(
        "Course retrieved successfully",
        CourseResponse.model_validate(course).model_dump(mode="json")
    )


@router.put("/{course_id}")
def update_course(course_id: int, course_data: CourseUpdate, db: Session = Depends(get_db)):
    updated_course = service.update_course(db, course_id, course_data.model_dump())
    return success_response(
        "Course updated successfully",
        CourseResponse.model_validate(updated_course).model_dump(mode="json")
    )


@router.delete("/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db)):
    service.delete_course(db, course_id)
    return success_response("Course deleted successfully", None)
