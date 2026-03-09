from sqlalchemy.orm import Session
from app.entities.models import Course


class CourseRepository:

    def create(self, db: Session, course_data: dict):
        course = Course(**course_data)
        db.add(course)
        db.commit()
        db.refresh(course)
        return course

    def get_all(self, db: Session):
        return db.query(Course).all()

    def get_by_id(self, db: Session, course_id: int):
        return db.query(Course).filter(Course.id == course_id).first()

    def update(self, db: Session, course: Course, course_data: dict):
        course.title = course_data["title"]
        course.description = course_data["description"]
        course.workload = course_data["workload"]
        db.commit()
        db.refresh(course)
        return course

    def delete(self, db: Session, course: Course):
        db.delete(course)
        db.commit()
