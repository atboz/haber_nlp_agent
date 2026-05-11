import os
from dotenv import load_dotenv
from google import genai

# .env dosyasındaki değişkenleri sisteme yükle
load_dotenv()

# Gemini Client'ı başlat
# api_key'i .env içinden otomatik olarak çekecek
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Kullanacağımız model
MODEL_NAME = "gemini-2.5-flash"

def ask_gemini(prompt: str) -> str:
    """Gemini modeline prompt gönderir ve sadece metin yanıtını döner."""
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    return response.text

# Eğer bu dosya doğrudan çalıştırılırsa test işlemini yap
if __name__ == "__main__":
    print("Gemini bağlantısı test ediliyor. Lütfen bekleyin...")
    try:
        test_cevabi = ask_gemini("Merhaba, duyuyor musun? Sadece 'Bağlantı başarılı!' yaz.")
        print("\nModelden Gelen Cevap:")
        print("---------------------")
        print(test_cevabi)
        print("---------------------")
    except Exception as e:
        print("\nBir hata oluştu! Lütfen API anahtarınızı kontrol edin.")
        print("Hata detayı:", e)