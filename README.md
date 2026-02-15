#  Kitapyurdu Haftalık En Çok Satanlar Takipçisi

Bu proje, **Kitapyurdu** sitesindeki "Haftalık En Çok Satanlar" listesinden ilk 5 kitabı otomatik olarak çeken ve yapılandırarak veritabanına kaydeden bir Python uygulamasıdır. İlk 5 kitabın adını, güncel fiyatını ve verinin çekilme tarihini bir **SQLite** veritabanına depolar.

##  Özellikler

* **Web Scraping:** `BeautifulSoup` ve `requests` kullanılarak web sayfasındaki HTML içeriği parse edilir.
* **Veri Temizleme:** Metin içerisindeki gereksiz boşluklar (`.strip()`) ve yeni satır karakterleri temizlenerek işlenir.
* **Fiyat Dönüştürme:** Sitedeki virgüllü fiyat formatı (265,63), matematiksel işlemlere uygun nokta formatına (265.63) dönüştürülür.
* **Zaman Damgası:** Her kayıt, işlemin yapıldığı günün tarihiyle (`YYYY-MM-DD`) otomatik olarak etiketlenir.
* **Otomatik Veritabanı:** SQLite üzerinde `AUTOINCREMENT` özelliği kullanılarak her kitaba benzersiz bir ID atanır.

##  Kullanılan Teknolojiler

* **Python 3.12**
* **Requests:** Web sayfasına HTTP istekleri göndermek için.
* **BeautifulSoup4:** HTML etiketleri arasından veri ayıklamak için.
* **SQLite3:** Verileri kalıcı olarak saklamak için.
* **Datetime:** Veri çekme zamanını kaydetmek için.

##  Proje Yapısı

* `main.py`: Veri çekme ve veritabanı işlemlerini yürüten ana dosya.
* `library.db`: Verilerin saklandığı yerel SQLite veritabanı.
* [cite_start]`.gitignore`: Gereksiz dosyaların (örn. `.idea/`, `.venv/`) Git takibine girmesini engeller.

---
**Hazırlayan:** [bratthan](https://github.com/bratthan)