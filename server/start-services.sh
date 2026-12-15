#!/bin/sh
# Boot every capstone service inside one container (Code Engine friendly).
set -e
cd /srv

python3 manage.py migrate --noinput
python3 manage.py shell -c "from djangoapp.populate import initiate; initiate()"
python3 manage.py collectstatic --noinput

mongod --fork --logpath /tmp/mongod.log || mongod &
sleep 4

(cd database && exec node app.js) &
(cd djangoapp/microservices && exec python3 -m flask --app app run \
    --host 0.0.0.0 -p 5050) &

exec gunicorn djangoproj.wsgi:application \
    --bind 0.0.0.0:${PORT:-8000} --workers 2 --threads 4
