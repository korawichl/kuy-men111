import math
import sys

def simpson(f, a, b, n=10000):
    if n % 2 == 1:
        n += 1
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4 if i % 2 == 1 else 2) * f(a + i * h)
    return s * h / 3.0

def deriv(F, x, h=1e-6):
    return (F(x + h) - F(x - h)) / (2.0 * h)

def assert_close(name, a, b, tol=1e-7):
    err = abs(a - b)
    scale = max(1.0, abs(b))
    if err > tol * scale:
        raise AssertionError(f"{name}: expected {b}, got {a} (err={err}, rel={err/scale})")

def assert_antideriv(name, f, F, pts):
    for x in pts:
        assert_close(f"{name}@{x}", deriv(F, x), f(x), tol=1e-5)

def main():
    # --- SET 1 ---
    # Q1
    assert_antideriv("S1 Q1(1)", lambda x: x**2026, lambda x: x**2027 / 2027, [0.5, 0.9, 0.995])
    assert_antideriv("S1 Q1(2)", lambda x: x**-0.01, lambda x: x**0.99 / 0.99, [0.5, 2.0])
    assert_antideriv("S1 Q1(3)", lambda t: t**math.pi, lambda t: t**(math.pi + 1) / (math.pi + 1), [0.5, 1.7])
    assert_antideriv("S1 Q1(4)", lambda x: x**(-1/5), lambda x: 5/4 * x**(4/5), [0.5, 2.5])
    assert_antideriv("S1 Q1(5)", lambda x: 1/x, lambda x: math.log(abs(x)), [-2.3, 0.7, 3.1])

    # Q2
    def f2(x):
        if x <= 2:
            return x**3 - 4
        elif x <= 4:
            return 2**x
        return 16.0
    assert_close("S1 Q2(a1)", simpson(f2, -1, 1, 2000), -8.0)
    assert_close("S1 Q2(a2)",
                 simpson(f2, 0, 2, 2000) + simpson(f2, 2 + 1e-12, 4, 2000) + simpson(f2, 4 + 1e-12, 5, 2000),
                 12.0 + 12.0 / math.log(2))
    assert_close("S1 Q2(b)", simpson(lambda x: abs(x**2 - 4), 0, 2, 2000) + simpson(lambda x: abs(x**2 - 4), 2, 3, 2000), 23.0 / 3.0)

    # Q3
    assert_antideriv("S1 Q3(a)", lambda x: math.exp(5*x) * (7 + math.exp(5*x))**99,
                     lambda x: (7 + math.exp(5*x))**100 / 500.0, [-0.5, 0.0, 0.2])
    assert_antideriv("S1 Q3(b)", lambda x: 1.0 / (math.sqrt(x) * (1 + math.sqrt(x))**3),
                     lambda x: -1.0 / (1 + math.sqrt(x))**2, [0.4, 1.5, 3.0])

    # Q4
    assert_antideriv("S1 Q4(a)", lambda x: (3*x + 4) / (x**2 - 3*x + 2),
                     lambda x: -7*math.log(abs(x - 1)) + 10*math.log(abs(x - 2)), [0.3, 1.4, 3.2])
    assert_antideriv("S1 Q4(b)", lambda x: math.exp(x) * math.sin(x),
                     lambda x: 0.5 * math.exp(x) * (math.sin(x) - math.cos(x)), [-1.0, 0.5, 2.0])

    # Q5 ([T-1])
    s1_q5_x = simpson(lambda x: math.exp(x) - (1 - x), 0, 1, 4000) + simpson(lambda x: math.exp(x) - math.log(x), 1, 2, 4000)
    s1_q5_y = (simpson(lambda y: math.exp(y) - (1 - y), 0, math.log(2), 4000)
               + simpson(lambda y: 2 - (1 - y), math.log(2), 1, 4000)
               + simpson(lambda y: 2 - math.log(y), 1, math.exp(2), 8000))
    s1_q5_exact = math.exp(2) - 2*math.log(2) - 0.5
    assert_close("S1 Q5 x vs exact", s1_q5_x, s1_q5_exact)
    assert_close("S1 Q5 y vs exact", s1_q5_y, s1_q5_exact)

    # Q6
    assert_close("S1 Q6", simpson(lambda x: (x**3 + x) * math.exp(x**4 + 2*x**2 + 1), 0, 1, 4000), (math.exp(4) - math.e) / 4.0)

    # Q7
    assert_antideriv("S1 Q7", lambda x: (math.cos(x)**5) * math.sqrt(math.sin(x)),
                     lambda x: (2/3)*math.sin(x)**1.5 - (4/7)*math.sin(x)**3.5 + (2/11)*math.sin(x)**5.5, [0.3, 0.8, 1.2])

    # Q8
    assert_close("S1 Q8", simpson(lambda x: math.sin(5*x)*math.cos(3*x), 0, math.pi/2, 4000), 0.5)

    # Q9
    f9 = lambda x: 4.0 / (1.0 + x**2)
    h9 = 0.25
    pts9 = [0, 0.25, 0.5, 0.75, 1.0]
    vals9 = [f9(x) for x in pts9]
    T4_9 = (h9 / 2) * (vals9[0] + 2*(vals9[1] + vals9[2] + vals9[3]) + vals9[4])
    S4_9 = (h9 / 3) * (vals9[0] + 4*vals9[1] + 2*vals9[2] + 4*vals9[3] + vals9[4])
    assert_close("S1 Q9 T4", T4_9, 3.1311764705882354)
    assert_close("S1 Q9 S4", S4_9, 3.1415686274509804)
    assert_close("S1 Q9 Exact", simpson(f9, 0, 1, 4000), math.pi)

    # Q10
    assert_antideriv("S1 Q10(a) antideriv", lambda x: 1.0 / (x * math.log(x)**2), lambda x: -1.0 / math.log(x), [2.5, 10.0])
    assert_close("S1 Q10(a) tail", simpson(lambda u: 1.0 / (u**2), math.log(2), math.log(1e4), 4000), 1.0 / math.log(2) - 1.0 / math.log(1e4))
    # Q10(b): subst u = 4 - x -> int_0^4 u^(-1/2) du = 4
    assert_antideriv("S1 Q10(b) antideriv", lambda x: 1.0 / math.sqrt(4 - x), lambda x: -2.0 * math.sqrt(4 - x), [0.5, 2.5, 3.8])

    # Q11 (Tutorial originals)
    assert_close("S1 Q11(a)", simpson(lambda x: x * math.exp(4*x**2 + 1), 0, 1, 4000), (math.exp(5) - math.e) / 8.0)
    assert_antideriv("S1 Q11(b)", lambda x: (math.cos(x)**3) * math.sqrt(math.sin(x)),
                     lambda x: (2/3)*math.sin(x)**1.5 - (2/7)*math.sin(x)**3.5, [0.3, 0.8, 1.2])
    assert_antideriv("S1 Q11(c)", lambda x: math.sin(3*x)*math.cos(5*x),
                     lambda x: -math.cos(8*x)/16.0 + math.cos(2*x)/4.0, [0.2, 0.7, 1.3])

    # Q12 (Tutorial [T-1]-style)
    s1_q12_x = simpson(lambda x: (x**2 + 1) - (1 - x), 0, 1, 2000) + simpson(lambda x: (x**2 + 1) - (x - 1)/2.0, 1, 2, 2000)
    s1_q12_y = (simpson(lambda y: (2*y + 1) - (1 - y), 0, 0.5, 2000)
                + simpson(lambda y: 2 - (1 - y), 0.5, 1, 2000)
                + simpson(lambda y: 2 - math.sqrt(y - 1), 1, 5, 4000))
    assert_close("S1 Q12 x", s1_q12_x, 47.0 / 12.0)
    assert_close("S1 Q12 y", s1_q12_y, 47.0 / 12.0, tol=1e-5)

    # --- SET 2 ---
    # Q1
    assert_antideriv("S2 Q1(a)", lambda x: x / ((x + 2)**(1/3)),
                     lambda x: 0.6*(x + 2)**(5/3) - 3.0*(x + 2)**(2/3), [-1.2, 0.5, 3.0])
    assert_antideriv("S2 Q1(b)", lambda x: x**2 / (x**2 + 9),
                     lambda x: x - 3.0*math.atan(x / 3.0), [-2.0, 0.5, 4.0])

    # Q2
    assert_antideriv("S2 Q2", lambda x: (x**3) * math.sin(x),
                     lambda x: -(x**3)*math.cos(x) + 3*(x**2)*math.sin(x) + 6*x*math.cos(x) - 6*math.sin(x), [0.3, 1.1, 2.2])

    # Q3
    assert_antideriv("S2 Q3", lambda x: math.sqrt(math.sin(x)) / (math.tan(x)**3),
                     lambda x: -2.0 / (3.0 * (math.sin(x)**1.5)) - 2.0 * math.sqrt(math.sin(x)), [0.4, 0.9, 1.3])

    # Q4
    s2_q4_x = simpson(lambda x: math.exp(x) - (1 - x), 0, 1, 4000) + simpson(lambda x: math.exp(x) - math.log(x), 1, math.e, 4000)
    s2_q4_y = simpson(lambda y: math.exp(y) - (1 - y), 0, 1, 4000) + simpson(lambda y: math.e - math.log(y), 1, math.exp(math.e), 12000)
    s2_q4_exact = math.exp(math.e) - 2.5
    assert_close("S2 Q4 x", s2_q4_x, s2_q4_exact)
    assert_close("S2 Q4 y", s2_q4_y, s2_q4_exact)

    # Q5
    assert_close("S2 Q5", simpson(lambda x: (x + math.atan(x)) / (1 + x**2), 0, 1, 4000), 0.5*math.log(2) + (math.pi**2)/32.0)

    # Q6
    assert_close("S2 Q6", simpson(lambda x: (x**2 + 3*x + 4)/(x**2 - 3*x + 2), 3, 4, 4000), 1 + 22*math.log(2) - 8*math.log(3))

    # Q7
    assert_close("S2 Q7(a)", simpson(lambda x: (x**2)*math.log(x), 1, math.e, 4000), (2*math.exp(3) + 1) / 9.0)
    assert_antideriv("S2 Q7(b)", lambda x: x * math.atan(x),
                     lambda x: 0.5*(x**2 + 1)*math.atan(x) - 0.5*x, [-1.5, 0.4, 2.0])

    # Q8
    pts8 = [1.0, 1.25, 1.5, 1.75, 2.0]
    vals8 = [1.0/x for x in pts8]
    T4_8 = (0.25/2) * (vals8[0] + 2*sum(vals8[1:4]) + vals8[4])
    S4_8 = (0.25/3) * (vals8[0] + 4*vals8[1] + 2*vals8[2] + 4*vals8[3] + vals8[4])
    assert_close("S2 Q8(a) T4", T4_8, 1171/1680)
    assert_close("S2 Q8(a) S4", S4_8, 1747/2520)
    d8 = [0, 1.8, 2.6, 3.1, 2.4, 1.2, 0]
    T6_8 = (2/2) * (d8[0] + 2*sum(d8[1:6]) + d8[6])
    S6_8 = (2/3) * (d8[0] + 4*d8[1] + 2*d8[2] + 4*d8[3] + 2*d8[4] + 4*d8[5] + d8[6])
    assert_close("S2 Q8(b) T6", T6_8, 22.2)
    assert_close("S2 Q8(b) S6", S6_8, 68.8 / 3.0)

    # Q9
    assert_close("S2 Q9(a)", simpson(lambda x: 1.0/(x**2 + 4), -200, 200, 40000) + 2*(1.0/200), math.pi / 2.0, tol=1e-4)
    assert_close("S2 Q9(b)", simpson(lambda x: x * math.exp(-2*x), 0, 30, 8000), 0.25)

    # Q10
    s2_q10_y = simpson(lambda y: (y + 2) - y**2, 0, 2, 2000)
    s2_q10_x = simpson(lambda x: math.sqrt(x), 0, 2, 4000) + simpson(lambda x: math.sqrt(x) - (x - 2), 2, 4, 4000)
    assert_close("S2 Q10 y", s2_q10_y, 10.0 / 3.0)
    assert_close("S2 Q10 x", s2_q10_x, 10.0 / 3.0, tol=1e-5)

    # Q11 (Tutorial additions)
    assert_antideriv("S2 Q11(a)", lambda x: (2*x + 5) / (x**2 + 2*x + 5),
                     lambda x: math.log(x**2 + 2*x + 5) + 1.5*math.atan((x + 1)/2.0), [-2.0, 0.3, 1.5])
    assert_antideriv("S2 Q11(b)", lambda x: (x + 3) / ((x - 1)*(x + 1)**2),
                     lambda x: math.log(abs((x - 1)/(x + 1))) + 1.0/(x + 1), [-2.5, 0.2, 2.5])

    # Q12 (Tutorial [T-1]-style)
    s2_q12_x = simpson(lambda x: 2 - x, 0, 1, 2000) + simpson(lambda x: math.exp(x - 1), 1, 2, 2000)
    s2_q12_y = (simpson(lambda y: 2.0, 0, 1, 2000)
                + simpson(lambda y: (2 - y) + (2 - (1 + math.log(y))), 1, 2, 2000)
                + simpson(lambda y: 2 - (1 + math.log(y)), 2, math.e, 2000))
    assert_close("S2 Q12 x", s2_q12_x, math.e + 0.5)
    assert_close("S2 Q12 y", s2_q12_y, math.e + 0.5)

    print("ALL 24 QUESTIONS VERIFIED SUCCESSFULLY!")

if __name__ == "__main__":
    main()
