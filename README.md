# Business Listings Dashboard

A full-stack project for the Data Science Intern assignment using **React.js + FastAPI + MySQL**. It stores business listing data, exposes REST APIs, and visualizes city-wise, category-wise and source-wise summaries.

> **Data transparency:** The included `data/business_listings.csv` and `database/business_listings.sql` contain 500 synthetic sample records for demonstration, not real scraped businesses. The assignment permits sample/mock data if scraping is blocked, provided the approach is explained. An optional OpenStreetMap Overpass collector is included; live results and counts depend on coverage and service availability.

## Features
- MySQL `listing_master` table
- 500-row synthetic CSV and SQL dump
- FastAPI bulk insert, listing retrieval, health, summary and grouped-count endpoints
- React dashboard with KPI cards, bar/pie charts and searchable table
- Optional OpenStreetMap data collector

## Structure
```text
backend/app/       FastAPI app, database, models and schemas
backend/scripts/   CSV importer
backend/scraper/   Optional OpenStreetMap collector
frontend/src/      React dashboard and styles
data/              500-row sample CSV
database/           MySQL schema and sample data dump
docs/               Data dictionary and demo narration
```

## Requirements
Python 3.10+, Node.js 18+, MySQL 8+, and internet access to install dependencies.

## Run on Windows

### 1. Load database
Open MySQL Workbench, open `database/business_listings.sql`, and execute the full script. It creates `business_listings`, creates `listing_master`, and inserts 500 sample rows. Alternatively:
```bash
mysql -u root -p < database/business_listings.sql
```
Do not also import the CSV after loading the SQL dump, or the sample records will be duplicated.

### 2. Start backend
Open PowerShell in the `backend` folder:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
Copy `.env.example` to `.env` and set the MySQL password:
```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=business_listings
CORS_ORIGINS=http://localhost:5173
```
Then run:
```powershell
uvicorn app.main:app --reload
```
Check `http://localhost:8000/docs` and `http://localhost:8000/api/health`.

### 3. Start frontend
Open a second terminal in `frontend`:
```bash
npm install
npm run dev
```
Open `http://localhost:5173`.

## API endpoints
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | API/database health |
| POST | `/api/listings/bulk` | Bulk insert up to 5,000 records |
| GET | `/api/listings?limit=100&offset=0` | List records |
| GET | `/api/dashboard/summary` | KPI totals |
| GET | `/api/dashboard/city-wise` | City aggregation |
| GET | `/api/dashboard/category-wise` | Category aggregation |
| GET | `/api/dashboard/source-wise` | Source aggregation |

Bulk insert example for Swagger:
```json
{"listings":[{"business_name":"Example Cafe","category":"Restaurant","city":"Bhopal","address":"MP Nagar, Bhopal, India","phone":null,"source":"Manual Import"}]}
```

## Import a CSV
Only use this if you have not already loaded the sample SQL dump:
```bash
cd backend
python scripts/import_csv.py
```
You can pass another CSV path as an argument. Required columns: `business_name,category,city,address,phone,source`.

## Optional OpenStreetMap collection
```bash
cd backend
python scraper/osm_scraper.py
```
It writes `data/osm_live_listings.csv`. Review the current Overpass usage policy, keep requests reasonable, and do not bypass access controls. The collector may return fewer than 500 listings. To import its CSV:
```bash
python scripts/import_csv.py ../data/osm_live_listings.csv
```
Keep the `source` value visible so live OSM records are not confused with sample data.

## Suggested challenges section (edit to reflect what you actually faced)
- Public directories can restrict automated access; a compliant open source and clearly labelled sample fallback were used.
- Phone numbers may not be published, so the database field is nullable.
- Aggregations are calculated in MySQL via SQLAlchemy and returned as concise JSON.
- CORS is configured because the Vite frontend and FastAPI backend use different local ports.

## Demo video (3–5 minutes)
Follow `docs/DEMO_SCRIPT.md`. Show the MySQL table, API docs and working dashboard. Explain sample-data transparency.

## Verification SQL
```sql
SELECT COUNT(*) FROM listing_master;
SELECT city,COUNT(*) FROM listing_master GROUP BY city;
SELECT category,COUNT(*) FROM listing_master GROUP BY category;
SELECT source,COUNT(*) FROM listing_master GROUP BY source;
```

## Notes
Do not scrape websites in ways that violate terms, robots policies, privacy expectations or access controls. For production, add authentication, rate limiting, migrations, logging and stronger deployment configuration.
