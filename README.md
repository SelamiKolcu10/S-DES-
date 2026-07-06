# S-DES (Simplified Data Encryption Standard) Eğitim Portalı

Bu proje, modern kriptografinin temellerinden biri olan DES algoritmasının basitleştirilmiş bir versiyonu olan S-DES'in çalışma prensiplerini görselleştirmek, öğretmek ve güvenlik analizlerini yapmak amacıyla geliştirilmiştir.

## 🚀 Proje Nasıl Çalışır? (Sistem Mimarisi)

Uygulama, modüler bir Python yapısı üzerine kuruludur ve kullanıcı etkileşimi için **Streamlit** arayüzünü kullanır. Sistemin ana bileşenleri şunlardır:

1.  **Çekirdek Algoritma (`sdes_core.py`):** Tüm bit tabanlı matematiksel işlemler (Permütasyonlar, S-Box aramaları, XOR) burada gerçekleşir.
2.  **Çalışma Modları (`sdes_modes.py`):** Metinlerin bloklara bölünmesi, ECB ve CBC modlarında şifreleme zincirlerinin yönetimi sağlanır.
3.  **Güvenlik Modülü (`sdes_attack.py`):** Algoritmanın zayıflıklarını göstermek için Brute-force ve Diferansiyel analiz araçları içerir.
4.  **İnteraktif Arayüz (`app.py`):** Kullanıcının girdiği verileri anlık olarak işler ve her adımı bit düzeyinde görselleştirerek ekrana basar.

---

## 🧠 S-DES Algoritması Nasıl Çalışır?

Algoritma, 10-bitlik bir anahtar ve 8-bitlik bir düz metin (plaintext) bloğu ile çalışır. Süreç iki ana aşamadan oluşur:

### 1. Anahtar Üretimi (Key Generation)
- **P10:** 10 bitlik anahtar karıştırılır.
- **LS-1:** Sol ve sağ 5-bitlik bloklar 1 bit sola kaydırılır.
- **P8:** Seçici permütasyon ile ilk 8-bitlik alt anahtar (**K1**) elde edilir.
- **LS-2:** Önceki bloklar 2 bit daha sola kaydırılır.
- **P8:** İkinci 8-bitlik alt anahtar (**K2**) elde edilir.

### 2. Şifreleme Adımları
- **IP (Initial Permutation):** Giriş bloğu yer değiştirilir.
- **fK Fonksiyonu (Round 1):** K1 anahtarı kullanılarak Feistel yapısı uygulanır (Genişleme, XOR, S-Box, P4).
- **SW (Switching):** Sol ve sağ 4-bitlik blokların yerleri değiştirilir.
- **fK Fonksiyonu (Round 2):** K2 anahtarı kullanılarak işlemler tekrarlanır.
- **IP⁻¹ (Inverse IP):** Son bir yer değiştirme ile 8-bitlik şifreli metin (ciphertext) elde edilir.

---

## 👥 Ekip ve Roller

Proje, üç ana rol üzerinden iş bölümü yapılarak tamamlanmıştır:

| Üye | Rol | Sorumluluklar |
| :--- | :--- | :--- |
| **Üye 1 (Lider)** | **Algoritma Geliştirici** | `sdes_core.py` yazımı, matematiksel mantığın kurulması ve çekirdek fonksiyonların testi. |
| **Üye 2** | **Arayüz Tasarımcısı** | Streamlit UI geliştirme, bit akış şemalarının görselleştirilmesi ve kullanıcı deneyimi. |
| **Üye 3** | **Analist & Raportör** | CBC/ECB modlarının entegrasyonu, Brute-force analizi ve proje dökümantasyonunun hazırlanması. |

---

## 🛠️ Kurulum ve Kullanım

1. Gerekli kütüphaneleri yükleyin: `pip install streamlit`
2. Uygulamayı başlatın: `streamlit run kod/src/app.py`
3. Testleri çalıştırın: `python kod/tests/test_sdes.py`

---
*Bu proje, Veri Güvenliği dersi kapsamında eğitim amaçlı hazırlanmıştır.*
