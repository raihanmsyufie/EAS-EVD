import json, sys
sys.path.insert(0, "/home/claude/evd/_build")
from k_umum import *
import k_awal, k_shiny, k_dplyr, k_gds, k_geoda, k_tableau, k_slide

G = json.load(open("geom.json"))
J = dict(data=H["data"],
         kelas={k: {v: H[f"{k}_{v}"] for v in ("MISKIN", "IPM")} for k in ("q5", "nb", "box")},
         lisa={v: H[f"lisa_{v}"]["lab"] for v in ("MISKIN", "IPM")},
         nbr=[H["nbr"][str(i)] for i in range(38)])
babak = [dict(judul="Mulai", nomor="", langkah=[k_awal.halaman_peta()]),
         k_awal.babak_strategi(), k_shiny.babak(), k_dplyr.babak(), k_gds.babak(), k_geoda.babak(),
         k_tableau.babak_tableau(), k_tableau.babak_penutup()]
for bb in babak:
    for l in bb["langkah"]:
        import re as _re
        if l.get("meta"):
            l["meta"] = _re.sub(r"^(Prioritas|Opsional)( · )?", "", l["meta"])
        sb = k_slide.blok(l["id"])
        if sb:
            l["blok"].insert(0, sb)
K = dict(kode="eas-evd", merek="Panduan EAS EVD", babak=babak, geom=G, jatim=J)
s = json.dumps(K, ensure_ascii=False)
open("/home/claude/evd/web/konten.js", "w").write("window.KONTEN = " + s + ";\n")
n = sum(len(b["langkah"]) for b in babak)
print("langkah", n, "ukuran", len(s))
