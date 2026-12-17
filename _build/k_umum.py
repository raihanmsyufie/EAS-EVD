import re
import json
def rb(x):
    s = f"{x:,.2f}".rstrip("0").rstrip(".") if isinstance(x, float) else f"{x:,}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

H = json.load(open("/home/claude/evd/_build/hasil.json"))


def mark(s):
    return f'<span class="mark">{s}</span>'


def teks(html):
    return dict(t="teks", html=html)


def cerita(*paras):
    return teks('<div class="cerita j">' + "".join(f"<p>{p}</p>" for p in paras) + "</div>")


def kartu(judul, html, kelas=""):
    return dict(t="kartu", judul=judul, html=html, kelas=kelas)


def ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def ol(items):
    return '<ol class="kertas">' + "".join(f"<li><span>{x}</span></li>" for x in items) + "</ol>"


def catat(html, judul="Yang ditulis di lembar jawaban"):
    return kartu(judul, html, "catat")


def jebak(items, judul="Jebakan"):
    return kartu(judul, ul(items), "jebak")


def rangkum(items, judul="Rangkuman"):
    return kartu(judul, ul(items), "rangkum")


def tabel(head, rows, judul=None, kiri=None, sorot=None):
    d = dict(t="tabel", head=head, rows=[[str(c) for c in r] for r in rows])
    if judul:
        d["judul"] = judul
    if kiri:
        d["kiri"] = kiri
    if sorot:
        d["sorot"] = sorot
    return d


def ket_teks(b):
    """'\\text{abc} = \\bar d \\times 52' menjadi 'abc = \\(\\bar d \\times 52\\)' supaya teksnya bisa patah baris"""
    if "\\" not in b or "\\(" in b:
        return b
    bag = re.split(r"\\text\{([^}]*)\}", b)
    out = []
    for i, x in enumerate(bag):
        if i % 2:
            out.append(x)
            continue
        y = x.strip()
        if not y:
            out.append(x)
        elif y == "=":
            out.append(" = ")
        else:
            lead = "= " if y.startswith("=") else ""
            y = y.lstrip("= ").strip()
            out.append(f" {lead}\\({y}\\) ")
    return re.sub(r"\s+", " ", "".join(out)).strip()


def rumus(tex, judul=None, ket=None):
    if ket:
        ket = [(a, ket_teks(b)) for a, b in ket]
    d = dict(t="rumus", tex=tex)
    if judul:
        d["judul"] = judul
    if ket:
        d["ket"] = ket
    return d


def latihan(soal, judul="Coba dulu"):
    return dict(t="latihan", judul=judul, soal=[dict(q=q, k=k, tol=tol, jw=jw, unit=u) for q, k, tol, jw, u in soal])


def alur(items):
    return dict(t="alur", item=[dict(b=b, isi=i, small=s) for b, i, s in items])


def uji(judul, baris):
    return dict(t="uji", judul=judul, baris=baris)


def L(id_, judul, meta, kenapa, blok, p=None):
    d = dict(id=id_, judul=judul, meta=meta, kenapa=kenapa, blok=blok)
    if p:
        d["p"] = p
    return d


def pr(b, nilai="O"):
    """tandai blok Prioritas (P) atau Opsional (O)"""
    b = dict(b)
    b["pr"] = nilai
    return b


def cs(b, nilai="K"):
    """tandai blok masuk cheat sheet, Krusial (K) atau Opsional (O)"""
    b = dict(b)
    b["cs"] = nilai
    return b


def peta(kolom, judul=None, cat=None):
    d = dict(t="peta", kolom=[dict(judul=j, node=[{k: v for k, v in zip(("t", "sub", "ke", "p", "bentuk"), n) if v and not (k == "p" and v == "P")} for n in ns]) for j, ns in kolom])
    if judul: d["judul"] = judul
    if cat: d["cat"] = cat
    return d


def ubin(item, judul=None, susun="grid", atas=None, bawah=None, pusat=None, awal=0):
    d = dict(t="ubin", susun=susun, awal=awal, item=[dict(k=k, sub=s, isi=i) for k, s, i in item])
    for k, v in dict(judul=judul, atas=atas, bawah=bawah, pusat=pusat).items():
        if v: d[k] = v
    return d


def kerangka(judul, langkah, contoh=None):
    h = '<ol class="kertas">' + "".join(f"<li><span>{x}</span></li>" for x in langkah) + "</ol>"
    if contoh:
        h += f'<details><summary>Lihat contoh jawaban jadi</summary><div class="contoh j">{contoh}</div></details>'
    return kartu(f"Kerangka jawaban · {judul}", h, "kerangka")


def tahap(id_, head, rows, langkah, judul=None, isi0=None, cat=None, sorot=None, lab=1, awal=None):
    """rows: baris tabel. Kolom < lab = label. Sel lain diisi lewat langkah: dict(isi={'r,c':v}, src=['r,c'], ket, judul)."""
    d = dict(t="tahap", id=id_, head=head, rows=[[str(c) if c is not None else None for c in r] for r in rows], langkah=langkah, lab=lab)
    for k, v in dict(judul=judul, isi0=isi0, cat=cat, sorot=sorot, awal=awal).items():
        if v: d[k] = v
    return d


def kalk(var, out, judul=None, grafik=None, cat=None):
    d = dict(t="kalk", var=[dict(zip(("n", "l", "min", "max", "step", "v", "fmt", "d"), v)) for v in var],
             out=[dict(zip(("l", "f", "fmt", "d"), o)) for o in out])
    for k, v in dict(judul=judul, grafik=grafik, cat=cat).items():
        if v: d[k] = v
    return d


def buka(item, terbuka=False):
    return dict(t="buka", item=[dict(judul=j, html=h) for j, h in item], terbuka=terbuka)


def pct(x, d=1):
    return rb(round(x * 100, d)) + "%"


def rp(x):
    return "Rp" + rb(x)


def usd(x):
    return "$" + rb(x)


def pohon(P, akar=None, judul="", cat="", llc=None):
    item = {}
    for k, it in P["items"].items():
        d = dict(nama=it["nama"], anak=[[a, rb(q) if q >= 1 else frac(q)] for a, q in it.get("anak", [])])
        if llc and k in llc:
            d["llc"] = llc[k]
        item[k] = d
    return dict(t="pohon", item=item, akar=akar or list(P["jpi"].keys()), judul=judul, cat=cat)


def frac(q):
    from fractions import Fraction
    f = Fraction(q).limit_denominator(64)
    return f"{f.numerator}/{f.denominator}"


def tabel_html(head, rows, kiri=(), sorot=()):
    h = '<div class="gulir"><table class="t"><thead><tr>' + "".join(f"<th>{x}</th>" for x in head) + "</tr></thead><tbody>"
    for i, r in enumerate(rows):
        h += f'<tr class="{"sorot" if i in sorot else ""}">' + "".join(f'<td class="{"kiri" if j in kiri else ""}">{c}</td>' for j, c in enumerate(r)) + "</tr>"
    return h + "</tbody></table></div>"


def kartu_soal(judul, isi, tabel=(), ditanya=(), tahun=None, catatan=None):
    """Kartu soal utuh. isi: paragraf (list atau str). tabel: list (judul, head, rows). ditanya: list butir."""
    paras = isi if isinstance(isi, (list, tuple)) else [isi]
    h = (f'<div class="soal-tahun">{tahun}</div>' if tahun else "") + "".join(f"<p class='j'>{p}</p>" for p in paras)
    for tj, hd, rows in tabel:
        if tj:
            h += f'<div class="lbl">{tj}</div>'
        h += tabel_html(hd, rows)
    if ditanya:
        h += '<div class="dit"><b class="lbl-d">Ditanya</b><ol>' + "".join(f"<li>{d}</li>" for d in ditanya) + "</ol></div>"
    if catatan:
        h += f"<p class='j'>{catatan}</p>"
    return kartu(f"Soal · {judul}", h, "soal")


def bawaan(judul, head, rows, teks=None, kiri=(), sorot=()):
    h = (f"<p class='j'>{teks}</p>" if teks else "") + tabel_html(head, rows, kiri, sorot)
    return kartu(f"Bawaan dari langkah sebelumnya · {judul}", h, "bawa-k")


def dibawa(judul, head, rows, teks=None, kiri=(), sorot=()):
    h = (f"<p class='j'>{teks}</p>" if teks else "") + tabel_html(head, rows, kiri, sorot)
    return kartu(f"Dibawa ke langkah berikutnya · {judul}", h, "bawa-k")


def _baris(src, pola, mulai=0):
    if isinstance(pola, int):
        return pola
    lines = src.strip("\n").split("\n")
    for i in range(mulai, len(lines)):
        if pola in lines[i]:
            return i + 1
    for i in range(len(lines)):
        if pola in lines[i]:
            return i + 1
    raise ValueError("pola tidak ditemukan: " + pola)


def kode(src, judul=None, cat=None, sorot=None, bhs="R"):
    d = dict(t="kode", kode=src.strip("\n") + "\n", bhs=bhs)
    if cat:
        out, m = [], 0
        for p, t in cat:
            n = _baris(src, p, m)
            m = n
            out.append((n, t))
        cat = out
    if sorot:
        sorot = [_baris(src, p) for p in sorot]
    if judul: d["judul"] = judul
    if cat: d["cat"] = cat
    if sorot: d["sorot"] = sorot
    return d


def gambar(src, cap=None, titik=None, lebar=None, alt=None):
    d = dict(t="gambar", src="img/" + src + ".jpg")
    for k, v in dict(cap=cap, titik=titik, lebar=lebar, alt=alt).items():
        if v: d[k] = v
    return d


def mock(kolom, area, judul=None, baris=None, bar=None, awal=0):
    d = dict(t="mock", kolom=kolom, area=[dict(ga=g, l=l, isi=i, ket=k) for g, l, i, k in area], awal=awal)
    for k, v in dict(judul=judul, baris=baris, bar=bar).items():
        if v: d[k] = v
    return d


def jatim(mode=None, judul=None, ket=None, var=True):
    d = dict(t="jatim", mode=mode or ["q5", "nb", "box"], var=var)
    if judul: d["judul"] = judul
    if ket: d["ket"] = ket
    return d


def pg(soal, judul="Latihan pilihan"):
    return dict(t="pg", judul=judul, soal=[dict(q=q, op=op, k=k, jw=jw, **({"kode": kd} if kd else {})) for q, op, k, jw, kd in soal])


def pasang(item, judul=None, kiri="UI", kanan="server", awal=None):
    d = dict(t="pasang", item=[dict(ui=u, sv=s, ket=k) for u, s, k in item], kiri=kiri, kanan=kanan)
    if judul: d["judul"] = judul
    if awal: d["awal"] = awal
    return d


def koma(x, d=3):
    s = f"{abs(x):,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("−" if x < 0 else "") + s
