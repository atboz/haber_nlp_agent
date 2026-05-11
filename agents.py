from gemini_client import ask_gemini

def analysis_agent(news_text: str) -> str:
    """Haber metnini yapısal olarak analiz eder."""
    prompt = f"""
Sen uzman bir haber analiz ajanısın.
Aşağıdaki haber metnini dikkatlice oku ve şu soruları yanıtlayarak analiz et:
1. Konu ve Kategori nedir? (Örn: Ekonomi, Teknoloji, Siyaset)
2. Ana olay/Gelişme nedir? (Tek cümleyle)
3. Kimler veya hangi kurumlar geçiyor?
4. Yer ve zaman bilgisi var mı?

Haber Metni:
{news_text}
"""
    return ask_gemini(prompt)


def title_agent(news_text: str, analysis: str) -> str:
    """Analizi ve metni kullanarak SEO uyumlu başlıklar üretir."""
    prompt = f"""
Sen profesyonel ve yaratıcı bir haber editörüsün.
Görevin, verilen haber metnine ve analiz raporuna bakarak dikkat çekici ama abartısız 3 farklı haber başlığı üretmek.

Kurallar:
- Tıklama tuzağı (clickbait) olmamalı.
- Okuyucuyu bilgilendiren, net başlıklar olmalı.
- Her başlık maksimum 10-12 kelime olmalı.
- Sadece başlıkları liste halinde ver.

Haber Analizi:
{analysis}

Haber Metni:
{news_text}
"""
    return ask_gemini(prompt)


def summary_agent(news_text: str) -> str:
    """Haberin kısa ve öz bir özetini çıkarır."""
    prompt = f"""
Sen bir haber özetleme uzmanısın.
Aşağıdaki haber metnini okuyucuyu sıkmadan, en önemli detayları koruyarak özetle.

Kurallar:
- Özet 3 veya 4 cümleden oluşmalı.
- Kendi yorumunu kesinlikle katmamalısın.
- Sadece metindeki gerçeklere dayan.

Haber Metni:
{news_text}
"""
    return ask_gemini(prompt)


def review_agent(news_text: str, titles: str, summary: str) -> str:
    """Üretilen içeriklerin haberin aslıyla uyumunu kontrol eder."""
    prompt = f"""
Sen son aşamada görev yapan, acımasız bir Kalite Kontrol (Review) ajanısın.
Aşağıdaki orijinal haber metnini, diğer ajanların ürettiği başlıkları ve özeti incele.

Şunları değerlendir:
1. Başlıklar haberin içeriğiyle %100 uyumlu mu? Yanıltıcı bir ifade var mı?
2. Özet, haberdeki kritik bilgileri atlamış mı veya yanlış aktarmış mı?

Son olarak, bu değerlendirmeni 2-3 cümleyle yaz ve üretilen 3 başlıktan en iyisini seçip "Önerilen En İyi Başlık:" şeklinde belirt.

Orijinal Haber Metni:
{news_text}

Üretilen Başlıklar:
{titles}

Üretilen Özet:
{summary}
"""
    return ask_gemini(prompt)