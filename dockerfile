# Django 6.0 requires Python 3.12+
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Permissions Fix: Match host UID/GID
ARG USER_ID=1000
ARG GROUP_ID=1000

RUN groupadd -g ${GROUP_ID} djangouser && \
    useradd -u ${USER_ID} -g djangouser -m djangouser

RUN chown -R djangouser:djangouser /app
USER djangouser

COPY --chown=djangouser:djangouser . /app/