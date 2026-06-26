# Kütüphane Yönetim Sistemi (Faz-2 Projesi)

## Proje Genel Özeti
Bu proje, İş Yeri Uygulaması Dersi Faz-2 kapsamında geliştirilmiş bir Kütüphane Yönetim Sistemidir. Sistem; kitap ekleme, listeleme ve silme (CRUD) kayıtlarının tutulmasına ve yönetilmesine olanak tanımaktadır. Tüm veriler yerel bir SQLite SQL veritabanında tutulmaktadır ve kullanıcı etkileşimi için Komut Satırı Arayüzü (CLI) kullanılmıştır.

## Kurulum ve Çalıştırma Talimatları
**Gerekli Bağımlılıklar:** * Python 3.x
* Herhangi bir harici kütüphane gerektirmez (Python'un yerleşik `sqlite3` kütüphanesi kullanılmıştır).

**Nasıl Çalıştırılır:**
1. Proje dizinini bilgisayarınıza indirin veya klonlayın.
2. Terminal veya komut satırını açarak proje dizinine gidin.
3. Öncelikle veritabanını ve tabloları oluşturmak için şu komutu çalıştırın:
   `python database.py`
4. Ardından ana uygulamayı başlatmak için şu komutu çalıştırın:
   `python main.py`
5. Ekrandaki menü yönergelerini takip ederek sistemi kullanabilirsiniz.

## Proje Süreci ve Öğrenimler

* **İzlenen Süreç:** İlk olarak `database.py` dosyası ile SQLite veritabanı şeması (Kitaplar, Üyeler, Ödünç Almalar tabloları) ve aralarındaki Foreign Key ilişkileri tasarlandı. Daha sonra `main.py` dosyası içerisinde Python kullanılarak bu veritabanına bağlanan CRUD fonksiyonları yazıldı ve kullanıcı dostu bir terminal arayüzüne bağlandı. Tüm süreç Git kullanılarak adım adım kayıt altına alındı.
* **Zorlanılan Kısımlar:** SQL sorgularını Python fonksiyonları içine entegre ederken parametrik sorgular (`?` işaretleri) kullanarak güvenliği sağlamak başlangıçta dikkat gerektiren bir kısımdı.
* **Öğrenilenler ve Teknolojilerin Rolü:** * **Python:** Uygulamanın temel mantığını oluşturmada ve komut satırı arayüzünü tasarlamada kullanıldı.
  * **SQL (SQLite):** Verilerin kalıcı olarak, ilişkisel tablolar halinde güvenli bir şekilde saklanmasını sağladı.
  * **GitHub:** Projenin versiyonlarının kontrol altında tutulmasını, yaptığım değişikliklerin adım adım yedeklenmesini ve düzenli `commit` geçmişi oluşturulmasını sağladı.