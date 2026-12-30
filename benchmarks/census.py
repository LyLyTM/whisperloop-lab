"""In các bảng kiểm chứng chính xác từ số liệu abstract arXiv:2612.44174."""
from fractions import Fraction

from whisperloop_lab import (
    ATTEMPTS_AFTER, ATTEMPTS_BEFORE, CER_AFTER, CER_BEFORE, LANGUAGES,
    attempts_reduction, byte_compression_ratio, cer_change,
    concentrated_savings, implied_improver_gain, outcome_shares,
    pattern_compression_ratio, sign_test_p, swap_example,
)


def pct(fr):
    return f"{float(fr) * 100:.2f}%"


def main():
    saved, frac = attempts_reduction()
    drop, rel = cer_change()
    print("== Lần thử giải mã ==")
    print(f"{ATTEMPTS_BEFORE} -> {ATTEMPTS_AFTER}: giảm {saved} "
          f"({frac} = {pct(frac)}); trung bình/ngôn ngữ "
          f"{float(Fraction(ATTEMPTS_BEFORE, LANGUAGES)):.2f} -> "
          f"{float(Fraction(ATTEMPTS_AFTER, LANGUAGES)):.2f}")
    print(f"Toàn bộ tiết kiệm nằm ở 9 ngôn ngữ không hòa: "
          f"{concentrated_savings()} ~ {float(concentrated_savings()):.2f}/ngôn ngữ")
    print("\n== CER trung bình ==")
    print(f"{float(CER_BEFORE):.2f}% -> {float(CER_AFTER):.2f}%: "
          f"-{float(drop):.2f} điểm, tương đối {rel} = {pct(rel)}")
    print(f"Cận dưới cải thiện trung bình mỗi ngôn ngữ thắng (nếu trung "
          f"bình trên 17 ngôn ngữ, 8 hòa không đổi): "
          f"{implied_improver_gain()} ~ {float(implied_improver_gain()):.2f} điểm")
    print("\n== Kết quả theo ngôn ngữ ==")
    for name, share in outcome_shares().items():
        print(f"{name}: {share} = {pct(share)}")
    print(f"Sign test 6 thắng/3 thua: p một phía = {sign_test_p()} "
          f"~ {float(sign_test_p()):.4f}")
    print("\n== Hoán đổi hai chữ bằng tần suất ==")
    text, swapped = swap_example()
    print(f"byte ratio: {byte_compression_ratio(text)} vs "
          f"{byte_compression_ratio(swapped)} "
          f"(~{float(byte_compression_ratio(text)):.2f} vs "
          f"~{float(byte_compression_ratio(swapped)):.2f})")
    print(f"pattern ratio: {pattern_compression_ratio(text)} vs "
          f"{pattern_compression_ratio(swapped)} (bằng nhau)")


if __name__ == "__main__":
    main()
