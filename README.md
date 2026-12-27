# Library Books

[![CI](https://github.com/OleksandrMekhed/library-books-ci-cd-pipelienes/actions/workflows/ci.yml/badge.svg)](https://github.com/OleksandrMekhed/library-books-ci-cd-pipelienes/actions/workflows/ci.yml)

A console library management app written in Python with a MySQL database.

This is a learning project focused on **CI/CD**: the app is intentionally small, while the
infrastructure around it is close to a real-world setup: Docker, Docker Compose, automated
tests against a real database, linting, protected branches, and automatic Docker image
releases to GitHub Container Registry.

## Features

- Show all books
- Show one book by ID
- Search books by title or author (case-insensitive)
- Borrow and return books
- Add a book (with validation)
- Remove a book (with confirmation)

Business rules:

- Title and author cannot be empty; surrounding spaces are trimmed
- Year must be between 0 and 2100
- A book is unique by title + author
- A borrowed book cannot be removed

## Tech stack

- **Python 3.14**
- **MySQL 8.4**
- **Docker** and **Docker Compose**
- **pytest**: integration tests against a real MySQL database
- **ruff**: linting and formatting
- **GitHub Actions**: CI and CD
- **GitHub Container Registry** (ghcr.io): published Docker images

## Quick start

Requirements: Docker with the Compose plugin.

```bash
git clone https://github.com/OleksandrMekhed/library-books-ci-cd-pipelienes.git
cd library-books-ci-cd-pipelienes

cp .env.example .env          # then fill in your own passwords

docker compose up -d --wait   # start MySQL and wait until it is healthy
docker compose run --rm --build app
```

The database schema is created automatically from `sql/init/01_schema.sql` on the first start.

> `docker compose up` does not attach your keyboard to the app, so the interactive menu is
> started with `docker compose run`.

To stop everything:

```bash
docker compose down        # keeps the data
docker compose down -v     # also deletes the database volume
```

## Run from the published image

Every release is published to GitHub Container Registry:

```bash
docker pull ghcr.io/oleksandrmekhed/library-books-ci-cd-pipelienes:latest
```

The image needs a MySQL database. To use the database from this project's Compose setup:

```bash
docker compose up -d --wait mysql
docker run --rm -it \
  --network book-db_default \
  --env-file .env \
  -e DB_HOST=mysql \
  -e DB_PORT=3306 \
  ghcr.io/oleksandrmekhed/library-books-ci-cd-pipelienes:latest
```

## Configuration

All settings come from environment variables (see `.env.example`):

| Variable              | Description                                  |
|-----------------------|----------------------------------------------|
| `MYSQL_ROOT_PASSWORD` | MySQL root password                          |
| `MYSQL_DATABASE`      | Database name                                |
| `MYSQL_USER`          | Application database user                    |
| `MYSQL_PASSWORD`      | Application database user password           |
| `DB_HOST`             | Database host for running the app locally    |
| `DB_PORT`             | Database port on your machine (default 3307) |

`.env` is listed in `.gitignore` and is never committed.

## Local development

```bash
python3.14 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt

docker compose up -d --wait mysql
python -m app.main
```

Lint and format before committing:

```bash
ruff check --fix .
ruff format .
```

## Running tests

Tests are integration tests: they run against a separate, disposable MySQL database
(the `mysql-test` service, port 3308, data stored in memory). Your real data is never touched.

```bash
docker compose up -d --wait mysql-test
pytest -v
```

Before the tests run, `tests/conftest.py` creates the table from the same `01_schema.sql`
and clears it before every test.

To stop the test database:

```bash
docker compose --profile test down
```

## CI/CD

### CI: `.github/workflows/ci.yml`

Runs on every pull request to `master` and on every push to `master`:

1. **lint**: `ruff check` and `ruff format --check`
2. **test**: starts MySQL as a GitHub Actions service and runs `pytest` (runs only if lint passed)

The `master` branch is protected: changes go only through pull requests, and both
checks must pass before merging.

### CD: `.github/workflows/release.yml`

Runs when a version tag (`v*.*.*`) is pushed:

1. Builds the Docker image from the `Dockerfile`
2. Pushes it to `ghcr.io` with three tags, for example `1.0.0`, `1.0` and `latest`

To make a new release from `master`:

```bash
git switch master
git pull
git tag -a v1.1.0 -m "Release v1.1.0"
git push origin v1.1.0
```

Versions follow [Semantic Versioning](https://semver.org/): `MAJOR.MINOR.PATCH`.

## Project structure

```
.
├── .github/workflows/
│   ├── ci.yml              # CI: lint + tests
│   └── release.yml         # CD: build and publish the Docker image
├── app/
│   ├── main.py             # entry point: checks the DB, then starts the menu
│   ├── menu.py             # menu loop and option selection
│   ├── actions.py          # menu actions: input, output, error messages
│   ├── library.py          # Book dataclass and Library class (business logic)
│   ├── db.py               # MySQL connection and query helpers
│   └── config.py           # settings from environment variables
├── sql/init/
│   └── 01_schema.sql       # books table schema
├── tests/
│   ├── conftest.py         # test DB setup and shared fixtures
│   └── test_*.py           # tests, one file per Library method
├── Dockerfile
├── docker-compose.yml      # mysql, mysql-test and app services
├── pyproject.toml          # pytest settings
├── requirements.txt        # app dependencies
├── requirements-dev.txt    # dev dependencies (ruff, pytest)
└── .env.example            # environment variables template
```