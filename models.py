from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from db import Base


class Book(Base):


    # Table name in the database
    __tablename__ = "Books"

    # Primary key column
    # index=True creates an index for faster lookups
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    description= Column(String, index=True, nullable=False)
    author = Column(String, index=True, nullable=False)
    year = Column(String, index=True, nullable=False)