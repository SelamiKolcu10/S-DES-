# ============================================================
#  sdes_attack.py — S-DES Saldırı Modülleri
#  Yazan: ROL 1 — Algoritma ve Çekirdek Geliştirici
#
#  İçerik:
#    1. brute_force_attack()   — 1024 anahtar kapsamlı kaba kuvvet
#    2. differential_analysis() — Diferansiyel kriptanaliz örneği
# ============================================================

import time
import random
from sdes_core import encrypt

# -- 1. Kaba Kuvvet Saldırısı ---------------------------------


def _int_to_key(n: int) -> list[int]:
    """0-1023 arası tam sayıyı 10-bitlik liste anahtara çevirir."""
    return [int(b) for b in format(n, "010b")]


def brute_force_attack(known_plaintext: list[int], known_ciphertext: list[int]) -> dict:
    """
    Bilinen düz metin / şifreli metin çiftiyle kaba kuvvet saldırısı.
    0'dan 1023'e kadar tüm olası S-DES anahtarları denenir.

    Parametreler:
        known_plaintext  : 8-bitlik düz metin (list[int])
        known_ciphertext : 8-bitlik şifreli metin (list[int])

    Döndürür:
        {
            "found":       bool,
            "found_key":   list[int] | None,
            "keys_tried":  int,
            "time_seconds": float,
            "all_matches": [list[int], ...]   # birden fazla eşleşme varsa
        }
    """
    start = time.time()
    found_key = None
    all_matches: list[list[int]] = []

    for n in range(1024):
        candidate = _int_to_key(n)
        result = encrypt(known_plaintext, candidate)
        if result["ciphertext"] == known_ciphertext:
            if found_key is None:
                found_key = candidate
            all_matches.append(candidate)

    elapsed = time.time() - start

    return {
        "found": found_key is not None,
        "found_key": found_key,
        "keys_tried": 1024,
        "time_seconds": elapsed,
        "all_matches": all_matches,
    }


# -- 2. Diferansiyel Kriptanaliz ------------------------------


def differential_analysis(
    key_10bit: list[int], num_pairs: int = 100, seed: int | None = 42
) -> dict:
    """
    Basit diferansiyel kriptanaliz örneği.

    Yöntem:
        1. Rastgele bir düz metin çifti (P1, P2) seç.
        2. Giriş farkını hesapla: ΔP = P1 XOR P2
        3. Aynı anahtarla ikisini de şifrele -> C1, C2
        4. Çıkış farkını hesapla: ΔC = C1 XOR C2
        5. num_pairs çift için tekrarla ve ΔC dağılımını tablo olarak raporla.

    ΔP'yi sabit tutarak (en yaygın 0b00001111) analiz yapar.

    Döndürür:
        {
            "fixed_delta_p":    list[int],
            "num_pairs":        int,
            "delta_c_counts":   dict[str, int],   # "01001011" -> kaç kez çıktı
            "most_common_delta_c": str,
            "most_common_count":  int,
            "pairs": [{"P1":..., "P2":..., "C1":..., "C2":..., "delta_c":...}, ...]
        }
    """
    if seed is not None:
        random.seed(seed)

    fixed_delta_p = [0, 0, 0, 0, 1, 1, 1, 1]  # 0x0F — sabit giriş farkı
    delta_c_counts: dict[str, int] = {}
    pairs = []

    for _ in range(num_pairs):
        # Rastgele P1 üret, P2 = P1 XOR ΔP
        p1 = [random.randint(0, 1) for _ in range(8)]
        p2 = [a ^ b for a, b in zip(p1, fixed_delta_p)]

        c1 = encrypt(p1, key_10bit)["ciphertext"]
        c2 = encrypt(p2, key_10bit)["ciphertext"]

        delta_c = [a ^ b for a, b in zip(c1, c2)]
        delta_c_str = "".join(str(b) for b in delta_c)

        delta_c_counts[delta_c_str] = delta_c_counts.get(delta_c_str, 0) + 1
        pairs.append(
            {
                "P1": p1,
                "P2": p2,
                "C1": c1,
                "C2": c2,
                "delta_c": delta_c,
            }
        )

    most_common = max(delta_c_counts, key=delta_c_counts.__getitem__)

    return {
        "fixed_delta_p": fixed_delta_p,
        "num_pairs": num_pairs,
        "delta_c_counts": delta_c_counts,
        "most_common_delta_c": most_common,
        "most_common_count": delta_c_counts[most_common],
        "pairs": pairs,
    }
