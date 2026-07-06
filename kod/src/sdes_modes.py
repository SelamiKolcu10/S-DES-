# ============================================================
#  sdes_modes.py — S-DES Çalışma Modları (ECB & CBC)
#  Yazan: ROL 1 — Algoritma ve Çekirdek Geliştirici
# ============================================================

from sdes_core import encrypt, decrypt

# -- Yardımcı: ASCII ↔ Bit Listeleri -------------------------


def text_to_blocks(text: str) -> list[list[int]]:
    """
    ASCII metni 8-bitlik blok listelerine çevirir.
    Her karakter -> 8 bitlik int listesi.

    Örnek:
        text_to_blocks("AB") -> [[0,1,0,0,0,0,0,1], [0,1,0,0,0,0,1,0]]
    """
    blocks = []
    for ch in text:
        bits = [int(b) for b in format(ord(ch), "08b")]
        blocks.append(bits)
    return blocks


def blocks_to_text(blocks: list[list[int]]) -> str:
    """
    8-bitlik blok listelerini ASCII metne çevirir.

    Örnek:
        blocks_to_text([[0,1,0,0,0,0,0,1]]) -> "A"
    """
    chars = []
    for block in blocks:
        val = int("".join(str(b) for b in block), 2)
        chars.append(chr(val))
    return "".join(chars)


def xor_blocks(a: list[int], b: list[int]) -> list[int]:
    """İki 8-bitlik bloğu XOR'lar."""
    return [x ^ y for x, y in zip(a, b)]


# -- ECB Modu (Electronic Code Book) -------------------------


def ecb_encrypt(plaintext: str, key_10bit: list[int]) -> dict:
    """
    ECB modunda şifreleme.
    Her blok bağımsız olarak şifrelenir.

    Döndürür:
        {
            "ciphertext_blocks": [[...], ...],
            "block_steps": [{"block_index": 0, "plaintext_block": [...],
                             "ciphertext_block": [...], "steps": [...], "key_steps": [...]}, ...]
        }
    """
    plain_blocks = text_to_blocks(plaintext)
    ciphertext_blocks = []
    block_steps = []

    for i, block in enumerate(plain_blocks):
        result = encrypt(block, key_10bit)
        ciphertext_blocks.append(result["ciphertext"])
        block_steps.append(
            {
                "block_index": i,
                "plaintext_block": block,
                "ciphertext_block": result["ciphertext"],
                "steps": result["steps"],
                "key_steps": result["key_steps"],
            }
        )

    return {
        "ciphertext_blocks": ciphertext_blocks,
        "block_steps": block_steps,
    }


def ecb_decrypt(ciphertext_blocks: list[list[int]], key_10bit: list[int]) -> dict:
    """
    ECB modunda şifre çözme.
    Her blok bağımsız olarak çözülür.

    Döndürür:
        {
            "plaintext": str,
            "plaintext_blocks": [[...], ...],
            "block_steps": [...]
        }
    """
    plaintext_blocks = []
    block_steps = []

    for i, block in enumerate(ciphertext_blocks):
        result = decrypt(block, key_10bit)
        plaintext_blocks.append(result["ciphertext"])
        block_steps.append(
            {
                "block_index": i,
                "ciphertext_block": block,
                "plaintext_block": result["ciphertext"],
                "steps": result["steps"],
                "key_steps": result["key_steps"],
            }
        )

    return {
        "plaintext": blocks_to_text(plaintext_blocks),
        "plaintext_blocks": plaintext_blocks,
        "block_steps": block_steps,
    }


# -- CBC Modu (Cipher Block Chaining) ------------------------


def cbc_encrypt(plaintext: str, key_10bit: list[int], iv: list[int]) -> dict:
    """
    CBC modunda şifreleme.
    Her blok, bir önceki şifreli blokla (veya IV ile) XOR'landıktan sonra şifrelenir.

    Akış:
        C[0] = encrypt(P[0] XOR IV,   key)
        C[i] = encrypt(P[i] XOR C[i-1], key)

    Döndürür:
        {
            "ciphertext_blocks": [[...], ...],
            "block_steps": [{"block_index": i, "plaintext_block": [...],
                             "xor_input": [...], "ciphertext_block": [...],
                             "steps": [...], "key_steps": [...], "prev_block": [...]}, ...]
        }
    """
    plain_blocks = text_to_blocks(plaintext)
    ciphertext_blocks = []
    block_steps = []
    prev_block = iv

    for i, block in enumerate(plain_blocks):
        xor_input = xor_blocks(block, prev_block)
        result = encrypt(xor_input, key_10bit)
        cipher_block = result["ciphertext"]
        ciphertext_blocks.append(cipher_block)
        block_steps.append(
            {
                "block_index": i,
                "plaintext_block": block,
                "prev_block": prev_block,
                "xor_input": xor_input,
                "ciphertext_block": cipher_block,
                "steps": result["steps"],
                "key_steps": result["key_steps"],
            }
        )
        prev_block = cipher_block

    return {
        "ciphertext_blocks": ciphertext_blocks,
        "block_steps": block_steps,
    }


def cbc_decrypt(
    ciphertext_blocks: list[list[int]], key_10bit: list[int], iv: list[int]
) -> dict:
    """
    CBC modunda şifre çözme.
    Önce decrypt, sonra önceki şifreli blok ile XOR.

    Akış:
        P[0] = decrypt(C[0], key) XOR IV
        P[i] = decrypt(C[i], key) XOR C[i-1]

    Döndürür:
        {
            "plaintext": str,
            "plaintext_blocks": [[...], ...],
            "block_steps": [{"block_index": i, "ciphertext_block": [...],
                             "decrypted_raw": [...], "prev_block": [...],
                             "plaintext_block": [...], "steps": [...], "key_steps": [...]}, ...]
        }
    """
    plaintext_blocks = []
    block_steps = []
    prev_block = iv

    for i, block in enumerate(ciphertext_blocks):
        result = decrypt(block, key_10bit)
        decrypted_raw = result["ciphertext"]
        plain_block = xor_blocks(decrypted_raw, prev_block)
        plaintext_blocks.append(plain_block)
        block_steps.append(
            {
                "block_index": i,
                "ciphertext_block": block,
                "decrypted_raw": decrypted_raw,
                "prev_block": prev_block,
                "plaintext_block": plain_block,
                "steps": result["steps"],
                "key_steps": result["key_steps"],
            }
        )
        prev_block = block  # bir sonraki için önceki cipher bloğu güncelle

    return {
        "plaintext": blocks_to_text(plaintext_blocks),
        "plaintext_blocks": plaintext_blocks,
        "block_steps": block_steps,
    }
