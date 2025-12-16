
from rate_limiter.bucket import TokenBucket
from rate_limiter.config import CAPACITY, REFILL_RATE


class RateLimiter:

    def __init__(self):
        self.buckets = {}   # key -> TokenBucket

    def allow(self, key: str) -> bool:


        if key not in self.buckets:
            self.buckets[key] = TokenBucket(
                capacity=CAPACITY,
                refill_rate=REFILL_RATE
            )

        return self.buckets[key].allow_request()
