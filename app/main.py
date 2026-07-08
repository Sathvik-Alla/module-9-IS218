from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import get_db, check_connection

app = FastAPI(title="FastAPI Calculator + PostgreSQL (Module 9)")


@app.get("/")
def root():
    return {"message": "FastAPI + PostgreSQL + pgAdmin — Module 9"}


@app.get("/health")
def health():
    db_ok = check_connection()
    return {"status": "ok" if db_ok else "db unreachable", "database": db_ok}


@app.get("/users")
def list_users(db: Session = Depends(get_db)):
    rows = db.execute(text("SELECT id, username, email, created_at FROM users ORDER BY id")).mappings().all()
    return [dict(r) for r in rows]


@app.get("/calculations")
def list_calculations(db: Session = Depends(get_db)):
    rows = db.execute(
        text(
            """
            SELECT c.id, u.username, c.operation, c.operand_a, c.operand_b, c.result, c.timestamp
            FROM calculations c
            JOIN users u ON c.user_id = u.id
            ORDER BY c.id
            """
        )
    ).mappings().all()
    return [dict(r) for r in rows]


@app.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    row = db.execute(
        text("SELECT id, username, email, created_at FROM users WHERE id = :uid"),
        {"uid": user_id},
    ).mappings().first()
    if not row:
        raise HTTPException(status_code=404, detail="User not found")
    return dict(row)
