"""Kiểm chứng số học chính xác cho arXiv:2612.44174 (Whisper repetition).

Chỉ dùng thư viện chuẩn. Mọi tỉ lệ công bố được giữ dạng Fraction để
không mất mát do làm tròn thập phân.
"""
import zlib
from fractions import Fraction
from math import comb

# --- Số liệu công bố trong abstract ---
LANGUAGES = 17
ATTEMPTS_BEFORE = 682
ATTEMPTS_AFTER = 488
CER_BEFORE = Fraction(3060, 100)   # 30.60%
CER_AFTER = Fraction(2733, 100)    # 27.33%
IMPROVED, TIED, WORSENED = 6, 8, 3


def attempts_reduction():
    """(số lần thử giảm, tỉ lệ giảm) chính xác."""
    saved = ATTEMPTS_BEFORE - ATTEMPTS_AFTER
    return saved, Fraction(saved, ATTEMPTS_BEFORE)


def cer_change():
    """(giảm tuyệt đối điểm %, giảm tương đối) chính xác."""
    drop = CER_BEFORE - CER_AFTER
    return drop, drop / CER_BEFORE


def outcome_shares():
    return {
        "improved": Fraction(IMPROVED, LANGUAGES),
        "tied": Fraction(TIED, LANGUAGES),
        "worsened": Fraction(WORSENED, LANGUAGES),
    }


def sign_test_p():
    """p một phía của sign test 6 thắng / 3 thua trên 9 ngôn ngữ không hòa."""
    n = IMPROVED + WORSENED
    return Fraction(sum(comb(n, k) for k in range(IMPROVED, n + 1)), 2 ** n)


def concentrated_savings():
    """8 ngôn ngữ hòa có hai kiểm tra trùng khớp mọi lần thử nên số lần
    thử ở đó không đổi: toàn bộ 194 lần thử tiết kiệm nằm ở 9 ngôn ngữ
    còn lại. Trả về trung bình tiết kiệm mỗi ngôn ngữ không hòa."""
    saved, _ = attempts_reduction()
    return Fraction(saved, IMPROVED + WORSENED)


def implied_improver_gain():
    """Nếu CER trung bình là trung bình trên 17 ngôn ngữ và 8 ngôn ngữ hòa
    có CER không đổi, tổng cải thiện ròng 17*3,27 điểm nằm ở 9 ngôn ngữ
    đổi khác; 3 ngôn ngữ xấu đi nên 6 ngôn ngữ cải thiện phải gánh hơn
    tổng đó. Trả về cận dưới trung bình mỗi ngôn ngữ cải thiện."""
    drop, _ = cer_change()
    return LANGUAGES * drop / IMPROVED


# --- Kiểm tra lặp: byte vs mẫu ký tự chuẩn hóa ---

def byte_compression_ratio(text):
    """Tỉ lệ nén kiểu Whisper gốc: nén byte UTF-8 của transcript."""
    raw = text.encode("utf-8")
    return Fraction(len(raw), len(zlib.compress(raw)))


def canonical_pattern(text):
    """Đánh số mỗi ký tự phân biệt theo thứ tự xuất hiện đầu tiên.

    Bất biến dưới mọi phép đổi nhãn song ánh: hoán đổi hai chữ cái bất kỳ
    cho cùng một dãy số.
    """
    ids = {}
    out = []
    for ch in text:
        if ch not in ids:
            ids[ch] = len(ids)
        out.append(ids[ch])
    return tuple(out)


def pattern_compression_ratio(text):
    """Nén dãy số chuẩn hóa (mỗi số một byte khi < 256 ký tự phân biệt)."""
    pat = canonical_pattern(text)
    raw = bytes(pat)
    return Fraction(len(raw), len(zlib.compress(raw)))


def half_ratios(text):
    """Kiểm tra từng nửa để bắt vòng lặp ngắn (theo abstract)."""
    mid = len(text) // 2
    return pattern_compression_ratio(text[:mid]), pattern_compression_ratio(text[mid:])


def swap_example():
    """Ví dụ hoán đổi hai chữ xuất hiện bằng nhau làm đảo tỉ lệ nén byte
    trong khi mẫu chuẩn hóa không đổi. 'a' là 1 byte UTF-8, 'à' là 2 byte;
    mỗi chữ xuất hiện đúng 56 lần."""
    pattern = "aabbbabbaaabba" * 8
    text = pattern.replace("b", "à")
    swapped = text.translate(str.maketrans({"a": "à", "à": "a"}))
    return text, swapped
