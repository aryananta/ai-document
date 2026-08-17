import os
from dotenv import load_dotenv

# Muat variabel lingkungan
load_dotenv()

def tanya_ai(isi_dokumen: str, pertanyaan: str):
    """Kirim isi dokumen + pertanyaan ke AI"""
    # Batasi panjang teks biar gak error ke AI
    isi_pendek = isi_dokumen[:12000]  # Potong kalau terlalu panjang
    
    prompt = f"""
    Berikut adalah isi dokumen:
    ---
    {isi_pendek}
    ---
    
    Jawab pertanyaan berikut HANYA berdasarkan isi dokumen di atas.
    Jika jawabannya tidak ada di dokumen, katakan "Saya tidak menemukan jawaban di dokumen tersebut."
    
    Pertanyaan: {pertanyaan}
    Jawaban:
    """
    
    try:
        # Coba pakai Gemini dulu
        
        if os.getenv("GOOGLE_API_KEY"):
            from langchain_google_genai import ChatGoogleGenerativeAI
            model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0)
            respons = model.invoke(prompt)
            return respons.content.strip(), None
            
        # Fallback ke OpenAI
        elif os.getenv("OPENROUTER_KEY") :#and os.getenv("OPENAI_API_KEY"):
            from langchain_openai import ChatOpenAI
            
            if os.getenv("OPENROUTER_KEY"):
                # Gunakan OpenRouter jika kunci tersedia
                model = ChatOpenAI(model="dots-studio/dots-3-note-preview:free", 
                                   temperature=0,
                                   base_url="https://openrouter.ai/api/v1", 
                                   api_key=os.getenv("OPENROUTER_KEY"))
            # else:
            #     model = ChatOpenAI(model="gpt-4o-mini", 
            #                        temperature=0,
            #                        openai_api_key=os.getenv("OPENAI_API_KEY"))
            
            respons = model.invoke(prompt)
            return respons.content.strip(), None
            
        else:
            return None, "Kunci API belum diatur di file .env"
            
    except Exception as e:
        return None, f"Error saat menghubungi AI: {str(e)}"
