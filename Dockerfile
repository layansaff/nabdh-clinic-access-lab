FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=10000

WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY .streamlit/config.toml .streamlit/config.toml
COPY app.py nabdh_core.py ./

RUN addgroup --system app && adduser --system --ingroup app --home /home/app app \
    && chown -R app:app /app /home/app
ENV HOME=/home/app
USER app

EXPOSE 10000
CMD ["sh", "-c", "streamlit run app.py --server.address 0.0.0.0 --server.port ${PORT:-10000} --server.headless true --browser.gatherUsageStats false"]
