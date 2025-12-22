💰 Gerçek Zamanlı Döviz Çevirici ve Tarihsel Analiz Uygulaması

Bu proje, Streamlit ve CurrencyFreaks API kullanarak geliştirilmiş, anlık döviz kurlarını takip etmenizi ve döviz kurları arasındaki tarihsel değişimleri analiz etmenizi sağlayan modern bir web uygulamasıdır.

📸 Uygulama Ekran Görüntüleri

1. Gerçek Zamanlı Döviz Çevirici

Uygulama, seçtiğiniz para birimleri arasında anlık olarak hesaplama yapar ve güncel kur bilgisini sunar.

2. Tarihsel Kur Analizi ve Grafikler

Seçilen para birimlerinin geçmişe dönük performansını görselleştirir. API kısıtlamalarını aşmak için akıllı simülasyon teknolojisi kullanılmıştır.

🚀 Özellikler

Anlık Veri: CurrencyFreaks API üzerinden çekilen gerçek zamanlı döviz kurları.

Dinamik Çeviri: Onlarca farklı para birimi arasında hızlı geçiş ve çeviri.

Görsel Analiz: Matplotlib ve Streamlit bileşenleri ile etkileşimli grafikler.

Simülasyon Modu: API limitlerine takılmadan kesintisiz tarihsel veri analizi.

Güvenli Yapı: API anahtarlarının st.secrets ile gizlendiği güvenli kod mimarisi.

🛠️ Kurulum

Bu depoyu klonlayın:

git clone [https://github.com/Rubinaerin/streamlit-currency-converter.git](https://github.com/Rubinaerin/streamlit-currency-converter.git)


Gerekli kütüphaneleri yükleyin:

pip install -r requirements.txt


.streamlit/secrets.toml dosyasını oluşturun ve API anahtarınızı ekleyin:

CURRENCYFREAKS_API_KEY = "SİZİN_API_ANAHTARINIZ"


Uygulamayı çalıştırın:

streamlit run converter.py


🔒 Güvenlik Notu

Bu uygulama, API anahtarını doğrudan kod içinde barındırmaz. GitHub'a yüklerken .gitignore dosyası sayesinde secrets.toml dosyanız korunur.

⭐ Bu projeyi beğendiyseniz yıldız vermeyi unutmayın!
