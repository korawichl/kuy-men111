"""Clean MathML Core helpers for Chromium/Edge offline PDF rendering."""

def math(inner: str, display: str = "inline") -> str:
    disp_attr = ' display="block"' if display == "block" else ""
    return f'<math xmlns="http://www.w3.org/1998/Math/MathML"{disp_attr}>{inner}</math>'

def mrow(*parts: str) -> str:
    return "<mrow>" + "".join(parts) + "</mrow>"

def mi(text: str, mathvariant: str = "") -> str:
    attr = f' mathvariant="{mathvariant}"' if mathvariant else ""
    return f"<mi{attr}>{text}</mi>"

def mn(text: str) -> str:
    return f"<mn>{text}</mn>"

def mo(text: str, stretchy: str = "") -> str:
    attr = f' stretchy="{stretchy}"' if stretchy else ""
    return f"<mo{attr}>{text}</mo>"

def mtext(text: str) -> str:
    return f"<mtext>{text}</mtext>"

def mfrac(num: str, den: str) -> str:
    return f"<mfrac><mrow>{num}</mrow><mrow>{den}</mrow></mfrac>"

def msup(base: str, exp: str) -> str:
    return f"<msup><mrow>{base}</mrow><mrow>{exp}</mrow></msup>"

def msub(base: str, sub: str) -> str:
    return f"<msub><mrow>{base}</mrow><mrow>{sub}</mrow></msub>"

def msubsup(base: str, sub: str, sup: str) -> str:
    return f"<msubsup><mrow>{base}</mrow><mrow>{sub}</mrow><mrow>{sup}</mrow></msubsup>"

def msqrt(inner: str) -> str:
    return f"<msqrt><mrow>{inner}</mrow></msqrt>"

def mroot(inner: str, index: str) -> str:
    return f"<mroot><mrow>{inner}</mrow><mrow>{index}</mrow></mroot>"

def paren(inner: str) -> str:
    return mrow(mo("("), inner, mo(")"))

def bracket(inner: str) -> str:
    return mrow(mo("["), inner, mo("]"))

def absval(inner: str) -> str:
    return mrow(mo("|"), inner, mo("|"))

def intg(body: str, var: str = "x", lo: str = "", hi: str = "") -> str:
    if lo or hi:
        op = f'<msubsup><mo largeop="true">∫</mo><mrow>{lo}</mrow><mrow>{hi}</mrow></msubsup>'
    else:
        op = '<mo largeop="true">∫</mo>'
    dx = f'<mspace width="0.22em"/><mi>d</mi><mi>{var}</mi>' if var else ""
    return mrow(op, body, dx)

def eval_bar(body: str, lo: str, hi: str) -> str:
    return mrow(
        f'<msubsup><mrow><mo>[</mo>{body}<mo>]</mo></mrow><mrow>{lo}</mrow><mrow>{hi}</mrow></msubsup>'
    )

def lim(var: str, target: str, body: str) -> str:
    op = f'<munder><mo movablelimits="true">lim</mo><mrow><mi>{var}</mi><mo>→</mo><mrow>{target}</mrow></mrow></munder>'
    return mrow(op, '<mspace width="0.18em"/>', body)

def piecewise(rows: list[tuple[str, str]]) -> str:
    trs = []
    for expr, cond in rows:
        trs.append(
            "<mtr>"
            f'<mtd columnalign="left">{expr}</mtd>'
            f'<mtd columnalign="left"><mo>;</mo><mspace width="0.4em"/>{cond}</mtd>'
            "</mtr>"
        )
    return mrow(mo("{", "true"), f'<mtable rowspacing="0.28em" columnspacing="0.7em">{"".join(trs)}</mtable>')

def func(name: str, arg: str) -> str:
    return mrow(mi(name, "normal"), '<mspace width="0.12em"/>', arg)

def trig_pow(name: str, exp: str, arg: str) -> str:
    return mrow(msup(mi(name, "normal"), exp), '<mspace width="0.12em"/>', arg)

def dx(var: str = "x") -> str:
    return mrow(mi("d"), mi(var))
