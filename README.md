# HIX AI App Integration

Asset management and AI integration layer for the Sovereign Ecosystem Omega.

## Features

- 78 assets across 6 categories
- 28 REST API routes (v3)
- HIX Q-Orchestrator V3.0.0 with telemetry
- IR Module v1.1.0 (NEC / Sony / Samsung / RC5 / RC6)
- Prisma + PostgreSQL
- Bloom deploy + verify scripts
- Docker stack

## Quick Start

    pip install -r requirements.txt
    python scripts/verify.py
    python scripts/test_routes.py
    python -m src.ir_module.hix_ir_module

## Layout

src/core    orchestrator, asset manager, telemetry
src/api     route registry, middleware
src/ir_module  IR v1.1.0, protocols, PWM tables
config      system, routes, 78-asset CSV
scripts     deploy, verify, test_routes
docs        pitch, API spec, IR manual, analysis, schedule
prisma      schema

Part of the Sovereign Ecosystem Omega.