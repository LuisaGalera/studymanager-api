from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repositories.enrollment_repository import EnrollmentRepository
from app.repositories.user_repository import UserRepository
from app.repositories.course_repository import CourseRepository


class EnrollmentService:

    def __init__(self):
        self.enrollment_repository = EnrollmentRepository()
        self.user_repository = UserRepository()
        self.course_repository = CourseRepository()

    def create_enrollment(self, db: Session, enrollment_data: dict):
        user = self.user_repository.get_by_id(db, enrollment_data["user_id"])
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        course = self.course_repository.get_by_id(db, enrollment_data["course_id"])
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")

        existing_enrollment = self.enrollment_repository.get_by_user_and_course(
            db, enrollment_data["user_id"], enrollment_data["course_id"]
        )
        if existing_enrollment:
            raise HTTPException(status_code=400, detail="Duplicate enrollment is not allowed")

        return self.enrollment_repository.create(db, enrollment_data)

    def get_user_courses(self, db: Session, user_id: int):
        user = self.user_repository.get_by_id(db, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        courses = [enrollment.course for enrollment in user.enrollments]

        return {
            "user": user,
            "courses": courses
        }
