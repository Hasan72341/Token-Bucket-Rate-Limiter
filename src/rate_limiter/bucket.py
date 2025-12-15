from rate_limiter.time_utils import now

class TokenBucket:

    def __init__(self, capacity: int, refill_rate: float):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.tokens = capacity           # start full
        self.last_refill_time = now()

    def allow_request(self) -> bool:
        
        current_time = now()
        elapsed = current_time - self.last_refill_time

        # Refill tokens based on elapsed time
        refill_amount = elapsed * self.refill_rate
        self.tokens = min(self.capacity, self.tokens + refill_amount)

        # Update last refill time
        self.last_refill_time = current_time

        if self.tokens >= 1:
            self.tokens -= 1
            return True

        return False
