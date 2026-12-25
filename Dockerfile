FROM python:3.12-slim
WORKDIR /srv
COPY pyproject.toml .
RUN pip install --no-cache-dir .
COPY backend/app app
COPY data/gold data/gold
COPY data/labels/automatic data/labels/automatic
COPY data/caveats.json data/caveats.json
COPY data/listed.json data/listed.json
ENV GOLD_DIR=/srv/data/gold
USER nobody
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
