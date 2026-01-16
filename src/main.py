#
#  Import LIBRARIES
from fastapi import FastAPI
from sqlalchemy import Engine
from sqlmodel import SQLModel, create_engine

# from sqlmodel import Field, Session, select
#  Import FILES
#
#  ______________________


# database setup
sqlite_url: str = "sqlite:///blog.db"
engine: Engine = create_engine(url=sqlite_url, echo=True)


def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(bind=engine)


app = FastAPI()


@app.get(path="/")
def main() -> dict[str, str]:
    return {"message": "Hello World"}
