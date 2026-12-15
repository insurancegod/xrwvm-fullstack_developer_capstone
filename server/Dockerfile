# syntax=docker/dockerfile:1
# Full-stack capstone image: React build served by Django (gunicorn).

FROM node:18-bookworm-slim AS fe
WORKDIR /fe
COPY frontend/package.json frontend/package-lock.json ./
RUN npm install --no-audit --no-fund
COPY frontend/ ./
ENV CI=false NO_UPDATE_NOTIFIER=1
RUN npm run build

FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PORT=8000
WORKDIR /srv
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt gunicorn
COPY manage.py ./
COPY djangoproj/ ./djangoproj/
COPY djangoapp/ ./djangoapp/
COPY database/data/ ./database/data/
COPY --from=fe /fe/build/index.html ./djangoapp/templates/index.html
COPY --from=fe /fe/build/static ./frontend/build/static/
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh
EXPOSE 8000
ENTRYPOINT ["/entrypoint.sh"]
