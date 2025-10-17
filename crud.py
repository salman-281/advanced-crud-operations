from sqlalchemy.orm import Session
import models, schemas



def get_students(db: Session) -> list[schemas.Student]:
    return db.query(models.Student).all()

def get_student(db: Session, student_id: int) -> schemas.Student:
    return db.query(models.Student).filter(models.Student.id == student_id).first()

def create_student(db: Session, student: schemas.StudentCreate) -> schemas.Student:
    db_student = models.Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def update_student(db: Session,student_id: int, student: schemas.StudentCreate) -> schemas.Student:
    db_student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if db_student:
        for key, value in student.dict().items():
            setattr(db_student, key, value)
        db.add(db_student)
        db.commit()
        db.refresh(db_student)
        return db_student
    else:
        return None
    

def delete_student(db: Session, student_id: int) -> schemas.Student | None:
    db_student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not db_student:
        return None

    db.delete(db_student)
    db.commit()
    return None
