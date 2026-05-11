import streamlit as st
from agents import analysis_agent, title_agent, summary_agent, review_agent

# Sayfa yapılandırması (Tarayıcı sekmesi ayarları)
st.set_page_config(
    page_title="Haber NLP Ajanı",
    page_icon="📰",
    layout="wide"
)

# Ana Başlık ve Açıklama
st.title("📰 Haber Başlığı ve Özetleme Ajanı")
st.markdown("""
Bu uygulama **Gemini 2.5 Flash** ve çoklu ajan (multi-agent) mimarisi kullanılarak geliştirilmiştir. 
Haber metnini girin; sistem analiz etsin, SEO uyumlu başlıklar üretsin, metni özetlesin ve son olarak kendi kendini denetlesin!
""")

st.divider()

# Kullanıcı giriş alanı
news_text = st.text_area("Haber Metnini Buraya Yapıştırın:", height=250, placeholder="Örneğin bir teknoloji veya ekonomi haberi kopyalayıp buraya yapıştırın...")

# Çalıştırma butonu
if st.button("🚀 Ajanları Başlat", type="primary"):
    if not news_text.strip():
        st.error("Lütfen işlenecek bir haber metni girin!")
    else:
        # spinner ile kullanıcıya işlem yapıldığını gösteriyoruz
        with st.spinner("Ajanlar metni okuyor ve birbiriyle iletişim kuruyor... Lütfen bekleyin."):
            
            # Ajanlarımızı sırayla göreve çağırıyoruz
            analysis = analysis_agent(news_text)
            titles = title_agent(news_text, analysis)
            summary = summary_agent(news_text)
            review = review_agent(news_text, titles, summary)
            
        st.success("Tüm işlemler başarıyla tamamlandı!")
        st.divider()
        
        # Sonuçları ekranda iki sütun halinde düzenli göstermek için:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🕵️‍♂️ 1. Analiz Ajanı Çıktısı")
            st.info(analysis)
            
            st.subheader("📝 3. Özetleme Ajanı Çıktısı")
            st.info(summary)
            
        with col2:
            st.subheader("💡 2. Editör Ajanın Başlıkları")
            st.success(titles)
            
            st.subheader("⚖️ 4. Kalite Kontrol Ajanı Raporu")
            st.warning(review)