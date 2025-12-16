import time
from rate_limiter.bucket import TokenBucket


def test_token_bucket_basic():
    bucket = TokenBucket(capacity=2, refill_rate=1)

    assert bucket.allow_request() is True
    assert bucket.allow_request() is True
    assert bucket.allow_request() is False

    time.sleep(1.1)
    assert bucket.allow_request() is True
