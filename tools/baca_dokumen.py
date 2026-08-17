from fastapi import UploadFile
import io

def baca_dokumen(berkas: UploadFile):
    """Baca isi berkas: PDF, DOCX, atau TXT"""
    nama = berkas.filename.lower()
    isi = ""
    
    try:
        isi_berkas = berkas.file.read()
        
        if nama.endswith(".pdf"):
            from pypdf import PdfReader
            reader = PdfReader(io.BytesIO(isi_berkas))
            for halaman in reader.pages:
                isi += halaman.extract_text() + "\n"
                
        elif nama.endswith(".docx"):
            from docx import Document
            doc = Document(io.BytesIO(isi_berkas))
            for paragraf in doc.paragraphs:
                isi += paragraf.text + "\n"
                
        elif nama.endswith(".txt"):
            isi = isi_berkas.decode("utf-8")
            
        else:
            return None, "Format berkas tidak didukung. Gunakan PDF, DOCX, atau TXT."
            
        return isi.strip(), None
        
    except Exception as e:
        return None, f"Gagal membaca berkas: {str(e)}"