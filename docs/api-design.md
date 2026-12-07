# API Design

All routes live under `/api/v1/`.

## Endpoints

| Area | Endpoint | Purpose |
|---|---|---|
| Auth | `POST /auth/register/` | Create account |
| Auth | `POST /auth/login/` | Returns access and refresh tokens |
| Auth | `POST /auth/refresh/` | New access token |
| Auth | `POST /auth/logout/` | Blacklist the refresh token |
| Auth | `POST /auth/password/change/` | Change password |
| Auth | `POST /auth/password/reset/` and `/auth/password/reset/confirm/` | Reset by email |
| Profile | `GET /me/`, `PATCH /me/` | View and update profile |
| Categories | `GET /categories/`, `POST /categories/` | List and create |
| Categories | `GET /categories/{id}/`, `PATCH /categories/{id}/`, `DELETE /categories/{id}/` | Retrieve, update, delete |
| Expenses | `GET /expenses/`, `POST /expenses/` | List and create |
| Expenses | `GET /expenses/{id}/`, `PATCH /expenses/{id}/`, `DELETE /expenses/{id}/` | Retrieve, update, delete |
| Expenses | `GET /expenses/?date_from=&date_to=&category=&search=&page=` | Filtering and pagination |
| Budgets | `GET /budgets/`, `POST /budgets/` | List and create |
| Budgets | `GET /budgets/{id}/`, `PATCH /budgets/{id}/`, `DELETE /budgets/{id}/` | Retrieve, update, delete |
| Summary | `GET /summary/?month=2026-12` | Totals, by-category breakdown, budget progress |
| Sync | `GET /sync/?since=<timestamp>` | Everything changed since last sync |
| Devices | `POST /devices/` | Register an FCM token |

## Error format

Every error uses one consistent shape so the Android app can parse it in a single place:

```json
{
  "error": {
    "code": "validation_error",
    "message": "Please correct the errors below.",
    "fields": { "amount": ["Ensure this value is greater than 0."] }
  }
}
```