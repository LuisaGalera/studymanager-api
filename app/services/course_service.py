from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repositories.course_repository import CourseRepository


class CourseService:

    def __init__(self):
        self.repository = CourseRepository()

    def create_course(self, db: Session, course_data: dict):
        return self.repository.create(db, course_data)

    def get_courses(self, db: Session):
        return self.repository.get_all(db)

    def get_course_by_id(self, db: Session, course_id: int):
        course = self.repository.get_by_id(db, course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        return course

    def update_course(self, db: Session, course_id: int, course_data: dict):
        course = self.repository.get_by_id(db, course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")

        return self.repository.update(db, course, course_data)

    def delete_course(self, db: Session, course_id: int):
        course = self.repository.get_by_id(db, course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")

        self.repository.delete(db, course)
