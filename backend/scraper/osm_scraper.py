# Optional OpenStreetMap collector. Check Overpass usage policy and rate limits.
# Does not bypass login, CAPTCHA, or access controls. Output is source-labelled.
import csv,time,requests
from pathlib import Path
URL="https://overpass-api.de/api/interpreter"
CITIES=["Bhopal","Indore","Jaipur","Pune","Ahmedabad"]
TAGS=["amenity","shop","office","craft","tourism"]
def main():
    rows=[]; seen=set()
    for city in CITIES:
        tag_query="\n".join(f' nwr(area.a)["{tag}"];' for tag in TAGS)
        query=f'[out:json][timeout:90]; area["name"="{city}"]["boundary"="administrative"]->.a; ({tag_query}); out center tags;'
        try:
            response=requests.post(URL,data={"data":query},timeout=120,
              headers={"User-Agent":"BusinessListingsDashboard/1.0 educational project"})
            response.raise_for_status()
            for item in response.json().get("elements",[]):
                t=item.get("tags",{}); name=t.get("name")
                if not name or (name.lower(),city.lower()) in seen: continue
                seen.add((name.lower(),city.lower()))
                category=next((t.get(k) for k in TAGS if t.get(k)),"Business")
                lat=item.get("lat") or item.get("center",{}).get("lat")
                lon=item.get("lon") or item.get("center",{}).get("lon")
                addr=", ".join(t[k] for k in ["addr:housenumber","addr:street","addr:suburb","addr:postcode"] if t.get(k))
                if not addr: addr=f"OpenStreetMap coordinates: {lat}, {lon}" if lat else city
                rows.append({"business_name":name,"category":str(category).replace("_"," ").title(),
                 "city":city,"address":addr,"phone":t.get("phone") or t.get("contact:phone") or "",
                 "source":"OpenStreetMap"})
            time.sleep(10)
        except Exception as exc: print(f"{city}: collection failed: {exc}")
    out=Path(__file__).resolve().parents[2]/"data"/"osm_live_listings.csv"
    with out.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=["business_name","category","city","address","phone","source"]); w.writeheader(); w.writerows(rows)
    print(f"Saved {len(rows)} OpenStreetMap records to {out}")
    if len(rows)<500: print("Fewer than 500 found; do not represent sample rows as scraped records.")
if __name__=="__main__": main()
