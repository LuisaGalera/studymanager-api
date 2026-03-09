from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.responses import success_response
from app.schemas.enrollment_schema import EnrollmentCreate, EnrollmentResponse
from app.schemas.user_schema import UserResponse
from app.schemas.course_schema import CourseResponse
from app.services.enrollment_service import EnrollmentService

router = APIRouter(tags=["Enrollments"])
service = EnrollmentService()


@router.post("/enrollments")
def create_enrollment(enrollment: EnrollmentCreate, db: Session = Depends(get_db)):
    new_enrollment = service.create_enrollment(db, enrollment.model_dump())
    return success_response(
        "Enrollment created successfully",
        EnrollmentResponse.model_validate(new_enrollment).model_dump(mode="json"),
        201
    )


@router.get("/users/{user_id}/courses")
def get_user_courses(user_id: int, db: Session = Depends(get_db)):
    result = service.get_user_courses(db, user_id)

    data = {
        "user": UserResponse.model_validate(result["user"]).model_dump(mode="json"),
        "courses": [
            CourseResponse.model_validate(course).model_dump(mode="json")
            for course in result["courses"]
        ]
    }

    return success_response("User courses retrieved successfully", data)
