from datetime import datetime
from typing import Optional
from pydantic import BaseModel,Field,ConfigDict
class ListingIn(BaseModel):
    business_name:str=Field(min_length=1,max_length=255)
    category:str=Field(min_length=1,max_length=120)
    city:str=Field(min_length=1,max_length=120)
    address:str=Field(min_length=1,max_length=500)
    phone:Optional[str]=Field(default=None,max_length=40)
    source:str=Field(default="Manual Import",max_length=80)
class ListingOut(ListingIn):
    id:int
    created_at:datetime
    model_config=ConfigDict(from_attributes=True)
class BulkInsertRequest(BaseModel):
    listings:list[ListingIn]=Field(min_length=1,max_length=5000)
