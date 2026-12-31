"""Automated test suite for Experimental Mathematics (Chapters 01-60).

Runs with Python's built-in unittest (no external dependencies required)
and is also compatible with pytest:
    python3 -m unittest discover -s tests -v
"""
from __future__ import annotations

import ast
import importlib.util
import math
import pathlib
import unittest
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load_chapter(num: int):
    path = ROOT / "codes" / f"chapter_{num:02d}.py"
    spec = importlib.util.spec_from_file_location(f"chapter_{num:02d}", path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestRepositoryCompleteness(unittest.TestCase):
    def test_all_60_chapters_exist(self) -> None:
        for i in range(1, 61):
            p = ROOT / "chapters" / f"chapter_{i:02d}.tex"
            self.assertTrue(p.exists(), f"Missing {p}")
            self.assertGreater(len(p.read_text(encoding="utf-8").splitlines()), 25)

    def test_all_60_scripts_parse(self) -> None:
        for i in range(1, 61):
            p = ROOT / "codes" / f"chapter_{i:02d}.py"
            self.assertTrue(p.exists(), f"Missing {p}")
            ast.parse(p.read_text(encoding="utf-8"), filename=str(p))


class TestMathematicalInvariants(unittest.TestCase):
    def test_ch03_euler_polynomial_first_failure(self) -> None:
        m = load_chapter(3)
        prime_count, composites = m.analyze_polynomial(45)
        self.assertEqual(composites[0][0], 40)
        self.assertEqual(composites[0][1], 1681)
        self.assertEqual(prime_count, 43)

    def test_ch04_goldbach_other_counterexamples(self) -> None:
        m = load_chapter(4)
        self.assertEqual(m.find_goldbach_other_counterexamples(6000), [5777, 5993])

    def test_ch06_nicomachus_and_harmonic(self) -> None:
        m = load_chapter(6)
        self.assertTrue(m.verify_sum_of_cubes(50))
        self.assertEqual(m.harmonic(5), Fraction(137, 60))

    def test_ch10_interval_sqrt2(self) -> None:
        m = load_chapter(10)
        iv = m.enclose_sqrt2(12)
        self.assertTrue((iv * iv).contains(Fraction(2)))

    def test_ch15_bbp_hex_digits(self) -> None:
        m = load_chapter(15)
        digits = "".join(m.pi_hex_digit(d) for d in range(8))
        self.assertEqual(digits, "243F6A88")

    def test_ch21_prime_count(self) -> None:
        m = load_chapter(21)
        self.assertEqual(len(m.sieve_primes(1000)), 168)

    def test_ch22_carmichael(self) -> None:
        m = load_chapter(22)
        self.assertTrue(m.is_carmichael(561))
        self.assertFalse(m.is_carmichael(15))

    def test_ch24_collatz_27(self) -> None:
        m = load_chapter(24)
        self.assertEqual(m.collatz_stats(27), (111, 9232))

    def test_ch28_partitions_ramanujan(self) -> None:
        m = load_chapter(28)
        p = m.partitions(60)
        self.assertEqual(p[60], 966467)
        for n in range(4, 61, 5):
            self.assertEqual(p[n] % 5, 0)

    def test_ch30_ramsey_witness(self) -> None:
        m = load_chapter(30)
        c5 = {tuple(sorted((i, (i + 1) % 5))) for i in range(5)}
        self.assertFalse(m.has_monochromatic_triangle(5, c5))

    def test_ch52_n_queens(self) -> None:
        m = load_chapter(52)
        self.assertEqual(m.solve_n_queens(8), 92)

    def test_ch53_dpll_php32(self) -> None:
        m = load_chapter(53)
        def v(p: int, h: int) -> int:
            return p * 2 + h + 1
        php = [(v(p, 0), v(p, 1)) for p in range(3)]
        for h in range(2):
            for p1 in range(3):
                for p2 in range(p1 + 1, 3):
                    php.append((-v(p1, h), -v(p2, h)))
        self.assertIsNone(m.dpll(php))


if __name__ == "__main__":
    unittest.main()
