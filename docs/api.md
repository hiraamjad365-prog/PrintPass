# PrintPass Backend API Contract

## Auth
- `POST /api/auth/register` - Register student/user account
- `POST /api/auth/login` - Authenticate user and return session/token + role

## Print Jobs & Pricing
- `POST /api/jobs/price` - Calculate print price from page count, copies, color mode, and paper size
- `POST /api/jobs/upload` - Upload document, count pages, store file, and create print job
- `GET /api/jobs` - List user's print jobs and statuses

## Payment & Queue Token
- `POST /api/payments/confirm` - Record/verify payment (mock/sandbox), mark Paid/Queued, generate token, create receipt

## Kiosk / Machine
- `POST /api/kiosk/verify-token` - Validate token (reject invalid, expired, or already used)
- `POST /api/kiosk/complete-job` - Mark Printing/Done and delete uploaded file from disk

## Admin & Logs
- `GET /api/admin/prices` / `PUT /api/admin/prices` - View/update pricing rules
- `GET /api/admin/reports` - Sales and job summary
- `GET /api/admin/logs` - Activity log entries
