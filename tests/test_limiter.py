from rate_limiter.limiter import RateLimiter


def test_rate_limiter_multiple_users():
    rl = RateLimiter()

    assert rl.allow("user1") is True
    assert rl.allow("user2") is True
