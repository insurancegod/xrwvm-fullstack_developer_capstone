FROM python:3.9.18-slim-bookworm


WORKDIR /python-docker

COPY requirements.txt requirements.txt
RUN pip3 install -r requirements.txt
COPY . .
RUN ls
# VADER lexicon ships in sentiment/vader_lexicon.zip; point NLTK at it.
ENV NLTK_DATA=/python-docker \
    FLASK_RUN_PORT=5000
CMD [ "python3", "-m" , "flask", "run", "--host=0.0.0.0"]
