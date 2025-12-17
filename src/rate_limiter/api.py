# src/rate_limiter/api.py

from fastapi import FastAPI, HTTPException, status
from rate_limiter.limiter import RateLimiter

app = FastAPI()
limiter = RateLimiter()

@app.get("/request")
def handle_request(user_id: str):
    if limiter.allow(user_id):
        return {"status": "allowed"}
    raise HTTPException(status_code=status.HTTP_429_TOO_MANY_REQUESTS)
