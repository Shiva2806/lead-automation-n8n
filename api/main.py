from fastapi import FastAPI, BackgroundTasks
from scrapers.yelp_scraper import scrape_yellowpages

app = FastAPI(title="AI Lead Automation API")

@app.get("/scrape")
def scrape(limit: int = 5, background_tasks: BackgroundTasks = None):
    # run scraper in background
    background_tasks.add_task(scrape_yellowpages, limit)

    # return immediately
    return {
        "status": "scraping started",
        "limit": limit
    }
