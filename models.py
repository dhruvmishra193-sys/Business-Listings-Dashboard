from sqlalchemy import Column,Integer,String,DateTime,func,Index
from .database import Base
class Listing(Base):
    __tablename__="listing_master"
    id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    business_name=Column(String(255),nullable=False,index=True)
    category=Column(String(120),nullable=False,index=True)
    city=Column(String(120),nullable=False,index=True)
    address=Column(String(500),nullable=False)
    phone=Column(String(40),nullable=True)
    source=Column(String(80),nullable=False,default="Sample Dataset",index=True)
    created_at=Column(DateTime,nullable=False,server_default=func.current_timestamp())
    __table_args__=(Index("ix_listing_city_category","city","category"),)
