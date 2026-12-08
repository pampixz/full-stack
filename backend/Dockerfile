FROM python:3.11.18-slim AS runtime

WORKDIR /srv

COPY backend/requirements.txt /srv/backend/requirements.txt

RUN pip install --no-cache-dir -r /srv/backend/requirements.txt

COPY backend /srv/backend

ENV PYTHONPATH=/srv

CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8080"]

FROM runtime AS tests
RUN pip install --no-cache-dir pytest pytest-cov pytest-asyncio
COPY tests /srv/tests
COPY pytest.ini /srv/pytest.ini

FROM runtime AS app
