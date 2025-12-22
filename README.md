# 💰 Gerçek Zamanlı Döviz Çevirici ve Tarihsel Analiz Uygulaması

Bu proje, **Streamlit** ve **CurrencyFreaks API** kullanarak geliştirilmiş; anlık döviz kurlarını takip etmenizi ve döviz kurları arasındaki tarihsel değişimleri analiz etmenizi sağlayan modern bir web uygulamasıdır.

---

## 📸 Uygulama Ekran Görüntüleri

### 1. Gerçek Zamanlı Döviz Çevirici
Uygulama, seçtiğiniz para birimleri arasında anlık olarak hesaplama yapar ve güncel kur bilgisini sunar.

![Döviz Çevirici Arayüzü](Ekran%20Resmi%202025-12-22%2012.13.19.png)

### 2. Tarihsel Kur Analizi ve Grafikler
Seçilen para birimlerinin geçmişe dönük performansını görselleştirir. API kısıtlamalarını aşmak için akıllı simülasyon teknolojisi kullanılmıştır.

![Grafik Analizi](Ekran%20Resmi%202025-12-22%2012.13.49.png)

---

## 🚀 Özellikler

* **Anlık Veri:** CurrencyFreaks API üzerinden çekilen gerçek zamanlı döviz kurları.
* **Dinamik Çeviri:** Onlarca farklı para birimi arasında hızlı geçiş ve çeviri.
* **Görsel Analiz:** Matplotlib ve Streamlit bileşenleri ile etkileşimli grafikler.
* **Simülasyon Modu:** API limitlerine takılmadan kesintisiz tarihsel veri analizi.
* **Güvenli Yapı:** API anahtarlarının `st.secrets` ile gizlendiği güvenli kod mimarisi.

---

## 🛠️ Kurulum

1. **Bu depoyu klonlayın:**
   ```bash
   git clone [https://github.com/Rubinaerin/streamlit-currency-converter.git](https://github.com/Rubinaerin/streamlit-currency-converter.git)
   cd streamlit-currency-converter

2. **Gerekli kütüphaneleri yükleyin:**
   ```bash
   pip install -r requirements.txt

3. **API Anahtarını Yapılandırın: `.streamlit/secrets.toml` dosyasını oluşturun ve API anahtarınızı ekleyin:**
   ```bash
   CURRENCYFREAKS_API_KEY = "SİZİN_API_ANAHTARINIZ"

4. **Uygulamayı çalıştırın:**
   ```bash
   streamlit run converter.py

## 🔒 Güvenlik Notu
Bu uygulama, API anahtarını doğrudan kod içinde barındırmaz. GitHub'a yüklerken `.gitignore` dosyası sayesinde `secrets.toml` dosyanız korunur.

## ⭐ Bu projeyi beğendiyseniz yıldız vermeyi unutmayın!
