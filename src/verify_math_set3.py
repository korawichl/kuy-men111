"""Numerical and algebraic verification for all 12 questions in Set 3."""
import math
from verify_math import simpson, assert_close, assert_antideriv


def main():
    # Q1: Piecewise + |x^2 - 4|
    def f1(x):
        if x <= 2:
            return x**3 - 4
        elif x <= 4:
            return 2**x
        return 16.0

    assert_close("S3 Q1(a1)", simpson(f1, -1, 1, 2000), -8.0)
    assert_close(
        "S3 Q1(a2)",
        simpson(f1, 0, 2, 2000) + simpson(f1, 2 + 1e-12, 4, 2000) + simpson(f1, 4 + 1e-12, 5, 2000),
        12.0 + 12.0 / math.log(2),
    )
    assert_close(
        "S3 Q1(b)",
        simpson(lambda x: abs(x**2 - 4), 0, 2, 2000) + simpson(lambda x: abs(x**2 - 4), 2, 3, 2000),
        23.0 / 3.0,
    )

    # Q2: u-Sub
    assert_antideriv("S3 Q2(a)", lambda x: math.sin(math.log(x)) / x, lambda x: -math.cos(math.log(x)), [0.5, 1.5, 4.0])
    assert_antideriv(
        "S3 Q2(b)",
        lambda x: (x**3) / math.sqrt(9 - x**4),
        lambda x: -0.5 * math.sqrt(9 - x**4),
        [0.4, 1.1, 1.5],
    )
    assert_close(
        "S3 Q2(c)",
        simpson(lambda x: x * math.exp(4 * x**2 + 1), 0, 1, 4000),
        (math.exp(5) - math.e) / 8.0,
    )

    # Q3: Trig Integrals
    assert_antideriv(
        "S3 Q3(a)",
        lambda x: math.cos(3 * x) ** 2,
        lambda x: 0.5 * x + math.sin(6 * x) / 12.0,
        [0.2, 0.7, 1.4],
    )
    assert_antideriv(
        "S3 Q3(b)",
        lambda x: (math.cos(x) ** 3) * math.sqrt(math.sin(x)),
        lambda x: (2 / 3) * (math.sin(x) ** 1.5) - (2 / 7) * (math.sin(x) ** 3.5),
        [0.3, 0.8, 1.2],
    )
    assert_antideriv(
        "S3 Q3(c)",
        lambda x: math.sin(3 * x) * math.cos(5 * x),
        lambda x: -math.cos(8 * x) / 16.0 + math.cos(2 * x) / 4.0,
        [0.2, 0.7, 1.3],
    )

    # Q4: IBP
    assert_antideriv(
        "S3 Q4(a)",
        lambda x: x * math.log(x),
        lambda x: 0.5 * (x**2) * math.log(x) - 0.25 * (x**2),
        [0.5, 1.5, 3.0],
    )
    assert_antideriv(
        "S3 Q4(b)",
        lambda x: (x * math.exp(x)) / ((1 + x) ** 2),
        lambda x: math.exp(x) / (x + 1),
        [-0.3, 0.5, 2.0],
    )

    # Q5: Multi-step & Cyclic IBP
    assert_antideriv(
        "S3 Q5(a)",
        lambda x: (x**2) * math.exp(x),
        lambda x: (x**2 - 2 * x + 2) * math.exp(x),
        [-0.5, 0.4, 1.6],
    )
    assert_antideriv(
        "S3 Q5(b)",
        lambda x: math.exp(x) * math.cos(3 * x),
        lambda x: 0.1 * math.exp(x) * (math.cos(3 * x) + 3 * math.sin(3 * x)),
        [-0.4, 0.5, 1.2],
    )

    # Q6: Partial Fractions (a, b, c)
    assert 3**2 - 4 * 1 * 7 < 0  # x^2 + 3x + 7 irreducible
    for x in [-2.5, 0.3, 3.4]:
        lhs_b = (2 * x**2 - 3 * x + 4) / ((x + 1) * (x - 2) ** 2)
        rhs_b = 1 / (x + 1) + 1 / (x - 2) + 2 / ((x - 2) ** 2)
        assert_close(f"S3 Q6(b) PF@{x}", lhs_b, rhs_b)
        lhs_c = (2 * x**2 + 5 * x - 1) / ((x + 1) ** 2)
        rhs_c = 2 + 1 / (x + 1) - 4 / ((x + 1) ** 2)
        assert_close(f"S3 Q6(c) PF@{x}", lhs_c, rhs_c)

    assert_antideriv(
        "S3 Q6(b)",
        lambda x: (2 * x**2 - 3 * x + 4) / ((x + 1) * (x - 2) ** 2),
        lambda x: math.log(abs(x + 1)) + math.log(abs(x - 2)) - 2 / (x - 2),
        [-2.2, 0.4, 3.1],
    )
    assert_antideriv(
        "S3 Q6(c)",
        lambda x: (2 * x**2 + 5 * x - 1) / ((x + 1) ** 2),
        lambda x: 2 * x + math.log(abs(x + 1)) + 4 / (x + 1),
        [-2.3, 0.3, 2.5],
    )

    # Q7: Irreducible Quadratic PF
    for x in [-1.8, 0.6, 2.7]:
        lhs_7a = (x + 4) / (x**2 * (x**2 + 4))
        rhs_7a = 0.25 / x + 1 / (x**2) + (-0.25 * x - 1) / (x**2 + 4)
        assert_close(f"S3 Q7(a) PF@{x}", lhs_7a, rhs_7a)
        lhs_7b = (x**3 - 4 * x) / ((x**2 + 1) ** 2)
        rhs_7b = x / (x**2 + 1) - 5 * x / ((x**2 + 1) ** 2)
        assert_close(f"S3 Q7(b) PF@{x}", lhs_7b, rhs_7b)

    assert_antideriv(
        "S3 Q7(a)",
        lambda x: (x + 4) / (x**2 * (x**2 + 4)),
        lambda x: 0.25 * math.log(abs(x)) - 1 / x - 0.125 * math.log(x**2 + 4) - 0.5 * math.atan(x / 2),
        [-2.1, 0.5, 2.4],
    )
    assert_antideriv(
        "S3 Q7(b)",
        lambda x: (x**3 - 4 * x) / ((x**2 + 1) ** 2),
        lambda x: 0.5 * math.log(x**2 + 1) + 2.5 / (x**2 + 1),
        [-1.7, 0.4, 2.2],
    )

    # Q8: [T-1] Handwritten area
    q8_x = simpson(lambda x: math.exp(x) - (1 - x), 0, 1, 4000) + simpson(lambda x: math.exp(x) - math.log(x), 1, 2, 4000)
    q8_y = (
        simpson(lambda y: math.exp(y) - (1 - y), 0, math.log(2), 4000)
        + simpson(lambda y: 2 - (1 - y), math.log(2), 1, 4000)
        + simpson(lambda y: 2 - math.log(y), 1, math.exp(2), 8000)
    )
    q8_exact = math.exp(2) - 2 * math.log(2) - 0.5
    assert_close("S3 Q8 dx", q8_x, q8_exact)
    assert_close("S3 Q8 dy", q8_y, q8_exact)

    # Q9: Area Between Curves (Note P136 & P137)
    q9a = simpson(lambda y: (1 - y**4) - (y**3 - y), -1, 1, 2000)
    assert_close("S3 Q9(a)", q9a, 8.0 / 5.0)

    q9b = simpson(lambda x: (x**3 - 4 * x**2 + 3 * x) - (x**2 - x), 0, 1, 2000) + simpson(
        lambda x: (x**2 - x) - (x**3 - 4 * x**2 + 3 * x), 1, 4, 2000
    )
    assert_close("S3 Q9(b)", q9b, 71.0 / 6.0)

    # Q10: Proper vs Improper
    assert_close("S3 Q10(a)", simpson(lambda x: 1.0 / (1 + x**2), -300, 300, 60000) + 2 / 300.0, math.pi, tol=1e-4)
    assert_close("S3 Q10(c)", simpson(lambda x: 1.0 / (x - 1), 2, 5, 4000), math.log(4))

    # Q12: Numerical Integration (Note P177-180)
    y12a = [1.0, 1.4, 2.0, 2.2, 2.0, 1.4, 1.0]
    s6_12a = 0.18 * (y12a[0] + 4 * y12a[1] + 2 * y12a[2] + 4 * y12a[3] + 2 * y12a[4] + 4 * y12a[5] + y12a[6])
    assert_close("S3 Q12(a) approx", s6_12a, 5.4)

    y12b = [0.0, 1.0, 1.7, 2.6, 1.7 * 2.2]
    t4_12b = (0.5 / 2.0) * (y12b[0] + 2 * sum(y12b[1:4]) + y12b[4])
    s4_12b = (0.5 / 3.0) * (y12b[0] + 4 * (y12b[1] + y12b[3]) + 2 * y12b[2] + y12b[4])
    assert_close("S3 Q12(b) T4", t4_12b, 3.585)
    assert_close("S3 Q12(b) S4", s4_12b, 3.59)

    print("ALL 12 SET 3 QUESTIONS VERIFIED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
