# HIX AI App: Technical API Specification v3

## Base URL

    https://api.hix-orchestrator.com/api/v3

## Authentication

All requests require a Bearer token in the Authorization header:

    Authorization: Bearer <your-token>

## Content Type

All request and response bodies are application/json.

## Routes (R01 - R28)

| ID | Method | Endpoint | Description |
|---|---|---|---|
| R01 | GET/POST | /service_1 | Core Service Node 1 Access |
| R02 | GET/POST | /service_2 | Core Service Node 2 Access |
| R03 | POST | /service_3 | Asset Indexing Ingestion |
| R04 | GET / WS | /service_4 | Telemetry Data Stream |
| R05 | POST | /service_5 | Multi-Language Engine Hook |
| R06 | POST | /service_6 | IR Module Control (tx/rx) |
| R07 | * | /service_7 | Asset Management CRUD |
| R08 | POST | /service_8 | User Authentication / JWT |
| R09 | POST | /service_9 | Protocol Translation |
| R10 | GET | /service_10 | Log Aggregation |
| R11 | GET | /service_11 | Monitoring Dashboard Feed |
| R12 | POST | /service_12 | Alert Management |
| R13 | POST | /service_13 | Resource Allocation |
| R14 | POST | /service_14 | Storage Gateway |
| R15 | GET | /service_15 | Asset Retrieval by ID |
| R16 | GET | /service_16 | Protocol Registry |
| R17 | GET | /service_17 | Device Discovery |
| R18 | POST | /service_18 | Firmware Update OTA |
| R19 | GET | /service_19 | Telemetry Export (CSV/JSON) |
| R20 | * | /service_20 | Node Management |
| R21 | POST | /service_21 | Language Engine |
| R22 | GET | /service_22 | Coherence Monitor |
| R23 | POST | /service_23 | Asset Sync (cross-region) |
| R24 | GET | /service_24 | IR Command Library |
| R25 | POST | /service_25 | Signal Analysis (FFT / pattern) |
| R26 | * | /service_26 | Device Registry |
| R27 | GET | /service_27 | Event Logging |
| R28 | GET | /service_28 | System Health / Liveness |

## Common Response Envelope

    {
      "status": "ok",
      "request_id": "hix_abc123",
      "coherence": 0.87,
      "bloom": "Calm",
      "data": {}
    }

## Error Format

    {
      "status": "error",
      "code": "AUTH_FAILED",
      "message": "Invalid or missing token",
      "http_status": 401
    }

## Rate Limits

- Standard tier: 1,000 req/min per key
- Enterprise tier: 10,000 req/min per key
- Burst tolerance: 2x sustained limit for 60 s

## Pagination

Collection endpoints accept ?page=1&per_page=50 (max per_page=200).
