import unittest
from fractions import Fraction

from whisperloop_lab import (
    ATTEMPTS_AFTER, ATTEMPTS_BEFORE, CER_AFTER, CER_BEFORE, LANGUAGES,
    attempts_reduction, byte_compression_ratio, canonical_pattern,
    cer_change, concentrated_savings, half_ratios, implied_improver_gain,
    outcome_shares, pattern_compression_ratio, sign_test_p, swap_example,
)


class TestPublishedNumbers(unittest.TestCase):
    def test_attempts(self):
        saved, frac = attempts_reduction()
        self.assertEqual(saved, 194)
        self.assertEqual(frac, Fraction(97, 341))
        self.assertAlmostEqual(float(frac), 0.2845, places=3)

    def test_cer(self):
        drop, rel = cer_change()
        self.assertEqual(drop, Fraction(327, 100))
        self.assertEqual(rel, Fraction(109, 1020))
        self.assertAlmostEqual(float(rel), 0.1069, places=3)

    def test_outcomes_sum_to_one(self):
        shares = outcome_shares()
        self.assertEqual(sum(shares.values()), 1)
        self.assertEqual(shares["tied"], Fraction(8, 17))

    def test_sign_test_not_significant(self):
        self.assertEqual(sign_test_p(), Fraction(65, 256))
        self.assertGreater(sign_test_p(), Fraction(1, 20))

    def test_savings_concentrated_in_nine_languages(self):
        self.assertEqual(concentrated_savings(), Fraction(194, 9))
        # Trung bình toàn cục nhỏ hơn hẳn trung bình ở nhóm đổi khác
        self.assertLess(Fraction(194, LANGUAGES), concentrated_savings())

    def test_improver_gain_lower_bound(self):
        bound = implied_improver_gain()
        self.assertEqual(bound, Fraction(17 * 327, 600))
        self.assertGreater(bound, Fraction(9, 1))  # > 9,27 điểm/ngôn ngữ


class TestPatternCheck(unittest.TestCase):
    def test_canonical_invariant_under_relabeling(self):
        text, swapped = swap_example()
        self.assertEqual(canonical_pattern(text), canonical_pattern(swapped))
        self.assertEqual(pattern_compression_ratio(text),
                         pattern_compression_ratio(swapped))

    def test_swap_example_equal_frequency(self):
        text, swapped = swap_example()
        self.assertEqual(text.count("a"), text.count("à"))
        self.assertEqual(text.count("a"), 56)

    def test_byte_ratio_not_invariant(self):
        text, swapped = swap_example()
        self.assertNotEqual(byte_compression_ratio(text),
                            byte_compression_ratio(swapped))
        # Một ngưỡng nằm giữa hai tỉ lệ sẽ đảo quyết định loại bỏ
        lo = min(byte_compression_ratio(text), byte_compression_ratio(swapped))
        hi = max(byte_compression_ratio(text), byte_compression_ratio(swapped))
        self.assertLess(lo, hi)

    def test_loop_scores_high(self):
        loop = "xin chào " * 40
        self.assertGreater(pattern_compression_ratio(loop), 3)

    def test_half_check_catches_short_loop_in_one_half(self):
        text = "một câu bình thường không lặp lại gì cả ở đây " * 2 + "ha " * 60
        first, second = half_ratios(text)
        self.assertGreater(second, first)


if __name__ == "__main__":
    unittest.main()
