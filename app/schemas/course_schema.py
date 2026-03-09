from pydantic import BaseModel, Field


class CourseCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=150)
    description: str = Field(..., min_length=1)
    workload: int = Field(..., gt=0)


class CourseUpdate(BaseModel):
    title: str = Field(..., min_length=1, max_length=150)
    description: str = Field(..., min_length=1)
    workload: int = Field(..., gt=0)


class CourseResponse(BaseModel):
    id: int
    title: str
    description: str
    workload: int

    class Config:
        from_attributes = True
