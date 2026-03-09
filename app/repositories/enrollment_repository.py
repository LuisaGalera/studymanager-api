from sqlalchemy.orm import Session
from app.entities.models import Enrollment


class EnrollmentRepository:

    def create(self, db: Session, enrollment_data: dict):
        enrollment = Enrollment(**enrollment_data)
        db.add(enrollment)
        db.commit()
        db.refresh(enrollment)
        return enrollment

    def get_by_user_and_course(self, db: Session, user_id: int, course_id: int):
        return db.query(Enrollment).filter(
            Enrollment.user_id == user_id,
            Enrollment.course_id == course_id
        ).first()
