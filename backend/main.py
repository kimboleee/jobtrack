from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

import models
import schemas
from database import SessionLocal, engine


# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="JobTrack API")


# Open a database connection for each request,
# then close it when the request finishes.
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@app.get("/")
def root():
    return {"message": "JobTrack API is running"}


@app.post("/applications", response_model=schemas.ApplicationResponse)
def create_application(
    application: schemas.ApplicationCreate,
    db: Session = Depends(get_db)
):
    new_application = models.Application(
        **application.model_dump()
    )

    db.add(new_application)
    db.commit()
    db.refresh(new_application)

    return new_application


@app.get("/applications", response_model=list[schemas.ApplicationResponse])
def get_applications(db: Session = Depends(get_db)):
    applications = db.query(models.Application).all()

    return applications