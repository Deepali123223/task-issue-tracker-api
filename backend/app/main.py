from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from . import models, schemas
from .database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task and Issue Tracker API")


@app.get("/issues", response_model=list[schemas.IssueResponse])
def list_issues(db: Session = Depends(get_db)):
    return db.query(models.Issue).all()


@app.post("/issues", response_model=schemas.IssueResponse, status_code=201)
def create_issue(issue: schemas.IssueCreate, db: Session = Depends(get_db)):
    db_issue = models.Issue(**issue.model_dump())
    db.add(db_issue)
    db.commit()
    db.refresh(db_issue)
    return db_issue


@app.put("/issues/{issue_id}", response_model=schemas.IssueResponse)
def update_issue(
    issue_id: int, updates: schemas.IssueUpdate, db: Session = Depends(get_db)
):
    db_issue = db.query(models.Issue).filter(models.Issue.id == issue_id).first()
    if not db_issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    for key, value in updates.model_dump(exclude_unset=True).items():
        setattr(db_issue, key, value)
    db.commit()
    db.refresh(db_issue)
    return db_issue


@app.delete("/issues/{issue_id}")
def delete_issue(issue_id: int, db: Session = Depends(get_db)):
    db_issue = db.query(models.Issue).filter(models.Issue.id == issue_id).first()
    if not db_issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    db.delete(db_issue)
    db.commit()
    return {"message": "Issue deleted"}