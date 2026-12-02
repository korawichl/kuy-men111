"""Questions and full step-by-step solutions for Set 3 (Complete Note + Tutorial 1)."""
from mathml_helpers import (
    math, mrow, mi, mn, mo, mtext, mfrac, msup, msub, msubsup, msqrt, mroot,
    paren, bracket, absval, intg, eval_bar, lim, piecewise, func, trig_pow
)
from svg_diagrams import svg_s1_q5_exam, svg_s1_q5_solution
from svg_diagrams_set3 import (
    svg_s3_q9a_exam, svg_s3_q9a_solution,
    svg_s3_q9b_exam, svg_s3_q9b_solution,
)

M = lambda inner: math(inner, "inline")
MB = lambda inner: math(inner, "block")

SET3_META = {
    "title": "MTH10102 Exam 3 (Integrals) — ชุดที่ 3: Complete Note & Tutorial 1 Examination",
    "subtitle": "อ้างอิงเอกสารเรียน MTH10102 Note (180 หน้า) + แนวข้อสอบตามสไลด์สรุป + โจทย์ติวครั้งแรก (เฉลยแยกไฟล์)",
    "total_score": 120,
    "time_note": "12 ข้อ ข้อละ 10 คะแนน รวม 120 คะแนน · เวลาแนะนำ 2 ชั่วโมง 30 นาที",
    "legend": "ORIGINAL = ตรงจากไฟล์ Note · MODIFIED = ดัดแปลงจากไฟล์ Note · TUTORIAL-1 = โจทย์จากติวครั้งแรก · ✱ = ต้นฉบับไม่มีวิธีทำจนจบ",
    "sol_title": "เฉลยละเอียด MTH10102 Exam 3 — ชุดที่ 3 (Complete Note & Tutorial 1)",
    "sol_subtitle": "แสดงวิธีทำครบทุกขั้นตอน พร้อมกราฟแบ่งพื้นที่ ตารางคำนวณ และการตรวจสอบคำตอบ",
}


def get_set3_questions():
    return [
        # ---------------- Q1 ----------------
        {
            "num": 1, "tag": "TUTORIAL-1", "star": False,
            "source": "ติวครั้งแรก & Note หน้า 23, 27 · 10 คะแนน",
            "prompt": f"""
                <p>(ก) กำหนด {M(func("f", paren(mi("x"))) + mo("=") + piecewise([
                    (msup(mi("x"), mn("3")) + mo("−") + mn("4"), mi("x") + mo("≤") + mn("2")),
                    (msup(mn("2"), mi("x")), mn("2") + mo("<") + mi("x") + mo("≤") + mn("4")),
                    (mn("16"), mi("x") + mo(">") + mn("4")),
                ]))} &nbsp; จงหา {M(intg(func("f", paren(mi("x"))), "x", mo("−") + mn("1"), mn("1")))} (2 คะแนน) และ {M(intg(func("f", paren(mi("x"))), "x", mn("0"), mn("5")))} (4 คะแนน)</p>
                <p>(ข) จงหา {M(intg(absval(msup(mi("x"), mn("2")) + mo("−") + mn("4")), "x", mn("0"), mn("3")))} (4 คะแนน)</p>
            """,
            "technique": "สมบัติการแบ่งช่วงอินทิกรัลจำกัดเขต (Definite Integral) และฟังก์ชันค่าสัมบูรณ์",
            "solution": f"""
                <p><strong>(ก) ส่วนที่ 1:</strong> บนช่วง {M(bracket(mo("−") + mn("1") + mo(",") + mn("1")))} เงื่อนไขคือ {M(mi("x") + mo("≤") + mn("2"))} ดังนั้น {M(func("f", paren(mi("x"))) + mo("=") + msup(mi("x"), mn("3")) + mo("−") + mn("4"))}</p>
                <div class="math-block">{MB(
                    intg(func("f", paren(mi("x"))), "x", mo("−") + mn("1"), mn("1"))
                    + mo("=") + intg(paren(msup(mi("x"), mn("3")) + mo("−") + mn("4")), "x", mo("−") + mn("1"), mn("1"))
                    + mo("=") + eval_bar(mfrac(msup(mi("x"), mn("4")), mn("4")) + mo("−") + mn("4") + mi("x"), mo("−") + mn("1"), mn("1"))
                    + mo("=") + paren(mfrac(mn("1"), mn("4")) + mo("−") + mn("4")) + mo("−") + paren(mfrac(mn("1"), mn("4")) + mo("+") + mn("4")) + mo("=") + mo("−") + mn("8")
                )}</div>
                <p><strong>(ก) ส่วนที่ 2:</strong> แบ่งช่วง {M(bracket(mn("0") + mo(",") + mn("5")))} ที่จุดเปลี่ยนสูตร {M(mi("x") + mo("=") + mn("2"))} และ {M(mi("x") + mo("=") + mn("4"))}</p>
                <div class="math-block">{MB(
                    intg(func("f", paren(mi("x"))), "x", mn("0"), mn("5"))
                    + mo("=") + intg(paren(msup(mi("x"), mn("3")) + mo("−") + mn("4")), "x", mn("0"), mn("2"))
                    + mo("+") + intg(msup(mn("2"), mi("x")), "x", mn("2"), mn("4"))
                    + mo("+") + intg(mn("16"), "x", mn("4"), mn("5"))
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + eval_bar(mfrac(msup(mi("x"), mn("4")), mn("4")) + mo("−") + mn("4") + mi("x"), mn("0"), mn("2"))
                    + mo("+") + eval_bar(mfrac(msup(mn("2"), mi("x")), func("ln", mn("2"))), mn("2"), mn("4"))
                    + mo("+") + eval_bar(mn("16") + mi("x"), mn("4"), mn("5"))
                    + mo("=") + paren(mn("4") + mo("−") + mn("8")) + mo("+") + mfrac(mn("16") + mo("−") + mn("4"), func("ln", mn("2"))) + mo("+") + mn("16")
                    + mo("=") + mn("12") + mo("+") + mfrac(mn("12"), func("ln", mn("2")))
                )}</div>
                <p><strong>(ข)</strong> พิจารณาเครื่องหมายของ {M(msup(mi("x"), mn("2")) + mo("−") + mn("4"))} บน {M(bracket(mn("0") + mo(",") + mn("3")))}: เมื่อ {M(mn("0") + mo("≤") + mi("x") + mo("≤") + mn("2"))} ได้ {M(msup(mi("x"), mn("2")) + mo("−") + mn("4") + mo("≤") + mn("0"))} และเมื่อ {M(mn("2") + mo("<") + mi("x") + mo("≤") + mn("3"))} ได้ {M(msup(mi("x"), mn("2")) + mo("−") + mn("4") + mo(">") + mn("0"))}</p>
                <div class="math-block">{MB(
                    intg(absval(msup(mi("x"), mn("2")) + mo("−") + mn("4")), "x", mn("0"), mn("3"))
                    + mo("=") + intg(paren(mn("4") + mo("−") + msup(mi("x"), mn("2"))), "x", mn("0"), mn("2"))
                    + mo("+") + intg(paren(msup(mi("x"), mn("2")) + mo("−") + mn("4")), "x", mn("2"), mn("3"))
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + paren(mn("8") + mo("−") + mfrac(mn("8"), mn("3"))) + mo("+") + paren(paren(mn("9") + mo("−") + mn("12")) + mo("−") + paren(mfrac(mn("8"), mn("3")) + mo("−") + mn("8")))
                    + mo("=") + mfrac(mn("16"), mn("3")) + mo("+") + mfrac(mn("7"), mn("3")) + mo("=") + mfrac(mn("23"), mn("3"))
                )}</div>
            """,
            "answer": f"(ก) {M(mo('−') + mn('8'))} และ {M(mn('12') + mo('+') + mfrac(mn('12'), func('ln', mn('2'))))} &nbsp;·&nbsp; (ข) {M(mfrac(mn('23'), mn('3')))}",
        },
        # ---------------- Q2 ----------------
        {
            "num": 2, "tag": "TUTORIAL-1", "star": False,
            "source": "ติวครั้งแรก & Note หน้า 36, 47, 62 · 10 คะแนน",
            "prompt": f"""
                <p>จงหาค่าอินทิกรัลต่อไปนี้</p>
                <p class="subq-row">
                  <span>(ก) {M(intg(mfrac(func("sin", paren(func("ln", mi("x")))), mi("x"))))} (3 คะแนน)</span>
                  <span>(ข) {M(intg(mfrac(msup(mi("x"), mn("3")), msqrt(mn("9") + mo("−") + msup(mi("x"), mn("4"))))))} (3 คะแนน)</span>
                  <span>(ค) {M(intg(mi("x") + msup(mi("e"), mrow(mn("4") + msup(mi("x"), mn("2")) + mo("+") + mn("1"))), "x", mn("0"), mn("1")))} (4 คะแนน)</span>
                </p>
            """,
            "technique": "u-Substitution (เปลี่ยนตัวแปรทั้งแบบไม่จำกัดเขตและแบบเปลี่ยนลิมิต)",
            "solution": f"""
                <p><strong>(ก)</strong> ให้ {M(mi("u") + mo("=") + func("ln", mi("x")))} จะได้ {M(mi("d") + mi("u") + mo("=") + mfrac(mn("1"), mi("x")) + mi("d") + mi("x"))}</p>
                <div class="math-block">{MB(
                    intg(mfrac(func("sin", paren(func("ln", mi("x")))), mi("x")))
                    + mo("=") + intg(func("sin", mi("u")), "u")
                    + mo("=") + mo("−") + func("cos", mi("u")) + mo("+") + mi("C")
                    + mo("=") + mo("−") + func("cos", paren(func("ln", mi("x")))) + mo("+") + mi("C")
                )}</div>
                <p><strong>(ข)</strong> ให้ {M(mi("u") + mo("=") + mn("9") + mo("−") + msup(mi("x"), mn("4")))} จะได้ {M(mi("d") + mi("u") + mo("=") + mo("−") + mn("4") + msup(mi("x"), mn("3")) + mi("d") + mi("x"))} หรือ {M(msup(mi("x"), mn("3")) + mi("d") + mi("x") + mo("=") + mo("−") + mfrac(mrow(mi("d"), mi("u")), mn("4")))}</p>
                <div class="math-block">{MB(
                    intg(mfrac(msup(mi("x"), mn("3")), msqrt(mn("9") + mo("−") + msup(mi("x"), mn("4")))))
                    + mo("=") + mo("−") + mfrac(mn("1"), mn("4")) + intg(msup(mi("u"), mrow(mo("−") + mfrac(mn("1"), mn("2")))), "u")
                    + mo("=") + mo("−") + mfrac(mn("1"), mn("4")) + mo("⋅") + mn("2") + msup(mi("u"), mfrac(mn("1"), mn("2"))) + mo("+") + mi("C")
                    + mo("=") + mo("−") + mfrac(mn("1"), mn("2")) + msqrt(mn("9") + mo("−") + msup(mi("x"), mn("4"))) + mo("+") + mi("C")
                )}</div>
                <p><strong>(ค)</strong> ให้ {M(mi("u") + mo("=") + mn("4") + msup(mi("x"), mn("2")) + mo("+") + mn("1"))} ⇒ {M(mi("d") + mi("u") + mo("=") + mn("8") + mi("x") + mi("d") + mi("x"))}; เปลี่ยนขอบเขต: {M(mi("x") + mo("=") + mn("0") + mo("→") + mi("u") + mo("=") + mn("1"))} และ {M(mi("x") + mo("=") + mn("1") + mo("→") + mi("u") + mo("=") + mn("5"))}</p>
                <div class="math-block">{MB(
                    intg(mi("x") + msup(mi("e"), mrow(mn("4") + msup(mi("x"), mn("2")) + mo("+") + mn("1"))), "x", mn("0"), mn("1"))
                    + mo("=") + mfrac(mn("1"), mn("8")) + intg(msup(mi("e"), mi("u")), "u", mn("1"), mn("5"))
                    + mo("=") + mfrac(mn("1"), mn("8")) + eval_bar(msup(mi("e"), mi("u")), mn("1"), mn("5"))
                    + mo("=") + mfrac(mrow(msup(mi("e"), mn("5")) + mo("−") + mi("e")), mn("8"))
                )}</div>
            """,
            "answer": f"(ก) {M(mo('−') + func('cos', paren(func('ln', mi('x')))) + mo('+') + mi('C'))} &nbsp;·&nbsp; (ข) {M(mo('−') + mfrac(mn('1'), mn('2')) + msqrt(mn('9') + mo('−') + msup(mi('x'), mn('4'))) + mo('+') + mi('C'))} &nbsp;·&nbsp; (ค) {M(mfrac(mrow(msup(mi('e'), mn('5')) + mo('−') + mi('e')), mn('8')))}",
        },
        # ---------------- Q3 ----------------
        {
            "num": 3, "tag": "TUTORIAL-1", "star": False,
            "source": "ติวครั้งแรก & Note หน้า 69–72 · 10 คะแนน",
            "prompt": f"""
                <p>จงหาอินทิกรัลฟังก์ชันตรีโกณมิติต่อไปนี้</p>
                <p class="subq-row">
                  <span>(ก) {M(intg(trig_pow("cos", mn("2"), mrow(mn("3") + mi("x")))))} (3 คะแนน)</span>
                  <span>(ข) {M(intg(trig_pow("cos", mn("3"), mi("x")) + msqrt(func("sin", mi("x")))))} (4 คะแนน)</span>
                  <span>(ค) {M(intg(func("sin", mrow(mn("3") + mi("x"))) + func("cos", mrow(mn("5") + mi("x")))))} (3 คะแนน)</span>
                </p>
            """,
            "technique": "เอกลักษณ์ลดกำลัง (Half-Angle), แยก cos x dx สำหรับกำลังคี่, และ Product-to-Sum",
            "solution": f"""
                <p><strong>(ก)</strong> ใช้สูตรลดกำลัง {M(trig_pow("cos", mn("2"), mi("θ")) + mo("=") + mfrac(mrow(mn("1") + mo("+") + func("cos", mrow(mn("2") + mi("θ")))), mn("2")))} โดยให้ {M(mi("θ") + mo("=") + mn("3") + mi("x"))}:</p>
                <div class="math-block">{MB(
                    intg(trig_pow("cos", mn("2"), mrow(mn("3") + mi("x"))))
                    + mo("=") + mfrac(mn("1"), mn("2")) + intg(paren(mn("1") + mo("+") + func("cos", mrow(mn("6") + mi("x")))))
                    + mo("=") + mfrac(mn("1"), mn("2")) + paren(mi("x") + mo("+") + mfrac(func("sin", mrow(mn("6") + mi("x"))), mn("6"))) + mo("+") + mi("C")
                    + mo("=") + mfrac(mi("x"), mn("2")) + mo("+") + mfrac(func("sin", mrow(mn("6") + mi("x"))), mn("12")) + mo("+") + mi("C")
                )}</div>
                <p><strong>(ข)</strong> แยก {M(func("cos", mi("x")) + mi("d") + mi("x"))} แล้วแทน {M(trig_pow("cos", mn("2"), mi("x")) + mo("=") + mn("1") + mo("−") + trig_pow("sin", mn("2"), mi("x")))}, ให้ {M(mi("u") + mo("=") + func("sin", mi("x")))}, {M(mi("d") + mi("u") + mo("=") + func("cos", mi("x")) + mi("d") + mi("x"))}:</p>
                <div class="math-block">{MB(
                    intg(trig_pow("cos", mn("3"), mi("x")) + msqrt(func("sin", mi("x"))))
                    + mo("=") + intg(paren(mn("1") + mo("−") + msup(mi("u"), mn("2"))) + msup(mi("u"), mfrac(mn("1"), mn("2"))), "u")
                    + mo("=") + intg(paren(msup(mi("u"), mfrac(mn("1"), mn("2"))) + mo("−") + msup(mi("u"), mfrac(mn("5"), mn("2")))), "u")
                    + mo("=") + mfrac(mn("2"), mn("3")) + trig_pow("sin", mfrac(mn("3"), mn("2")), mi("x")) + mo("−") + mfrac(mn("2"), mn("7")) + trig_pow("sin", mfrac(mn("7"), mn("2")), mi("x")) + mo("+") + mi("C")
                )}</div>
                <p><strong>(ค)</strong> ใช้ {M(func("sin", mi("A")) + func("cos", mi("B")) + mo("=") + mfrac(mn("1"), mn("2")) + bracket(func("sin", paren(mi("A") + mo("+") + mi("B"))) + mo("+") + func("sin", paren(mi("A") + mo("−") + mi("B")))))}:</p>
                <div class="math-block">{MB(
                    intg(func("sin", mrow(mn("3") + mi("x"))) + func("cos", mrow(mn("5") + mi("x"))))
                    + mo("=") + mfrac(mn("1"), mn("2")) + intg(paren(func("sin", mrow(mn("8") + mi("x"))) + mo("−") + func("sin", mrow(mn("2") + mi("x")))))
                    + mo("=") + mo("−") + mfrac(func("cos", mrow(mn("8") + mi("x"))), mn("16")) + mo("+") + mfrac(func("cos", mrow(mn("2") + mi("x"))), mn("4")) + mo("+") + mi("C")
                )}</div>
            """,
            "answer": f"(ก) {M(mfrac(mi('x'), mn('2')) + mo('+') + mfrac(func('sin', mrow(mn('6') + mi('x'))), mn('12')) + mo('+') + mi('C'))} &nbsp;·&nbsp; (ข) {M(mfrac(mn('2'), mn('3')) + trig_pow('sin', mfrac(mn('3'), mn('2')), mi('x')) + mo('−') + mfrac(mn('2'), mn('7')) + trig_pow('sin', mfrac(mn('7'), mn('2')), mi('x')) + mo('+') + mi('C'))} &nbsp;·&nbsp; (ค) {M(mo('−') + mfrac(func('cos', mrow(mn('8') + mi('x'))), mn('16')) + mo('+') + mfrac(func('cos', mrow(mn('2') + mi('x'))), mn('4')) + mo('+') + mi('C'))}",
        },
        # ---------------- Q4 ----------------
        {
            "num": 4, "tag": "ORIGINAL", "star": False,
            "source": "Note หน้า 81 และ 83–84 · 10 คะแนน",
            "prompt": f"""
                <p>จงหาค่าอินทิกรัลต่อไปนี้โดยใช้วิธีแยกส่วน (Integration by Parts)</p>
                <p class="subq-row">
                  <span>(ก) {M(intg(mi("x") + func("ln", mi("x"))))} (4 คะแนน)</span>
                  <span>(ข) {M(intg(mfrac(mrow(mi("x") + msup(mi("e"), mi("x"))), msup(paren(mn("1") + mo("+") + mi("x")), mn("2")))))} (6 คะแนน)</span>
                </p>
            """,
            "technique": "Integration by Parts (LIATE และการเลือก u, dv ที่ตัดพจน์ได้อย่างลงตัว)",
            "solution": f"""
                <p><strong>(ก)</strong> ตามลำดับ LIATE เลือก {M(mi("u") + mo("=") + func("ln", mi("x")))} และ {M(mi("d") + mi("v") + mo("=") + mi("x") + mi("d") + mi("x"))} ⇒ {M(mi("d") + mi("u") + mo("=") + mfrac(mrow(mi("d"), mi("x")), mi("x")))}, {M(mi("v") + mo("=") + mfrac(msup(mi("x"), mn("2")), mn("2")))}:</p>
                <div class="math-block">{MB(
                    intg(mi("x") + func("ln", mi("x")))
                    + mo("=") + mfrac(msup(mi("x"), mn("2")), mn("2")) + func("ln", mi("x")) + mo("−") + intg(mfrac(msup(mi("x"), mn("2")), mn("2")) + mo("⋅") + mfrac(mn("1"), mi("x")))
                    + mo("=") + mfrac(msup(mi("x"), mn("2")), mn("2")) + func("ln", mi("x")) + mo("−") + mfrac(msup(mi("x"), mn("2")), mn("4")) + mo("+") + mi("C")
                )}</div>
                <p><strong>(ข)</strong> ให้ {M(mi("u") + mo("=") + mi("x") + msup(mi("e"), mi("x")))} และ {M(mi("d") + mi("v") + mo("=") + mfrac(mrow(mi("d"), mi("x")), msup(paren(mn("1") + mo("+") + mi("x")), mn("2"))))} จะได้ {M(mi("d") + mi("u") + mo("=") + msup(mi("e"), mi("x")) + paren(mi("x") + mo("+") + mn("1")) + mi("d") + mi("x"))} และ {M(mi("v") + mo("=") + mo("−") + mfrac(mn("1"), mrow(mi("x") + mo("+") + mn("1"))))}:</p>
                <div class="math-block">{MB(
                    intg(mfrac(mrow(mi("x") + msup(mi("e"), mi("x"))), msup(paren(mn("1") + mo("+") + mi("x")), mn("2"))))
                    + mo("=") + paren(mi("x") + msup(mi("e"), mi("x"))) + paren(mo("−") + mfrac(mn("1"), mrow(mi("x") + mo("+") + mn("1"))))
                    + mo("−") + intg(paren(mo("−") + mfrac(mn("1"), mrow(mi("x") + mo("+") + mn("1")))) + msup(mi("e"), mi("x")) + paren(mi("x") + mo("+") + mn("1")))
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + mo("−") + mfrac(mrow(mi("x") + msup(mi("e"), mi("x"))), mrow(mi("x") + mo("+") + mn("1"))) + mo("+") + intg(msup(mi("e"), mi("x")))
                    + mo("=") + mo("−") + mfrac(mrow(mi("x") + msup(mi("e"), mi("x"))), mrow(mi("x") + mo("+") + mn("1"))) + mo("+") + msup(mi("e"), mi("x")) + mo("+") + mi("C")
                    + mo("=") + mfrac(msup(mi("e"), mi("x")), mrow(mi("x") + mo("+") + mn("1"))) + mo("+") + mi("C")
                )}</div>
            """,
            "answer": f"(ก) {M(mfrac(msup(mi('x'), mn('2')), mn('2')) + func('ln', mi('x')) + mo('−') + mfrac(msup(mi('x'), mn('2')), mn('4')) + mo('+') + mi('C'))} &nbsp;·&nbsp; (ข) {M(mfrac(msup(mi('e'), mi('x')), mrow(mi('x') + mo('+') + mn('1'))) + mo('+') + mi('C'))}",
        },
        # ---------------- Q5 ----------------
        {
            "num": 5, "tag": "ORIGINAL", "star": False,
            "source": "Note หน้า 85–88 · 10 คะแนน",
            "prompt": f"""
                <p>จงหาค่าอินทิกรัลต่อไปนี้ (ต้องใช้การแยกส่วนมากกว่า 1 ครั้ง)</p>
                <p class="subq-row">
                  <span>(ก) {M(intg(msup(mi("x"), mn("2")) + msup(mi("e"), mi("x"))))} (4 คะแนน)</span>
                  <span>(ข) {M(intg(msup(mi("e"), mi("x")) + func("cos", mrow(mn("3") + mi("x")))))} (6 คะแนน)</span>
                </p>
            """,
            "technique": "(ก) Tabular Integration (วิธีตาราง) &nbsp;·&nbsp; (ข) Integration by Parts แบบวนซ้ำ (Cyclic IBP)",
            "solution": f"""
                <p><strong>(ก)</strong> ใช้ตารางแยกส่วน (ดิฟ {M(mi("u") + mo("=") + msup(mi("x"), mn("2")))} จนเป็น 0 และอินทิเกรต {M(mi("d") + mi("v") + mo("=") + msup(mi("e"), mi("x")) + mi("d") + mi("x"))}) ตาม Note หน้า 86:</p>
                <table class="num-table">
                  <tr><th>เครื่องหมาย</th><th>u (diff)</th><th>dv (∫)</th><th>พจน์ในคำตอบ</th></tr>
                  <tr><td>+</td><td>x²</td><td>eˣ</td><td>+x²eˣ</td></tr>
                  <tr><td>−</td><td>2x</td><td>eˣ</td><td>−2xeˣ</td></tr>
                  <tr><td>+</td><td>2</td><td>eˣ</td><td>+2eˣ</td></tr>
                  <tr><td></td><td>0</td><td>eˣ</td><td>(หยุด)</td></tr>
                </table>
                <div class="math-block">{MB(
                    intg(msup(mi("x"), mn("2")) + msup(mi("e"), mi("x")))
                    + mo("=") + msup(mi("x"), mn("2")) + msup(mi("e"), mi("x")) + mo("−") + mn("2") + mi("x") + msup(mi("e"), mi("x")) + mo("+") + mn("2") + msup(mi("e"), mi("x")) + mo("+") + mi("C")
                    + mo("=") + paren(msup(mi("x"), mn("2")) + mo("−") + mn("2") + mi("x") + mo("+") + mn("2")) + msup(mi("e"), mi("x")) + mo("+") + mi("C")
                )}</div>
                <p><strong>(ข)</strong> ให้ {M(mi("I") + mo("=") + intg(msup(mi("e"), mi("x")) + func("cos", mrow(mn("3") + mi("x")))))} ใช้ IBP รอบ 1: {M(mi("u") + mo("=") + func("cos", mrow(mn("3") + mi("x"))) + mo(",") + mi("d") + mi("v") + mo("=") + msup(mi("e"), mi("x")) + mi("d") + mi("x"))}:</p>
                <div class="math-block">{MB(
                    mi("I") + mo("=") + msup(mi("e"), mi("x")) + func("cos", mrow(mn("3") + mi("x"))) + mo("+") + mn("3") + intg(msup(mi("e"), mi("x")) + func("sin", mrow(mn("3") + mi("x"))))
                )}</div>
                <p>ใช้ IBP รอบ 2 กับ {M(intg(msup(mi("e"), mi("x")) + func("sin", mrow(mn("3") + mi("x")))))} โดยให้ {M(msub(mi("u"), mn("1")) + mo("=") + func("sin", mrow(mn("3") + mi("x"))) + mo(",") + mi("d") + msub(mi("v"), mn("1")) + mo("=") + msup(mi("e"), mi("x")) + mi("d") + mi("x"))}:</p>
                <div class="math-block">{MB(
                    mi("I") + mo("=") + msup(mi("e"), mi("x")) + func("cos", mrow(mn("3") + mi("x"))) + mo("+") + mn("3") + bracket(msup(mi("e"), mi("x")) + func("sin", mrow(mn("3") + mi("x"))) + mo("−") + mn("3") + intg(msup(mi("e"), mi("x")) + func("cos", mrow(mn("3") + mi("x")))))
                    + mo("=") + msup(mi("e"), mi("x")) + func("cos", mrow(mn("3") + mi("x"))) + mo("+") + mn("3") + msup(mi("e"), mi("x")) + func("sin", mrow(mn("3") + mi("x"))) + mo("−") + mn("9") + mi("I")
                )}</div>
                <p>ย้ายข้าง {M(mn("10") + mi("I") + mo("=") + msup(mi("e"), mi("x")) + paren(func("cos", mrow(mn("3") + mi("x"))) + mo("+") + mn("3") + func("sin", mrow(mn("3") + mi("x")))))} ดังนั้น {M(mi("I") + mo("=") + mfrac(mn("1"), mn("10")) + msup(mi("e"), mi("x")) + paren(func("cos", mrow(mn("3") + mi("x"))) + mo("+") + mn("3") + func("sin", mrow(mn("3") + mi("x")))) + mo("+") + mi("C"))}</p>
            """,
            "answer": f"(ก) {M(paren(msup(mi('x'), mn('2')) + mo('−') + mn('2') + mi('x') + mo('+') + mn('2')) + msup(mi('e'), mi('x')) + mo('+') + mi('C'))} &nbsp;·&nbsp; (ข) {M(mfrac(mn('1'), mn('10')) + msup(mi('e'), mi('x')) + paren(func('cos', mrow(mn('3') + mi('x'))) + mo('+') + mn('3') + func('sin', mrow(mn('3') + mi('x')))) + mo('+') + mi('C'))}",
        },
        # ---------------- Q6 ----------------
        {
            "num": 6, "tag": "ORIGINAL", "star": False,
            "source": "Note หน้า 95, 99–102 · 10 คะแนน",
            "prompt": f"""
                <p>(ก) จงเขียนรูปแบบการแยกเศษส่วนย่อยของ {M(mfrac(mrow(mn("3") + mi("x") + mo("+") + mn("1")), mrow(msup(mi("x"), mn("2")) + paren(msup(mi("x"), mn("2")) + mo("+") + mn("3") + mi("x") + mo("+") + mn("7")) + paren(msup(mi("x"), mn("2")) + mo("+") + mn("1")))))} โดยไม่ต้องหาค่าคงที่ (3 คะแนน)</p>
                <p class="subq-row">
                  <span>(ข) จงหา {M(intg(mfrac(mrow(mn("2") + msup(mi("x"), mn("2")) + mo("−") + mn("3") + mi("x") + mo("+") + mn("4")), mrow(paren(mi("x") + mo("+") + mn("1")) + msup(paren(mi("x") + mo("−") + mn("2")), mn("2"))))))} (3 คะแนน)</span>
                  <span>(ค) จงหา {M(intg(mfrac(mrow(mn("2") + msup(mi("x"), mn("2")) + mo("+") + mn("5") + mi("x") + mo("−") + mn("1")), msup(paren(mi("x") + mo("+") + mn("1")), mn("2")))))} (4 คะแนน)</span>
                </p>
            """,
            "technique": "Partial Fractions: การตั้งรูปตัวประกอบซ้ำ/ลดทอนไม่ได้, หาสัมประสิทธิ์, และหารยาวพหุนาม",
            "solution": f"""
                <p><strong>(ก)</strong> {M(msup(mi("x"), mn("2")))} เป็นตัวประกอบเชิงเส้นซ้ำ 2 ครั้ง ส่วน {M(msup(mi("x"), mn("2")) + mo("+") + mn("3") + mi("x") + mo("+") + mn("7"))} ({M(mi("Δ") + mo("=") + mn("9") + mo("−") + mn("28") + mo("<") + mn("0"))}) และ {M(msup(mi("x"), mn("2")) + mo("+") + mn("1"))} เป็นพหุนามกำลังสองลดทอนไม่ได้:</p>
                <div class="math-block">{MB(
                    mfrac(mrow(mn("3") + mi("x") + mo("+") + mn("1")), mrow(msup(mi("x"), mn("2")) + paren(msup(mi("x"), mn("2")) + mo("+") + mn("3") + mi("x") + mo("+") + mn("7")) + paren(msup(mi("x"), mn("2")) + mo("+") + mn("1"))))
                    + mo("=") + mfrac(mi("A"), mi("x")) + mo("+") + mfrac(mi("B"), msup(mi("x"), mn("2"))) + mo("+") + mfrac(mrow(mi("C") + mi("x") + mo("+") + mi("D")), mrow(msup(mi("x"), mn("2")) + mo("+") + mn("3") + mi("x") + mo("+") + mn("7"))) + mo("+") + mfrac(mrow(mi("E") + mi("x") + mo("+") + mi("F")), mrow(msup(mi("x"), mn("2")) + mo("+") + mn("1")))
                )}</div>
                <p><strong>(ข)</strong> ตั้งรูป {M(mfrac(mrow(mn("2") + msup(mi("x"), mn("2")) + mo("−") + mn("3") + mi("x") + mo("+") + mn("4")), mrow(paren(mi("x") + mo("+") + mn("1")) + msup(paren(mi("x") + mo("−") + mn("2")), mn("2")))) + mo("=") + mfrac(mi("A"), mrow(mi("x") + mo("+") + mn("1"))) + mo("+") + mfrac(mi("B"), mrow(mi("x") + mo("−") + mn("2"))) + mo("+") + mfrac(mi("C"), msup(paren(mi("x") + mo("−") + mn("2")), mn("2"))))}:</p>
                <p>คูณตลอดได้ {M(mn("2") + msup(mi("x"), mn("2")) + mo("−") + mn("3") + mi("x") + mo("+") + mn("4") + mo("=") + mi("A") + msup(paren(mi("x") + mo("−") + mn("2")), mn("2")) + mo("+") + mi("B") + paren(mi("x") + mo("+") + mn("1")) + paren(mi("x") + mo("−") + mn("2")) + mo("+") + mi("C") + paren(mi("x") + mo("+") + mn("1")))}; แทน {M(mi("x") + mo("=") + mo("−") + mn("1"))} ⇒ {M(mi("A") + mo("=") + mn("1"))}, แทน {M(mi("x") + mo("=") + mn("2"))} ⇒ {M(mi("C") + mo("=") + mn("2"))}, แทน {M(mi("x") + mo("=") + mn("0"))} ⇒ {M(mi("B") + mo("=") + mn("1"))}</p>
                <div class="math-block">{MB(
                    intg(paren(mfrac(mn("1"), mrow(mi("x") + mo("+") + mn("1"))) + mo("+") + mfrac(mn("1"), mrow(mi("x") + mo("−") + mn("2"))) + mo("+") + mfrac(mn("2"), msup(paren(mi("x") + mo("−") + mn("2")), mn("2")))))
                    + mo("=") + func("ln", absval(mi("x") + mo("+") + mn("1"))) + mo("+") + func("ln", absval(mi("x") + mo("−") + mn("2"))) + mo("−") + mfrac(mn("2"), mrow(mi("x") + mo("−") + mn("2"))) + mo("+") + mi("C")
                )}</div>
                <p><strong>(ค)</strong> ดีกรีเศษ = ดีกรีส่วน (= 2) จึง<strong>หารยาว</strong>ก่อน: {M(msup(paren(mi("x") + mo("+") + mn("1")), mn("2")) + mo("=") + msup(mi("x"), mn("2")) + mo("+") + mn("2") + mi("x") + mo("+") + mn("1"))}</p>
                <div class="math-block">{MB(
                    mfrac(mrow(mn("2") + msup(mi("x"), mn("2")) + mo("+") + mn("5") + mi("x") + mo("−") + mn("1")), msup(paren(mi("x") + mo("+") + mn("1")), mn("2")))
                    + mo("=") + mn("2") + mo("+") + mfrac(mrow(mi("x") + mo("−") + mn("3")), msup(paren(mi("x") + mo("+") + mn("1")), mn("2")))
                    + mo("=") + mn("2") + mo("+") + mfrac(mn("1"), mrow(mi("x") + mo("+") + mn("1"))) + mo("−") + mfrac(mn("4"), msup(paren(mi("x") + mo("+") + mn("1")), mn("2")))
                )}</div>
                <div class="math-block">{MB(
                    mo("⇒") + '<mspace width="0.3em"/>' + intg(paren(mn("2") + mo("+") + mfrac(mn("1"), mrow(mi("x") + mo("+") + mn("1"))) + mo("−") + mfrac(mn("4"), msup(paren(mi("x") + mo("+") + mn("1")), mn("2")))))
                    + mo("=") + mn("2") + mi("x") + mo("+") + func("ln", absval(mi("x") + mo("+") + mn("1"))) + mo("+") + mfrac(mn("4"), mrow(mi("x") + mo("+") + mn("1"))) + mo("+") + mi("C")
                )}</div>
            """,
            "answer": f"(ก) {M(mfrac(mi('A'), mi('x')) + mo('+') + mfrac(mi('B'), msup(mi('x'), mn('2'))) + mo('+') + mfrac(mrow(mi('C') + mi('x') + mo('+') + mi('D')), mrow(msup(mi('x'), mn('2')) + mo('+') + mn('3') + mi('x') + mo('+') + mn('7'))) + mo('+') + mfrac(mrow(mi('E') + mi('x') + mo('+') + mi('F')), mrow(msup(mi('x'), mn('2')) + mo('+') + mn('1'))))} · (ข) {M(func('ln', absval(mi('x') + mo('+') + mn('1'))) + mo('+') + func('ln', absval(mi('x') + mo('−') + mn('2'))) + mo('−') + mfrac(mn('2'), mrow(mi('x') + mo('−') + mn('2'))) + mo('+') + mi('C'))} · (ค) {M(mn('2') + mi('x') + mo('+') + func('ln', absval(mi('x') + mo('+') + mn('1'))) + mo('+') + mfrac(mn('4'), mrow(mi('x') + mo('+') + mn('1'))) + mo('+') + mi('C'))}",
        },
        # ---------------- Q7 ----------------
        {
            "num": 7, "tag": "ORIGINAL", "star": True,
            "source": "Note หน้า 103–106 (ข้อ ข ต้นฉบับมีแค่การตั้งรูป) · 10 คะแนน",
            "prompt": f"""
                <p>จงหาอินทิกรัลของฟังก์ชันตรรกยะต่อไปนี้</p>
                <p class="subq-row">
                  <span>(ก) {M(intg(mfrac(mrow(mi("x") + mo("+") + mn("4")), mrow(msup(mi("x"), mn("2")) + paren(msup(mi("x"), mn("2")) + mo("+") + mn("4"))))))} (6 คะแนน)</span>
                  <span>(ข) {M(intg(mfrac(mrow(msup(mi("x"), mn("3")) + mo("−") + mn("4") + mi("x")), msup(paren(msup(mi("x"), mn("2")) + mo("+") + mn("1")), mn("2")))))} (4 คะแนน)</span>
                </p>
            """,
            "technique": "Partial Fractions กรณีตัวประกอบกำลังสองลดทอนไม่ได้ (ไม่ซ้ำและซ้ำ) + arctan",
            "solution": f"""
                <p><strong>(ก)</strong> ตั้งรูป {M(mfrac(mrow(mi("x") + mo("+") + mn("4")), mrow(msup(mi("x"), mn("2")) + paren(msup(mi("x"), mn("2")) + mo("+") + mn("4")))) + mo("=") + mfrac(mi("A"), mi("x")) + mo("+") + mfrac(mi("B"), msup(mi("x"), mn("2"))) + mo("+") + mfrac(mrow(mi("C") + mi("x") + mo("+") + mi("D")), mrow(msup(mi("x"), mn("2")) + mo("+") + mn("4"))))}:</p>
                <p>คูณตลอด: {M(mi("x") + mo("+") + mn("4") + mo("=") + paren(mi("A") + mo("+") + mi("C")) + msup(mi("x"), mn("3")) + mo("+") + paren(mi("B") + mo("+") + mi("D")) + msup(mi("x"), mn("2")) + mo("+") + mn("4") + mi("A") + mi("x") + mo("+") + mn("4") + mi("B"))}</p>
                <p>เทียบสัมประสิทธิ์ได้ {M(mi("B") + mo("=") + mn("1") + mo(",") + mi("A") + mo("=") + mfrac(mn("1"), mn("4")) + mo(",") + mi("C") + mo("=") + mo("−") + mfrac(mn("1"), mn("4")) + mo(",") + mi("D") + mo("=") + mo("−") + mn("1"))}:</p>
                <div class="math-block">{MB(
                    intg(mfrac(mrow(mi("x") + mo("+") + mn("4")), mrow(msup(mi("x"), mn("2")) + paren(msup(mi("x"), mn("2")) + mo("+") + mn("4")))))
                    + mo("=") + mfrac(mn("1"), mn("4")) + intg(mfrac(mn("1"), mi("x"))) + mo("+") + intg(msup(mi("x"), mrow(mo("−") + mn("2"))))
                    + mo("−") + mfrac(mn("1"), mn("4")) + intg(mfrac(mi("x"), mrow(msup(mi("x"), mn("2")) + mo("+") + mn("4"))))
                    + mo("−") + intg(mfrac(mn("1"), mrow(msup(mi("x"), mn("2")) + mo("+") + msup(mn("2"), mn("2")))))
                )}</div>
                <div class="math-block">{MB(
                    mo("=") + mfrac(mn("1"), mn("4")) + func("ln", absval(mi("x"))) + mo("−") + mfrac(mn("1"), mi("x"))
                    + mo("−") + mfrac(mn("1"), mn("8")) + func("ln", paren(msup(mi("x"), mn("2")) + mo("+") + mn("4")))
                    + mo("−") + mfrac(mn("1"), mn("2")) + msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + paren(mfrac(mi("x"), mn("2"))) + mo("+") + mi("C")
                )}</div>
                <p><strong>(ข)</strong> ตั้งรูป {M(mfrac(mrow(msup(mi("x"), mn("3")) + mo("−") + mn("4") + mi("x")), msup(paren(msup(mi("x"), mn("2")) + mo("+") + mn("1")), mn("2"))) + mo("=") + mfrac(mrow(mi("A") + mi("x") + mo("+") + mi("B")), mrow(msup(mi("x"), mn("2")) + mo("+") + mn("1"))) + mo("+") + mfrac(mrow(mi("C") + mi("x") + mo("+") + mi("D")), msup(paren(msup(mi("x"), mn("2")) + mo("+") + mn("1")), mn("2"))))}:</p>
                <p>คูณตลอด: {M(msup(mi("x"), mn("3")) + mo("−") + mn("4") + mi("x") + mo("=") + paren(mi("A") + mi("x") + mo("+") + mi("B")) + paren(msup(mi("x"), mn("2")) + mo("+") + mn("1")) + mo("+") + mi("C") + mi("x") + mo("+") + mi("D"))} ⇒ {M(mi("A") + mo("=") + mn("1") + mo(",") + mi("B") + mo("=") + mn("0") + mo(",") + mi("C") + mo("=") + mo("−") + mn("5") + mo(",") + mi("D") + mo("=") + mn("0"))}</p>
                <div class="math-block">{MB(
                    intg(mfrac(mrow(msup(mi("x"), mn("3")) + mo("−") + mn("4") + mi("x")), msup(paren(msup(mi("x"), mn("2")) + mo("+") + mn("1")), mn("2"))))
                    + mo("=") + intg(mfrac(mi("x"), mrow(msup(mi("x"), mn("2")) + mo("+") + mn("1"))))
                    + mo("−") + mn("5") + intg(mfrac(mi("x"), msup(paren(msup(mi("x"), mn("2")) + mo("+") + mn("1")), mn("2"))))
                )}</div>
                <p>ให้ {M(mi("u") + mo("=") + msup(mi("x"), mn("2")) + mo("+") + mn("1"))}, {M(mi("x") + mi("d") + mi("x") + mo("=") + mfrac(mrow(mi("d"), mi("u")), mn("2")))}:</p>
                <div class="math-block">{MB(
                    mo("=") + mfrac(mn("1"), mn("2")) + func("ln", paren(msup(mi("x"), mn("2")) + mo("+") + mn("1")))
                    + mo("+") + mfrac(mn("5"), mrow(mn("2") + paren(msup(mi("x"), mn("2")) + mo("+") + mn("1")))) + mo("+") + mi("C")
                )}</div>
            """,
            "answer": f"(ก) {M(mfrac(mn('1'), mn('4')) + func('ln', absval(mi('x'))) + mo('−') + mfrac(mn('1'), mi('x')) + mo('−') + mfrac(mn('1'), mn('8')) + func('ln', paren(msup(mi('x'), mn('2')) + mo('+') + mn('4'))) + mo('−') + mfrac(mn('1'), mn('2')) + msup(mi('tan', 'normal'), mrow(mo('−') + mn('1'))) + paren(mfrac(mi('x'), mn('2'))) + mo('+') + mi('C'))} &nbsp;·&nbsp; (ข) {M(mfrac(mn('1'), mn('2')) + func('ln', paren(msup(mi('x'), mn('2')) + mo('+') + mn('1'))) + mo('+') + mfrac(mn('5'), mrow(mn('2') + paren(msup(mi('x'), mn('2')) + mo('+') + mn('1')))) + mo('+') + mi('C'))}",
        },
        # ---------------- Q8 ----------------
        {
            "num": 8, "tag": "TUTORIAL-1", "star": False,
            "source": "ติวครั้งแรก: ลายมืออาจารย์ \"จารย์ฝากมา\" [T-1] · 10 คะแนน",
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
                <p><strong>(ข) เทียบ {M(mi("y"))}:</strong> แปลงสมการเป็น {M(mi("x") + mo("=") + func("ln", mi("y")))}, {M(mi("x") + mo("=") + mn("1") + mo("−") + mi("y"))}, {M(mi("x") + mo("=") + msup(mi("e"), mi("y")))} และจุดตัดที่ {M(mi("x") + mo("=") + mn("2"))} ให้ {M(mi("y") + mo("=") + func("ln", mn("2")))} กับ {M(mi("y") + mo("=") + msup(mi("e"), mn("2")))} จึงแบ่งเป็น 3 แถบ:</p>
                <div class="math-block">{MB(
                    mtext("Area") + mo("=")
                    + intg(bracket(msup(mi("e"), mi("y")) + mo("−") + paren(mn("1") + mo("−") + mi("y"))), "y", mn("0"), func("ln", mn("2")))
                    + mo("+") + intg(bracket(mn("2") + mo("−") + paren(mn("1") + mo("−") + mi("y"))), "y", func("ln", mn("2")), mn("1"))
                    + mo("+") + intg(paren(mn("2") + mo("−") + func("ln", mi("y"))), "y", mn("1"), msup(mi("e"), mn("2")))
                )}</div>
                <p><strong>(ค) คำนวณพื้นที่:</strong> ใช้ {M(intg(func("ln", mi("x"))) + mo("=") + mi("x") + func("ln", mi("x")) + mo("−") + mi("x") + mo("+") + mi("C"))}</p>
                <div class="math-block">{MB(
                    mtext("Area") + mo("=") + eval_bar(msup(mi("e"), mi("x")) + mo("−") + mi("x") + mo("+") + mfrac(msup(mi("x"), mn("2")), mn("2")), mn("0"), mn("1"))
                    + mo("+") + eval_bar(msup(mi("e"), mi("x")) + mo("−") + paren(mi("x") + func("ln", mi("x")) + mo("−") + mi("x")), mn("1"), mn("2"))
                    + mo("=") + msup(mi("e"), mn("2")) + mo("−") + mn("2") + func("ln", mn("2")) + mo("−") + mfrac(mn("1"), mn("2"))
                )}</div>
            """,
            "answer": f"{M(msup(mi('e'), mn('2')) + mo('−') + mn('2') + func('ln', mn('2')) + mo('−') + mfrac(mn('1'), mn('2')))} (≈ 5.5028 ตารางหน่วย)",
        },
        # ---------------- Q9 ----------------
        {
            "num": 9, "tag": "ORIGINAL", "star": False,
            "source": "Note หน้า 136 และ 137 · 10 คะแนน",
            "prompt": f"""
                <p>(ก) จงหาพื้นที่ของบริเวณที่ปิดล้อมด้วยเส้นโค้ง {M(mi("x") + mo("=") + msup(mi("y"), mn("3")) + mo("−") + mi("y"))} และ {M(mi("x") + mo("=") + mn("1") + mo("−") + msup(mi("y"), mn("4")))} ดังรูป (5 คะแนน)</p>
                <p>(ข) จงเขียนอินทิกรัลจำกัดเขตและหาพื้นที่ของบริเวณที่ปิดล้อมด้วย {M(mi("y") + mo("=") + msup(mi("x"), mn("2")) + mo("−") + mi("x"))} และ {M(mi("y") + mo("=") + msup(mi("x"), mn("3")) + mo("−") + mn("4") + msup(mi("x"), mn("2")) + mo("+") + mn("3") + mi("x"))} ดังรูป (5 คะแนน)</p>
                <div style="display:flex;justify-content:center;gap:14px;margin-top:4px;align-items:flex-start">
                  <div style="text-align:center">{svg_s3_q9a_exam()}<div style="font-size:8pt;color:#475569">(ก)</div></div>
                  <div style="text-align:center">{svg_s3_q9b_exam()}<div style="font-size:8pt;color:#475569">(ข)</div></div>
                </div>
            """,
            "technique": "พื้นที่ระหว่างเส้นโค้ง (เทียบ y เมื่อสมการเป็น x = g(y) และแบ่งช่วงเมื่อเส้นโค้งตัดสลับบน-ล่าง)",
            "solution": f"""
                <div style="display:flex;gap:12px;align-items:flex-start;margin-bottom:6px">
                  <div>{svg_s3_q9a_solution()}</div>
                  <div style="flex:1">
                    <p><strong>(ก) เทียบ {M(mi("y"))}:</strong> จุดตัดคือ {M(mi("y") + mo("=") + mo("−") + mn("1"))} และ {M(mi("y") + mo("=") + mn("1"))} โดยขอบขวาคือ {M(mn("1") + mo("−") + msup(mi("y"), mn("4")))} และขอบซ้ายคือ {M(msup(mi("y"), mn("3")) + mo("−") + mi("y"))}:</p>
                    <div class="math-block">{MB(
                        msub(mi("A"), mtext("ก")) + mo("=") + intg(bracket(paren(mn("1") + mo("−") + msup(mi("y"), mn("4"))) + mo("−") + paren(msup(mi("y"), mn("3")) + mo("−") + mi("y"))), "y", mo("−") + mn("1"), mn("1"))
                    )}</div>
                    <div class="math-block">{MB(
                        mo("=") + eval_bar(mi("y") + mo("−") + mfrac(msup(mi("y"), mn("5")), mn("5")) + mo("−") + mfrac(msup(mi("y"), mn("4")), mn("4")) + mo("+") + mfrac(msup(mi("y"), mn("2")), mn("2")), mo("−") + mn("1"), mn("1"))
                        + mo("=") + mn("2") + paren(mn("1") + mo("−") + mfrac(mn("1"), mn("5"))) + mo("=") + mfrac(mn("8"), mn("5"))
                    )}</div>
                  </div>
                </div>
                <div style="display:flex;gap:12px;align-items:flex-start">
                  <div>{svg_s3_q9b_solution()}</div>
                  <div style="flex:1">
                    <p><strong>(ข) หาจุดตัด:</strong> {M(msup(mi("x"), mn("3")) + mo("−") + mn("4") + msup(mi("x"), mn("2")) + mo("+") + mn("3") + mi("x") + mo("=") + msup(mi("x"), mn("2")) + mo("−") + mi("x"))} ⇒ {M(mi("x") + paren(mi("x") + mo("−") + mn("1")) + paren(mi("x") + mo("−") + mn("4")) + mo("=") + mn("0"))} ได้ {M(mi("x") + mo("=") + mn("0") + mo(",") + mn("1") + mo(",") + mn("4"))}</p>
                    <p>ช่วง {M(bracket(mn("0") + mo(",") + mn("1")))} เส้นกำลังสามอยู่บน; ช่วง {M(bracket(mn("1") + mo(",") + mn("4")))} พาราโบลาอยู่บน:</p>
                    <div class="math-block">{MB(
                        msub(mi("A"), mtext("ข"))
                        + mo("=") + intg(paren(msup(mi("x"), mn("3")) + mo("−") + mn("5") + msup(mi("x"), mn("2")) + mo("+") + mn("4") + mi("x")), "x", mn("0"), mn("1"))
                        + mo("+") + intg(paren(mo("−") + msup(mi("x"), mn("3")) + mo("+") + mn("5") + msup(mi("x"), mn("2")) + mo("−") + mn("4") + mi("x")), "x", mn("1"), mn("4"))
                    )}</div>
                    <div class="math-block">{MB(
                        mo("=") + paren(mfrac(mn("1"), mn("4")) + mo("−") + mfrac(mn("5"), mn("3")) + mo("+") + mn("2"))
                        + mo("+") + mfrac(mn("45"), mn("4"))
                        + mo("=") + mfrac(mn("7"), mn("12")) + mo("+") + mfrac(mn("45"), mn("4"))
                        + mo("=") + mfrac(mn("71"), mn("6"))
                    )}</div>
                  </div>
                </div>
            """,
            "answer": f"(ก) {M(mfrac(mn('8'), mn('5')))} ตารางหน่วย &nbsp;·&nbsp; (ข) {M(mfrac(mn('71'), mn('6')))} ตารางหน่วย",
        },
        # ---------------- Q10 ----------------
        {
            "num": 10, "tag": "MODIFIED", "star": False,
            "source": "Note หน้า 144–145, 150–152 & แนว Improper + Proper · 10 คะแนน",
            "prompt": f"""
                <p>จงระบุว่าอินทิกรัลแต่ละข้อเป็น <strong>อินทิกรัลตรงแบบ (Proper)</strong> หรือ <strong>ไม่ตรงแบบ (Improper ชนิดใด)</strong> พร้อมพิจารณาการลู่เข้าและหาค่า (ถ้าลู่เข้า)</p>
                <p class="subq-row">
                  <span>(ก) {M(intg(mfrac(mn("1"), mrow(mn("1") + mo("+") + msup(mi("x"), mn("2")))), "x", mo("−") + mi("∞"), mi("∞")))} (3 คะแนน)</span>
                  <span>(ข) {M(intg(mfrac(mn("1"), msup(mi("x"), mn("2"))), "x", mo("−") + mn("1"), mn("1")))} (4 คะแนน)</span>
                  <span>(ค) {M(intg(mfrac(mn("1"), mrow(mi("x") + mo("−") + mn("1"))), "x", mn("2"), mn("5")))} (3 คะแนน)</span>
                </p>
            """,
            "technique": "จำแนก Proper vs Improper Integral ชนิดที่ 1 และ 2 + ระวังจุดไม่ต่อเนื่องภายในช่วง",
            "solution": f"""
                <p><strong>(ก) Improper Integral ชนิดที่ 1</strong> (ขอบเขตเป็น {M(mo("−") + mi("∞"))} และ {M(mi("∞"))}) แยกที่ {M(mi("x") + mo("=") + mn("0"))}:</p>
                <div class="math-block">{MB(
                    intg(mfrac(mn("1"), mrow(mn("1") + mo("+") + msup(mi("x"), mn("2")))), "x", mo("−") + mi("∞"), mi("∞"))
                    + mo("=") + lim("t", mo("−") + mi("∞"), eval_bar(msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + mi("x"), mi("t"), mn("0")))
                    + mo("+") + lim("s", mi("∞"), eval_bar(msup(mi("tan", "normal"), mrow(mo("−") + mn("1"))) + mi("x"), mn("0"), mi("s")))
                    + mo("=") + paren(mn("0") + mo("−") + paren(mo("−") + mfrac(mi("π"), mn("2")))) + mo("+") + mfrac(mi("π"), mn("2")) + mo("=") + mi("π") + '<mspace width="0.4em"/>' + mtext("(ลู่เข้า)")
                )}</div>
                <p><strong>(ข) Improper Integral ชนิดที่ 2</strong> เพราะ {M(mfrac(mn("1"), msup(mi("x"), mn("2"))))} ไม่ต่อเนื่องแบบอนันต์ที่ {M(mi("x") + mo("=") + mn("0") + mo("∈") + bracket(mo("−") + mn("1") + mo(",") + mn("1")))} (<strong>ห้าม</strong>แทนค่า {M(eval_bar(mo("−") + mfrac(mn("1"), mi("x")), mo("−") + mn("1"), mn("1")) + mo("=") + mo("−") + mn("2"))} โดยตรงเด็ดขาด!)</p>
                <div class="math-block">{MB(
                    intg(mfrac(mn("1"), msup(mi("x"), mn("2"))), "x", mo("−") + mn("1"), mn("1"))
                    + mo("=") + lim("t", msup(mn("0"), mo("−")), intg(msup(mi("x"), mrow(mo("−") + mn("2"))), "x", mo("−") + mn("1"), mi("t")))
                    + mo("+") + lim("s", msup(mn("0"), mo("+")), intg(msup(mi("x"), mrow(mo("−") + mn("2"))), "x", mi("s"), mn("1")))
                )}</div>
                <p>พิจารณาพจน์แรก: {M(lim("t", msup(mn("0"), mo("−")), paren(mo("−") + mfrac(mn("1"), mi("t")) + mo("−") + mn("1"))) + mo("=") + mo("+") + mi("∞"))} จึงสรุปได้ว่า <strong>ลู่ออก (Divergent)</strong></p>
                <p><strong>(ค) Proper Integral (อินทิกรัลตรงแบบ)</strong> เพราะจุดไม่ต่อเนื่องคือ {M(mi("x") + mo("=") + mn("1"))} ซึ่ง <strong>ไม่อยู่</strong> ในช่วง {M(bracket(mn("2") + mo(",") + mn("5")))} จึงคำนวณด้วยทฤษฎีบทหลักมูลแคลคูลัสได้ทันที:</p>
                <div class="math-block">{MB(
                    intg(mfrac(mn("1"), mrow(mi("x") + mo("−") + mn("1"))), "x", mn("2"), mn("5"))
                    + mo("=") + eval_bar(func("ln", absval(mi("x") + mo("−") + mn("1"))), mn("2"), mn("5"))
                    + mo("=") + func("ln", mn("4")) + mo("−") + func("ln", mn("1")) + mo("=") + func("ln", mn("4")) + mo("=") + mn("2") + func("ln", mn("2"))
                )}</div>
            """,
            "answer": f"(ก) Improper ชนิดที่ 1, ลู่เข้าสู่ {M(mi('π'))} &nbsp;·&nbsp; (ข) Improper ชนิดที่ 2, ลู่ออก &nbsp;·&nbsp; (ค) Proper, ค่าเท่ากับ {M(func('ln', mn('4')) + mo('=') + mn('2') + func('ln', mn('2')))}",
        },
        # ---------------- Q11 ----------------
        {
            "num": 11, "tag": "ORIGINAL", "star": False,
            "source": "Note หน้า 156–159 (อินทิกรัลไม่ตรงแบบชนิดที่ 3) · 10 คะแนน",
            "prompt": f"""
                <p>จงเขียนอินทิกรัลไม่ตรงแบบต่อไปนี้ในรูปของลิมิตของอินทิกรัลจำกัดเขต โดย<strong>ไม่ต้องคำนวณค่าอินทิกรัล</strong></p>
                <p class="subq-row">
                  <span>(ก) {M(intg(mfrac(mn("1"), mrow(mi("x") + mo("+") + mn("2"))), "x", mo("−") + mn("3"), mi("∞")))} (5 คะแนน)</span>
                  <span>(ข) {M(intg(mfrac(mn("1"), mrow(mn("4") + mi("x") + mo("−") + msup(mi("x"), mn("2")))), "x", mn("0"), mn("5")))} (5 คะแนน)</span>
                </p>
            """,
            "technique": "แบ่งช่วงที่จุดไม่ต่อเนื่องและขอบเขต ∞ ให้แต่ละอินทิกรัลมีปัญหาเพียงจุดเดียวที่ปลายช่วง",
            "solution": f"""
                <p><strong>(ก)</strong> ตัวถูกอินทิกรัลไม่ต่อเนื่องที่ {M(mi("x") + mo("=") + mo("−") + mn("2"))} (ภายในช่วง) และมีขอบบน {M(mi("∞"))} จึงแบ่งที่ {M(mi("x") + mo("=") + mo("−") + mn("2"))} และจุดกั้น {M(mi("x") + mo("=") + mn("0"))} (หรือจำนวนจริง {M(mi("c") + mo(">") + mo("−") + mn("2"))} ใด ๆ):</p>
                <div class="math-block">{MB(
                    intg(mfrac(mn("1"), mrow(mi("x") + mo("+") + mn("2"))), "x", mo("−") + mn("3"), mi("∞"))
                    + mo("=") + lim(msub(mi("t"), mn("1")), msup(paren(mo("−") + mn("2")), mo("−")), intg(mfrac(mn("1"), mrow(mi("x") + mo("+") + mn("2"))), "x", mo("−") + mn("3"), msub(mi("t"), mn("1"))))
                    + mo("+") + lim(msub(mi("t"), mn("2")), msup(paren(mo("−") + mn("2")), mo("+")), intg(mfrac(mn("1"), mrow(mi("x") + mo("+") + mn("2"))), "x", msub(mi("t"), mn("2")), mn("0")))
                    + mo("+") + lim(msub(mi("t"), mn("3")), mi("∞"), intg(mfrac(mn("1"), mrow(mi("x") + mo("+") + mn("2"))), "x", mn("0"), msub(mi("t"), mn("3"))))
                )}</div>
                <p><strong>(ข)</strong> แยกตัวประกอบตัวส่วน {M(mn("4") + mi("x") + mo("−") + msup(mi("x"), mn("2")) + mo("=") + mi("x") + paren(mn("4") + mo("−") + mi("x")))} พบจุดไม่ต่อเนื่องที่ {M(mi("x") + mo("=") + mn("0"))} (ขอบล่าง) และ {M(mi("x") + mo("=") + mn("4"))} (ภายในช่วง) จึงแบ่งด้วยจุดกั้น {M(mi("x") + mo("=") + mn("2"))} (หรือ {M(mi("c") + mo("∈") + paren(mn("0") + mo(",") + mn("4")))} ใด ๆ) และ {M(mi("x") + mo("=") + mn("4"))}:</p>
                <div class="math-block">{MB(
                    intg(mfrac(mn("1"), mrow(mn("4") + mi("x") + mo("−") + msup(mi("x"), mn("2")))), "x", mn("0"), mn("5"))
                    + mo("=") + lim("t", msup(mn("0"), mo("+")), intg(mfrac(mn("1"), mrow(mn("4") + mi("x") + mo("−") + msup(mi("x"), mn("2")))), "x", mi("t"), mn("2")))
                    + mo("+") + lim("s", msup(mn("4"), mo("−")), intg(mfrac(mn("1"), mrow(mn("4") + mi("x") + mo("−") + msup(mi("x"), mn("2")))), "x", mn("2"), mi("s")))
                    + mo("+") + lim("r", msup(mn("4"), mo("+")), intg(mfrac(mn("1"), mrow(mn("4") + mi("x") + mo("−") + msup(mi("x"), mn("2")))), "x", mi("r"), mn("5")))
                )}</div>
            """,
            "answer": f"(ก) แบ่งเป็น 3 ลิมิตที่ {M(mi('x') + mo('=') + mo('−') + mn('2'))} และ {M(mn('0'))} (และ {M(msub(mi('t'), mn('3')) + mo('→') + mi('∞'))}) &nbsp;·&nbsp; (ข) แบ่งเป็น 3 ลิมิตที่ {M(mn('0') + mtext('⁺,'))}, {M(mn('4') + mtext('⁻'))} และ {M(mn('4') + mtext('⁺'))} (โดยใช้จุดกั้น {M(mn('2'))} หรือ {M(mi('c') + mo('∈') + paren(mn('0') + mo(',') + mn('4')))} )",
        },
        # ---------------- Q12 ----------------
        {
            "num": 12, "tag": "ORIGINAL", "star": False,
            "source": "Note หน้า 177–180 (สไลด์เน้นออก 90%) · 10 คะแนน",
            "prompt": f"""
                <p>กำหนดให้ใช้ค่าประมาณ: {M(msqrt(mn("2")) + mo("≈") + mn("1.4") + mo(",") + '<mspace width="0.2em"/>' + msqrt(mn("3")) + mo("≈") + mn("1.7") + mo(",") + '<mspace width="0.2em"/>' + msqrt(mn("5")) + mo("≈") + mn("2.2") + mo(",") + '<mspace width="0.2em"/>' + msqrt(mn("7")) + mo("≈") + mn("2.6") + mo(",") + '<mspace width="0.2em"/>' + mfrac(mi("π"), mn("18")) + mo("≈") + mn("0.18"))}</p>
                <p>(ก) จงใช้กฎของซิมป์สัน (Simpson’s Rule) ประมาณค่า {M(intg(msqrt(mn("1") + mo("+") + mn("4") + trig_pow("sin", mn("2"), mi("x"))), "x", mn("0"), mi("π")))} โดยแบ่งช่วงออกเป็น {M(mi("n") + mo("=") + mn("6"))} ส่วนเท่า ๆ กัน (5 คะแนน)</p>
                <p>(ข) จงใช้กฎสี่เหลี่ยมคางหมู (Trapezoidal Rule) ประมาณค่า {M(intg(msqrt(msup(mn("4"), mi("x")) + mo("−") + mn("1")), "x", mn("0"), mn("2")))} โดยแบ่งช่วงออกเป็น {M(mi("n") + mo("=") + mn("4"))} ส่วนเท่า ๆ กัน (5 คะแนน)</p>
            """,
            "technique": "Numerical Integration: Simpson's 1/3 Rule (Note P177–178) และ Trapezoidal Rule (Note P179–180)",
            "solution": f"""
                <p><strong>(ก) Simpson’s Rule ({M(mi("n") + mo("=") + mn("6"))}):</strong> ให้ {M(func("f", paren(mi("x"))) + mo("=") + msqrt(mn("1") + mo("+") + mn("4") + trig_pow("sin", mn("2"), mi("x"))))} และ {M(mi("h") + mo("=") + mfrac(mrow(mi("π") + mo("−") + mn("0")), mn("6")) + mo("=") + mfrac(mi("π"), mn("6")))}:</p>
                <table class="num-table">
                  <tr><th>i</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr>
                  <tr><td>xᵢ</td><td>0</td><td>π/6</td><td>π/3</td><td>π/2</td><td>2π/3</td><td>5π/6</td><td>π</td></tr>
                  <tr><td>yᵢ = f(xᵢ)</td><td>1</td><td>√2 ≈ 1.4</td><td>√4 = 2</td><td>√5 ≈ 2.2</td><td>√4 = 2</td><td>√2 ≈ 1.4</td><td>1</td></tr>
                </table>
                <div class="math-block">{MB(
                    msub(mi("S"), mn("6")) + mo("=") + mfrac(mi("h"), mn("3")) + bracket(msub(mi("y"), mn("0")) + mo("+") + mn("4") + msub(mi("y"), mn("1")) + mo("+") + mn("2") + msub(mi("y"), mn("2")) + mo("+") + mn("4") + msub(mi("y"), mn("3")) + mo("+") + mn("2") + msub(mi("y"), mn("4")) + mo("+") + mn("4") + msub(mi("y"), mn("5")) + mo("+") + msub(mi("y"), mn("6")))
                )}</div>
                <div class="math-block">{MB(
                    mo("≈") + mfrac(mi("π"), mn("18")) + bracket(mn("1") + mo("+") + mn("4") + paren(mn("1.4")) + mo("+") + mn("2") + paren(mn("2")) + mo("+") + mn("4") + paren(mn("2.2")) + mo("+") + mn("2") + paren(mn("2")) + mo("+") + mn("4") + paren(mn("1.4")) + mo("+") + mn("1"))
                    + mo("≈") + mn("0.18") + paren(mn("30")) + mo("=") + mn("5.4")
                )}</div>
                <p><strong>(ข) Trapezoidal Rule ({M(mi("n") + mo("=") + mn("4"))}):</strong> ให้ {M(func("f", paren(mi("x"))) + mo("=") + msqrt(msup(mn("4"), mi("x")) + mo("−") + mn("1")))} และ {M(mi("h") + mo("=") + mfrac(mrow(mn("2") + mo("−") + mn("0")), mn("4")) + mo("=") + mn("0.5"))} (โดย {M(msqrt(mn("15")) + mo("=") + msqrt(mn("3")) + mo("⋅") + msqrt(mn("5")) + mo("≈") + mn("1.7") + mo("×") + mn("2.2") + mo("=") + mn("3.74"))}):</p>
                <table class="num-table">
                  <tr><th>i</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th></tr>
                  <tr><td>xᵢ</td><td>0</td><td>0.5</td><td>1.0</td><td>1.5</td><td>2.0</td></tr>
                  <tr><td>yᵢ = f(xᵢ)</td><td>0</td><td>1</td><td>√3 ≈ 1.7</td><td>√7 ≈ 2.6</td><td>√15 ≈ 3.74</td></tr>
                </table>
                <div class="math-block">{MB(
                    msub(mi("T"), mn("4")) + mo("=") + mfrac(mn("0.5"), mn("2")) + bracket(mn("0") + mo("+") + mn("2") + paren(mn("1")) + mo("+") + mn("2") + paren(mn("1.7")) + mo("+") + mn("2") + paren(mn("2.6")) + mo("+") + mn("3.74"))
                    + mo("=") + mn("0.25") + paren(mn("14.34")) + mo("=") + mn("3.585")
                )}</div>
                <p><em>(หมายเหตุเพิ่มเติม: หากข้อ (ข) สั่งใช้ Simpson’s Rule จะได้ {M(msub(mi("S"), mn("4")) + mo("=") + mfrac(mn("0.5"), mn("3")) + bracket(mn("0") + mo("+") + mn("4") + paren(mn("1")) + mo("+") + mn("2") + paren(mn("1.7")) + mo("+") + mn("4") + paren(mn("2.6")) + mo("+") + mn("3.74")) + mo("=") + mfrac(mn("21.54"), mn("6")) + mo("=") + mn("3.59"))} )</em></p>
            """,
            "answer": f"(ก) {M(msub(mi('S'), mn('6')) + mo('≈') + mn('5.4'))} &nbsp;·&nbsp; (ข) {M(msub(mi('T'), mn('4')) + mo('≈') + mn('3.585'))}",
        },
    ]
