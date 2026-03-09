from fastapi import FastAPI
from app.core.database import Base, engine
from app.core.exceptions import register_exception_handlers
from app.routes.user_routes import router as user_router
from app.routes.course_routes import router as course_router
from app.routes.enrollment_routes import router as enrollment_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="StudyManager API")

register_exception_handlers(app)

app.include_router(user_router)
app.include_router(course_router)
app.include_router(enrollment_router)


@app.get("/")
def root():
    return {
        "success": True,
        "message": "StudyManager API is running",
        "data": None
    }
