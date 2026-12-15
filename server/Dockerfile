# syntax=docker/dockerfile:1
# Full-stack capstone image for IBM Code Engine: MongoDB + Express API +
# Flask/VADER sentiment service + Django (gunicorn) serving the React build.
# Everything talks over localhost, so one container = one public URL.

FROM node:18-bookworm-slim AS fe
WORKDIR /fe
COPY frontend/package.json frontend/package-lock.json ./
RUN npm install --no-audit --no-fund
COPY frontend/ ./
ENV CI=false NO_UPDATE_NOTIFIER=1
RUN npm run build

FROM mongo:7
# Node 18 + Python tooling on the Ubuntu jammy base of mongo:7.
RUN apt-get update \
    && apt-get install -y --no-install-recommends curl ca-certificates gnupg \
       python3 python3-pip \
    && curl -fsSL https://deb.nodesource.com/setup_18.x | bash - \
    && apt-get install -y --no-install-recommends nodejs \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /srv
COPY requirements.txt ./
RUN pip3 install --no-cache-dir --break-system-packages \
        -r requirements.txt \
        -r djangoapp/microservices/requirements.txt \
        gunicorn
COPY manage.py start-services.sh ./
COPY djangoproj/ ./djangoproj/
COPY djangoapp/ ./djangoapp/
COPY database/ ./database/
COPY --from=fe /fe/build/index.html ./djangoapp/templates/index.html
COPY --from=fe /fe/build/static ./frontend/build/static/
# VADER lexicon for the sentiment microservice.
RUN mkdir -p /srv/nltk/sentiment \
    && cp djangoapp/microservices/sentiment/vader_lexicon.zip /srv/nltk/sentiment/
ENV NLTK_DATA=/srv/nltk \
    MONGO_URL=mongodb://localhost:27017 \
    PORT=8000
RUN chmod +x /srv/start-services.sh
EXPOSE 8000
ENTRYPOINT ["/srv/start-services.sh"]
