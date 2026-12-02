"""Questions and full step-by-step solutions for Set 1 (Tutorial-Based Examination — Updated)."""
from mathml_helpers import (
    math, mrow, mi, mn, mo, mtext, mfrac, msup, msub, msubsup, msqrt, mroot,
    paren, bracket, absval, intg, eval_bar, lim, piecewise, func, trig_pow
)
from svg_diagrams import (
    svg_s1_q5_exam, svg_s1_q5_solution,
    svg_s1_q12_exam, svg_s1_q12_solution,
)

M = lambda inner: math(inner, "inline")
MB = lambda inner: math(inner, "block")

SET1_META = {
    "title": "MTH10102 Exam 3 (Integrals) — ชุดที่ 1: Tutorial-Based Examination",
    "subtitle": "โจทย์ฝึกทำครบ 10 ข้อเดิม + เพิ่มรูปกราฟแนว \"จารย์ฝากมา\" และโจทย์ติวเพิ่มเติม (เฉลยแยกไฟล์)",
    "total_score": 120,
    "time_note": "เวลาแนะนำ 2 ชั่วโมง 30 นาที (12 ข้อ ข้อละ 10 คะแนน รวม 120 คะแนน)",
    "sol_title": "เฉลยละเอียด MTH10102 Exam 3 — ชุดที่ 1 (Updated)",
    "sol_subtitle": "แสดงวิธีทำครบทุกขั้นตอน พร้อมกราฟแบ่งพื้นที่ตามแกน x และแกน y",
}

def get_set1_questions():
    return [
        # ---------------- Q1 ----------------
        {
            "num": 1, "tag": "ORIGINAL", "star": False,
            "source": "หน้า 31 ①–⑤ · 10 คะแนน",
            "lines": 11,
            "prompt": f"""
                <p><strong>(ข้อละ 2 คะแนน)</strong> จงหา</p>
                <p class="subq-row">
                  <span>(1) {M(intg(msup(mi("x"), mn("2026"))))}</span>
                  <span>(2) {M(intg(msup(mi("x"), mrow(mo("−"), mn("0.01")))))}</span>
                  <span>(3) {M(intg(msup(mi("t"), mi("π")), "t"))}</span>
                  <span>(4) {M(intg(mfrac(mrow(mi("d"), mi("x")), mroot(mi("x"), mn("5"))), ""))}</span>
                  <span>(5) {M(intg(paren(mfrac(mn("1"), mi("x")))))}</span>
                </p>
            """,
            "technique": "สูตรพื้นฐานของปฏิยานุพันธ์ (Power Rule & Log Rule)",
            "solution": f"""
                <p>ใช้สูตร {M(intg(msup(mi("x"), mi("n"))) + mo("=") + mfrac(msup(mi("x"), mrow(mi("n"), mo("+"), mn("1"))), mrow(mi("n"), mo("+"), mn("1"))) + mo("+") + mi("C"))} เมื่อ {M(mi("n") + mo("≠") + mo("−") + mn("1"))} และ {M(intg(mfrac(mn("1"), mi("x"))) + mo("=") + func("ln", absval(mi("x"))) + mo("+") + mi("C"))}</p>
                <ol class="sol-list">
                  <li>{M(intg(msup(mi("x"), mn("2026"))) + mo("=") + mfrac(msup(mi("x"), mn("2027")), mn("2027")) + mo("+") + mi("C"))}</li>
                  <li>{M(intg(msup(mi("x"), mrow(mo("−"), mn("0.01")))) + mo("=") + mfrac(msup(mi("x"), mn("0.99")), mn("0.99")) + mo("+") + mi("C") + mo("=") + mfrac(mn("100"), mn("99")) + msup(mi("x"), mfrac(mn("99"), mn("100"))) + mo("+") + mi("C"))}</li>
                  <li>{M(intg(msup(mi("t"), mi("π")), "t") + mo("=") + mfrac(msup(mi("t"), mrow(mi("π"), mo("+"), mn("1"))), mrow(mi("π"), mo("+"), mn("1"))) + mo("+") + mi("C"))}</li>
                  <li>{M(intg(mfrac(mrow(mi("d"), mi("x")), mroot(mi("x"), mn("5"))), "") + mo("=") + intg(msup(mi("x"), mrow(mo("−"), mfrac(mn("1"), mn("5"))))) + mo("=") + mfrac(msup(mi("x"), mfrac(mn("4"), mn("5"))), mfrac(mn("4"), mn("5"))) + mo("+") + mi("C") + mo("=") + mfrac(mn("5"), mn("4")) + msup(mi("x"), mfrac(mn("4"), mn("5"))) + mo("+") + mi("C"))}</li>
                  <li>{M(intg(mfrac(mn("1"), mi("x"))) + mo("=") + func("ln", absval(mi("x"))) + mo("+") + mi("C"))}</li>
                </ol>
            """,
            "answer": "(1) x²⁰²⁷/2027 + C &nbsp;·&nbsp; (2) (100/99)x⁰·⁹⁹ + C &nbsp;·&nbsp; (3) t^(π+1)/(π+1) + C &nbsp;·&nbsp; (4) (5/4)x^(4/5) + C &nbsp;·&nbsp; (5) ln|x| + C",
        },
        # ---------------- Q2 ----------------
        {
            "num": 2, "tag": "ORIGINAL", "star": False,
            "source": "หน้า 24 และ 27–28 · 10 คะแนน",
            "lines": 10,
            "prompt": f"""
                <p>(ก) กำหนด {M(func("f", paren(mi("x"))) + mo("=") + piecewise([
                    (msup(mi("x"), mn("3")) + mo("−") + mn("4"), mi("x") + mo("≤") + mn("2")),
                    (msup(mn("2"), mi("x")), mn("2") + mo("<") + mi("x") + mo("≤") + mn("4")),
                    (mn("16"), mi("x") + mo(">") + mn("4")),
                ]))} &nbsp; จงหา {M(intg(func("f", paren(mi("x"))), "x", mo("−") + mn("1"), mn("1")))} (2 คะแนน) และ {M(intg(func("f", paren(mi("x"))), "x", mn("0"), mn("5")))} (4 คะแนน)</p>
                <p>(ข) จงหา {M(intg(absval(msup(mi("x"), mn("2")) + mo("−") + mn("4")), "x", mn("0"), mn("3")))} (4 คะแนน)</p>
            """,
            "technique": "สมบัติการแบ่งช่วงอินทิกรัลจำกัดเขต และค่าสัมบูรณ์",
            "solution": f"""
                <p><strong>(ก) ส่วนที่ 1:</strong> บนช่วง {M(bracket(mo("−") + mn("1") + mo(",") + mn("1")))} เงื่อนไขคือ {M(mi("x") + mo("≤") + mn("2"))} ดังนั้น {M(func("f", paren(mi("x"))) + mo("=") + msup(mi("x"), mn("3")) + mo("−") + mn("4"))}</p>
                <div class="math-block">{MB(
                    intg(func("f", paren(mi("x"))), "x", mo("−") + mn("1"), mn("1")) + mo("=")
                    + intg(paren(msup(mi("x"), mn("3")) + mo("−") + mn("4")), "x", mo("−") + mn("1"), mn("1")) + mo("=")
                    + eval_bar(mfrac(msup(mi("x"), mn("4")), mn("4")) + mo("−") + mn("4") + mi("x"), mo("−") + mn("1"), mn("1"))
                    + mo("=") + paren(mfrac(mn("1"), mn("4")) + mo("−") + mn("4")) + mo("−") + paren(mfrac(mn("1"), mn("4")) + mo("+") + mn("4")) + mo("=") + mo("−") + mn("8")
                )}</div>
                <p><strong>(ก) ส่วนที่ 2:</strong> แบ่งช่วง {M(bracket(mn("0") + mo(",") + mn("5")))} ที่จุดเปลี่ยนสูตร {M(mi("x") + mo("=") + mn("2"))} และ {M(mi("x") + mo("=") + mn("4"))}</p>
                <div class="math-block">{MB(
                    intg(func("f", paren(mi("x"))), "x", mn("0"), mn("5")) + mo("=")
                    + intg(paren(msup(mi("x"), mn("3")) + mo("−") + mn("4")), "x", mn("0"), mn("2")) + mo("+")
                    + intg(msup(mn("2"), mi("x")), "x", mn("2"), mn("4")) + mo("+")
                    + intg(mn("16"), "x", mn("4"), mn("5"))
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + eval_bar(mfrac(msup(mi("x"), mn("4")), mn("4")) + mo("−") + mn("4") + mi("x"), mn("0"), mn("2"))
                    + mo("+") + eval_bar(mfrac(msup(mn("2"), mi("x")), func("ln", mn("2"))), mn("2"), mn("4"))
                    + mo("+") + eval_bar(mn("16") + mi("x"), mn("4"), mn("5"))
                    + mo("=") + paren(mn("4") + mo("−") + mn("8")) + mo("+") + mfrac(mn("16") + mo("−") + mn("4"), func("ln", mn("2"))) + mo("+") + mn("16")
                    + mo("=") + mn("12") + mo("+") + mfrac(mn("12"), func("ln", mn("2")))
                )}</div>
                <p><strong>(ข)</strong> พิจารณาเครื่องหมายของ {M(msup(mi("x"), mn("2")) + mo("−") + mn("4"))} บน {M(bracket(mn("0") + mo(",") + mn("3")))}: เมื่อ {M(mn("0") + mo("≤") + mi("x") + mo("≤") + mn("2"))} จะได้ {M(msup(mi("x"), mn("2")) + mo("−") + mn("4") + mo("≤") + mn("0"))} และเมื่อ {M(mn("2") + mo("<") + mi("x") + mo("≤") + mn("3"))} จะได้ {M(msup(mi("x"), mn("2")) + mo("−") + mn("4") + mo(">") + mn("0"))}</p>
                <div class="math-block">{MB(
                    intg(absval(msup(mi("x"), mn("2")) + mo("−") + mn("4")), "x", mn("0"), mn("3")) + mo("=")
                    + intg(paren(mn("4") + mo("−") + msup(mi("x"), mn("2"))), "x", mn("0"), mn("2")) + mo("+")
                    + intg(paren(msup(mi("x"), mn("2")) + mo("−") + mn("4")), "x", mn("2"), mn("3"))
                    + mo("=") + paren(mn("8") + mo("−") + mfrac(mn("8"), mn("3"))) + mo("+") + paren(paren(mn("9") + mo("−") + mn("12")) + mo("−") + paren(mfrac(mn("8"), mn("3")) + mo("−") + mn("8")))
                    + mo("=") + mfrac(mn("16"), mn("3")) + mo("+") + mfrac(mn("7"), mn("3")) + mo("=") + mfrac(mn("23"), mn("3"))
                )}</div>
            """,
            "answer": f"(ก) {M(mo('−') + mn('8'))} และ {M(mn('12') + mo('+') + mfrac(mn('12'), func('ln', mn('2'))))} &nbsp;·&nbsp; (ข) {M(mfrac(mn('23'), mn('3')))}",
        },
        # ---------------- Q3 ----------------
        {
            "num": 3, "tag": "ORIGINAL", "star": False,
            "source": "หน้า 47 และ 49 · 10 คะแนน",
            "lines": 12,
            "prompt": f"""
                <p><strong>(ข้อละ 5 คะแนน)</strong> จงหา</p>
                <p class="subq-row">
                  <span>(ก) {M(intg(msup(mi("e"), mrow(mn("5") + mi("x"))) + msup(paren(mn("7") + mo("+") + msup(mi("e"), mrow(mn("5") + mi("x")))), mn("99"))))}</span>
                  <span>(ข) {M(intg(mfrac(mrow(mi("d"), mi("x")), mrow(msqrt(mi("x")), msup(paren(mn("1") + mo("+") + msqrt(mi("x"))), mn("3")))), ""))}</span>
                </p>
            """,
            "technique": "การแทนค่าตัวแปร (u-Substitution)",
            "solution": f"""
                <p><strong>(ก)</strong> ให้ {M(mi("u") + mo("=") + mn("7") + mo("+") + msup(mi("e"), mrow(mn("5") + mi("x"))))} จะได้ {M(mi("d") + mi("u") + mo("=") + mn("5") + msup(mi("e"), mrow(mn("5") + mi("x"))) + mi("d") + mi("x"))} หรือ {M(msup(mi("e"), mrow(mn("5") + mi("x"))) + mi("d") + mi("x") + mo("=") + mfrac(mrow(mi("d"), mi("u")), mn("5")))}</p>
                <div class="math-block">{MB(
                    intg(msup(mi("e"), mrow(mn("5") + mi("x"))) + msup(paren(mn("7") + mo("+") + msup(mi("e"), mrow(mn("5") + mi("x")))), mn("99")))
                    + mo("=") + mfrac(mn("1"), mn("5")) + intg(msup(mi("u"), mn("99")), "u")
                    + mo("=") + mfrac(mn("1"), mn("5")) + mo("⋅") + mfrac(msup(mi("u"), mn("100")), mn("100")) + mo("+") + mi("C")
                    + mo("=") + mfrac(msup(paren(mn("7") + mo("+") + msup(mi("e"), mrow(mn("5") + mi("x")))), mn("100")), mn("500")) + mo("+") + mi("C")
                )}</div>
                <p><strong>(ข)</strong> ให้ {M(mi("u") + mo("=") + mn("1") + mo("+") + msqrt(mi("x")))} จะได้ {M(mi("d") + mi("u") + mo("=") + mfrac(mn("1"), mrow(mn("2"), msqrt(mi("x")))) + mi("d") + mi("x"))} นั่นคือ {M(mfrac(mrow(mi("d"), mi("x")), msqrt(mi("x"))) + mo("=") + mn("2") + mi("d") + mi("u"))}</p>
                <div class="math-block">{MB(
                    intg(mfrac(mrow(mi("d"), mi("x")), mrow(msqrt(mi("x")), msup(paren(mn("1") + mo("+") + msqrt(mi("x"))), mn("3")))), "")
                    + mo("=") + mn("2") + intg(msup(mi("u"), mrow(mo("−") + mn("3"))), "u")
                    + mo("=") + mn("2") + mo("⋅") + mfrac(msup(mi("u"), mrow(mo("−") + mn("2"))), mrow(mo("−") + mn("2"))) + mo("+") + mi("C")
                    + mo("=") + mo("−") + mfrac(mn("1"), msup(paren(mn("1") + mo("+") + msqrt(mi("x"))), mn("2"))) + mo("+") + mi("C")
                )}</div>
            """,
            "answer": f"(ก) {M(mfrac(msup(paren(mn('7') + mo('+') + msup(mi('e'), mrow(mn('5') + mi('x')))), mn('100')), mn('500')) + mo('+') + mi('C'))} &nbsp;·&nbsp; (ข) {M(mo('−') + mfrac(mn('1'), msup(paren(mn('1') + mo('+') + msqrt(mi('x'))), mn('2'))) + mo('+') + mi('C'))}",
        },
        # ---------------- Q4 ----------------
        {
            "num": 4, "tag": "ORIGINAL", "star": True,
            "source": "หน้า 36 (ต้นฉบับมีแต่โจทย์ ไม่มีวิธีทำ) · 10 คะแนน",
            "lines": 12,
            "prompt": f"""
                <p><strong>(ข้อละ 5 คะแนน)</strong> จงหา</p>
                <p class="subq-row">
                  <span>(ก) {M(intg(mfrac(mrow(mn("3") + mi("x") + mo("+") + mn("4")), mrow(msup(mi("x"), mn("2")) + mo("−") + mn("3") + mi("x") + mo("+") + mn("2")))))}</span>
                  <span>(ข) {M(intg(msup(mi("e"), mi("x")) + func("sin", mi("x"))))}</span>
                </p>
            """,
            "technique": "(ก) เศษส่วนย่อย (Partial Fractions) &nbsp;·&nbsp; (ข) อินทิกรัลแยกส่วนแบบวนซ้ำ (Integration by Parts 2 รอบ)",
            "solution": f"""
                <p><strong>(ก)</strong> แยกตัวประกอบตัวส่วน: {M(msup(mi("x"), mn("2")) + mo("−") + mn("3") + mi("x") + mo("+") + mn("2") + mo("=") + paren(mi("x") + mo("−") + mn("1")) + paren(mi("x") + mo("−") + mn("2")))}</p>
                <div class="math-block">{MB(
                    mfrac(mrow(mn("3") + mi("x") + mo("+") + mn("4")), mrow(paren(mi("x") + mo("−") + mn("1")) + paren(mi("x") + mo("−") + mn("2"))))
                    + mo("=") + mfrac(mi("A"), mrow(mi("x") + mo("−") + mn("1"))) + mo("+") + mfrac(mi("B"), mrow(mi("x") + mo("−") + mn("2")))
                    + mtext("  ⇒  ") + mn("3") + mi("x") + mo("+") + mn("4") + mo("=") + mi("A") + paren(mi("x") + mo("−") + mn("2")) + mo("+") + mi("B") + paren(mi("x") + mo("−") + mn("1"))
                )}</div>
                <p>แทน {M(mi("x") + mo("=") + mn("1"))} ได้ {M(mn("7") + mo("=") + mo("−") + mi("A") + mtext(" ⇒ ") + mi("A") + mo("=") + mo("−") + mn("7"))} &nbsp;|&nbsp; แทน {M(mi("x") + mo("=") + mn("2"))} ได้ {M(mn("10") + mo("=") + mi("B"))}</p>
                <div class="math-block">{MB(
                    intg(mfrac(mrow(mn("3") + mi("x") + mo("+") + mn("4")), mrow(msup(mi("x"), mn("2")) + mo("−") + mn("3") + mi("x") + mo("+") + mn("2"))))
                    + mo("=") + mo("−") + mn("7") + func("ln", absval(mi("x") + mo("−") + mn("1"))) + mo("+") + mn("10") + func("ln", absval(mi("x") + mo("−") + mn("2"))) + mo("+") + mi("C")
                )}</div>
                <p><strong>(ข)</strong> ให้ {M(mi("I") + mo("=") + intg(msup(mi("e"), mi("x")) + func("sin", mi("x"))))} ใช้ IBP รอบ 1: {M(mi("u") + mo("=") + func("sin", mi("x")) + mo(",") + mi("d") + mi("v") + mo("=") + msup(mi("e"), mi("x")) + mi("d") + mi("x"))}</p>
                <div class="math-block">{MB(
                    mi("I") + mo("=") + msup(mi("e"), mi("x")) + func("sin", mi("x")) + mo("−") + intg(msup(mi("e"), mi("x")) + func("cos", mi("x")))
                )}</div>
                <p>ใช้ IBP รอบ 2 กับ {M(intg(msup(mi("e"), mi("x")) + func("cos", mi("x"))))}: ให้ {M(mi("u") + mo("=") + func("cos", mi("x")) + mo(",") + mi("d") + mi("v") + mo("=") + msup(mi("e"), mi("x")) + mi("d") + mi("x"))}</p>
                <div class="math-block">{MB(
                    mi("I") + mo("=") + msup(mi("e"), mi("x")) + func("sin", mi("x")) + mo("−") + bracket(msup(mi("e"), mi("x")) + func("cos", mi("x")) + mo("+") + intg(msup(mi("e"), mi("x")) + func("sin", mi("x"))))
                    + mo("=") + msup(mi("e"), mi("x")) + paren(func("sin", mi("x")) + mo("−") + func("cos", mi("x"))) + mo("−") + mi("I")
                )}</div>
                <p>ย้ายข้าง {M(mn("2") + mi("I") + mo("=") + msup(mi("e"), mi("x")) + paren(func("sin", mi("x")) + mo("−") + func("cos", mi("x"))))} ดังนั้น {M(mi("I") + mo("=") + mfrac(mn("1"), mn("2")) + msup(mi("e"), mi("x")) + paren(func("sin", mi("x")) + mo("−") + func("cos", mi("x"))) + mo("+") + mi("C"))}</p>
            """,
            "answer": f"(ก) {M(mo('−') + mn('7') + func('ln', absval(mi('x') + mo('−') + mn('1'))) + mo('+') + mn('10') + func('ln', absval(mi('x') + mo('−') + mn('2'))) + mo('+') + mi('C'))} &nbsp;·&nbsp; (ข) {M(mfrac(mn('1'), mn('2')) + msup(mi('e'), mi('x')) + paren(func('sin', mi('x')) + mo('−') + func('cos', mi('x'))) + mo('+') + mi('C'))}",
        },
        # ---------------- Q5 ----------------
        {
            "num": 5, "tag": "ORIGINAL", "star": False,
            "source": "ไฟล์ลายมืออาจารย์ [T-1] \"จารย์ฝากมา\" · 10 คะแนน",
            "lines": 10,
            "svg": svg_s1_q5_exam(),
            "prompt": f"""
                <p>ให้ {M(mi("R"))} เป็นบริเวณที่ปิดล้อมด้วย {M(mi("y") + mo("=") + msup(mi("e"), mi("x")))} (ด้านบน), เส้นตรง {M(mi("y") + mo("=") + mn("1") + mo("−") + mi("x"))} (จาก {M(mi("x") + mo("=") + mn("0"))} ถึง {M(mn("1"))}), เส้นโค้ง {M(mi("y") + mo("=") + func("ln", mi("x")))} (จาก {M(mi("x") + mo("=") + mn("1"))} ถึง {M(mn("2"))}) (ด้านล่าง) และเส้นตรง {M(mi("x") + mo("=") + mn("2"))} (ด้านขวา)</p>
                <p>(ก) เขียนพื้นที่ของ {M(mi("R"))} ในรูปอินทิกรัลเทียบ {M(mi("x"))} (3 คะแนน)</p>
                <p>(ข) เขียนพื้นที่ของ {M(mi("R"))} ในรูปอินทิกรัลเทียบ {M(mi("y"))} (3 คะแนน)</p>
                <p>(ค) คำนวณพื้นที่ของ {M(mi("R"))} (4 คะแนน)</p>
            """,
            "technique": "พื้นที่ระหว่างเส้นโค้งตามแกน x และแกน y + Integration by Parts สำหรับ ln x",
            "solution": f"""
                {svg_s1_q5_solution()}
                <p><strong>(ก) เทียบ {M(mi("x"))}:</strong> จุดเปลี่ยนขอบล่างอยู่ที่ {M(mi("x") + mo("=") + mn("1"))} จึงแบ่งเป็น 2 ช่วงคือ {M(bracket(mn("0") + mo(",") + mn("1")))} และ {M(bracket(mn("1") + mo(",") + mn("2")))}:</p>
                <div class="math-block">{MB(
                    mtext("Area") + mo("=") + intg(bracket(msup(mi("e"), mi("x")) + mo("−") + paren(mn("1") + mo("−") + mi("x"))), "x", mn("0"), mn("1"))
                    + mo("+") + intg(paren(msup(mi("e"), mi("x")) + mo("−") + func("ln", mi("x"))), "x", mn("1"), mn("2"))
                )}</div>
                <p><strong>(ข) เทียบ {M(mi("y"))}:</strong> แปลงสมการเป็น {M(mi("x") + mo("=") + func("ln", mi("y")))}, {M(mi("x") + mo("=") + mn("1") + mo("−") + mi("y"))}, {M(mi("x") + mo("=") + msup(mi("e"), mi("y")))} และจุดตัดที่ {M(mi("x") + mo("=") + mn("2"))} ให้ {M(mi("y") + mo("=") + func("ln", mn("2")))} กับ {M(mi("y") + mo("=") + msup(mi("e"), mn("2")))} จึงแบ่งเป็น 3 แถบ (①②③ ตามเอกสารอาจารย์):</p>
                <div class="math-block">{MB(
                    mtext("Area") + mo("=")
                    + intg(bracket(msup(mi("e"), mi("y")) + mo("−") + paren(mn("1") + mo("−") + mi("y"))), "y", mn("0"), func("ln", mn("2")))
                    + mo("+") + intg(bracket(mn("2") + mo("−") + paren(mn("1") + mo("−") + mi("y"))), "y", func("ln", mn("2")), mn("1"))
                    + mo("+") + intg(paren(mn("2") + mo("−") + func("ln", mi("y"))), "y", mn("1"), msup(mi("e"), mn("2")))
                )}</div>
                <p><strong>(ค) คำนวณพื้นที่:</strong> คำนวณจากแบบ (ก) โดยใช้ {M(intg(func("ln", mi("x"))) + mo("=") + mi("x") + func("ln", mi("x")) + mo("−") + mi("x") + mo("+") + mi("C"))}</p>
                <div class="math-block">{MB(
                    mtext("Area") + mo("=") + eval_bar(msup(mi("e"), mi("x")) + mo("−") + mi("x") + mo("+") + mfrac(msup(mi("x"), mn("2")), mn("2")), mn("0"), mn("1"))
                    + mo("+") + eval_bar(msup(mi("e"), mi("x")) + mo("−") + paren(mi("x") + func("ln", mi("x")) + mo("−") + mi("x")), mn("1"), mn("2"))
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + paren(mi("e") + mo("−") + mn("1") + mo("+") + mfrac(mn("1"), mn("2")) + mo("−") + mn("1"))
                    + mo("+") + paren(msup(mi("e"), mn("2")) + mo("−") + mn("2") + func("ln", mn("2")) + mo("+") + mn("2") + mo("−") + mi("e") + mo("−") + mn("1"))
                    + mo("=") + msup(mi("e"), mn("2")) + mo("−") + mn("2") + func("ln", mn("2")) + mo("−") + mfrac(mn("1"), mn("2"))
                )}</div>
            """,
            "answer": f"{M(msup(mi('e'), mn('2')) + mo('−') + mn('2') + func('ln', mn('2')) + mo('−') + mfrac(mn('1'), mn('2')))} (≈ 5.5028 ตารางหน่วย)",
        },
        # ---------------- Q6 ----------------
        {
            "num": 6, "tag": "MODIFIED", "star": False,
            "source": "ดัดแปลงจากหน้า 61–62 (Example 31) · 10 คะแนน",
            "lines": 11,
            "prompt": f"""
                <p>จงหา {M(intg(paren(msup(mi("x"), mn("3")) + mo("+") + mi("x")) + msup(mi("e"), mrow(msup(mi("x"), mn("4")) + mo("+") + mn("2") + msup(mi("x"), mn("2")) + mo("+") + mn("1"))), "x", mn("0"), mn("1")))}</p>
            """,
            "technique": "การแทนค่าตัวแปรสำหรับอินทิกรัลจำกัดเขต (เปลี่ยนขอบเขต)",
            "solution": f"""
                <p>ให้ {M(mi("u") + mo("=") + msup(mi("x"), mn("4")) + mo("+") + mn("2") + msup(mi("x"), mn("2")) + mo("+") + mn("1"))} จะได้ {M(mi("d") + mi("u") + mo("=") + paren(mn("4") + msup(mi("x"), mn("3")) + mo("+") + mn("4") + mi("x")) + mi("d") + mi("x") + mo("=") + mn("4") + paren(msup(mi("x"), mn("3")) + mo("+") + mi("x")) + mi("d") + mi("x"))}</p>
                <p>เปลี่ยนขอบเขต: เมื่อ {M(mi("x") + mo("=") + mn("0"))} ⇒ {M(mi("u") + mo("=") + mn("1"))} &nbsp;|&nbsp; เมื่อ {M(mi("x") + mo("=") + mn("1"))} ⇒ {M(mi("u") + mo("=") + mn("1") + mo("+") + mn("2") + mo("+") + mn("1") + mo("=") + mn("4"))}</p>
                <div class="math-block">{MB(
                    intg(paren(msup(mi("x"), mn("3")) + mo("+") + mi("x")) + msup(mi("e"), mrow(msup(mi("x"), mn("4")) + mo("+") + mn("2") + msup(mi("x"), mn("2")) + mo("+") + mn("1"))), "x", mn("0"), mn("1"))
                    + mo("=") + mfrac(mn("1"), mn("4")) + intg(msup(mi("e"), mi("u")), "u", mn("1"), mn("4"))
                    + mo("=") + mfrac(mn("1"), mn("4")) + eval_bar(msup(mi("e"), mi("u")), mn("1"), mn("4"))
                    + mo("=") + mfrac(mrow(msup(mi("e"), mn("4")) + mo("−") + mi("e")), mn("4"))
                )}</div>
            """,
            "answer": f"{M(mfrac(mrow(msup(mi('e'), mn('4')) + mo('−') + mi('e')), mn('4')))}",
        },
        # ---------------- Q7 ----------------
        {
            "num": 7, "tag": "MODIFIED", "star": False,
            "source": "ดัดแปลงจากหน้า 67 (∫ cos³x √(sin x) dx) · 10 คะแนน",
            "lines": 12,
            "prompt": f"""
                <p>จงหา {M(intg(trig_pow("cos", mn("5"), mi("x")) + msqrt(func("sin", mi("x")))))}</p>
            """,
            "technique": "อินทิกรัลตรีโกณมิติ (กำลังคี่ของ cos x แยก cos x dx)",
            "solution": f"""
                <p>แยก {M(func("cos", mi("x")) + mi("d") + mi("x"))} ออก 1 ตัว แล้วแปลง {M(trig_pow("cos", mn("4"), mi("x")) + mo("=") + msup(paren(mn("1") + mo("−") + trig_pow("sin", mn("2"), mi("x"))), mn("2")))} จากนั้นให้ {M(mi("u") + mo("=") + func("sin", mi("x")))}, {M(mi("d") + mi("u") + mo("=") + func("cos", mi("x")) + mi("d") + mi("x"))}</p>
                <div class="math-block">{MB(
                    intg(trig_pow("cos", mn("5"), mi("x")) + msqrt(func("sin", mi("x"))))
                    + mo("=") + intg(msup(paren(mn("1") + mo("−") + msup(mi("u"), mn("2"))), mn("2")) + msup(mi("u"), mfrac(mn("1"), mn("2"))), "u")
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + intg(paren(mn("1") + mo("−") + mn("2") + msup(mi("u"), mn("2")) + mo("+") + msup(mi("u"), mn("4"))) + msup(mi("u"), mfrac(mn("1"), mn("2"))), "u")
                    + mo("=") + intg(paren(msup(mi("u"), mfrac(mn("1"), mn("2"))) + mo("−") + mn("2") + msup(mi("u"), mfrac(mn("5"), mn("2"))) + mo("+") + msup(mi("u"), mfrac(mn("9"), mn("2")))), "u")
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + mfrac(mn("2"), mn("3")) + msup(mi("u"), mfrac(mn("3"), mn("2"))) + mo("−") + mfrac(mn("4"), mn("7")) + msup(mi("u"), mfrac(mn("7"), mn("2"))) + mo("+") + mfrac(mn("2"), mn("11")) + msup(mi("u"), mfrac(mn("11"), mn("2"))) + mo("+") + mi("C")
                )}</div>
                <p>แทน {M(mi("u") + mo("=") + func("sin", mi("x")))} กลับคืนได้คำตอบ</p>
            """,
            "answer": f"{M(mfrac(mn('2'), mn('3')) + trig_pow('sin', mfrac(mn('3'), mn('2')), mi('x')) + mo('−') + mfrac(mn('4'), mn('7')) + trig_pow('sin', mfrac(mn('7'), mn('2')), mi('x')) + mo('+') + mfrac(mn('2'), mn('11')) + trig_pow('sin', mfrac(mn('11'), mn('2')), mi('x')) + mo('+') + mi('C'))}",
        },
        # ---------------- Q8 ----------------
        {
            "num": 8, "tag": "MODIFIED", "star": False,
            "source": "ดัดแปลงจากหน้า 71 (∫ sin3x cos5x dx) · 10 คะแนน",
            "lines": 12,
            "prompt": f"""
                <p>จงหา {M(intg(func("sin", mrow(mn("5") + mi("x"))) + func("cos", mrow(mn("3") + mi("x"))), "x", mn("0"), mfrac(mi("π"), mn("2"))))}</p>
            """,
            "technique": "เอกลักษณ์ Product-to-Sum: sin A cos B = ½[sin(A+B) + sin(A−B)]",
            "solution": f"""
                <p>ใช้สูตร {M(func("sin", mrow(mn("5") + mi("x"))) + func("cos", mrow(mn("3") + mi("x"))) + mo("=") + mfrac(mn("1"), mn("2")) + bracket(func("sin", mrow(mn("8") + mi("x"))) + mo("+") + func("sin", mrow(mn("2") + mi("x")))))}</p>
                <div class="math-block">{MB(
                    intg(func("sin", mrow(mn("5") + mi("x"))) + func("cos", mrow(mn("3") + mi("x"))), "x", mn("0"), mfrac(mi("π"), mn("2")))
                    + mo("=") + mfrac(mn("1"), mn("2")) + intg(paren(func("sin", mrow(mn("8") + mi("x"))) + mo("+") + func("sin", mrow(mn("2") + mi("x")))), "x", mn("0"), mfrac(mi("π"), mn("2")))
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + mfrac(mn("1"), mn("2")) + eval_bar(mo("−") + mfrac(func("cos", mrow(mn("8") + mi("x"))), mn("8")) + mo("−") + mfrac(func("cos", mrow(mn("2") + mi("x"))), mn("2")), mn("0"), mfrac(mi("π"), mn("2")))
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + mfrac(mn("1"), mn("2")) + bracket(paren(mo("−") + mfrac(mn("1"), mn("8")) + mo("+") + mfrac(mn("1"), mn("2"))) + mo("−") + paren(mo("−") + mfrac(mn("1"), mn("8")) + mo("−") + mfrac(mn("1"), mn("2"))))
                    + mo("=") + mfrac(mn("1"), mn("2")) + paren(mn("1")) + mo("=") + mfrac(mn("1"), mn("2"))
                )}</div>
            """,
            "answer": f"{M(mfrac(mn('1'), mn('2')))}",
        },
        # ---------------- Q9 ----------------
        {
            "num": 9, "tag": "NEW", "star": False,
            "source": "ไม่มีโจทย์ต้นฉบับในไฟล์ · 10 คะแนน",
            "lines": 10,
            "prompt": f"""
                <p>ให้ {M(mi("I") + mo("=") + intg(mfrac(mn("4"), mrow(mn("1") + mo("+") + msup(mi("x"), mn("2")))), "x", mn("0"), mn("1")))}</p>
                <p>(ก) หาค่าแท้จริงของ {M(mi("I"))} ด้วยสูตรปฏิยานุพันธ์ (2 คะแนน)</p>
                <p>(ข) ประมาณค่า {M(mi("I"))} ด้วย Trapezoidal Rule เมื่อ {M(mi("n") + mo("=") + mn("4"))} (3 คะแนน)</p>
                <p>(ค) ประมาณค่า {M(mi("I"))} ด้วย Simpson’s Rule เมื่อ {M(mi("n") + mo("=") + mn("4"))} (3 คะแนน)</p>
                <p>(ง) วิธีใดใกล้ค่าแท้จริงกว่า ให้ตัวเลขสนับสนุน (2 คะแนน)</p>
            """,
            "technique": "การประมาณค่าอินทิกรัลเชิงตัวเลข (Trapezoidal & Simpson's 1/3 Rule)",
            "solution": f"""
                <p><strong>(ก) ค่าแท้จริง:</strong> {M(mi("I") + mo("=") + eval_bar(mn("4") + msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + mi("x"), mn("0"), mn("1")) + mo("=") + mn("4") + paren(mfrac(mi("π"), mn("4")) + mo("−") + mn("0")) + mo("=") + mi("π") + mo("≈") + mn("3.141593"))}</p>
                <p>แบ่งช่วง {M(bracket(mn("0") + mo(",") + mn("1")))} ออกเป็น {M(mi("n") + mo("=") + mn("4"))} ส่วน ได้ {M(mi("h") + mo("=") + mfrac(mrow(mn("1") + mo("−") + mn("0")), mn("4")) + mo("=") + mn("0.25"))}:</p>
                <table class="num-table">
                  <tr><th>i</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th></tr>
                  <tr><td>xᵢ</td><td>0</td><td>0.25 (1/4)</td><td>0.50 (1/2)</td><td>0.75 (3/4)</td><td>1</td></tr>
                  <tr><td>f(xᵢ) = 4/(1+xᵢ²)</td><td>4</td><td>64/17 ≈ 3.764706</td><td>16/5 = 3.2</td><td>64/25 = 2.56</td><td>2</td></tr>
                </table>
                <p><strong>(ข) Trapezoidal Rule:</strong></p>
                <div class="math-block">{MB(
                    msub(mi("T"), mn("4")) + mo("=") + mfrac(mn("0.25"), mn("2")) + bracket(mn("4") + mo("+") + mn("2") + paren(mfrac(mn("64"), mn("17")) + mo("+") + mn("3.2") + mo("+") + mn("2.56")) + mo("+") + mn("2"))
                    + mo("=") + mfrac(mn("1"), mn("8")) + paren(mn("25.049412")) + mo("≈") + mn("3.131176")
                )}</div>
                <p><strong>(ค) Simpson’s 1/3 Rule:</strong></p>
                <div class="math-block">{MB(
                    msub(mi("S"), mn("4")) + mo("=") + mfrac(mn("0.25"), mn("3")) + bracket(mn("4") + mo("+") + mn("4") + paren(mfrac(mn("64"), mn("17")) + mo("+") + mn("2.56")) + mo("+") + mn("2") + paren(mn("3.2")) + mo("+") + mn("2"))
                    + mo("=") + mfrac(mn("1"), mn("12")) + paren(mn("37.698824")) + mo("≈") + mn("3.141569")
                )}</div>
                <p><strong>(ง) เปรียบเทียบความคลาดเคลื่อน:</strong> {M(absval(msub(mi("T"), mn("4")) + mo("−") + mi("π")) + mo("≈") + mn("0.010416"))} ส่วน {M(absval(msub(mi("S"), mn("4")) + mo("−") + mi("π")) + mo("≈") + mn("0.000024"))} ดังนั้น <strong>Simpson’s Rule ใกล้ค่าแท้จริงมากกว่าอย่างชัดเจน</strong></p>
            """,
            "answer": "(ก) π ≈ 3.141593 &nbsp;·&nbsp; (ข) T₄ ≈ 3.131176 &nbsp;·&nbsp; (ค) S₄ ≈ 3.141569 &nbsp;·&nbsp; (ง) Simpson’s Rule ใกล้กว่า",
        },
        # ---------------- Q10 ----------------
        {
            "num": 10, "tag": "NEW", "star": False,
            "source": "ไม่มีโจทย์ต้นฉบับในไฟล์ · 10 คะแนน",
            "lines": 10,
            "prompt": f"""
                <p>จงพิจารณาว่าอินทิกรัลต่อไปนี้ลู่เข้าหรือลู่ออก ถ้าลู่เข้าให้หาค่า</p>
                <p class="subq-row">
                  <span>(ก) {M(intg(mfrac(mrow(mi("d"), mi("x")), mrow(mi("x"), msup(paren(func("ln", mi("x"))), mn("2")))), "", mn("2"), mi("∞")))} (4 คะแนน)</span>
                  <span>(ข) {M(intg(mfrac(mrow(mi("d"), mi("x")), msqrt(mn("4") + mo("−") + mi("x"))), "", mn("0"), mn("4")))} (4 คะแนน)</span>
                  <span>(ค) {M(intg(mfrac(mrow(mi("d"), mi("x")), msqrt(mi("x"))), "", mn("1"), mi("∞")))} (2 คะแนน)</span>
                </p>
            """,
            "technique": "อินทิกรัลไม่ตรงแบบ (Improper Integrals ชนิดขอบเขต ∞ และจุดไม่ต่อเนื่อง)",
            "solution": f"""
                <p><strong>(ก)</strong> ให้ {M(mi("u") + mo("=") + func("ln", mi("x")))}, {M(mi("d") + mi("u") + mo("=") + mfrac(mrow(mi("d"), mi("x")), mi("x")))} จะได้ปฏิยานุพันธ์คือ {M(mo("−") + mfrac(mn("1"), func("ln", mi("x"))))}</p>
                <div class="math-block">{MB(
                    lim("b", mi("∞"), intg(mfrac(mrow(mi("d"), mi("x")), mrow(mi("x"), msup(paren(func("ln", mi("x"))), mn("2")))), "", mn("2"), mi("b")))
                    + mo("=") + lim("b", mi("∞"), eval_bar(mo("−") + mfrac(mn("1"), func("ln", mi("x"))), mn("2"), mi("b")))
                    + mo("=") + lim("b", mi("∞"), paren(mo("−") + mfrac(mn("1"), func("ln", mi("b"))) + mo("+") + mfrac(mn("1"), func("ln", mn("2")))))
                    + mo("=") + mfrac(mn("1"), func("ln", mn("2"))) + '<mspace width="0.5em"/>' + mtext("(ลู่เข้า)")
                )}</div>
                <p><strong>(ข)</strong> ตัวถูกอินทิกรัลไม่นิยามที่ขอบบน {M(mi("x") + mo("=") + mn("4"))} จึงหาลิมิตทางซ้าย {M(mi("b") + mo("→") + msup(mn("4"), mo("−")))}:</p>
                <div class="math-block">{MB(
                    lim("b", msup(mn("4"), mo("−")), intg(msup(paren(mn("4") + mo("−") + mi("x")), mrow(mo("−") + mfrac(mn("1"), mn("2")))), "x", mn("0"), mi("b")))
                    + mo("=") + lim("b", msup(mn("4"), mo("−")), eval_bar(mo("−") + mn("2") + msqrt(mn("4") + mo("−") + mi("x")), mn("0"), mi("b")))
                    + mo("=") + lim("b", msup(mn("4"), mo("−")), paren(mo("−") + mn("2") + msqrt(mn("4") + mo("−") + mi("b")) + mo("+") + mn("4")))
                    + mo("=") + mn("4") + '<mspace width="0.5em"/>' + mtext("(ลู่เข้า)")
                )}</div>
                <p><strong>(ค)</strong> อินทิกรัลแบบ p: {M(intg(msup(mi("x"), mrow(mo("−") + mfrac(mn("1"), mn("2")))), "x", mn("1"), mi("∞")))} มี {M(mi("p") + mo("=") + mfrac(mn("1"), mn("2")) + mo("≤") + mn("1"))} หรือคำนวณโดยตรง:</p>
                <div class="math-block">{MB(
                    lim("b", mi("∞"), eval_bar(mn("2") + msqrt(mi("x")), mn("1"), mi("b")))
                    + mo("=") + lim("b", mi("∞"), paren(mn("2") + msqrt(mi("b")) + mo("−") + mn("2")))
                    + mo("=") + mi("∞") + '<mspace width="0.5em"/>' + mtext("(ลู่ออก)")
                )}</div>
            """,
            "answer": f"(ก) ลู่เข้าสู่ {M(mfrac(mn('1'), func('ln', mn('2'))))} &nbsp;·&nbsp; (ข) ลู่เข้าสู่ 4 &nbsp;·&nbsp; (ค) ลู่ออก",
        },
        # ---------------- Q11 (ADDED TUTORIAL ORIGINALS) ----------------
        {
            "num": 11, "tag": "TUTORIAL", "star": False,
            "source": "โจทย์ต้นฉบับจากเอกสารติว (หน้า 61–62, 67, 71) · 10 คะแนน",
            "lines": 11,
            "prompt": f"""
                <p>จงหาค่าอินทิกรัลต่อไปนี้ (โจทย์ต้นฉบับในเอกสารติวที่ข้อ 6–8 นำมาดัดแปลง)</p>
                <p>(ก) {M(intg(mi("x") + msup(mi("e"), mrow(mn("4") + msup(mi("x"), mn("2")) + mo("+") + mn("1"))), "x", mn("0"), mn("1")))} (หน้า 61–62 Example 31) (3 คะแนน)</p>
                <p>(ข) {M(intg(trig_pow("cos", mn("3"), mi("x")) + msqrt(func("sin", mi("x")))))} (หน้า 67) (3 คะแนน)</p>
                <p>(ค) {M(intg(func("sin", mrow(mn("3") + mi("x"))) + func("cos", mrow(mn("5") + mi("x")))))} (หน้า 71) (4 คะแนน)</p>
            """,
            "technique": "u-Substitution, ตรีโกณมิติกำลังคี่, Product-to-Sum (ต้นฉบับเอกสารติว)",
            "solution": f"""
                <p><strong>(ก)</strong> ให้ {M(mi("u") + mo("=") + mn("4") + msup(mi("x"), mn("2")) + mo("+") + mn("1"))} ⇒ {M(mi("d") + mi("u") + mo("=") + mn("8") + mi("x") + mi("d") + mi("x"))}, ขอบเขต {M(mi("x") + mo("=") + mn("0") + mo("→") + mn("1"))} กลายเป็น {M(mi("u") + mo("=") + mn("1") + mo("→") + mn("5"))}</p>
                <div class="math-block">{MB(
                    intg(mi("x") + msup(mi("e"), mrow(mn("4") + msup(mi("x"), mn("2")) + mo("+") + mn("1"))), "x", mn("0"), mn("1"))
                    + mo("=") + mfrac(mn("1"), mn("8")) + intg(msup(mi("e"), mi("u")), "u", mn("1"), mn("5"))
                    + mo("=") + mfrac(mrow(msup(mi("e"), mn("5")) + mo("−") + mi("e")), mn("8"))
                )}</div>
                <p><strong>(ข)</strong> ให้ {M(mi("u") + mo("=") + func("sin", mi("x")))}, {M(mi("d") + mi("u") + mo("=") + func("cos", mi("x")) + mi("d") + mi("x"))} และ {M(trig_pow("cos", mn("2"), mi("x")) + mo("=") + mn("1") + mo("−") + msup(mi("u"), mn("2")))}:</p>
                <div class="math-block">{MB(
                    intg(paren(mn("1") + mo("−") + msup(mi("u"), mn("2"))) + msup(mi("u"), mfrac(mn("1"), mn("2"))), "u")
                    + mo("=") + mfrac(mn("2"), mn("3")) + trig_pow("sin", mfrac(mn("3"), mn("2")), mi("x")) + mo("−") + mfrac(mn("2"), mn("7")) + trig_pow("sin", mfrac(mn("7"), mn("2")), mi("x")) + mo("+") + mi("C")
                )}</div>
                <p><strong>(ค)</strong> ใช้ {M(func("sin", mrow(mn("3") + mi("x"))) + func("cos", mrow(mn("5") + mi("x"))) + mo("=") + mfrac(mn("1"), mn("2")) + bracket(func("sin", mrow(mn("8") + mi("x"))) + mo("+") + func("sin", paren(mo("−") + mn("2") + mi("x")))))}:</p>
                <div class="math-block">{MB(
                    mfrac(mn("1"), mn("2")) + intg(paren(func("sin", mrow(mn("8") + mi("x"))) + mo("−") + func("sin", mrow(mn("2") + mi("x")))))
                    + mo("=") + mo("−") + mfrac(func("cos", mrow(mn("8") + mi("x"))), mn("16")) + mo("+") + mfrac(func("cos", mrow(mn("2") + mi("x"))), mn("4")) + mo("+") + mi("C")
                )}</div>
            """,
            "answer": f"(ก) {M(mfrac(mrow(msup(mi('e'), mn('5')) + mo('−') + mi('e')), mn('8')))} &nbsp;·&nbsp; (ข) {M(mfrac(mn('2'), mn('3')) + trig_pow('sin', mfrac(mn('3'), mn('2')), mi('x')) + mo('−') + mfrac(mn('2'), mn('7')) + trig_pow('sin', mfrac(mn('7'), mn('2')), mi('x')) + mo('+') + mi('C'))} &nbsp;·&nbsp; (ค) {M(mo('−') + mfrac(func('cos', mrow(mn('8') + mi('x'))), mn('16')) + mo('+') + mfrac(func('cos', mrow(mn('2') + mi('x'))), mn('4')) + mo('+') + mi('C'))}",
        },
        # ---------------- Q12 (ADDED TUTORIAL [T-1]-STYLE) ----------------
        {
            "num": 12, "tag": "TUTORIAL", "star": False,
            "source": "โจทย์ติวเพิ่มเติม แนวจารย์ฝากมา [T-1] · 10 คะแนน",
            "lines": 10,
            "svg": svg_s1_q12_exam(),
            "prompt": f"""
                <p>ให้ {M(mi("R"))} เป็นบริเวณที่ปิดล้อมด้วย {M(mi("y") + mo("=") + msup(mi("x"), mn("2")) + mo("+") + mn("1"))} (ด้านบน), เส้นตรง {M(mi("y") + mo("=") + mn("1") + mo("−") + mi("x"))} (จาก {M(mi("x") + mo("=") + mn("0"))} ถึง {M(mn("1"))}), เส้นตรง {M(mi("y") + mo("=") + mfrac(mrow(mi("x") + mo("−") + mn("1")), mn("2")))} (จาก {M(mi("x") + mo("=") + mn("1"))} ถึง {M(mn("2"))}) (ด้านล่าง) และเส้นตรง {M(mi("x") + mo("=") + mn("2"))} (ด้านขวา)</p>
                <p>(ก) เขียนพื้นที่ของ {M(mi("R"))} ในรูปอินทิกรัลเทียบ {M(mi("x"))} (3 คะแนน)</p>
                <p>(ข) เขียนพื้นที่ของ {M(mi("R"))} ในรูปอินทิกรัลเทียบ {M(mi("y"))} (3 คะแนน)</p>
                <p>(ค) คำนวณพื้นที่ของ {M(mi("R"))} (4 คะแนน)</p>
            """,
            "technique": "ฝึกตั้งอินทิกรัล 2 แกน (แบ่ง 2 ช่วงตาม x และ 3 แถบตาม y) แนว [T-1]",
            "solution": f"""
                {svg_s1_q12_solution()}
                <p><strong>(ก) เทียบ {M(mi("x"))}:</strong> แบ่งที่ {M(mi("x") + mo("=") + mn("1"))}:</p>
                <div class="math-block">{MB(
                    mtext("Area") + mo("=") + intg(bracket(paren(msup(mi("x"), mn("2")) + mo("+") + mn("1")) + mo("−") + paren(mn("1") + mo("−") + mi("x"))), "x", mn("0"), mn("1"))
                    + mo("+") + intg(bracket(paren(msup(mi("x"), mn("2")) + mo("+") + mn("1")) + mo("−") + mfrac(mrow(mi("x") + mo("−") + mn("1")), mn("2"))), "x", mn("1"), mn("2"))
                )}</div>
                <p><strong>(ข) เทียบ {M(mi("y"))}:</strong> แปลงขอบเขตเป็น {M(mi("x") + mo("=") + mn("1") + mo("−") + mi("y"))}, {M(mi("x") + mo("=") + mn("2") + mi("y") + mo("+") + mn("1"))}, และ {M(mi("x") + mo("=") + msqrt(mi("y") + mo("−") + mn("1")))} แบ่งเป็น 3 แถบที่ {M(mi("y") + mo("=") + mfrac(mn("1"), mn("2")))} และ {M(mi("y") + mo("=") + mn("1"))}:</p>
                <div class="math-block">{MB(
                    mtext("Area") + mo("=")
                    + intg(bracket(paren(mn("2") + mi("y") + mo("+") + mn("1")) + mo("−") + paren(mn("1") + mo("−") + mi("y"))), "y", mn("0"), mfrac(mn("1"), mn("2")))
                    + mo("+") + intg(bracket(mn("2") + mo("−") + paren(mn("1") + mo("−") + mi("y"))), "y", mfrac(mn("1"), mn("2")), mn("1"))
                    + mo("+") + intg(paren(mn("2") + mo("−") + msqrt(mi("y") + mo("−") + mn("1"))), "y", mn("1"), mn("5"))
                )}</div>
                <p><strong>(ค) คำนวณพื้นที่ (และตรวจทั้งสองแกน):</strong></p>
                <div class="math-block">{MB(
                    mtext("ตามแกน x: ") + intg(paren(msup(mi("x"), mn("2")) + mo("+") + mi("x")), "x", mn("0"), mn("1"))
                    + mo("+") + intg(paren(msup(mi("x"), mn("2")) + mo("−") + mfrac(mi("x"), mn("2")) + mo("+") + mfrac(mn("3"), mn("2"))), "x", mn("1"), mn("2"))
                    + mo("=") + paren(mfrac(mn("1"), mn("3")) + mo("+") + mfrac(mn("1"), mn("2"))) + mo("+") + paren(mfrac(mn("7"), mn("3")) + mo("−") + mfrac(mn("3"), mn("4")) + mo("+") + mfrac(mn("3"), mn("2")))
                    + mo("=") + mfrac(mn("5"), mn("6")) + mo("+") + mfrac(mn("37"), mn("12")) + mo("=") + mfrac(mn("47"), mn("12"))
                )}</div>
                <div class="math-block">{MB(
                    mtext("ตรวจตามแกน y: ") + mfrac(mn("3"), mn("8")) + mo("+") + mfrac(mn("7"), mn("8")) + mo("+") + eval_bar(mn("2") + mi("y") + mo("−") + mfrac(mn("2"), mn("3")) + msup(paren(mi("y") + mo("−") + mn("1")), mfrac(mn("3"), mn("2"))), mn("1"), mn("5"))
                    + mo("=") + mfrac(mn("5"), mn("4")) + mo("+") + paren(mn("10") + mo("−") + mfrac(mn("16"), mn("3")) + mo("−") + mn("2"))
                    + mo("=") + mfrac(mn("5"), mn("4")) + mo("+") + mfrac(mn("8"), mn("3")) + mo("=") + mfrac(mn("47"), mn("12"))
                )}</div>
            """,
            "answer": f"{M(mfrac(mn('47'), mn('12')))} ตารางหน่วย",
        },
    ]
