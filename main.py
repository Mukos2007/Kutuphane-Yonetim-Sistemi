import sqlite3
import sys

def connect_db():
    return sqlite3.connect('kutuphane.db')

def kitap_ekle():
    baslik = input("Kitap Başlığı: ")
    yazar = input("Yazar: ")
    yayin_yili = input("Yayın Yılı: ")
    
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Kitaplar (baslik, yazar, yayin_yili) VALUES (?, ?, ?)", (baslik, yazar, yayin_yili))
    conn.commit()
    conn.close()
    print(f"\n[BAŞARILI] '{baslik}' sisteme eklendi!\n")

def kitaplari_listele():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Kitaplar")
    kitaplar = cursor.fetchall()
    conn.close()
    
    print("\n--- Kütüphanedeki Kitaplar ---")
    if not kitaplar:
        print("Kütüphanede henüz kitap bulunmuyor.")
    else:
        for kitap in kitaplar:
            print(f"ID: {kitap[0]} | Başlık: {kitap[1]} | Yazar: {kitap[2]} | Durum: {kitap[4]}")
    print("------------------------------\n")

def kitap_sil():
    kitap_id = input("Silmek istediğiniz kitabın ID numarasını girin: ")
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Kitaplar WHERE kitap_id = ?", (kitap_id,))
    conn.commit()
    
    if cursor.rowcount > 0:
        print(f"\n[BAŞARILI] ID {kitap_id} olan kitap silindi.\n")
    else:
        print(f"\n[HATA] ID {kitap_id} bulunamadı.\n")
    conn.close()

def menu():
    print("Kütüphane Yönetim Sistemine Hoş Geldiniz!")
    while True:
        print("1. Kitap Ekle (Create)")
        print("2. Kitapları Listele (Read)")
        print("3. Kitap Sil (Delete)")
        print("4. Çıkış")
        
        secim = input("Lütfen bir işlem seçin (1/2/3/4): ")
        
        if secim == '1':
            kitap_ekle()
        elif secim == '2':
            kitaplari_listele()
        elif secim == '3':
            kitap_sil()
        elif secim == '4':
            print("Sistemden çıkılıyor. İyi günler!")
            sys.exit()
        else:
            print("\n[HATA] Geçersiz seçim. Lütfen tekrar deneyin.\n")

if __name__ == "__main__":
    menu()