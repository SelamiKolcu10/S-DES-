============================================================
S-DES EĞİTİM PORTALI - KURULUM VE ÇALIŞTIRMA REHBERİ
============================================================

Bu proje, S-DES (Simplified Data Encryption Standard) algoritmasını
görselleştirmek ve öğretmek amacıyla geliştirilmiş bir Python
uygulamasıdır.

------------------------------------------------------------
1. GEREKSİNİMLER
------------------------------------------------------------
- Python 3.8 veya üzeri
- Streamlit kütüphanesi

Gerekli kütüphaneyi yüklemek için (kod/ dizinindeyken):
pip install streamlit

------------------------------------------------------------
2. DOSYA YAPISI
------------------------------------------------------------
kod/
├-- src/
│   ├-- app.py           (Ana Streamlit arayüzü)
│   ├-- sdes_core.py     (S-DES çekirdek algoritması)
│   ├-- sdes_modes.py    (Çalışma modları: ECB, CBC)
│   └-- sdes_attack.py   (Güvenlik analizleri: Brute-force)
├-- tests/
│   └-- test_sdes.py     (Doğrulama testleri)
└-- README.txt           (Bu dosya)

------------------------------------------------------------
3. UYGULAMAYI ÇALIŞTIRMA
------------------------------------------------------------
Uygulamayı başlatmak için iki seçeneğiniz vardır:

A) Ana dizindeki 'baslat.bat' dosyasına çift tıklayın.
B) Terminalde proje ana dizinindeyken şu komutu çalıştırın:

   streamlit run kod/src/app.py

Komutu çalıştırdıktan sonra tarayıcınızda otomatik olarak
yerel bir adres (genelde http://localhost:8501) açılacaktır.

------------------------------------------------------------
4. TESTLERİ ÇALIŞTIRMA
------------------------------------------------------------
Algoritmanın doğruluğunu test etmek için:

python tests/test_sdes.py

(Not: Import hataları alırsanız PYTHONPATH ayarını src dizinini
içerecek şekilde güncelleyin veya test dosyasını src dizinine
taşıyıp çalıştırın.)
------------------------------------------------------------
Grup [XX] - Veri Güvenliği Projesi
============================================================
