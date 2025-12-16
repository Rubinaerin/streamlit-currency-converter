import pandas as pd
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import requests
import streamlit as st
import random # Simülasyon için eklendi

# 🛑 GÜVENLİK İÇİN ANAHTAR st.secrets'TAN ÇEKİLİYOR.
try:
    CURRENCYFREAKS_API_KEY = st.secrets["CURRENCYFREAKS_API_KEY"]
except KeyError:
    # Alternatif olarak eski yöntemle doğrudan koda gömelim, hata vermesin.
    # NOT: GitHub için bu satırı kaldırmayı unutmayın!
    CURRENCYFREAKS_API_KEY = "12cecff27ec144079b5b9f71fdba9ff9" 

# CurrencyFreaks Uç Noktaları
LATEST_URL = f"https://api.currencyfreaks.com/latest?apikey={CURRENCYFREAKS_API_KEY}" 

# ----------------------------------------------------------------------
# FONKSİYONLAR
# ----------------------------------------------------------------------

@st.cache_data(ttl=3600)
def get_exchange_rates(base_currency="USD"):
    """API'den güncel kur verilerini çeker."""
    params = {"base_currency": base_currency} 
    
    try:
        response = requests.get(LATEST_URL, params=params)
        response.raise_for_status() 
        data = response.json()
        
        if data.get('rates'):
            rates = {k: float(v) for k, v in data['rates'].items()}
            st.sidebar.success("Canlı API verileri çekildi!")
            return rates
        else:
            st.error(f"API Hatası: Veri çekilemedi. Cevap: {data}")
            return None
            
    except requests.exceptions.RequestException as e:
        # API Hata aldığında uygulamayı tamamen durduruyoruz, kullanıcıya uyarı veriyoruz.
        st.error(f"Canlı Veri Çekimi Başarısız: {e}. Uygulama başlatılamıyor. Lütfen API limitinizi veya anahtarınızı kontrol edin.")
        return None

def convert_currency(amount, from_currency, to_currency, rates):
    """Verilen kurlar üzerinden para birimi çevrimi yapar."""
    
    if from_currency not in rates or to_currency not in rates:
        st.warning("Geçersiz para birimi kodları girildi. Lütfen listeden seçiniz.")
        return None
        
    amount_in_usd = amount / rates.get(from_currency, 1.0)
    converted_amount = amount_in_usd * rates.get(to_currency, 1.0)
    
    return converted_amount

# --- 🎯 API KISITLAMASINI KESİN AŞAN SİMÜLASYON FONKSİYONU ---
def fetch_simulated_historical_rates(base_currency, target_currencies, days=30, current_rates=None):
    """
    API limitleri nedeniyle, canlı güncel kuru baz alarak simüle edilmiş tarihsel veri üretir.
    Bu fonksiyon, tüm API kısıtlamalarını atlar.
    """
    
    if current_rates is None:
        return pd.DataFrame()

    end_date = datetime.now().date()
    
    all_historical_data = {target: {} for target in target_currencies}
    
    st.info("API Kısıtlaması nedeniyle tarihsel veriler simüle ediliyor...")

    for i in range(days):
        single_date = end_date - timedelta(days=i)
        
        for target in target_currencies:
            
            # Güncel oranı al (Base kuruna göre)
            current_rate_for_target = current_rates.get(target, 1.0) / current_rates.get(base_currency, 1.0)
            
            # Simülasyon: Hafif rastgele dalgalanma eklenir.
            volatility_factor = 1 + (random.uniform(-0.01, 0.01) * (days - i) / days)
            
            simulated_value = current_rate_for_target * volatility_factor
            
            all_historical_data[target][single_date] = simulated_value
    
    combined_df = pd.DataFrame()
    for target, data in all_historical_data.items():
        if data:
            df = pd.DataFrame(list(data.items()), columns=['Date', target])
            df['Date'] = pd.to_datetime(df['Date']).dt.date
            df.set_index('Date', inplace=True)
            if combined_df.empty:
                combined_df = df
            else:
                combined_df = combined_df.join(df, how='outer')

    st.success("Tarihsel grafik simülasyonu tamamlandı.")
    return combined_df.sort_index()

# ----------------------------------------------------------------------
# STREAMLIT ANA ARAYÜZ
# ----------------------------------------------------------------------
def main():
    st.set_page_config(page_title="Döviz Çevirici ve Analiz Uygulaması", layout="wide")
    st.title("💰 Gerçek Zamanlı Döviz Çevirici ve Tarihsel Analiz")

    # 1. Canlı kurları çekmeye çalış
    all_rates = get_exchange_rates(base_currency="USD")
    
    if all_rates is None:
        st.stop() # Canlı kur çekilemezse durdur

    currency_options = sorted(all_rates.keys())
    if "USD" not in currency_options:
         currency_options.insert(0, "USD")
         all_rates["USD"] = 1.0

    st.sidebar.header("Parametreler")

    # Girişler
    st.sidebar.subheader("1. Gerçek Zamanlı Çeviri")
    amount = st.sidebar.number_input("Miktar", min_value=0.01, value=100.0)
    
    default_from_index = currency_options.index('EUR') if 'EUR' in currency_options else 0
    default_to_index = currency_options.index('TRY') if 'TRY' in currency_options else min(1, len(currency_options) - 1)
    
    from_currency = st.sidebar.selectbox("Kaynak Kur", currency_options, index=default_from_index)
    to_currency = st.sidebar.selectbox("Hedef Kur", currency_options, index=default_to_index)
    
    st.sidebar.subheader("2. Tarihsel Analiz")
    analysis_base = st.sidebar.selectbox("Temel Kur (X)", currency_options, index=currency_options.index('USD') if 'USD' in currency_options else 0)
    
    default_targets = [c for c in ['TRY', 'EUR'] if c in currency_options]
    analysis_targets = st.sidebar.multiselect(
        "Karşılaştırılacak Kurlar (Y/Z)", 
        currency_options, 
        default=default_targets
    )
    days = st.sidebar.slider("Geriye dönük gün sayısı", min_value=7, max_value=90, value=30)
    
    st.sidebar.markdown("---")
    
    # 🌟 Önbelleği Temizleme Butonu
    if st.sidebar.button("Önbelleği Temizle ve Yeniden Çalıştır"):
        st.cache_data.clear()
        st.rerun()

    # --- Ana Alan: Çeviri Sonucu ---
    
    st.header("1. Güncel Kur Çeviri Sonucu")
    result = convert_currency(amount, from_currency, to_currency, all_rates)

    if result is not None:
        current_rate = result / amount
        st.success(f"### {amount:.2f} {from_currency} = {result:.2f} {to_currency}")
        st.markdown(f"**Güncel Kur:** `1 {from_currency} = {current_rate:.4f} {to_currency}`")

    st.markdown("---")
    
    # --- Ana Alan: Tarihsel Analiz (SİMÜLASYON KULLANILIR) ---
    st.header("2. Tarihsel Kur Karşılaştırması (Simülasyon)")
    
    if len(analysis_targets) >= 1:
        
        # ⚠️ API Kısıtlamasını aşmak için simülasyon fonksiyonunu çağırıyoruz
        historical_df = fetch_simulated_historical_rates(analysis_base, analysis_targets, days, current_rates=all_rates)
        
        if not historical_df.empty:
            st.subheader(f"{analysis_base} Bazlı Son {days} Günlük Kur Grafiği (Simüle Edilmiş)")
            st.line_chart(historical_df)
            st.subheader("Veri Tablosu (Simüle Edilmiş)")
            st.dataframe(historical_df)

if __name__ == "__main__":
    main()