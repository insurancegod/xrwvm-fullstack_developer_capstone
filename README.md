# xrwvm-fullstack_developer_capstone

**Repository name:** `xrwvm-fullstack_developer_capstone` (fork of
[ibm-developer-skills-network/xrwvm-fullstack_developer_capstone](https://github.com/ibm-developer-skills-network/xrwvm-fullstack_developer_capstone))

**Project name:** Cars Dealership — Full Stack Application Development Capstone

Capstone project for the IBM Full Stack Software Developer Professional
Certificate: a responsive web application for *Cars Dealership*, a national car
retailer in the U.S. Users browse dealership branches, read customer reviews
and post their own reviews (enriched with sentiment analysis).

## Architecture (microservices)

| Service | Tech | Port | Purpose |
|---------|------|------|---------|
| Web front-end | React 18 (CRA) served by Django | via Django | Dealership list, dealer details, post review, login/register |
| Main application server | Django 6 + SQLite | 8000 | User management, proxies to back-end APIs, car makes/models DB, admin |
| Back-end API | Node.js/Express + Mongoose → MongoDB | 3030 | Dealerships & reviews persistence (`server/database`, docker-compose) |
| Sentiment microservice | Flask + NLTK VADER | 5050 | `GET /analyze/<text>` → positive/negative/neutral |

Static pages (Home / About Us / Contact Us) are Django templates in
`server/djangoapp/templates/`; their sources live in `server/frontend/static/`.

## Running locally

```bash
# 1. MongoDB + Express API
cd server/database && docker build -t nodeapp . && docker compose up -d

# 2. Sentiment analyzer (needs the bundled VADER lexicon on NLTK_DATA)
cd server/djangoapp/microservices
NLTK_DATA=<dir-containing-sentiment/vader_lexicon.zip> \
  ../../.venv/bin/python -m flask --app app run -p 5050

# 3. Django app (React build served from frontend/build/static)
cd server
python -m venv .venv && ./.venv/bin/pip install -r requirements.txt
(cd frontend && npm install && npm run build \
  && cp build/index.html ../djangoapp/templates/index.html)
./.venv/bin/python manage.py migrate
./.venv/bin/python manage.py shell -c "from djangoapp.populate import initiate; initiate()"
./.venv/bin/python manage.py runserver
```

Then open http://localhost:8000 — log in or register, browse dealerships,
filter by state, and post reviews.

## CI/CD

GitHub Actions workflow `.github/workflows/capstone-ci.yml` runs Django system
checks, syntax-checks the Express API and builds the React front-end on every
push to `main`.
