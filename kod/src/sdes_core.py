# ============================================================
#  sdes_core.py — S-DES Çekirdek Algoritma
#  Rol: ROL 1 — Algoritma ve Çekirdek Geliştirici (Grup Lideri)
# ============================================================

# -- Permutasyon Tabloları (1-tabanlı indeks) ------------------
P10 = [3, 5, 2, 7, 4, 10, 1, 9, 8, 6]
P8 = [6, 3, 7, 4, 8, 5, 10, 9]
P4 = [2, 4, 3, 1]
IP = [2, 6, 3, 1, 4, 8, 5, 7]
IP_INV = [4, 1, 3, 5, 7, 2, 8, 6]
EP = [4, 1, 2, 3, 2, 3, 4, 1]

# -- S-Kutuları ------------------------------------------------
S0 = [[1, 0, 3, 2], [3, 2, 1, 0], [0, 2, 1, 3], [3, 1, 3, 2]]

S1 = [[0, 1, 2, 3], [2, 0, 1, 3], [3, 0, 1, 0], [2, 1, 0, 3]]


# -- Yardımcı Fonksiyonlar ------------------------------------


def permute(bits: list[int], table: list[int]) -> list[int]:
    """
    Genel permutasyon fonksiyonu.
    Tablodaki her indeks 1-tabanlı (1'den başlar).
    Python'un 0-tabanlı indeksine çevirmek için table[i] - 1 kullanılır.

    Örnek:
        permute([1,0,1,1,0,0,1,0,1,0], P10)
        P10 = [3,5,2,7,4,10,1,9,8,6]
        -> 3. pozisyon = bits[2] = 1, 5. pozisyon = bits[4] = 0, ...
    """
    return [bits[i - 1] for i in table]


def left_shift(bits: list[int], n: int) -> list[int]:
    """
    Dairesel sola kaydırma.

    Örnek:
        left_shift([1,0,1,1,0], 1) -> [0,1,1,0,1]
        left_shift([0,1,1,0,1], 2) -> [1,0,1,0,1]
    """
    return bits[n:] + bits[:n]


# -- Anahtar Üretimi ------------------------------------------


def generate_keys(key_10bit: list[int]) -> dict:
    """
    10-bit anahtardan K1 ve K2 alt anahtarlarını üretir.

    Akış:
    1. P10 permutasyonu uygula
    2. İkiye böl (sol 5, sağ 5)
    3. Her iki yarıya LS-1 (1 bit sola kaydır)
    4. Birleştir -> P8 uygula -> K1
    5. Her iki yarıya LS-2 (2 bit sola kaydır)
    6. Birleştir -> P8 uygula -> K2
    """
    steps = []

    # P10 permutasyonu
    p10_out = permute(key_10bit, P10)
    steps.append({"step_name": "P10", "input": key_10bit, "output": p10_out, "table": P10, "table_name": "P10"})

    # İkiye böl
    left = p10_out[:5]
    right = p10_out[5:]

    # LS-1 (1 bit sola kaydır)
    left_ls1 = left_shift(left, 1)
    steps.append({"step_name": "LS-1 (Sol)", "input": left, "output": left_ls1})
    right_ls1 = left_shift(right, 1)
    steps.append({"step_name": "LS-1 (Sag)", "input": right, "output": right_ls1})

    # K1 = P8(birleşik)
    combined1 = left_ls1 + right_ls1
    k1 = permute(combined1, P8)
    steps.append({"step_name": "P8 -> K1", "input": combined1, "output": k1, "table": P8, "table_name": "P8"})

    # LS-2 (2 bit daha sola kaydır)
    left_ls2 = left_shift(left_ls1, 2)
    steps.append({"step_name": "LS-2 (Sol)", "input": left_ls1, "output": left_ls2})
    right_ls2 = left_shift(right_ls1, 2)
    steps.append({"step_name": "LS-2 (Sag)", "input": right_ls1, "output": right_ls2})

    # K2 = P8(birleşik)
    combined2 = left_ls2 + right_ls2
    k2 = permute(combined2, P8)
    steps.append({"step_name": "P8 -> K2", "input": combined2, "output": k2, "table": P8, "table_name": "P8"})

    return {"K1": k1, "K2": k2, "steps": steps}


# -- S-Kutusu Arama -------------------------------------------


def sbox_lookup(bits_4: list[int], sbox: list[list[int]]) -> list[int]:
    """
    S-kutusu çıktısını hesaplar.

    4-bit girişten:
    - Satır = bit0 ve bit3 birleşimi (2-bit -> 0-3 arası)
    - Sütun = bit1 ve bit2 birleşimi (2-bit -> 0-3 arası)
    - Çıkış = sbox[satır][sütun] -> 2-bit binary
    """
    row = bits_4[0] * 2 + bits_4[3]
    col = bits_4[1] * 2 + bits_4[2]
    val = sbox[row][col]
    return [val >> 1, val & 1]


# -- Feistel Tur Fonksiyonu -----------------------------------


def f_function(right_4bit: list[int], subkey_8bit: list[int]) -> dict:
    """
    Feistel tur fonksiyonu fK.

    Akış:
    1. EP (4->8 bit genişlet)
    2. XOR subkey ile
    3. İkiye böl -> sol 4 bit S0'a, sağ 4 bit S1'e
    4. S-kutusu sonuçlarını birleştir (4 bit)
    5. P4 permutasyonu
    """
    steps = []

    # EP genişleme
    ep_out = permute(right_4bit, EP)
    steps.append({"step_name": "EP (Genişleme)", "input": right_4bit, "output": ep_out})

    # XOR with subkey
    xor_out = [a ^ b for a, b in zip(ep_out, subkey_8bit)]
    steps.append(
        {
            "step_name": "XOR with Key",
            "input": ep_out,
            "key": subkey_8bit,
            "output": xor_out,
        }
    )

    # İkiye böl -> S-kutuları
    left_4 = xor_out[:4]
    right_4 = xor_out[4:]

    s0_out = sbox_lookup(left_4, S0)
    steps.append({"step_name": "S0 Lookup", "input": left_4, "output": s0_out})

    s1_out = sbox_lookup(right_4, S1)
    steps.append({"step_name": "S1 Lookup", "input": right_4, "output": s1_out})

    # Birleştir + P4
    s_combined = s0_out + s1_out
    p4_out = permute(s_combined, P4)
    steps.append({"step_name": "P4", "input": s_combined, "output": p4_out})

    return {"output": p4_out, "steps": steps}


# -- Şifreleme ------------------------------------------------


def encrypt(plaintext_8bit: list[int], key_10bit: list[int]) -> dict:
    """
    S-DES şifreleme.

    Akış: IP -> fK1 -> SW -> fK2 -> IP-1
    """
    steps = []

    # Anahtar üretimi
    keys = generate_keys(key_10bit)
    k1, k2 = keys["K1"], keys["K2"]

    # Giriş
    steps.append({"step_name": "Giriş (Plaintext)", "data": plaintext_8bit})

    # IP
    ip_out = permute(plaintext_8bit, IP)
    steps.append({"step_name": "IP", "input": plaintext_8bit, "output": ip_out})

    # Böl: L0 | R0
    left = ip_out[:4]
    right = ip_out[4:]
    steps.append({"step_name": "Bölme: L0 | R0", "left": left, "right": right})

    # fK1 (Tur 1)
    fk1_result = f_function(right, k1)
    steps.append({"step_name": "fK1 (Tur 1)", "substeps": fk1_result["steps"]})

    # XOR L0 XOR fK1
    new_left = [a ^ b for a, b in zip(left, fk1_result["output"])]
    steps.append({"step_name": "XOR L0 XOR fK1", "input": left, "output": new_left})

    # SW (Takas) — sağ ve sol yer değiştirir
    sw_left = right
    sw_right = new_left
    steps.append({"step_name": "SW (Takas)", "left": sw_left, "right": sw_right})

    # fK2 (Tur 2)
    fk2_result = f_function(sw_right, k2)
    steps.append({"step_name": "fK2 (Tur 2)", "substeps": fk2_result["steps"]})

    # XOR L1 XOR fK2
    new_left2 = [a ^ b for a, b in zip(sw_left, fk2_result["output"])]
    steps.append({"step_name": "XOR L1 XOR fK2", "input": sw_left, "output": new_left2})

    # Birleştir
    combined = new_left2 + sw_right
    steps.append({"step_name": "Birleştirme", "combined": combined})

    # IP-1
    ciphertext = permute(combined, IP_INV)
    steps.append(
        {
            "step_name": "IP-1 (Ters Permutasyon)",
            "input": combined,
            "output": ciphertext,
        }
    )

    return {"ciphertext": ciphertext, "steps": steps, "key_steps": keys["steps"]}


# -- Şifre Çözme ----------------------------------------------


def decrypt(ciphertext_8bit: list[int], key_10bit: list[int]) -> dict:
    """
    S-DES şifre çözme.
    Şifreleme ile aynı yapı — sadece K1 ve K2 ters sırayla kullanılır.
    İlk turda K2, ikinci turda K1.
    """
    steps = []

    # Anahtar üretimi
    keys = generate_keys(key_10bit)
    # Şifre çözmede anahtarlar şifrelemenin tersi sırada kullanılır:
    # 1. Turda K2, 2. Turda K1
    round1_key = keys["K2"]
    round2_key = keys["K1"]

    steps.append({"step_name": "Giriş (Ciphertext)", "data": ciphertext_8bit})

    # IP
    ip_out = permute(ciphertext_8bit, IP)
    steps.append({"step_name": "IP", "input": ciphertext_8bit, "output": ip_out})

    left = ip_out[:4]
    right = ip_out[4:]
    steps.append({"step_name": "Bölme: L0 | R0", "left": left, "right": right})

    # fK ile K2 (ters sıra!)
    fk1_result = f_function(right, round1_key)
    steps.append({"step_name": "fK (K2 ile - Tur 1)", "substeps": fk1_result["steps"]})

    new_left = [a ^ b for a, b in zip(left, fk1_result["output"])]
    steps.append({"step_name": "XOR L0 XOR fK", "input": left, "output": new_left})

    # SW
    sw_left = right
    sw_right = new_left
    steps.append({"step_name": "SW (Takas)", "left": sw_left, "right": sw_right})

    # fK ile K1 (ters sıra!)
    fk2_result = f_function(sw_right, round2_key)
    steps.append({"step_name": "fK (K1 ile - Tur 2)", "substeps": fk2_result["steps"]})

    new_left2 = [a ^ b for a, b in zip(sw_left, fk2_result["output"])]
    steps.append({"step_name": "XOR L1 XOR fK", "input": sw_left, "output": new_left2})

    combined = new_left2 + sw_right
    steps.append({"step_name": "Birleştirme", "combined": combined})

    plaintext = permute(combined, IP_INV)
    steps.append(
        {"step_name": "IP-1 (Ters Permutasyon)", "input": combined, "output": plaintext}
    )

    return {"ciphertext": plaintext, "steps": steps, "key_steps": keys["steps"]}
