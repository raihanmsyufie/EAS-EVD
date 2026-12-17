import json, shutil, os
JS = json.load(open("/home/claude/evd/_build/judul_slide.json"))
NAMA = {"shiny": "R Shiny", "dplyr": "dplyr", "gds": "GDS", "tableau": "Tableau", "geoda": "GeoDa"}
R = lambda a, b: list(range(a, b + 1))
PETA = {
    "sh-logika": [("shiny", R(4, 6) + R(8, 12))],
    "sh-baru": [("shiny", [13])],
    "sh-widget": [("shiny", R(15, 20))],
    "sh-mtcars": [("shiny", [29])],
    "sh-layout": [("shiny", R(22, 24))],
    "sh-peta": [("shiny", [24, 28])],
    "sh-dasbor": [("shiny", [23])],
    "sh-publish": [("shiny", [26, 27])],
    "dp-verb": [("dplyr", R(2, 17))],
    "dp-join": [("dplyr", R(18, 23))],
    "gds-konsep": [("gds", R(4, 7) + R(19, 25))],
    "gds-data": [("gds", R(9, 16))],
    "gds-editor": [("gds", [17, 18])],
    "gds-share": [("gds", [26, 27])],
    "gd-buka": [("geoda", [4, 5, 6, 8])],
    "gd-peta": [("geoda", [9])],
    "gd-eda": [("geoda", [10])],
    "gd-bobot": [("geoda", [12])],
    "gd-moran": [("geoda", [13])],
    "gd-ols": [("geoda", [15])],
    "gd-pilih": [("geoda", [16])],
    "tb-konsep": [("tableau", [4, 10, 11, 12] + R(14, 20))],
    "tb-ruang": [("tableau", R(21, 26))],
    "tb-langkah": [("tableau", R(27, 35))],
    "tb-dasbor": [("tableau", R(36, 38))],
}
SRC = "/home/claude/evd/slide"; DST = "/home/claude/evd/web/slide"


def judul(m, n):
    t = JS[m].get(str(n), "")
    if m == "tableau" and 27 <= n <= 35:
        t = f"Visualization, step {n - 26} of 9"
    return t


def blok(pid):
    if pid not in PETA:
        return None
    os.makedirs(DST, exist_ok=True)
    item = []
    for m, nos in PETA[pid]:
        for n in nos:
            f = f"{m}-{n:02d}.jpg"
            shutil.copy(f"{SRC}/{f}", f"{DST}/{f}")
            item.append(dict(src=f"slide/{f}", mod=NAMA[m], no=n, jdl=judul(m, n)))
    return dict(t="slide", item=item, judul="Slide dosen yang dibahas di halaman ini" if len(item) > 1 else "Slide dosen yang dibahas")
