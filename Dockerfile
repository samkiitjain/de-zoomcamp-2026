FROM python:3.13.11-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/
WORKDIR /code

ENV PATH="/code/.venv/bin:$PATH"
COPY pyproject.toml uv.lock .python-version green_tripdata_2025-11.parquet ./

RUN uv sync --locked

COPY pipeline/ingest_data_hw.py ingest_data_hw.py

ENTRYPOINT [ "python", "ingest_data_hw.py" ]
