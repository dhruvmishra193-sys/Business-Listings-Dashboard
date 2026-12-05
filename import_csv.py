import csv,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app.database import SessionLocal
from app.models import Listing
path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]/"data"/"business_listings.csv"
db=SessionLocal()
try:
    with path.open(newline="",encoding="utf-8") as f: rows=[Listing(**r) for r in csv.DictReader(f)]
    db.add_all(rows); db.commit(); print(f"Imported {len(rows)} rows")
finally: db.close()
