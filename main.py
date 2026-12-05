import os
from dotenv import load_dotenv
from fastapi import FastAPI,Depends,HTTPException,Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func,desc
from sqlalchemy.exc import SQLAlchemyError
from .database import Base,engine,get_db
from .models import Listing
from .schemas import BulkInsertRequest,ListingOut
load_dotenv()
app=FastAPI(title="Business Listings Dashboard API",version="1.0.0",
 description="Business listing storage and dashboard aggregation APIs.")
app.add_middleware(CORSMiddleware,allow_origins=os.getenv("CORS_ORIGINS","http://localhost:5173").split(","),
 allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
@app.on_event("startup")
def startup(): Base.metadata.create_all(bind=engine)
@app.get("/")
def root(): return {"message":"Business Listings Dashboard API","docs":"/docs"}
@app.get("/api/health")
def health(db:Session=Depends(get_db)):
    try: return {"status":"ok","database":"connected","total_listings":db.query(func.count(Listing.id)).scalar()}
    except SQLAlchemyError as e: raise HTTPException(503,"Database connection failed") from e
@app.post("/api/listings/bulk",status_code=201)
def bulk_insert(payload:BulkInsertRequest,db:Session=Depends(get_db)):
    try:
        db.add_all([Listing(**x.model_dump()) for x in payload.listings]); db.commit()
        return {"inserted":len(payload.listings),"message":"Listings inserted successfully"}
    except SQLAlchemyError as e:
        db.rollback(); raise HTTPException(500,"Bulk insert failed") from e
@app.get("/api/listings",response_model=list[ListingOut])
def get_listings(city:str|None=None,category:str|None=None,
 limit:int=Query(100,ge=1,le=1000),offset:int=Query(0,ge=0),db:Session=Depends(get_db)):
    q=db.query(Listing)
    if city: q=q.filter(Listing.city==city)
    if category: q=q.filter(Listing.category==category)
    return q.order_by(desc(Listing.created_at)).offset(offset).limit(limit).all()
def grouped(db,field):
    rows=db.query(field.label("name"),func.count(Listing.id).label("count")).group_by(field).order_by(desc("count")).all()
    return [{"name":r.name,"count":r.count} for r in rows]
@app.get("/api/dashboard/summary")
def summary(db:Session=Depends(get_db)):
    return {"total_listings":db.query(func.count(Listing.id)).scalar() or 0,
    "total_cities":db.query(func.count(func.distinct(Listing.city))).scalar() or 0,
    "total_categories":db.query(func.count(func.distinct(Listing.category))).scalar() or 0,
    "total_sources":db.query(func.count(func.distinct(Listing.source))).scalar() or 0}
@app.get("/api/dashboard/city-wise")
def city_wise(db:Session=Depends(get_db)): return grouped(db,Listing.city)
@app.get("/api/dashboard/category-wise")
def category_wise(db:Session=Depends(get_db)): return grouped(db,Listing.category)
@app.get("/api/dashboard/source-wise")
def source_wise(db:Session=Depends(get_db)): return grouped(db,Listing.source)
