FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

ENV HF_HOME=/app/.cache

RUN pip install --no-cache-dir -r requirements.txt

# 🔽 BAIXA STOPWORDS DO NLTK NO BUILD
RUN python - <<EOF
import nltk
nltk.download("stopwords")
EOF

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
