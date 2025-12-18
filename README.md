# Rate Limiter (Token Bucket)

## Overview

This project implements an in-memory rate limiting system using the **token bucket algorithm**.
The system controls request throughput per client while allowing short bursts of traffic and smooth recovery over time.

The rate limiter is exposed via a FastAPI endpoint and containerized using Docker to resemble how request throttling is implemented in real backend services and API gateways.

## Problem Statement

Unrestricted request rates can lead to abuse, resource exhaustion, and service instability.
Rate limiting is a standard backend mechanism used to enforce fair usage and protect systems from overload.

This project focuses on implementing the core rate limiting logic with clear data structures, deterministic behavior, and constant-time request validation.

## Design

### Token Bucket Algorithm

Each client is associated with a token bucket characterized by:

- **Capacity**: maximum number of tokens in the bucket
- **Refill rate**: number of tokens added per second

Each request consumes one token.
If no tokens are available, the request is rejected.

This design:

- Allows burst traffic up to the bucket capacity
- Enforces an average request rate over time
- Avoids harsh blocking seen in fixed-window limiters

### Data Structures

- **Hash map**: maps client identifiers to token buckets
- **Token bucket**: stores token count and last refill timestamp

### Complexity Analysis

| Operation          | Time Complexity | Space Complexity |
| ------------------ | --------------- | ---------------- |
| Request validation | O(1)            | O(1) per request |
| Storage            | —               | O(N) clients     |

## API

### Endpoint

```
GET /request?user_id=<id>
```

### Responses

| Status | Description          |
| ------ | -------------------- |
| 200    | Request allowed      |
| 429    | Rate limit exceeded  |

## Project Structure

```
rate-limiter/
├── src/
│   └── rate_limiter/
│       ├── api.py
│       ├── bucket.py
│       ├── limiter.py
│       ├── config.py
│       └── time_utils.py
├── tests/
├── examples/
├── Dockerfile
├── docker-compose.yaml
└── README.md
```

## Running the Service

Start the service using Docker Compose:

```bash/zsh
docker compose up --build
```

Swagger API documentation will be available at:

```
http://localhost:8000/docs
```

The `/request` endpoint can be tested directly from the Swagger UI.

## Example Behavior

With the default configuration:

1. A client may issue several requests immediately (burst)
2. Subsequent requests are temporarily rejected
3. Requests are allowed again as tokens refill over time

This behavior reflects rate limiting strategies used in production API systems.

## Testing

Unit tests validate:

- Correct token refill behavior
- Independent rate limits across different clients

Run tests using:

```bash/zsh
pytest
```

## Limitations

- In-memory, single-instance implementation
- No persistence across restarts
- Not suitable for distributed or multi-node deployments

## Possible Extensions

- [ ] Distributed rate limiting using Redis
- [ ] Sliding window or leaky bucket algorithms
- [ ] Per-endpoint or per-IP rate limits
- [ ] Middleware integration in an API gateway

## Summary

This project demonstrates the implementation of a fundamental backend system component using core data structures and time-based logic. The emphasis is on correctness, simplicity, and explainability, making it suitable for understanding and evaluating rate limiting behavior in real-world systems.
