# Pakai gambar resmi UV + Python 3.11 = SEMUA SUDAH SIAP!
FROM ghcr.io/astral-sh/uv:python3.11-bookworm

WORKDIR /app

# Salin berkas yang sudah dikunci
COPY requirements.txt .
COPY requirements-lock.txt .

# Pasang HANYA dari berkas terkunci
RUN uv pip install --no-cache-dir --system -r requirements-lock.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]