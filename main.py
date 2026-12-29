"""
#uptime site monitor

#Data base structur:
{
sites{
    id             (PK)
    url            (str, unique)
    name           (str - example "Google")
    check_interval (int)
    created_at     (datetime)
} 
checks {
    id               (PK)
    site_id          (FK -> sites.id)
    status_code      (int, nullable)
    response_time_ms (float)
    is_up            (bool)
    checked_at       (datetime)
}
}

#EndPoints:
1) POST /sites
2) GET /sites
3) GET /sites/{site_id}/history         pagination
4) DELETE /sites/{site_id}
5) POST /sites/{site_id}/check          asyncio
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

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