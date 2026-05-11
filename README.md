# 📰 Haber Başlığı ve Özetleme Ajanı (News NLP Agent)

Bu proje, **Google Gemini 2.5 Flash** modelini temel alan çoklu ajan (multi-agent) mimarisine sahip bir Doğal Dil İşleme (NLP) uygulamasıdır. Kullanıcı tarafından girilen haber metinlerini otonom ajanlar yardımıyla analiz eder, SEO uyumlu başlıklar üretir, metni özetler ve kendi ürettiği sonuçları bir kalite kontrol süzgecinden geçirir.

## ✨ Özellikler ve Ajan Mimarisi

Sistem, belirli görevlere odaklanmış 4 farklı ajandan oluşur:

1.  **🕵️‍♂️ Analiz Ajanı:** Haber metnini okur; konuyu, ana olayı, geçen kişileri/kurumları ve zaman/mekan bilgilerini yapısal olarak çıkarır.
2.  **💡 Editör Ajan:** Analiz raporunu ve orijinal metni kullanarak, tıklama tuzağı (clickbait) olmayan, SEO uyumlu ve dikkat çekici 3 farklı alternatif başlık üretir.
3.  **📝 Özetleme Ajanı:** Uzun haber metinlerini en kritik detayları koruyarak 3-4 cümlelik net ve tarafsız bir özete dönüştürür.
4.  **⚖️ Kalite Kontrol (Review) Ajanı:** Halüsinasyon (yanlış bilgi üretme) riskini önlemek için üretilen başlıkları ve özeti orijinal metinle kıyaslar. Uyum skorunu değerlendirir ve en iyi başlığı seçer.

## 🛠️ Kullanılan Teknolojiler

*   **Dil:** Python 3.13.12
*   **Arayüz:** Streamlit
*   **Büyük Dil Modeli (LLM):** Google Gemini 2.5 Flash (`google-genai` kütüphanesi)
*   **Çevre Değişkenleri:** `python-dotenv`

## 🚀 Kurulum

Projeyi kendi bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyin:

**1. Proje klasörüne gidin:**
```bash
cd haber_nlp_agent

## 📂 Proje Yapısı ve Dosya İşlevleri

```text
haber_nlp_agent/
│
├── app.py                # Streamlit ile yazılmış, kullanıcı etkileşimini sağlayan ana web arayüzü.
├── agents.py             # Ajanların sistem talimatlarını (prompt engineering) barındıran çekirdek dosya.
├── gemini_client.py      # Google GenAI SDK üzerinden API bağlantısını ve model yapılandırmasını yönetir.
├── requirements.txt      # Projenin çalışması için gereken Python kütüphanelerinin listesi.
└── .env                  # API anahtarı gibi hassas verilerin saklandığı yerel ortam dosyası (Git'e atılmaz).