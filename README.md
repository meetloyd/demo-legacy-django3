# Legacy Django 3.2 Monolith -- Migration Demo

**Purpose:** Demo codebase for MeetLoyd code migration tours (architecture shift).

## Stack
- Python 3.8
- Django 3.2 LTS
- Django REST Framework (partial API)
- jQuery + Bootstrap 4
- PostgreSQL 12
- Server-rendered templates

## Apps
| App | LOC | Purpose |
|-----|-----|---------|
| accounts | ~150 | User model, template-based auth views, Django forms |
| dashboard | ~200 | Metrics aggregation, jQuery chart rendering |
| billing | ~150 | Stripe integration, webhook handling, Django signals |
| api | ~100 | Partial REST API (DRF serializers, not all routes) |

## Known Tech Debt
- Server-rendered templates mixed with partial API (inconsistent)
- jQuery for interactivity (no React/Vue)
- Django signals for billing events (hard to trace)
- Django forms for user input (not API-friendly)
- No TypeScript, no frontend build pipeline
- Template-based auth (no JWT/token auth)
- Test coverage ~25%

## Migration Target
Decoupled architecture: React frontend + FastAPI backend (or Next.js + tRPC).

## Size
~600 LOC across 4 apps.

---
*Intentionally frozen at Django 3.2 monolith patterns for migration demonstration.
The mix of templates + partial API is the classic "half-migrated" state many teams are stuck in.*
