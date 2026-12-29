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

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
sites = []
global next_id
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
    return {"status": "added", "site" : site, "id" : new_site}

@app.get("/print")
async def get_sites():
    return sites