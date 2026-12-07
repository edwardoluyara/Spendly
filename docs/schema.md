# Schema and Design Decisions

## Key design decisions

### Money
- Never stored as floats.
- Backend uses `DecimalField(max_digits=12, decimal_places=2)`.
- The API sends amounts as strings (e.g. `"2500.00"`).
- Default currency is NGN, stored as a single field on the user for now.

### Custom user model
- Created at the start of the project, since switching later is very painful.
- Users log in with email instead of username.

### Offline-first sync
- The app generates the record ID (UUID), so it can create records offline.
- Every record has `created_at` and `updated_at`.
- Deletes are soft deletes (`deleted_at`), so the app can learn what was deleted.
- The app asks the server "what changed since time X?" to sync.
- Conflict rule for v1: last write wins (newest `updated_at`).

## Database schema

### User (custom)
| Field | Notes |
|---|---|
| `id` | Primary key |
| `email` | Unique |
| `password` | Hashed |
| `full_name` | |
| `currency` | Default `NGN` |
| `date_joined` | |

### Category
| Field | Notes |
|---|---|
| `id` | UUID |
| `user` | FK to User |
| `name` | Unique per user among non-deleted |
| `color` | |
| `icon` | |
| `created_at` | |
| `updated_at` | |
| `deleted_at` | Nullable (soft delete) |

### Expense
| Field | Notes |
|---|---|
| `id` | UUID |
| `user` | FK to User |
| `category` | FK to Category |
| `amount` | Decimal |
| `note` | |
| `spent_on` | Date |
| `created_at` | |
| `updated_at` | |
| `deleted_at` | Nullable (soft delete) |

### Budget
| Field | Notes |
|---|---|
| `id` | UUID |
| `user` | FK to User |
| `category` | FK to Category, nullable (null means overall budget) |
| `amount` | Decimal |
| `month` | First day of the month |
| `created_at` | |
| `updated_at` | |
| `deleted_at` | Nullable (soft delete) |

Unique per user on (`category`, `month`).

### Device (for push notifications, added later)
| Field | Notes |
|---|---|
| `id` | Primary key |
| `user` | FK to User |
| `fcm_token` | |
| `created_at` | |