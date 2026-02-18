

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-a6c6891e553b437fa11667ac24e0f528-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzE0MDE1OTUsInAiOnsicm9hIjp7Im5zIjpbIjNkNjQ2Y2IzLTBlZjEtNGZmZS04ODM0LTM3NjYzOWMzNDRlZSJdfSwicnciOnsibnMiOlsiM2Q2NDZjYjMtMGVmMS00ZmZlLTg4MzQtMzc2NjM5YzM0NGVlIl19fSwicmlkIjoiOTk5MDRlODctYjZlMS00MDEyLWI4NjktNDgwYTgyNGI5NzdiIn0.DWhHHzfFhHyHQC-xqImkkHGOHOOq0kc0_0XFlDeZARHufK_qo9S7Fy1Uv_aXWhvLmvbbrNu7DD9wZeeJGU3tCw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

