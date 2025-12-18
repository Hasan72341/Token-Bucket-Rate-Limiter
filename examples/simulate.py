import time
from rate_limiter.limiter import RateLimiter

rate_limiter = RateLimiter()
user_id = "user_1"

print("Sending 10 requests quickly:\n")


for i in range(10):
    allowed = rate_limiter.allow(user_id)
    print(f"Request {i + 1}: {'ALLOWED' if allowed else 'BLOCKED'}")
    time.sleep(0.2)
