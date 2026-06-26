import sqlite3

def init_db():
    # Veritabanı bağlantısını oluştur (dosya yoksa yaratılır)
    conn = sqlite3.connect('kutuphane.db')
    cursor = conn.cursor()

    # Kitaplar Tablosu
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Kitaplar (
        kitap_id INTEGER PRIMARY KEY AUTOINCREMENT,
        baslik TEXT NOT NULL,
        yazar TEXT NOT NULL,
        yayin_yili INTEGER,
        durum TEXT DEFAULT 'Mevcut'
    )
    ''')

    # Üyeler Tablosu
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Uyeler (
        uye_id INTEGER PRIMARY KEY AUTOINCREMENT,
        ad_soyad TEXT NOT NULL,
        telefon TEXT
    )
    ''')

    # Ödünç Alma Kayıtları Tablosu
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS OduncAlmalar (
        islem_id INTEGER PRIMARY KEY AUTOINCREMENT,
        kitap_id INTEGER,
        uye_id INTEGER,
        odunc_tarihi DATE DEFAULT CURRENT_DATE,
        iade_tarihi DATE,
        FOREIGN KEY (kitap_id) REFERENCES Kitaplar(kitap_id),
        FOREIGN KEY (uye_id) REFERENCES Uyeler(uye_id)
    )
    ''')

    # Örnek Veri Ekleme (İstenen şartlardan biri)
    cursor.execute("INSERT INTO Kitaplar (baslik, yazar, yayin_yili) VALUES ('1984', 'George Orwell', 1949)")
    cursor.execute("INSERT INTO Kitaplar (baslik, yazar, yayin_yili) VALUES ('Suç ve Ceza', 'Dostoyevski', 1866)")
    
    conn.commit()
    conn.close()
    print("Veritabanı (kutuphane.db), tablolar ve örnek veriler başarıyla oluşturuldu.")

if __name__ == "__main__":
    init_db()