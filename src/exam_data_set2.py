"""Questions and full step-by-step solutions for Set 2 (KMUTT Mock Final Examination — Updated)."""
from mathml_helpers import (
    math, mrow, mi, mn, mo, mtext, mfrac, msup, msub, msubsup, msqrt, mroot,
    paren, bracket, absval, intg, eval_bar, lim, func, trig_pow
)
from svg_diagrams import (
    svg_s2_q4_exam, svg_s2_q4_solution,
    svg_s2_q10_exam, svg_s2_q10_solution,
    svg_s2_q12_exam, svg_s2_q12_solution,
)

M = lambda inner: math(inner, "inline")
MB = lambda inner: math(inner, "block")

SET2_META = {
    "title": "MTH10102 Exam 3 (Integrals) — ชุดที่ 2: KMUTT Mock Final Examination",
    "subtitle": "โจทย์ฝึกทำ เน้นหลายขั้นตอนและเลือกเทคนิคเอง + เพิ่มรูปกราฟและโจทย์ติวเพิ่มเติม (เฉลยแยกไฟล์)",
    "total_score": 120,
    "time_note": "เวลาแนะนำ 3 ชั่วโมง (12 ข้อ ข้อละ 10 คะแนน รวม 120 คะแนน)",
    "sol_title": "เฉลยละเอียด MTH10102 Exam 3 — ชุดที่ 2 (Updated)",
    "sol_subtitle": "แสดงวิธีทำครบทุกขั้นตอน พร้อมกราฟแบ่งพื้นที่และการตรวจคำตอบ",
}

def get_set2_questions():
    return [
        # ---------------- Q1 ----------------
        {
            "num": 1, "tag": "ORIGINAL", "star": False,
            "source": "หน้า 57 และ 58 · 10 คะแนน",
            "lines": 12,
            "prompt": f"""
                <p><strong>(ข้อละ 5 คะแนน)</strong> จงหา</p>
                <p class="subq-row">
                  <span>(ก) {M(intg(mfrac(mi("x"), mroot(mrow(mi("x") + mo("+") + mn("2")), mn("3")))))}</span>
                  <span>(ข) {M(intg(mfrac(msup(mi("x"), mn("2")), mrow(msup(mi("x"), mn("2")) + mo("+") + mn("9")))))}</span>
                </p>
            """,
            "technique": "(ก) แทนค่าตัวแปร u = x + 2 &nbsp;·&nbsp; (ข) ปรับเศษให้เข้ากับตัวส่วน + สูตร arctan",
            "solution": f"""
                <p><strong>(ก)</strong> ให้ {M(mi("u") + mo("=") + mi("x") + mo("+") + mn("2"))} จะได้ {M(mi("x") + mo("=") + mi("u") + mo("−") + mn("2"))} และ {M(mi("d") + mi("x") + mo("=") + mi("d") + mi("u"))}</p>
                <div class="math-block">{MB(
                    intg(mfrac(mi("x"), mroot(mrow(mi("x") + mo("+") + mn("2")), mn("3"))))
                    + mo("=") + intg(mfrac(mrow(mi("u") + mo("−") + mn("2")), msup(mi("u"), mfrac(mn("1"), mn("3")))), "u")
                    + mo("=") + intg(paren(msup(mi("u"), mfrac(mn("2"), mn("3"))) + mo("−") + mn("2") + msup(mi("u"), mrow(mo("−") + mfrac(mn("1"), mn("3"))))), "u")
                    + mo("=") + mfrac(mn("3"), mn("5")) + msup(paren(mi("x") + mo("+") + mn("2")), mfrac(mn("5"), mn("3"))) + mo("−") + mn("3") + msup(paren(mi("x") + mo("+") + mn("2")), mfrac(mn("2"), mn("3"))) + mo("+") + mi("C")
                )}</div>
                <p><strong>(ข)</strong> บวกลบ 9 ที่ตัวเศษ: {M(msup(mi("x"), mn("2")) + mo("=") + paren(msup(mi("x"), mn("2")) + mo("+") + mn("9")) + mo("−") + mn("9"))}</p>
                <div class="math-block">{MB(
                    intg(mfrac(msup(mi("x"), mn("2")), mrow(msup(mi("x"), mn("2")) + mo("+") + mn("9"))))
                    + mo("=") + intg(paren(mn("1") + mo("−") + mfrac(mn("9"), mrow(msup(mi("x"), mn("2")) + mo("+") + msup(mn("3"), mn("2"))))))
                    + mo("=") + mi("x") + mo("−") + mn("9") + mo("⋅") + mfrac(mn("1"), mn("3")) + msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + paren(mfrac(mi("x"), mn("3"))) + mo("+") + mi("C")
                    + mo("=") + mi("x") + mo("−") + mn("3") + msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + paren(mfrac(mi("x"), mn("3"))) + mo("+") + mi("C")
                )}</div>
            """,
            "answer": f"(ก) {M(mfrac(mn('3'), mn('5')) + msup(paren(mi('x') + mo('+') + mn('2')), mfrac(mn('5'), mn('3'))) + mo('−') + mn('3') + msup(paren(mi('x') + mo('+') + mn('2')), mfrac(mn('2'), mn('3'))) + mo('+') + mi('C'))} &nbsp;·&nbsp; (ข) {M(mi('x') + mo('−') + mn('3') + msup(mi('tan', 'normal'), mrow(mo('−') + mn('1'))) + paren(mfrac(mi('x'), mn('3'))) + mo('+') + mi('C'))}",
        },
        # ---------------- Q2 ----------------
        {
            "num": 2, "tag": "ORIGINAL", "star": True,
            "source": "หน้า 36 (ต้นฉบับไม่มีวิธีทำ) · 10 คะแนน",
            "lines": 12,
            "prompt": f"""
                <p>จงหา {M(intg(msup(mi("x"), mn("3")) + func("sin", mi("x"))))}</p>
            """,
            "technique": "Integration by Parts 3 รอบ (หรือวิธีตาราง Tabular Method)",
            "solution": f"""
                <p>ใช้ <strong>Tabular Integration</strong> โดยดิฟพจน์ {M(mi("u") + mo("=") + msup(mi("x"), mn("3")))} จนเป็น 0 และอินทิเกรต {M(mi("d") + mi("v") + mo("=") + func("sin", mi("x")) + mi("d") + mi("x"))}:</p>
                <table class="num-table">
                  <tr><th>เครื่องหมาย</th><th>ดิฟ (u)</th><th>อินทิเกรต (dv)</th><th>ผลคูณในคำตอบ</th></tr>
                  <tr><td>+</td><td>x³</td><td>−cos x</td><td>−x³ cos x</td></tr>
                  <tr><td>−</td><td>3x²</td><td>−sin x</td><td>+3x² sin x</td></tr>
                  <tr><td>+</td><td>6x</td><td>cos x</td><td>+6x cos x</td></tr>
                  <tr><td>−</td><td>6</td><td>sin x</td><td>−6 sin x</td></tr>
                  <tr><td></td><td>0</td><td>−cos x</td><td>(หยุด)</td></tr>
                </table>
                <div class="math-block">{MB(
                    intg(msup(mi("x"), mn("3")) + func("sin", mi("x")))
                    + mo("=") + mo("−") + msup(mi("x"), mn("3")) + func("cos", mi("x")) + mo("+") + mn("3") + msup(mi("x"), mn("2")) + func("sin", mi("x")) + mo("+") + mn("6") + mi("x") + func("cos", mi("x")) + mo("−") + mn("6") + func("sin", mi("x")) + mo("+") + mi("C")
                )}</div>
            """,
            "answer": f"{M(mo('−') + msup(mi('x'), mn('3')) + func('cos', mi('x')) + mo('+') + mn('3') + msup(mi('x'), mn('2')) + func('sin', mi('x')) + mo('+') + mn('6') + mi('x') + func('cos', mi('x')) + mo('−') + mn('6') + func('sin', mi('x')) + mo('+') + mi('C'))}",
        },
        # ---------------- Q3 ----------------
        {
            "num": 3, "tag": "ORIGINAL", "star": True,
            "source": "หน้า 70 (ต้นฉบับมีแค่การตั้งต้น) · 10 คะแนน",
            "lines": 12,
            "prompt": f"""
                <p>จงหา {M(intg(mfrac(trig_pow("sin", mfrac(mn("1"), mn("2")), mi("x")), trig_pow("tan", mn("3"), mi("x")))))}</p>
            """,
            "technique": "แปลง tan x เป็น sin x / cos x แล้วแทนค่า u = sin x",
            "solution": f"""
                <p>เปลี่ยน {M(trig_pow("tan", mn("3"), mi("x")) + mo("=") + mfrac(trig_pow("sin", mn("3"), mi("x")), trig_pow("cos", mn("3"), mi("x"))))} จะได้:</p>
                <div class="math-block">{MB(
                    intg(mfrac(trig_pow("sin", mfrac(mn("1"), mn("2")), mi("x")), trig_pow("tan", mn("3"), mi("x"))))
                    + mo("=") + intg(trig_pow("sin", mrow(mo("−") + mfrac(mn("5"), mn("2"))), mi("x")) + trig_pow("cos", mn("3"), mi("x")))
                    + mo("=") + intg(trig_pow("sin", mrow(mo("−") + mfrac(mn("5"), mn("2"))), mi("x")) + paren(mn("1") + mo("−") + trig_pow("sin", mn("2"), mi("x"))) + func("cos", mi("x")))
                )}</div>
                <p>ให้ {M(mi("u") + mo("=") + func("sin", mi("x")))}, {M(mi("d") + mi("u") + mo("=") + func("cos", mi("x")) + mi("d") + mi("x"))}:</p>
                <div class="math-block">{MB(
                    mo("=") + intg(paren(msup(mi("u"), mrow(mo("−") + mfrac(mn("5"), mn("2")))) + mo("−") + msup(mi("u"), mrow(mo("−") + mfrac(mn("1"), mn("2"))))), "u")
                    + mo("=") + mo("−") + mfrac(mn("2"), mn("3")) + msup(mi("u"), mrow(mo("−") + mfrac(mn("3"), mn("2")))) + mo("−") + mn("2") + msup(mi("u"), mfrac(mn("1"), mn("2"))) + mo("+") + mi("C")
                    + mo("=") + mo("−") + mfrac(mn("2"), mrow(mn("3") + trig_pow("sin", mfrac(mn("3"), mn("2")), mi("x")))) + mo("−") + mn("2") + msqrt(func("sin", mi("x"))) + mo("+") + mi("C")
                )}</div>
            """,
            "answer": f"{M(mo('−') + mfrac(mn('2'), mrow(mn('3') + trig_pow('sin', mfrac(mn('3'), mn('2')), mi('x')))) + mo('−') + mn('2') + msqrt(func('sin', mi('x'))) + mo('+') + mi('C'))}",
        },
        # ---------------- Q4 ----------------
        {
            "num": 4, "tag": "MODIFIED", "star": False,
            "source": "ดัดแปลงจากไฟล์ลายมืออาจารย์ [T-1] · 10 คะแนน",
            "lines": 10,
            "svg": svg_s2_q4_exam(),
            "prompt": f"""
                <p>ให้ {M(mi("R"))} เป็นบริเวณที่ปิดล้อมด้วย {M(mi("y") + mo("=") + msup(mi("e"), mi("x")))} (ด้านบน), {M(mi("y") + mo("=") + mn("1") + mo("−") + mi("x"))} ({M(mn("0") + mo("≤") + mi("x") + mo("≤") + mn("1"))}), {M(mi("y") + mo("=") + func("ln", mi("x")))} ({M(mn("1") + mo("≤") + mi("x") + mo("≤") + mi("e"))}) (ด้านล่าง) และเส้นตรง {M(mi("x") + mo("=") + mi("e"))} (ด้านขวา)</p>
                <p>(ก) เขียนพื้นที่เป็นอินทิกรัลเทียบ {M(mi("x"))} แล้วคำนวณค่า (6 คะแนน)</p>
                <p>(ข) เขียนพื้นที่เป็นอินทิกรัลเทียบ {M(mi("y"))} (ไม่ต้องคำนวณ) (4 คะแนน)</p>
            """,
            "technique": "พื้นที่ระหว่างเส้นโค้ง (ข้อสังเกต: ขอบขวา x = e ทำให้ ln e = 1 พอดี จึงเหลือ 2 แถบตามแกน y)",
            "solution": f"""
                {svg_s2_q4_solution()}
                <p><strong>(ก) เทียบ {M(mi("x"))} และคำนวณค่า:</strong></p>
                <div class="math-block">{MB(
                    mtext("Area") + mo("=") + intg(bracket(msup(mi("e"), mi("x")) + mo("−") + paren(mn("1") + mo("−") + mi("x"))), "x", mn("0"), mn("1"))
                    + mo("+") + intg(paren(msup(mi("e"), mi("x")) + mo("−") + func("ln", mi("x"))), "x", mn("1"), mi("e"))
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + eval_bar(msup(mi("e"), mi("x")) + mo("−") + mi("x") + mo("+") + mfrac(msup(mi("x"), mn("2")), mn("2")), mn("0"), mn("1"))
                    + mo("+") + eval_bar(msup(mi("e"), mi("x")) + mo("−") + paren(mi("x") + func("ln", mi("x")) + mo("−") + mi("x")), mn("1"), mi("e"))
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + paren(mi("e") + mo("−") + mfrac(mn("3"), mn("2")))
                    + mo("+") + paren(msup(mi("e"), mi("e")) + mo("−") + paren(mi("e") + mo("−") + mi("e")) + mo("−") + paren(mi("e") + mo("+") + mn("1")))
                    + mo("=") + msup(mi("e"), mi("e")) + mo("−") + mfrac(mn("5"), mn("2"))
                )}</div>
                <p><strong>(ข) เทียบ {M(mi("y"))}:</strong> ที่ขอบขวา {M(mi("x") + mo("=") + mi("e"))} เส้น {M(mi("y") + mo("=") + func("ln", mi("x")))} มีค่า {M(mi("y") + mo("=") + func("ln", mi("e")) + mo("=") + mn("1"))} ซึ่งตรงกับจุด {M(paren(mn("0") + mo(",") + mn("1")))} พอดี! ดังนั้นแถบกลางหายไป เหลือเพียง 2 แถบคือ {M(bracket(mn("0") + mo(",") + mn("1")))} และ {M(bracket(mn("1") + mo(",") + msup(mi("e"), mi("e"))))}:</p>
                <div class="math-block">{MB(
                    mtext("Area") + mo("=")
                    + intg(bracket(msup(mi("e"), mi("y")) + mo("−") + paren(mn("1") + mo("−") + mi("y"))), "y", mn("0"), mn("1"))
                    + mo("+") + intg(paren(mi("e") + mo("−") + func("ln", mi("y"))), "y", mn("1"), msup(mi("e"), mi("e")))
                )}</div>
            """,
            "answer": f"(ก) {M(msup(mi('e'), mi('e')) + mo('−') + mfrac(mn('5'), mn('2')))} (≈ 12.6543) &nbsp;·&nbsp; (ข) {M(intg(bracket(msup(mi('e'), mi('y')) + mo('−') + paren(mn('1') + mo('−') + mi('y'))), 'y', mn('0'), mn('1')) + mo('+') + intg(paren(mi('e') + mo('−') + func('ln', mi('y'))), 'y', mn('1'), msup(mi('e'), mi('e'))))}",
        },
        # ---------------- Q5 ----------------
        {
            "num": 5, "tag": "MODIFIED", "star": False,
            "source": "ดัดแปลงจากหน้า 52 และ 59 · 10 คะแนน",
            "lines": 12,
            "prompt": f"""
                <p>จงหา {M(intg(mfrac(mrow(mi("x") + mo("+") + msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + mi("x")), mrow(mn("1") + mo("+") + msup(mi("x"), mn("2")))), "x", mn("0"), mn("1")))}</p>
            """,
            "technique": "แยกเป็น 2 พจน์ แล้วใช้ u-Substitution ทั้งสองพจน์",
            "solution": f"""
                <p>แยกตัวเศษออกเป็นสองส่วน:</p>
                <div class="math-block">{MB(
                    intg(mfrac(mi("x"), mrow(mn("1") + mo("+") + msup(mi("x"), mn("2")))), "x", mn("0"), mn("1"))
                    + mo("+") + intg(mfrac(mrow(msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + mi("x")), mrow(mn("1") + mo("+") + msup(mi("x"), mn("2")))), "x", mn("0"), mn("1"))
                )}</div>
                <p><strong>พจน์ที่ 1:</strong> ให้ {M(mi("u") + mo("=") + mn("1") + mo("+") + msup(mi("x"), mn("2")))}, {M(mi("d") + mi("u") + mo("=") + mn("2") + mi("x") + mi("d") + mi("x"))} ⇒ {M(mfrac(mn("1"), mn("2")) + eval_bar(func("ln", paren(mn("1") + mo("+") + msup(mi("x"), mn("2")))), mn("0"), mn("1")) + mo("=") + mfrac(mn("1"), mn("2")) + func("ln", mn("2")))}</p>
                <p><strong>พจน์ที่ 2:</strong> ให้ {M(mi("w") + mo("=") + msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + mi("x"))}, {M(mi("d") + mi("w") + mo("=") + mfrac(mrow(mi("d"), mi("x")), mrow(mn("1") + mo("+") + msup(mi("x"), mn("2")))))} ⇒ ขอบเขต {M(mn("0") + mo("→") + mfrac(mi("π"), mn("4")))}:</p>
                <div class="math-block">{MB(
                    intg(mi("w"), "w", mn("0"), mfrac(mi("π"), mn("4")))
                    + mo("=") + eval_bar(mfrac(msup(mi("w"), mn("2")), mn("2")), mn("0"), mfrac(mi("π"), mn("4")))
                    + mo("=") + mfrac(msup(mi("π"), mn("2")), mn("32"))
                )}</div>
                <p>รวมทั้งสองพจน์ได้ {M(mfrac(mn("1"), mn("2")) + func("ln", mn("2")) + mo("+") + mfrac(msup(mi("π"), mn("2")), mn("32")))}</p>
            """,
            "answer": f"{M(mfrac(mn('1'), mn('2')) + func('ln', mn('2')) + mo('+') + mfrac(msup(mi('π'), mn('2')), mn('32')))}",
        },
        # ---------------- Q6 ----------------
        {
            "num": 6, "tag": "MODIFIED", "star": True,
            "source": "ดัดแปลงจากหน้า 36 ((3x+4)/(x²−3x+2)) · 10 คะแนน",
            "lines": 12,
            "prompt": f"""
                <p>จงหา {M(intg(mfrac(mrow(msup(mi("x"), mn("2")) + mo("+") + mn("3") + mi("x") + mo("+") + mn("4")), mrow(msup(mi("x"), mn("2")) + mo("−") + mn("3") + mi("x") + mo("+") + mn("2"))), "x", mn("3"), mn("4")))}</p>
            """,
            "technique": "หารยาวพหุนาม (Long Division) ก่อนแยกเศษส่วนย่อย",
            "solution": f"""
                <p>เนื่องจากดีกรีเศษเท่ากับดีกรีส่วน (= 2) ต้อง<strong>หารยาว</strong>ก่อน:</p>
                <div class="math-block">{MB(
                    mfrac(mrow(msup(mi("x"), mn("2")) + mo("+") + mn("3") + mi("x") + mo("+") + mn("4")), mrow(msup(mi("x"), mn("2")) + mo("−") + mn("3") + mi("x") + mo("+") + mn("2")))
                    + mo("=") + mn("1") + mo("+") + mfrac(mrow(mn("6") + mi("x") + mo("+") + mn("2")), mrow(paren(mi("x") + mo("−") + mn("1")) + paren(mi("x") + mo("−") + mn("2"))))
                )}</div>
                <p>แยกเศษส่วนย่อย: {M(mfrac(mrow(mn("6") + mi("x") + mo("+") + mn("2")), mrow(paren(mi("x") + mo("−") + mn("1")) + paren(mi("x") + mo("−") + mn("2")))) + mo("=") + mfrac(mi("A"), mrow(mi("x") + mo("−") + mn("1"))) + mo("+") + mfrac(mi("B"), mrow(mi("x") + mo("−") + mn("2"))))}</p>
                <p>แทน {M(mi("x") + mo("=") + mn("1"))} ได้ {M(mi("A") + mo("=") + mo("−") + mn("8"))} &nbsp;|&nbsp; แทน {M(mi("x") + mo("=") + mn("2"))} ได้ {M(mi("B") + mo("=") + mn("14"))}</p>
                <div class="math-block">{MB(
                    intg(paren(mn("1") + mo("−") + mfrac(mn("8"), mrow(mi("x") + mo("−") + mn("1"))) + mo("+") + mfrac(mn("14"), mrow(mi("x") + mo("−") + mn("2")))), "x", mn("3"), mn("4"))
                    + mo("=") + eval_bar(mi("x") + mo("−") + mn("8") + func("ln", absval(mi("x") + mo("−") + mn("1"))) + mo("+") + mn("14") + func("ln", absval(mi("x") + mo("−") + mn("2"))), mn("3"), mn("4"))
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + paren(mn("4") + mo("−") + mn("8") + func("ln", mn("3")) + mo("+") + mn("14") + func("ln", mn("2")))
                    + mo("−") + paren(mn("3") + mo("−") + mn("8") + func("ln", mn("2")) + mo("+") + mn("0"))
                    + mo("=") + mn("1") + mo("+") + mn("22") + func("ln", mn("2")) + mo("−") + mn("8") + func("ln", mn("3"))
                )}</div>
            """,
            "answer": f"{M(mn('1') + mo('+') + mn('22') + func('ln', mn('2')) + mo('−') + mn('8') + func('ln', mn('3')))}",
        },
        # ---------------- Q7 ----------------
        {
            "num": 7, "tag": "NEW", "star": False,
            "source": "ไม่มีโจทย์ต้นฉบับในไฟล์ · 10 คะแนน",
            "lines": 12,
            "prompt": f"""
                <p><strong>(ข้อละ 5 คะแนน)</strong> จงหา</p>
                <p class="subq-row">
                  <span>(ก) {M(intg(msup(mi("x"), mn("2")) + func("ln", mi("x")), "x", mn("1"), mi("e")))}</span>
                  <span>(ข) {M(intg(mi("x") + msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + mi("x")))}</span>
                </p>
            """,
            "technique": "Integration by Parts (LIATE: เลือก ln x หรือ arctan x เป็น u)",
            "solution": f"""
                <p><strong>(ก)</strong> ให้ {M(mi("u") + mo("=") + func("ln", mi("x")) + mo(",") + mi("d") + mi("v") + mo("=") + msup(mi("x"), mn("2")) + mi("d") + mi("x"))} ⇒ {M(mi("d") + mi("u") + mo("=") + mfrac(mrow(mi("d"), mi("x")), mi("x")) + mo(",") + mi("v") + mo("=") + mfrac(msup(mi("x"), mn("3")), mn("3")))}</p>
                <div class="math-block">{MB(
                    intg(msup(mi("x"), mn("2")) + func("ln", mi("x")), "x", mn("1"), mi("e"))
                    + mo("=") + eval_bar(mfrac(msup(mi("x"), mn("3")), mn("3")) + func("ln", mi("x")), mn("1"), mi("e"))
                    + mo("−") + intg(mfrac(msup(mi("x"), mn("2")), mn("3")), "x", mn("1"), mi("e"))
                    + mo("=") + mfrac(msup(mi("e"), mn("3")), mn("3")) + mo("−") + paren(mfrac(msup(mi("e"), mn("3")) + mo("−") + mn("1"), mn("9")))
                    + mo("=") + mfrac(mrow(mn("2") + msup(mi("e"), mn("3")) + mo("+") + mn("1")), mn("9"))
                )}</div>
                <p><strong>(ข)</strong> ให้ {M(mi("u") + mo("=") + msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + mi("x") + mo(",") + mi("d") + mi("v") + mo("=") + mi("x") + mi("d") + mi("x"))} ⇒ {M(mi("d") + mi("u") + mo("=") + mfrac(mrow(mi("d"), mi("x")), mrow(mn("1") + mo("+") + msup(mi("x"), mn("2")))) + mo(",") + mi("v") + mo("=") + mfrac(msup(mi("x"), mn("2")), mn("2")))}</p>
                <div class="math-block">{MB(
                    intg(mi("x") + msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + mi("x"))
                    + mo("=") + mfrac(msup(mi("x"), mn("2")), mn("2")) + msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + mi("x")
                    + mo("−") + mfrac(mn("1"), mn("2")) + intg(mfrac(msup(mi("x"), mn("2")), mrow(mn("1") + mo("+") + msup(mi("x"), mn("2")))))
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + mfrac(msup(mi("x"), mn("2")), mn("2")) + msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + mi("x")
                    + mo("−") + mfrac(mn("1"), mn("2")) + paren(mi("x") + mo("−") + msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + mi("x")) + mo("+") + mi("C")
                    + mo("=") + mfrac(mrow(msup(mi("x"), mn("2")) + mo("+") + mn("1")), mn("2")) + msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + mi("x") + mo("−") + mfrac(mi("x"), mn("2")) + mo("+") + mi("C")
                )}</div>
            """,
            "answer": f"(ก) {M(mfrac(mrow(mn('2') + msup(mi('e'), mn('3')) + mo('+') + mn('1')), mn('9')))} &nbsp;·&nbsp; (ข) {M(mfrac(mrow(msup(mi('x'), mn('2')) + mo('+') + mn('1')), mn('2')) + msup(mi('tan', 'normal'), mrow(mo('−') + mn('1'))) + mi('x') + mo('−') + mfrac(mi('x'), mn('2')) + mo('+') + mi('C'))}",
        },
        # ---------------- Q8 ----------------
        {
            "num": 8, "tag": "NEW", "star": False,
            "source": "ไม่มีโจทย์ต้นฉบับในไฟล์ · 10 คะแนน",
            "lines": 11,
            "prompt": f"""
                <p>(ก) ประมาณ {M(intg(mfrac(mrow(mi("d"), mi("x")), mi("x")), "", mn("1"), mn("2")))} ด้วย Trapezoidal และ Simpson เมื่อ {M(mi("n") + mo("=") + mn("4"))} แล้วเทียบกับ {M(func("ln", mn("2")) + mo("≈") + mn("0.6931"))} (5 คะแนน)</p>
                <p>(ข) วัดความลึกของลำน้ำทุก ๆ 2 เมตรตลอดความกว้าง 12 เมตร ได้ 0, 1.8, 2.6, 3.1, 2.4, 1.2, 0 เมตร จงประมาณพื้นที่หน้าตัดด้วย Trapezoidal และ Simpson’s 1/3 Rule (5 คะแนน)</p>
            """,
            "technique": "Trapezoidal Rule และ Simpson's 1/3 Rule (จากฟังก์ชันและจากตารางข้อมูล)",
            "solution": f"""
                <p><strong>(ก)</strong> {M(mi("h") + mo("=") + mfrac(mrow(mn("2") + mo("−") + mn("1")), mn("4")) + mo("=") + mfrac(mn("1"), mn("4")))}, จุดแบ่ง {M(mn("1") + mo(",") + mfrac(mn("5"), mn("4")) + mo(",") + mfrac(mn("6"), mn("4")) + mo(",") + mfrac(mn("7"), mn("4")) + mo(",") + mn("2"))} ให้ค่า {M(func("f", paren(mi("x"))) + mo("=") + mfrac(mn("1"), mi("x")))} คือ {M(mn("1") + mo(",") + mfrac(mn("4"), mn("5")) + mo(",") + mfrac(mn("2"), mn("3")) + mo(",") + mfrac(mn("4"), mn("7")) + mo(",") + mfrac(mn("1"), mn("2")))}</p>
                <div class="math-block">{MB(
                    msub(mi("T"), mn("4")) + mo("=") + mfrac(mn("1"), mn("8")) + bracket(mn("1") + mo("+") + mn("2") + paren(mfrac(mn("4"), mn("5")) + mo("+") + mfrac(mn("2"), mn("3")) + mo("+") + mfrac(mn("4"), mn("7"))) + mo("+") + mfrac(mn("1"), mn("2")))
                    + mo("=") + mfrac(mn("1171"), mn("1680")) + mo("≈") + mn("0.697024")
                )}</div>
                <div class="math-block">{MB(
                    msub(mi("S"), mn("4")) + mo("=") + mfrac(mn("1"), mn("12")) + bracket(mn("1") + mo("+") + mn("4") + paren(mfrac(mn("4"), mn("5")) + mo("+") + mfrac(mn("4"), mn("7"))) + mo("+") + mn("2") + paren(mfrac(mn("2"), mn("3"))) + mo("+") + mfrac(mn("1"), mn("2")))
                    + mo("=") + mfrac(mn("1747"), mn("2520")) + mo("≈") + mn("0.693254")
                )}</div>
                <p>เทียบกับ {M(func("ln", mn("2")) + mo("≈") + mn("0.693147"))}: {M(msub(mi("S"), mn("4")))} คลาดเคลื่อนเพียง ~0.00011 ส่วน {M(msub(mi("T"), mn("4")))} คลาดเคลื่อน ~0.00388 (Simpson แม่นยำกว่ามาก)</p>
                <p><strong>(ข)</strong> ความกว้างช่วง {M(mi("h") + mo("=") + mn("2"))} เมตร, {M(mi("n") + mo("=") + mn("6"))} ช่วง:</p>
                <div class="math-block">{MB(
                    msub(mi("T"), mn("6")) + mo("=") + mfrac(mn("2"), mn("2")) + bracket(mn("0") + mo("+") + mn("2") + paren(mn("1.8") + mo("+") + mn("2.6") + mo("+") + mn("3.1") + mo("+") + mn("2.4") + mo("+") + mn("1.2")) + mo("+") + mn("0"))
                    + mo("=") + mn("22.2") + '<mspace width="0.35em"/>' + mtext("ตร.ม.")
                )}</div>
                <div class="math-block">{MB(
                    msub(mi("S"), mn("6")) + mo("=") + mfrac(mn("2"), mn("3")) + bracket(mn("0") + mo("+") + mn("4") + paren(mn("1.8") + mo("+") + mn("3.1") + mo("+") + mn("1.2")) + mo("+") + mn("2") + paren(mn("2.6") + mo("+") + mn("2.4")) + mo("+") + mn("0"))
                    + mo("=") + mfrac(mn("68.8"), mn("3")) + mo("≈") + mn("22.9333") + '<mspace width="0.35em"/>' + mtext("ตร.ม.")
                )}</div>
            """,
            "answer": "(ก) T₄ = 1171/1680 ≈ 0.6970, S₄ = 1747/2520 ≈ 0.6933 &nbsp;·&nbsp; (ข) T₆ = 22.2 ตร.ม., S₆ ≈ 22.9333 ตร.ม.",
        },
        # ---------------- Q9 ----------------
        {
            "num": 9, "tag": "NEW", "star": False,
            "source": "ไม่มีโจทย์ต้นฉบับในไฟล์ · 10 คะแนน",
            "lines": 10,
            "prompt": f"""
                <p>จงพิจารณาการลู่เข้า และหาค่าถ้าลู่เข้า</p>
                <p class="subq-row">
                  <span>(ก) {M(intg(mfrac(mrow(mi("d"), mi("x")), mrow(msup(mi("x"), mn("2")) + mo("+") + mn("4"))), "", mo("−") + mi("∞"), mi("∞")))} (4 คะแนน)</span>
                  <span>(ข) {M(intg(mi("x") + msup(mi("e"), mrow(mo("−") + mn("2") + mi("x"))), "x", mn("0"), mi("∞")))} (4 คะแนน)</span>
                </p>
                <p>(ค) {M(intg(msup(mi("x"), mrow(mo("−") + mi("p"))), "x", mn("1"), mi("∞")))} ลู่เข้าเมื่อ {M(mi("p"))} มีค่าใด (2 คะแนน)</p>
            """,
            "technique": "อินทิกรัลไม่ตรงแบบอนันต์สองฝั่ง, IBP + L'Hôpital, และ p-integral test",
            "solution": f"""
                <p><strong>(ก)</strong> แยกที่ {M(mi("x") + mo("=") + mn("0"))} (หรือใช้ความเป็นฟังก์ชันคู่):</p>
                <div class="math-block">{MB(
                    intg(mfrac(mrow(mi("d"), mi("x")), mrow(msup(mi("x"), mn("2")) + mo("+") + mn("4"))), "", mo("−") + mi("∞"), mi("∞"))
                    + mo("=") + mn("2") + lim("b", mi("∞"), eval_bar(mfrac(mn("1"), mn("2")) + msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + paren(mfrac(mi("x"), mn("2"))), mn("0"), mi("b")))
                    + mo("=") + lim("b", mi("∞"), msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + paren(mfrac(mi("b"), mn("2"))))
                    + mo("=") + mfrac(mi("π"), mn("2")) + mtext("  (ลู่เข้า)")
                )}</div>
                <p><strong>(ข)</strong> ใช้ IBP: {M(intg(mi("x") + msup(mi("e"), mrow(mo("−") + mn("2") + mi("x")))) + mo("=") + mo("−") + mfrac(mi("x"), mn("2")) + msup(mi("e"), mrow(mo("−") + mn("2") + mi("x"))) + mo("−") + mfrac(mn("1"), mn("4")) + msup(mi("e"), mrow(mo("−") + mn("2") + mi("x"))))}</p>
                <div class="math-block">{MB(
                    lim("b", mi("∞"), eval_bar(mo("−") + paren(mfrac(mi("x"), mn("2")) + mo("+") + mfrac(mn("1"), mn("4"))) + msup(mi("e"), mrow(mo("−") + mn("2") + mi("x"))), mn("0"), mi("b")))
                    + mo("=") + lim("b", mi("∞"), mo("−") + mfrac(mrow(mn("2") + mi("b") + mo("+") + mn("1")), mrow(mn("4") + msup(mi("e"), mrow(mn("2") + mi("b")))))) + mo("+") + mfrac(mn("1"), mn("4"))
                    + mo("=") + mn("0") + mo("+") + mfrac(mn("1"), mn("4")) + mo("=") + mfrac(mn("1"), mn("4")) + mtext("  (ลู่เข้า)")
                )}</div>
                <p>(หมายเหตุ: ใช้กฎของโลปิตาลได้ว่า {M(lim("b", mi("∞"), mfrac(mrow(mn("2") + mi("b") + mo("+") + mn("1")), mrow(mn("4") + msup(mi("e"), mrow(mn("2") + mi("b")))))) + mo("=") + mn("0"))} )</p>
                <p><strong>(ค)</strong> {M(intg(msup(mi("x"), mrow(mo("−") + mi("p"))), "x", mn("1"), mi("∞")))} ลู่เข้าเมื่อ <strong>{M(mi("p") + mo(">") + mn("1"))}</strong> (ค่าเท่ากับ {M(mfrac(mn("1"), mrow(mi("p") + mo("−") + mn("1"))))} ) และลู่ออกเมื่อ {M(mi("p") + mo("≤") + mn("1"))}</p>
            """,
            "answer": f"(ก) ลู่เข้าสู่ {M(mfrac(mi('π'), mn('2')))} &nbsp;·&nbsp; (ข) ลู่เข้าสู่ {M(mfrac(mn('1'), mn('4')))} &nbsp;·&nbsp; (ค) p &gt; 1",
        },
        # ---------------- Q10 ----------------
        {
            "num": 10, "tag": "NEW", "star": False,
            "source": "ไม่มีโจทย์ต้นฉบับในไฟล์ · 10 คะแนน",
            "lines": 10,
            "svg": svg_s2_q10_exam(),
            "prompt": f"""
                <p>ให้ {M(mi("R"))} เป็นบริเวณที่ปิดล้อมด้วย {M(mi("y") + mo("=") + msqrt(mi("x")))}, {M(mi("y") + mo("=") + mi("x") + mo("−") + mn("2"))} และแกน {M(mi("x"))}</p>
                <p>(ก) หาพื้นที่ของ {M(mi("R"))} โดยอินทิเกรตเทียบ {M(mi("y"))} (6 คะแนน)</p>
                <p>(ข) ตรวจคำตอบโดยอินทิเกรตเทียบ {M(mi("x"))} (4 คะแนน)</p>
            """,
            "technique": "เปรียบเทียบการหาพื้นที่เทียบ y (ช่วงเดียว) กับเทียบ x (ต้องแบ่ง 2 ช่วง)",
            "solution": f"""
                {svg_s2_q10_solution()}
                <p>หาจุดตัด: {M(msqrt(mi("x")) + mo("=") + mi("x") + mo("−") + mn("2"))} ⇒ {M(mi("x") + mo("=") + msup(paren(mi("x") + mo("−") + mn("2")), mn("2")) + mo("=") + msup(mi("x"), mn("2")) + mo("−") + mn("4") + mi("x") + mo("+") + mn("4"))} ⇒ {M(mi("x") + mo("=") + mn("4"))} (เพราะ {M(mi("y") + mo("≥") + mn("0"))}) ได้จุดตัด {M(paren(mn("4") + mo(",") + mn("2")))} และตัดแกน x ที่ {M(paren(mn("0") + mo(",") + mn("0")))} กับ {M(paren(mn("2") + mo(",") + mn("0")))}</p>
                <p><strong>(ก) เทียบ {M(mi("y"))}:</strong> ขอบขวาคือ {M(mi("x") + mo("=") + mi("y") + mo("+") + mn("2"))}, ขอบซ้ายคือ {M(mi("x") + mo("=") + msup(mi("y"), mn("2")))} สำหรับ {M(mn("0") + mo("≤") + mi("y") + mo("≤") + mn("2"))}:</p>
                <div class="math-block">{MB(
                    mtext("Area") + mo("=") + intg(paren(mi("y") + mo("+") + mn("2") + mo("−") + msup(mi("y"), mn("2"))), "y", mn("0"), mn("2"))
                    + mo("=") + eval_bar(mfrac(msup(mi("y"), mn("2")), mn("2")) + mo("+") + mn("2") + mi("y") + mo("−") + mfrac(msup(mi("y"), mn("3")), mn("3")), mn("0"), mn("2"))
                    + mo("=") + mn("2") + mo("+") + mn("4") + mo("−") + mfrac(mn("8"), mn("3")) + mo("=") + mfrac(mn("10"), mn("3"))
                )}</div>
                <p><strong>(ข) ตรวจคำตอบเทียบ {M(mi("x"))}:</strong> แบ่งที่ {M(mi("x") + mo("=") + mn("2"))}:</p>
                <div class="math-block">{MB(
                    mtext("Area") + mo("=") + intg(msqrt(mi("x")), "x", mn("0"), mn("2")) + mo("+") + intg(paren(msqrt(mi("x")) + mo("−") + paren(mi("x") + mo("−") + mn("2"))), "x", mn("2"), mn("4"))
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + eval_bar(mfrac(mn("2"), mn("3")) + msup(mi("x"), mfrac(mn("3"), mn("2"))), mn("0"), mn("4"))
                    + mo("−") + eval_bar(mfrac(msup(paren(mi("x") + mo("−") + mn("2")), mn("2")), mn("2")), mn("2"), mn("4"))
                    + mo("=") + mfrac(mn("16"), mn("3")) + mo("−") + mn("2") + mo("=") + mfrac(mn("10"), mn("3"))
                )}</div>
            """,
            "answer": f"{M(mfrac(mn('10'), mn('3')))} ตารางหน่วย (ตรงกันทั้งสองวิธี)",
        },
        # ---------------- Q11 (ADDED TUTORIAL) ----------------
        {
            "num": 11, "tag": "TUTORIAL", "star": False,
            "source": "โจทย์ติวเพิ่มเติม: กำลังสองสมบูรณ์ & เศษส่วนย่อยซ้ำ · 10 คะแนน",
            "lines": 12,
            "prompt": f"""
                <p><strong>(ข้อละ 5 คะแนน)</strong> จงหา</p>
                <p class="subq-row">
                  <span>(ก) {M(intg(mfrac(mrow(mn("2") + mi("x") + mo("+") + mn("5")), mrow(msup(mi("x"), mn("2")) + mo("+") + mn("2") + mi("x") + mo("+") + mn("5")))))}</span>
                  <span>(ข) {M(intg(mfrac(mrow(mi("x") + mo("+") + mn("3")), mrow(paren(mi("x") + mo("−") + mn("1")) + msup(paren(mi("x") + mo("+") + mn("1")), mn("2"))))))}</span>
                </p>
            """,
            "technique": "(ก) จัดตัวเศษเป็นอนุพันธ์ตัวส่วน + กำลังสองสมบูรณ์ &nbsp;·&nbsp; (ข) เศษส่วนย่อยกรณีตัวประกอบซ้ำ",
            "solution": f"""
                <p><strong>(ก)</strong> สังเกต {M(mfrac(mi("d"), mrow(mi("d") + mi("x"))) + paren(msup(mi("x"), mn("2")) + mo("+") + mn("2") + mi("x") + mo("+") + mn("5")) + mo("=") + mn("2") + mi("x") + mo("+") + mn("2"))} และ {M(msup(mi("x"), mn("2")) + mo("+") + mn("2") + mi("x") + mo("+") + mn("5") + mo("=") + msup(paren(mi("x") + mo("+") + mn("1")), mn("2")) + mo("+") + msup(mn("2"), mn("2")))}</p>
                <div class="math-block">{MB(
                    intg(mfrac(mrow(mn("2") + mi("x") + mo("+") + mn("5")), mrow(msup(mi("x"), mn("2")) + mo("+") + mn("2") + mi("x") + mo("+") + mn("5"))))
                    + mo("=") + intg(mfrac(mrow(mn("2") + mi("x") + mo("+") + mn("2")), mrow(msup(mi("x"), mn("2")) + mo("+") + mn("2") + mi("x") + mo("+") + mn("5"))))
                    + mo("+") + mn("3") + intg(mfrac(mrow(mi("d"), mi("x")), mrow(msup(paren(mi("x") + mo("+") + mn("1")), mn("2")) + mo("+") + msup(mn("2"), mn("2")))), "")
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + func("ln", paren(msup(mi("x"), mn("2")) + mo("+") + mn("2") + mi("x") + mo("+") + mn("5"))) + mo("+") + mfrac(mn("3"), mn("2")) + msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + paren(mfrac(mrow(mi("x") + mo("+") + mn("1")), mn("2"))) + mo("+") + mi("C")
                )}</div>
                <p><strong>(ข)</strong> ตั้งเศษส่วนย่อยสำหรับตัวประกอบซ้ำ {M(msup(paren(mi("x") + mo("+") + mn("1")), mn("2")))}:</p>
                <div class="math-block">{MB(
                    mfrac(mrow(mi("x") + mo("+") + mn("3")), mrow(paren(mi("x") + mo("−") + mn("1")) + msup(paren(mi("x") + mo("+") + mn("1")), mn("2"))))
                    + mo("=") + mfrac(mi("A"), mrow(mi("x") + mo("−") + mn("1"))) + mo("+") + mfrac(mi("B"), mrow(mi("x") + mo("+") + mn("1"))) + mo("+") + mfrac(mi("C"), msup(paren(mi("x") + mo("+") + mn("1")), mn("2")))
                )}</div>
                <p>คูณตลอดแล้วเทียบค่า: แทน {M(mi("x") + mo("=") + mn("1"))} ⇒ {M(mn("4") + mo("=") + mn("4") + mi("A") + mtext(" ⇒ ") + mi("A") + mo("=") + mn("1"))}; แทน {M(mi("x") + mo("=") + mo("−") + mn("1"))} ⇒ {M(mn("2") + mo("=") + mo("−") + mn("2") + mi("C") + mtext(" ⇒ ") + mi("C") + mo("=") + mo("−") + mn("1"))}; แทน {M(mi("x") + mo("=") + mn("0"))} ⇒ {M(mo("−") + mn("3") + mo("=") + mo("−") + mi("A") + mo("+") + mi("B") + mo("+") + mi("C") + mtext(" ⇒ ") + mi("B") + mo("=") + mo("−") + mn("1"))}</p>
                <div class="math-block">{MB(
                    intg(paren(mfrac(mn("1"), mrow(mi("x") + mo("−") + mn("1"))) + mo("−") + mfrac(mn("1"), mrow(mi("x") + mo("+") + mn("1"))) + mo("−") + mfrac(mn("1"), msup(paren(mi("x") + mo("+") + mn("1")), mn("2")))))
                    + mo("=") + func("ln", absval(mfrac(mrow(mi("x") + mo("−") + mn("1")), mrow(mi("x") + mo("+") + mn("1"))))) + mo("+") + mfrac(mn("1"), mrow(mi("x") + mo("+") + mn("1"))) + mo("+") + mi("C")
                )}</div>
            """,
            "answer": f"(ก) {M(func('ln', paren(msup(mi('x'), mn('2')) + mo('+') + mn('2') + mi('x') + mo('+') + mn('5'))) + mo('+') + mfrac(mn('3'), mn('2')) + msup(mi('tan', 'normal'), mrow(mo('−') + mn('1'))) + paren(mfrac(mrow(mi('x') + mo('+') + mn('1')), mn('2'))) + mo('+') + mi('C'))} &nbsp;·&nbsp; (ข) {M(func('ln', absval(mfrac(mrow(mi('x') + mo('−') + mn('1')), mrow(mi('x') + mo('+') + mn('1'))))) + mo('+') + mfrac(mn('1'), mrow(mi('x') + mo('+') + mn('1'))) + mo('+') + mi('C'))}",
        },
        # ---------------- Q12 (ADDED TUTORIAL [T-1]-STYLE) ----------------
        {
            "num": 12, "tag": "TUTORIAL", "star": False,
            "source": "โจทย์ติวเพิ่มเติม แนวจารย์ฝากมา [T-1] ระดับข้อสอบจริง · 10 คะแนน",
            "lines": 10,
            "svg": svg_s2_q12_exam(),
            "prompt": f"""
                <p>ให้ {M(mi("R"))} เป็นบริเวณที่ปิดล้อมด้วยเส้นตรง {M(mi("x") + mo("=") + mn("0"))} (ด้านซ้าย), {M(mi("x") + mo("=") + mn("2"))} (ด้านขวา), แกน {M(mi("x"))} (ด้านล่าง) และขอบบนประกอบด้วยเส้นตรง {M(mi("y") + mo("=") + mn("2") + mo("−") + mi("x"))} ({M(mn("0") + mo("≤") + mi("x") + mo("≤") + mn("1"))}) กับเส้นโค้ง {M(mi("y") + mo("=") + msup(mi("e"), mrow(mi("x") + mo("−") + mn("1"))))} ({M(mn("1") + mo("≤") + mi("x") + mo("≤") + mn("2"))})</p>
                <p>(ก) หาพื้นที่ของ {M(mi("R"))} โดยอินทิเกรตเทียบ {M(mi("x"))} (5 คะแนน)</p>
                <p>(ข) เขียนพื้นที่ของ {M(mi("R"))} ในรูปอินทิกรัลเทียบ {M(mi("y"))} และตรวจคำตอบ (5 คะแนน)</p>
            """,
            "technique": "ตั้งอินทิกรัล 2 แกนแบบมีแถบแยก 2 ชิ้น (②L และ ②R) คล้าย [T-1]",
            "solution": f"""
                {svg_s2_q12_solution()}
                <p><strong>(ก) เทียบ {M(mi("x"))}:</strong> ขอบบนเปลี่ยนสูตรที่ {M(mi("x") + mo("=") + mn("1"))}:</p>
                <div class="math-block">{MB(
                    mtext("Area") + mo("=") + intg(paren(mn("2") + mo("−") + mi("x")), "x", mn("0"), mn("1")) + mo("+") + intg(msup(mi("e"), mrow(mi("x") + mo("−") + mn("1"))), "x", mn("1"), mn("2"))
                    + mo("=") + eval_bar(mn("2") + mi("x") + mo("−") + mfrac(msup(mi("x"), mn("2")), mn("2")), mn("0"), mn("1")) + mo("+") + eval_bar(msup(mi("e"), mrow(mi("x") + mo("−") + mn("1"))), mn("1"), mn("2"))
                    + mo("=") + mfrac(mn("3"), mn("2")) + mo("+") + paren(mi("e") + mo("−") + mn("1")) + mo("=") + mi("e") + mo("+") + mfrac(mn("1"), mn("2"))
                )}</div>
                <p><strong>(ข) เทียบ {M(mi("y"))}:</strong> แปลงขอบเป็น {M(mi("x") + mo("=") + mn("2") + mo("−") + mi("y"))} และ {M(mi("x") + mo("=") + mn("1") + mo("+") + func("ln", mi("y")))} แบ่งเป็น 3 แถบ: ① {M(bracket(mn("0") + mo(",") + mn("1")))} กว้างเต็ม {M(mn("2"))}; ② {M(bracket(mn("1") + mo(",") + mn("2")))} แบ่งซ้าย-ขวา; ③ {M(bracket(mn("2") + mo(",") + mi("e")))}:</p>
                <div class="math-block">{MB(
                    mtext("Area") + mo("=") + intg(mn("2"), "y", mn("0"), mn("1"))
                    + mo("+") + intg(bracket(paren(mn("2") + mo("−") + mi("y")) + mo("+") + paren(mn("2") + mo("−") + paren(mn("1") + mo("+") + func("ln", mi("y"))))), "y", mn("1"), mn("2"))
                    + mo("+") + intg(paren(mn("2") + mo("−") + paren(mn("1") + mo("+") + func("ln", mi("y")))), "y", mn("2"), mi("e"))
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + mn("2") + mo("+") + intg(paren(mn("3") + mo("−") + mi("y")), "y", mn("1"), mn("2")) + mo("+") + intg(mn("1"), "y", mn("2"), mi("e")) + mo("−") + intg(func("ln", mi("y")), "y", mn("1"), mi("e"))
                    + mo("=") + mn("2") + mo("+") + mfrac(mn("3"), mn("2")) + mo("+") + paren(mi("e") + mo("−") + mn("2")) + mo("−") + eval_bar(mi("y") + func("ln", mi("y")) + mo("−") + mi("y"), mn("1"), mi("e"))
                    + mo("=") + mi("e") + mo("+") + mfrac(mn("3"), mn("2")) + mo("−") + mn("1") + mo("=") + mi("e") + mo("+") + mfrac(mn("1"), mn("2"))
                )}</div>
            """,
            "answer": f"{M(mi('e') + mo('+') + mfrac(mn('1'), mn('2')))} (≈ 3.2183 ตารางหน่วย)",
        },
    ]
