# 📰 NewsAI: Çoklu Ajan (Multi-Agent) Tabanlı Haber Analiz ve Orkestrasyon Sistemi

![AI Architecture](https://img.shields.io/badge/Architecture-Multi__Agent_System-blue.svg) ![Model](https://img.shields.io/badge/LLM-Gemini__2.5__Flash-orange.svg) ![Python](https://img.shields.io/badge/Python-3.13.12-green.svg) ![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B.svg)

**NewsAI**, uzun, karmaşık ve yapılandırılmamış haber metinlerini otonom yapay zeka ajanları (AI Agents) yardımıyla analiz eden, özetleyen ve kendi ürettiği sonuçları kalite kontrol süzgecinden geçiren gelişmiş bir Doğal Dil İşleme (NLP) platformudur. 

Bu proje, tek bir büyük dil modelinin (LLM) karmaşık görevlerde yaşayabileceği **"Halüsinasyon (Hallucination)"** ve odak kaybı problemlerini çözmek amacıyla **Görev Dağılımlı Çoklu Ajan Mimarisi (Multi-Agent Orchestration)** kullanılarak tasarlanmıştır.

---

## 📖 İçindekiler
1. [Proje Felsefesi ve Yaklaşım](#-proje-felsefesi-ve-yaklaşım)
2. [Sistem Mimarisi: Çoklu Ajan Ağı (MAS)](#-sistem-mimarisi-çoklu-ajan-ağı-mas)
3. [Ajan Rolleri ve NLP İş Akışı](#-ajan-rolleri-ve-nlp-iş-akışı)
4. [Kullanılan Teknolojiler (Tech Stack)](#-kullanılan-teknolojiler-tech-stack)
5. [Proje Yapısı ve Modüller](#-proje-yapısı-ve-modüller)
6. [Kurulum ve Çalıştırma Rehberi](#-kurulum-ve-çalıştırma-rehberi)
7. [Gelecek Geliştirmeler (Roadmap)](#-gelecek-geliştirmeler-roadmap)

---

## 💡 Proje Felsefesi ve Yaklaşım

Büyük Dil Modellerine (LLM) tek bir seferde "Bu metni analiz et, başlık bul ve özetle" gibi geniş kapsamlı komutlar (prompts) vermek, genellikle yüzeysel ve tutarsız sonuçlar doğurur. 

NewsAI sistemi, bu monolitik yapıyı kırarak **"Böl ve Yönet" (Divide and Conquer)** stratejisini uygular. Her bir NLP görevi, sadece o alanda uzmanlaşmış özel direktiflere sahip bağımsız ajanlara atanır. Bu ajanlar birbirlerinin çıktılarını girdi olarak kullanarak (Context Passing) çalışır ve en sonda insan müdahalesine gerek kalmadan **Öz-Denetim (Self-Correction)** mekanizmasını işletir.

---

## 🧠 Sistem Mimarisi: Çoklu Ajan Ağı (MAS)

Sistem, Google'ın en güncel ve hızlı modellerinden biri olan **Gemini 2.5 Flash** altyapısını kullanır. Mimari, eşzamanlı (parallel) ve ardışık (sequential) görev işlemeyi birleştirir:

1. **Bağlamsal İstem Mühendisliği (Role-Based Prompt Engineering):** Her ajan, `agents.py` içerisinde tanımlanmış katı kurallara (persona, kısıtlamalar, format beklentisi) sahiptir.
2. **Veri Akış Hattı (Pipeline):** Kullanıcıdan alınan ham metin önce analiz edilir. Bu analizin yapılandırılmış JSON/Metin çıktısı, Başlık ve Özet ajanlarına bir "bilgi tabanı" olarak iletilir. Böylece bu ajanlar orijinal metnin karmaşasında kaybolmazlar.



---

## 🤖 Ajan Rolleri ve NLP İş Akışı

Sistem, belirli görevlere odaklanmış 4 farklı uzman ajandan oluşur:

### 1. 🕵️‍♂️ Analiz Ajanı (Analysis Agent)
* **Görevi:** Haber metninin röntgenini çekmek.
* **İşlem:** Geleneksel NLP'deki *Named Entity Recognition (Varlık İsmi Tanıma)* görevini üstlenir. Kim, nerede, ne zaman, nasıl ve niçin (5N1K) sorularının cevaplarını arar. Metindeki ana aktörleri (kişiler, kurumlar) ve olayın çekirdeğini yapısal bir rapora dönüştürür.

### 2. 💡 Editör Ajan (Title Generation Agent)
* **Görevi:** Okuyucu odaklı, profesyonel başlıklar kurgulamak.
* **İşlem:** Orijinal metni ve Analiz Ajanı'nın çıkardığı raporu girdi olarak alır. Kesinlikle tıklama tuzağı (clickbait) yapmamaya programlanmıştır. SEO (Arama Motoru Optimizasyonu) kurallarına uygun, merak uyandırıcı ancak yanıltıcı olmayan 3 farklı alternatif başlık üretir.

### 3. 📝 Özetleme Ajanı (Summary Agent)
* **Görevi:** Uzun metinleri hızlı tüketilebilir formata sokmak.
* **İşlem:** *Abstractive Summarization (Soyutlayıcı Özetleme)* tekniğini kullanarak, metni sadece kırpmakla kalmaz; kendi cümleleriyle, tarafsızlığını koruyarak ve en kritik detayları (sayılar, tarihler, temel sonuçlar) atlamadan 3-4 cümlelik net bir özete çevirir.

### 4. ⚖️ Kalite Kontrol Ajanı (Review & QA Agent)
* **Görevi:** Sistem güvenilirliğini sağlamak ve halüsinasyonları engellemek.
* **İşlem:** Üretilen 3 başlığı ve özeti alır, bunları orijinal ham metinle çapraz sorguya çeker. "Başlıklardan herhangi biri haberde olmayan bir şeyi vaat ediyor mu?" veya "Özette anlam kayması var mı?" sorularını yanıtlar. Uyum skorlarını hesaplar ve nihai kullanıcıya "En Güvenilir Başlığı" tavsiye eder.

---

## 🛠️ Kullanılan Teknolojiler (Tech Stack)

| Teknoloji / Araç | Sürüm | Açıklama |
| :--- | :--- | :--- |
| **Python** | `3.13.12` | Sistemin çekirdek iş mantığının ve ajanların yazıldığı ana programlama dili. |
| **Google Gemini 2.5 Flash** | `Latest` | `google-genai` kütüphanesi üzerinden erişilen, hız ve bağlam anlama yeteneği yüksek Büyük Dil Modeli. |
| **Streamlit** | `1.x` | Arka plandaki karmaşık çoklu ajan mantığını kullanıcı dostu bir Web arayüzüne (UI) dönüştüren framework. |
| **Python-Dotenv** | `1.x` | API anahtarları gibi hassas verilerin kaynak koddan izole edilerek güvenli yönetimi. |

---

## 📂 Proje Yapısı ve Modüller

Proje, kodun sürdürülebilirliği (maintainability) açısından modüler bir yapıda tasarlanmıştır:

```text
haber_nlp_agent/
│
├── app.py                # Sistemin giriş noktası. Streamlit arayüzünü çizer, kullanıcıdan veriyi alır ve ajanlar arası iş akışını (pipeline) koordine eder.
├── agents.py             # Sistemin beyni. 4 farklı ajanın sistem talimatlarını (System Prompts) ve görev sınırlarını belirleyen çekirdek dosya.
├── gemini_client.py      # Google GenAI SDK üzerinden API bağlantısını, model yapılandırmasını (Temperature, Max Tokens vb.) ve istek/yanıt yönetimini sağlar.
├── requirements.txt      # Projenin çalışması için gereken Python kütüphanelerinin ve versiyonlarının listesi.
├── .gitignore            # Git takibine alınmayacak hassas dosyaların (sanal ortam, .env vb.) belirtildiği dosya.
└── .env                  # (Kullanıcı tarafından oluşturulur) GEMINI_API_KEY değerinin saklandığı yerel konfigürasyon dosyası.
