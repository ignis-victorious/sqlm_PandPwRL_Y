# 
#  Import LIBRARIES
from datetime import datetime
from sqlmodel import Field, SQLModel
#  Import FILES
# 
#  ______________________



class BlogPost (SQLModel, table=True) :
    id : int|None= Field(default=None, primary_key=True)
    date: datetime = Field(default_factory=datetime.now)
    title : str 
    text: str