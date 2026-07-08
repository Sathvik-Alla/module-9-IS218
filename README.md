# Module 9 — Working with Raw SQL in pgAdmin

FastAPI + PostgreSQL + pgAdmin, wired together with Docker Compose. This
project satisfies the Module 9 assignment: a running containerized stack,
plus raw SQL create/insert/query/update/delete operations executed through
pgAdmin's Query Tool.

## Stack

| Service | Purpose | Port |
|---|---|---|
| `web` | FastAPI app (reads from Postgres) | http://localhost:8000 |
| `db` | PostgreSQL 16 | localhost:5432 |
| `pgadmin` | pgAdmin 4 web UI | http://localhost:5050 |

## 1. Run it

```bash
docker-compose up --build
```

Wait for all three containers to report healthy/running. Check with:

```bash
docker-compose ps
```

Screenshot this terminal output — it's your "successful run of Docker
Compose services" evidence for the assignment.

## 2. Open pgAdmin

1. Go to http://localhost:5050
2. Log in with:
   - Email: `admin@example.com`
   - Password: `admin`
3. A server called **FastAPI DB (Docker)** is pre-registered in the left
   sidebar (via `pgadmin/servers.json`). Click it to connect.
4. When prompted for the Postgres password, enter `postgres`. Check "Save
   password" so you aren't asked again.
5. Expand **Servers → FastAPI DB (Docker) → Databases → fastapi_db**.

## 3. Run the SQL

Open the Query Tool on `fastapi_db` (right-click the database → Query
Tool), then open `sql/module9_queries.sql` from this repo (or copy/paste
each block). Run the blocks **one at a time**, in order:

1. **(A) Create Tables** — `users`, `calculations` with a foreign key
2. **(B) Insert Records** — seed two users and three calculations
3. **(C) Query Data** — `SELECT *` on each table, plus the join query
4. **(D) Update a Record** — fixes calculation `id = 1`
5. **(E) Delete a Record** — removes calculation `id = 2`

After each block, screenshot the pgAdmin **Data Output** / **Messages**
tab showing the query and its "Query returned successfully" (or result
rows) message.

## 4. Confirm the FastAPI app can read the data too

With the containers running:

```bash
curl http://localhost:8000/health
curl http://localhost:8000/users
curl http://localhost:8000/calculations
```

Or visit http://localhost:8000/docs for interactive Swagger UI. This
demonstrates the Python ↔ SQL integration (CLO11) beyond pgAdmin alone.

## 5. Tear down

```bash
docker-compose down          # stop containers, keep data
docker-compose down -v       # stop containers AND wipe the db volume
```

## Project structure

```
fastapi-calculator-db/
├── docker-compose.yml       # fastapi + postgres + pgadmin services
├── Dockerfile                # builds the FastAPI image
├── requirements.txt
├── app/
│   ├── main.py               # FastAPI routes (raw SQL via SQLAlchemy text())
│   └── database.py           # engine/session + /health check
├── sql/
│   └── module9_queries.sql   # all A–E SQL blocks from the assignment
├── pgadmin/
│   └── servers.json          # pre-registers the db connection in pgAdmin
└── docs/
    └── Module9_Reflection.docx   # screenshot log + reflection template
```

## Notes

- The `web` service isn't strictly required by the assignment (which
  centers on pgAdmin), but it's included to show the same database being
  read from a real FastAPI app — useful evidence for CLO11.
- Table creation order matters: `users` before `calculations`, since
  `calculations.user_id` has a foreign key back to `users.id`.
- `ON DELETE CASCADE` means deleting a user would also delete their
  calculations — worth mentioning in your reflection when discussing
  the one-to-many relationship.
