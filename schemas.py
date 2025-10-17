from pydantic import BaseModel

class StudentBase(BaseModel):
    name: str
    email: str
    age: int
    grade: str

class StudentCreate(StudentBase):
    pass

class Student(StudentBase):
    id: int

    class Config:
        from_attributes = True
