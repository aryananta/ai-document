from fastapi import FastAPI, File, UploadFile, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from tools.baca_dokumen import baca_dokumen
from tools.tanya_ai import tanya_ai

# Inisialisasi aplikasi
app = FastAPI(title="Asisten Dokumen AI")
templates = Jinja2Templates(directory="templates")

# ===== HALAMAN WEB =====
@app.get("/", response_class=HTMLResponse)
async def halaman_utama(request: Request):
    return templates.TemplateResponse(request, "index.html", {
        "hasil": None,
        "error": None
    })


@app.post("/tanya", response_class=HTMLResponse)
async def proses_tanya(
    request: Request,
    berkas: UploadFile = File(...),
    pertanyaan: str = Form(...)
):
    hasil = None
    error = None
    
    # Langkah 1: Baca berkas
    isi_dokumen, err = baca_dokumen(berkas)
    if err:
        error = err
        return templates.TemplateResponse(request, "index.html", {
            "hasil": hasil, "error": error
        })
    
    # Langkah 2: Kirim ke AI
    jawaban, err = tanya_ai(isi_dokumen, pertanyaan)
    if err:
        error = err
    else:
        hasil = jawaban
    
    return templates.TemplateResponse(request, "index.html", {
        "hasil": hasil,
        "error": error
    })


# ===== JALANKAN SERVER =====
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)