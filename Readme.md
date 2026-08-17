# 📄 Asisten Dokumen AI

> Aplikasi cerdas untuk membaca dokumen dan menjawab pertanyaan berdasarkan isinya.
> Dibangun dengan: **FastAPI • Python • LLM API • Docker**

## ✅ Fitur
- Unggah berkas **PDF / DOCX / TXT**
- AI membaca & memahami isi dokumen
- Menjawab pertanyaan **hanya berdasarkan dokumen** — tidak mengarang
- Dibungkus **Docker** → berjalan konsisten di mana saja
- Antarmuka web sederhana & cepat

## 🛠️ Teknologi
- **Backend**: FastAPI + Uvicorn
- **AI**: Gemini / Openrouter / OpenAI via LangChain
- **Pemrosesan dokumen**: PyPDF, python-docx
- **Kontainerisasi**: Docker
- **Frontend**: HTML + Jinja2

## 🚀 Cara Menjalankan
```bash
# Jalankan langsung
pip install -r requirements.txt
python main.py

# Atau pakai Docker
docker build -t asisten-dokumen-ai .
docker run -p 8000:8000 --env-file .env asisten-dokumen-ai