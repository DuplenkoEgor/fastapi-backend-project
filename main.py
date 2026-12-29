from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

app = FastAPI()

sites = []
next_id = 0

class SiteCreate(BaseModel):
    url: str
    name: str


@app.get("/")
async def root():
    return {"message": "hello world!"}

@app.post("/sites")
async def add_site(site: SiteCreate):
    global next_id
    new_site = {"id": next_id, **site.model_dump()}
    next_id += 1
    sites.append(new_site)
    return {"status": "added", "site" : new_site}

@app.post("/sites/{id}/check")
async def check_site(id: int):
    for i in sites:
        if i["id"] == id:
            url = i["url"]
            try:
                async with httpx.AsyncClient(timeout=5.0, follow_redirects=True) as client:
                    response = await client.get(url)
                    ms = round(response.elapsed.total_seconds() * 1000)
                    return {
                        "site_id": id,
                        "status_code": response.status_code,
                        "response_time_ms": ms,
                        "is_up": 200 <= response.status_code < 400,
                    }
            except httpx.RequestError as e:
                return {
                    "site_id": id,
                    "is_up": False,
                    "status_code": None,
                    "response_time_ms": None,
                    "error": str(e),
                }
    raise HTTPException(status_code=404, detail="Site not found")

@app.delete("/sites/{id}")
async def delet_site(id: int):
    global sites
    new_sites = []
    for i in sites:
        if i["id"] != id:
            new_sites.append(i)
    if len(new_sites) == len(sites):
        raise HTTPException(status_code=404, detail="Site not found")
    sites = new_sites
    return {"status" : "deleted", "sites": sites}

@app.get("/sites")
async def get_sites():
    return sites