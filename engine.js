/* Engine panduan web Regi. Isi diambil dari window.KONTEN (konten.js). */
{
  const K = window.KONTEN;
  const $ = (s, el = document) => el.querySelector(s);
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const simpan = {
    get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* tanpa storage */ } },
  };
  const KUNCI = "panduan-" + (K.kode || "x");
  let selesai = new Set(simpan.get(KUNCI + "-selesai", []));
  let sep = simpan.get(KUNCI + "-sep", ",");
  let modeRumus = false;
  let modeP = simpan.get(KUNCI + "-modep", false);
  const PR = { P: "Prioritas", O: "Opsional" }, CS = { K: "Krusial", O: "Opsional" };

  // daftar langkah datar
  const LANGKAH = [];
  K.babak.forEach((b, bi) => b.langkah.forEach((l, li) => LANGKAH.push(Object.assign(l, { babak: b, no: b.nomor ? b.nomor + "." + (li + 1) : "" }))));
  const cari = (id) => LANGKAH.find((l) => l.id === id) || LANGKAH[0];

  // format angka gaya Indonesia
  const angka = (x, d = 3) => (x < 0 ? "−" : "") + Math.abs(x).toFixed(d).replace(".", ",");
  const persen = (x, d = 3) => angka(x * 100, d) + "%";
  window.FMT = { angka, persen };

  // ---------- render blok ----------
  function fmtRumus(f) { return sep === ";" ? f.replace(/,/g, ";") : f; }

  function blokSheet(b) {
    const id = "s" + Math.random().toString(36).slice(2, 8);
    const kol = b.kol;
    let h = `<div class="buku" id="${id}">`;
    if (b.judul) h += `<div class="lbl" style="margin:10px 0 0">${b.judul}</div>`;
    h += `<div class="bar-f"><div class="nm">&nbsp;</div><div class="fx">fx</div><div class="rm"></div></div><div class="ket-sel"></div>`;
    h += `<div class="grid"><table><thead><tr><th class="rn"></th>${kol.map((c) => `<th>${c}</th>`).join("")}</tr></thead><tbody>`;
    b.baris.forEach((r) => {
      if (r === "gap" || r[0] === "gap") {
        h += `<tr class="celah"><th class="rn">⋮</th>${kol.map(() => `<td>⋮</td>`).join("")}</tr>`;
        return;
      }
      h += `<tr><th class="rn">${r[0]}</th>`;
      kol.forEach((c, i) => {
        let s = r[i + 1];
        if (s === undefined || s === null || s === "") { h += "<td></td>"; return; }
        if (typeof s !== "object") s = { v: s };
        const teks = typeof s.v === "string" && !/^[−\-]?[\d.,]+%?$/.test(s.v);
        const kls = [s.f ? "f" : "", s.b ? "b" : "", s.hl ? "hl" : "", s.d ? "tarik" : "", teks || s.tx ? "tx" : ""].join(" ");
        const isi = s.v === undefined ? "" : s.v;
        h += `<td class="${kls}" data-a="${c}${r[0]}" ${s.f ? `data-f="${esc(s.f)}"` : ""} ${s.k ? `data-k="${esc(s.k)}"` : ""} data-v="${esc(isi)}">${esc(modeRumus && s.f ? fmtRumus(s.f) : isi)}</td>`;
      });
      h += "</tr>";
    });
    h += "</tbody></table></div>";
    if (b.tabs) h += `<div class="tab-sheet">${b.tabs.map((t) => `<span class="${t === b.aktif ? "aktif" : ""}">${esc(t)}</span>`).join("")}</div>`;
    if (b.cat) h += `<div class="cat">${b.cat}</div>`;
    return h + "</div>";
  }

  function blokDialog(b) {
    let n = 0;
    const alasan = [];
    let h = `<div class="dialog"><div class="jd"><span>${esc(b.judul)}</span><span>?  ✕</span></div>`;
    if (b.path) h += `<div class="path">Dibuka lewat <code>${esc(b.path)}</code></div>`;
    h += `<div class="bd">`;
    b.baris.forEach((r) => {
      if (r.seksi) { h += `<div class="seksi">${esc(r.seksi)}</div>`; return; }
      let nm = "";
      if (r.a) { n++; nm = `<span class="nmr">${n}</span>`; alasan.push(r.a); }
      let isi;
      if (r.cek !== undefined) isi = `<span class="cek"><i class="${r.cek ? "on" : ""}">${r.cek ? "✓" : ""}</i>${esc(r.l)}</span>`;
      else if (r.radio) isi = `<span class="cek">${r.radio.map((o) => `<i class="radio ${o === r.v ? "on" : ""}">${o === r.v ? "•" : ""}</i>${esc(o)}`).join("&nbsp;&nbsp;")}</span>`;
      else if (r.daftar) isi = `<div class="daftar">${r.daftar.map((x) => `<div>${esc(fmtRumus(x))}</div>`).join("")}</div>`;
      else isi = `<div class="kotak">${esc(r.v)}</div>`;
      const label = r.cek !== undefined ? "" : esc(r.l);
      h += `<div class="br">${nm || "<span></span>"}<span>${label}</span>${isi}</div>`;
    });
    h += `</div><div class="tombol">${(b.tombol || ["OK", "Cancel"]).map((t, i) => `<span class="${i === 0 ? "utama" : ""}">${esc(t)}</span>`).join("")}</div></div>`;
    if (alasan.length) h += `<ol class="alasan">${alasan.map((a, i) => `<li><span class="nmr" style="width:22px;height:22px;border-radius:50%;background:var(--hl);display:grid;place-items:center;font:600 12.5px Golos Text">${i + 1}</span><span>${a}</span></li>`).join("")}</ol>`;
    return h;
  }

  function blokTabel(b) {
    const kiri = new Set(b.kiri || []);
    let h = b.judul ? `<div class="lbl">${b.judul}</div>` : "";
    h += `<div class="gulir"><table class="t ${b.kelas || ""}"><thead><tr>${b.head.map((x) => `<th>${x}</th>`).join("")}</tr></thead><tbody>`;
    b.rows.forEach((r, i) => {
      h += `<tr class="${(b.sorot || []).includes(i) ? "sorot" : ""}">${r.map((c, j) => `<td class="${kiri.has(j) ? "kiri" : ""}" data-l="${esc(String(b.head[j]).replace(/<[^>]+>/g, ""))}">${c}</td>`).join("")}</tr>`;
    });
    return h + "</tbody></table></div>";
  }

  function blokUji(b) {
    let h = `<div class="kartu">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}<div class="uji-grid">`;
    b.baris.forEach(([k, v]) => { h += `<div class="k">${k}</div><div class="v">${v}</div>`; });
    return h + "</div></div>";
  }

  function blokLatihan(b) {
    let h = `<div class="kartu"><div class="jdl">${b.judul || "Coba dulu"}</div>`;
    b.soal.forEach((s, i) => {
      h += `<div class="soal" data-k="${s.k}" data-tol="${s.tol || 0.001}" data-jw="${esc(s.jw || "")}"><div class="j">${i + 1}. ${s.q}</div>
        <div class="baris"><input inputmode="decimal" aria-label="Jawaban soal ${i + 1}" placeholder="jawaban${s.unit ? " (" + s.unit + ")" : ""}"><button class="tbl alt" data-cek>Cek</button></div><div class="hasil-cek" aria-live="polite"></div></div>`;
    });
    return h + "</div>";
  }

  function blokRumus(b) {
    let h = `<div class="kartu">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}<div class="rumus">\\[${b.tex}\\]</div>`;
    if (b.ket) h += `<div class="lbl" style="margin-top:6px">Keterangan</div><ul class="ket">${b.ket.map(([s, a]) => `<li>\\(${s}\\) = ${a}</li>`).join("")}</ul>`;
    return h + "</div>";
  }


  // ---------- v1.7 (EAS EVD): kode, gambar, mock, peta Jatim, sebar, pg, pasang ----------
  const KODE = {};
  const warnaR = (s) => {
    let out = "", last = 0;
    const re = /("[^"\n]*"|'[^'\n]*')|(#[^\n]*)|(%>%|\|>|<-)|([A-Za-z_][\w.]*)(?=\()/g;
    let m;
    while ((m = re.exec(s))) {
      out += esc(s.slice(last, m.index));
      const k = m[1] ? "ks" : m[2] ? "kc" : m[3] ? "ko" : "kf";
      out += `<i class="${k}">${esc(m[0])}</i>`;
      last = re.lastIndex;
    }
    return out + esc(s.slice(last));
  };
  function blokKode(b) {
    const id = "c" + Math.random().toString(36).slice(2, 8);
    KODE[id] = b;
    const baris = b.kode.replace(/\n$/, "").split("\n");
    const cat = {};
    (b.cat || []).forEach(([n, t], i) => (cat[n] = { t, i: i + 1 }));
    const sorot = new Set(b.sorot || []);
    let h = `<div class="kode-k" id="${id}"><div class="kode-atas"><span>${b.judul || (b.bhs || "R")}</span><button class="tbl alt kecil" data-salin>Salin kode</button></div><pre class="kode"><code>`;
    baris.forEach((l, i) => {
      const n = i + 1, c = cat[n];
      h += `<span class="kb ${sorot.has(n) ? "sr" : ""} ${c ? "ada" : ""}" ${c ? `data-cn="${c.i}"` : ""}><span class="kn">${n}</span>${b.bhs === "teks" ? esc(l) : warnaR(l)}${c ? `<b class="kbadge">${c.i}</b>` : ""}\n</span>`;
    });
    h += `</code></pre>`;
    if (b.cat && b.cat.length) h += `<ol class="kode-cat">${b.cat.map(([n, t], i) => `<li data-ci="${i + 1}"><span class="kbadge">${i + 1}</span><span><b>Baris ${n}</b> · ${t}</span></li>`).join("")}</ol>`;
    return h + `</div>`;
  }
  function pasangKode(box) {
    const b = KODE[box.id];
    box.addEventListener("click", (e) => {
      if (e.target.closest("[data-salin]")) {
        const btn = e.target.closest("[data-salin]");
        const ok = () => { btn.textContent = "Tersalin"; setTimeout(() => (btn.textContent = "Salin kode"), 1600); };
        const cad = () => { const t = document.createElement("textarea"); t.value = b.kode; document.body.appendChild(t); t.select(); try { document.execCommand("copy"); ok(); } catch (x) {} t.remove(); };
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(b.kode).then(ok, cad); else cad();
        return;
      }
      const l = e.target.closest("[data-cn], [data-ci]");
      if (!l) return;
      const i = l.dataset.cn || l.dataset.ci;
      box.querySelectorAll(".on").forEach((x) => x.classList.remove("on"));
      box.querySelectorAll(`[data-cn="${i}"], [data-ci="${i}"]`).forEach((x) => x.classList.add("on"));
    });
  }

  function blokGambar(b) {
    const id = "g" + Math.random().toString(36).slice(2, 8);
    let h = `<figure class="gbr" id="${id}"><div class="gbr-w" style="max-width:${b.lebar || 760}px"><img src="${b.src}" alt="${esc(b.alt || b.cap || "")}" loading="lazy">`;
    (b.titik || []).forEach(([x, y], i) => { h += `<button class="gtitik" style="left:${x}%;top:${y}%" data-gt="${i + 1}" aria-label="Titik ${i + 1}">${i + 1}</button>`; });
    h += `</div>${b.cap ? `<figcaption>${b.cap}</figcaption>` : ""}`;
    if (b.titik && b.titik.length) h += `<ol class="kode-cat gcat">${b.titik.map((t, i) => `<li data-gi="${i + 1}"><span class="kbadge">${i + 1}</span><span>${t[2]}</span></li>`).join("")}</ol>`;
    return h + `</figure>`;
  }
  function pasangGambar(box) {
    box.addEventListener("click", (e) => {
      const t = e.target.closest("[data-gt], [data-gi]");
      if (!t) return;
      const i = t.dataset.gt || t.dataset.gi;
      box.querySelectorAll(".on").forEach((x) => x.classList.remove("on"));
      box.querySelectorAll(`[data-gt="${i}"], [data-gi="${i}"]`).forEach((x) => x.classList.add("on"));
    });
  }

  // tiruan layar yang bisa diklik per area
  const MOCK = {};
  function blokMock(b) {
    const id = "m" + Math.random().toString(36).slice(2, 8);
    MOCK[id] = b;
    let h = `<div class="kartu mock-k" id="${id}">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}${b.bar ? `<div class="mock-bar">${b.bar}</div>` : ""}<div class="mock" style="grid-template-columns:${b.kolom};grid-template-rows:${b.baris || "auto"}">`;
    b.area.forEach((a, i) => { h += `<button class="mock-a ${i === (b.awal || 0) ? "on" : ""}" style="grid-area:${a.ga}" data-ma="${i}"><span class="mock-l">${a.l}</span><span class="mock-i">${a.isi || ""}</span></button>`; });
    h += `</div><div class="mock-ket" aria-live="polite">${b.area[b.awal || 0].ket}</div></div>`;
    return h;
  }
  function pasangMock(box) {
    const b = MOCK[box.id];
    box.addEventListener("click", (e) => {
      const a = e.target.closest("[data-ma]");
      if (!a) return;
      box.querySelectorAll(".mock-a").forEach((x) => x.classList.toggle("on", x === a));
      box.querySelector(".mock-ket").innerHTML = b.area[+a.dataset.ma].ket;
      ketikMath(box.querySelector(".mock-ket"));
    });
  }

  // peta Jawa Timur
  const PETA = {};
  const WARNA5 = ["#fde9c8", "#f6c07d", "#e8894f", "#c4512f", "#8c2a1d"];
  const WARNA5B = ["#d9ecdf", "#a9d3b8", "#6fb08d", "#3b8462", "#1d5940"];
  const WARNA_BOX = ["#2c5877", "#a9c6dc", "#e9e3d6", "#f2c49b", "#e08a5a", "#a3472b"];
  const WARNA_LISA = { HH: "#c0392b", LL: "#2c5877", LH: "#9cc3e0", HL: "#f0a38d", ns: "#ece7dd" };
  function blokJatim(b) {
    const id = "j" + Math.random().toString(36).slice(2, 8);
    PETA[id] = b;
    const G = K.geom;
    const mode = b.mode || ["q5", "nb", "box"];
    let h = `<div class="kartu jatim" id="${id}">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}<div class="jt-kendali">`;
    if (b.var !== false) h += `<div class="seg" data-g="var">${["MISKIN", "IPM"].map((v, i) => `<button data-v="${v}" class="${i === 0 ? "on" : ""}">${v}</button>`).join("")}</div>`;
    h += `<div class="seg" data-g="mode">${mode.map((m, i) => `<button data-v="${m}" class="${i === 0 ? "on" : ""}">${{ q5: "Quantile 5", nb: "Natural Breaks", box: "Box Map", lisa: "LISA (cluster)", tetangga: "Tetangga Queen" }[m]}</button>`).join("")}</div></div>`;
    h += `<div class="jt-w"><svg viewBox="0 0 ${G.w} ${G.h}" role="img" aria-label="Peta Jawa Timur">${G.d.map((d, i) => `<path d="${d}" data-i="${i}"></path>`).join("")}</svg><div class="jt-tip" hidden></div></div><div class="jt-leg"></div><div class="jt-ket j" aria-live="polite"></div></div>`;
    return h;
  }
  function pasangJatim(box) {
    const b = PETA[box.id], G = K.geom, D = K.jatim;
    let v = "MISKIN", m = (b.mode || ["q5"])[0], pilih = 31;
    const fmt = (x) => angka(x, 2);
    const gambar = () => {
      const C = D.kelas[m === "tetangga" || m === "lisa" ? "q5" : m][v];
      let warna, leg = "";
      const paths = box.querySelectorAll("path");
      if (m === "lisa") {
        const L = D.lisa[v];
        warna = (i) => WARNA_LISA[L[i]];
        const n = (k) => L.filter((x) => x === k).length;
        leg = [["HH", "High-High"], ["LL", "Low-Low"], ["LH", "Low-High"], ["HL", "High-Low"], ["ns", "Tidak signifikan"]].map(([k, t]) => `<span><i style="background:${WARNA_LISA[k]}"></i>${t} (${n(k)})</span>`).join("");
      } else if (m === "tetangga") {
        const nb = new Set(D.nbr[pilih]);
        warna = (i) => (i === pilih ? "#c0392b" : nb.has(i) ? "#f2c49b" : "#ece7dd");
        leg = `<span><i style="background:#c0392b"></i>Wilayah yang diklik</span><span><i style="background:#f2c49b"></i>Tetangga Queen (${nb.size})</span>`;
      } else {
        const pal = m === "box" ? WARNA_BOX : v === "IPM" ? WARNA5B : WARNA5;
        warna = (i) => pal[C.yb[i]];
        const n = (k) => C.yb.filter((x) => x === k).length;
        if (m === "box") {
          const lab = ["Outlier bawah", "< 25%", "25–50%", "50–75%", "> 75%", "Outlier atas"];
          leg = lab.map((t, k) => `<span><i style="background:${pal[k]}"></i>${t} (${n(k)})</span>`).join("");
        } else {
          let lo = Math.min(...D.data.map((r) => r[v]));
          leg = C.bins.map((hi, k) => { const s = `<span><i style="background:${pal[k]}"></i>${fmt(lo)}–${fmt(hi)} (${n(k)})</span>`; lo = hi; return s; }).join("");
        }
      }
      paths.forEach((p, i) => { p.style.fill = warna(i); p.classList.toggle("pilih", m === "tetangga" && i === pilih); });
      box.querySelector(".jt-leg").innerHTML = leg;
      box.querySelector(".jt-ket").innerHTML = (b.ket || {})[m + "_" + v] || (b.ket || {})[m] || "";
    };
    box.addEventListener("click", (e) => {
      const bt = e.target.closest(".seg button");
      if (bt) {
        bt.parentNode.querySelectorAll("button").forEach((x) => x.classList.toggle("on", x === bt));
        if (bt.parentNode.dataset.g === "var") v = bt.dataset.v; else m = bt.dataset.v;
        gambar();
        return;
      }
      const p = e.target.closest("path");
      if (p && m === "tetangga") { pilih = +p.dataset.i; gambar(); }
    });
    const tip = box.querySelector(".jt-tip"), w = box.querySelector(".jt-w");
    box.querySelector("svg").addEventListener("mousemove", (e) => {
      const p = e.target.closest("path");
      if (!p) { tip.hidden = true; return; }
      const r = D.data[+p.dataset.i], rc = w.getBoundingClientRect();
      tip.hidden = false;
      tip.innerHTML = `<b>${r.KABKOTA}</b><br>MISKIN ${fmt(r.MISKIN)}% · IPM ${fmt(r.IPM)}${m === "lisa" ? "<br>LISA " + D.lisa[v][+p.dataset.i] : ""}${m === "tetangga" ? "<br>" + D.nbr[+p.dataset.i].length + " tetangga" : ""}`;
      tip.style.left = Math.min(e.clientX - rc.left + 12, rc.width - 170) + "px";
      tip.style.top = e.clientY - rc.top + 12 + "px";
    });
    box.querySelector("svg").addEventListener("mouseleave", () => (tip.hidden = true));
    gambar();
  }

  // diagram pencar dengan nama titik
  const SEBAR = {};
  function blokSebar(b) {
    const id = "s" + Math.random().toString(36).slice(2, 8);
    SEBAR[id] = b;
    const W = 760, H = 470, pl = 60, pr = 18, pt = 22, pb = 50;
    const xs = b.x, ys = b.y;
    const xmn = Math.min(...xs), xmx = Math.max(...xs), ymn = Math.min(...ys), ymx = Math.max(...ys);
    const padx = (xmx - xmn) * 0.08, pady = (ymx - ymn) * 0.08;
    const x0 = xmn - padx, x1 = xmx + padx, y0 = ymn - pady, y1 = ymx + pady;
    const X = (x) => pl + ((x - x0) / (x1 - x0)) * (W - pl - pr), Y = (y) => H - pb - ((y - y0) / (y1 - y0)) * (H - pt - pb);
    let s = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(b.judul || "diagram pencar")}"><rect x="${pl}" y="${pt}" width="${W - pl - pr}" height="${H - pt - pb}" fill="var(--sf)" stroke="var(--sf2)"/>`;
    for (let i = 0; i <= 4; i++) { const yv = y0 + ((y1 - y0) * i) / 4, xv = x0 + ((x1 - x0) * i) / 4; s += `<line x1="${pl}" x2="${W - pr}" y1="${Y(yv)}" y2="${Y(yv)}" stroke="var(--sf2)"/><text x="${pl - 6}" y="${Y(yv) + 4}" text-anchor="end" class="ax">${angka(yv, 1)}</text><text x="${X(xv)}" y="${H - pb + 16}" text-anchor="middle" class="ax">${angka(xv, 1)}</text>`; }
    if (b.nol) s += `<line x1="${X(0)}" x2="${X(0)}" y1="${pt}" y2="${H - pb}" stroke="var(--mu)" stroke-dasharray="4 4"/><line x1="${pl}" x2="${W - pr}" y1="${Y(0)}" y2="${Y(0)}" stroke="var(--mu)" stroke-dasharray="4 4"/>`;
    if (b.kuadran) b.kuadran.forEach(([t, x, y]) => (s += `<text x="${X(x)}" y="${Y(y)}" text-anchor="middle" class="lbl-g" fill="var(--mu)">${t}</text>`));
    if (b.garis) { const [a, c] = b.garis; s += `<line x1="${X(x0)}" y1="${Y(a + c * x0)}" x2="${X(x1)}" y2="${Y(a + c * x1)}" stroke="var(--k4)" stroke-width="2.4"/>`; }
    xs.forEach((x, i) => (s += `<circle cx="${X(x)}" cy="${Y(ys[i])}" r="6" data-i="${i}" fill="${b.warna ? b.warna[i] : "var(--k1)"}" stroke="var(--sf)" stroke-width="1.5"/>`));
    s += `<text x="${(pl + W - pr) / 2}" y="${H - 8}" text-anchor="middle" class="ax">${b.xl || ""}</text><text x="14" y="${(pt + H - pb) / 2}" text-anchor="middle" class="ax" transform="rotate(-90 14 ${(pt + H - pb) / 2})">${b.yl || ""}</text></svg>`;
    return `<div class="kartu sebar" id="${id}">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}<div class="jt-w">${s}<div class="jt-tip" hidden></div></div>${b.cat ? `<div class="j" style="margin-top:10px">${b.cat}</div>` : ""}</div>`;
  }
  function pasangSebar(box) {
    const b = SEBAR[box.id], tip = box.querySelector(".jt-tip"), w = box.querySelector(".jt-w");
    box.querySelector("svg").addEventListener("mousemove", (e) => {
      const c = e.target.closest("circle");
      if (!c) { tip.hidden = true; return; }
      const i = +c.dataset.i, rc = w.getBoundingClientRect();
      tip.hidden = false;
      tip.innerHTML = `<b>${b.nama[i]}</b><br>${b.xl}: ${angka(b.x[i], 2)}<br>${b.yl}: ${angka(b.y[i], 2)}`;
      tip.style.left = Math.min(e.clientX - rc.left + 12, rc.width - 170) + "px";
      tip.style.top = e.clientY - rc.top + 12 + "px";
    });
    box.querySelector("svg").addEventListener("mouseleave", () => (tip.hidden = true));
  }

  // pilihan ganda dengan pembahasan
  function blokPg(b) {
    let h = `<div class="kartu pg-k"><div class="jdl">${b.judul || "Latihan pilihan"}</div>`;
    b.soal.forEach((s, i) => {
      h += `<div class="pg" data-k="${s.k}"><div class="j pg-q">${i + 1}. ${s.q}</div>${s.kode ? `<pre class="kode mini"><code>${warnaR(s.kode)}</code></pre>` : ""}<div class="pg-op">${s.op.map((o, j) => `<button data-j="${j}">${o}</button>`).join("")}</div><div class="pg-jw j" hidden>${s.jw}</div></div>`;
    });
    return h + `</div>`;
  }
  function pasangPg(box) {
    box.addEventListener("click", (e) => {
      const bt = e.target.closest(".pg-op button");
      if (!bt) return;
      const pg = bt.closest(".pg"), k = +pg.dataset.k;
      pg.querySelectorAll(".pg-op button").forEach((x, j) => { x.classList.remove("benar", "salah"); if (j === k) x.classList.add("benar"); });
      if (+bt.dataset.j !== k) bt.classList.add("salah");
      const jw = pg.querySelector(".pg-jw");
      jw.hidden = false;
      jw.innerHTML = (+bt.dataset.j === k ? '<span class="naik">Benar.</span> ' : '<span class="turun">Belum tepat.</span> ') + jw.innerHTML.replace(/^<span class="(naik|turun)">[^<]*<\/span> /, "");
      ketikMath(jw);
    });
  }

  // pasangan ID antara UI dan server
  function blokPasang(b) {
    let h = `<div class="kartu pasang">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}<div class="pasang-g"><div><div class="lbl">${b.kiri || "UI"}</div>`;
    b.item.forEach((x, i) => (h += `<button class="ps" data-ps="${i}" style="--w:var(--k${(i % 6) + 1})"><code>${esc(x.ui)}</code></button>`));
    h += `</div><div><div class="lbl">${b.kanan || "server"}</div>`;
    b.item.forEach((x, i) => (h += `<button class="ps" data-ps="${i}" style="--w:var(--k${(i % 6) + 1})"><code>${esc(x.sv)}</code></button>`));
    h += `</div></div><div class="mock-ket j" aria-live="polite">${b.awal || "Klik salah satu kotak untuk melihat pasangannya."}</div></div>`;
    PASANG.push(b);
    return h.replace('class="kartu pasang"', `class="kartu pasang" data-pi="${PASANG.length - 1}"`);
  }
  const PASANG = [];
  function pasangPasang(box) {
    const b = PASANG[+box.dataset.pi];
    box.addEventListener("click", (e) => {
      const p = e.target.closest("[data-ps]");
      if (!p) return;
      const i = p.dataset.ps;
      box.querySelectorAll(".ps").forEach((x) => x.classList.toggle("on", x.dataset.ps === i));
      box.querySelector(".mock-ket").innerHTML = b.item[+i].ket;
    });
  }

  // strip gambar slide dosen + lightbox
  const SLIDE = [];
  function blokSlide(b) {
    const gi = SLIDE.push(b.item) - 1;
    let h = `<div class="kartu slide-k" data-sg="${gi}"><div class="jdl">${b.judul || "Slide dosen yang dibahas di halaman ini"}</div><div class="slide-strip">`;
    b.item.forEach((s, i) => { h += `<button class="slide-t" data-si="${i}"><img src="${s.src}" alt="${esc(s.mod + " slide " + s.no)}" loading="lazy"><span><b>${esc(s.mod)} · slide ${s.no}</b>${s.jdl ? "<br>" + esc(s.jdl) : ""}</span></button>`; });
    if (b.item.length === 1) return h.replace('class="kartu slide-k"', 'class="kartu slide-k satu"') + `</div><div class="slide-nav"><span>Klik slide untuk memperbesar</span></div></div>`;
    return h + `</div><div class="slide-nav"><button class="tbl alt kecil" data-sgeser="-1">Geser kiri</button><span>${b.item.length} slide · klik untuk perbesar</span><button class="tbl alt kecil" data-sgeser="1">Geser kanan</button></div></div>`;
  }
  let LB = null;
  function bukaLB(items, i) {
    if (!LB) {
      LB = document.createElement("div");
      LB.className = "lb"; LB.hidden = true;
      LB.innerHTML = `<div class="lb-isi" role="dialog" aria-modal="true" aria-label="Slide dosen"><img alt=""><div class="lb-bawah"><button class="tbl alt" data-lb="-1">Sebelumnya</button><span class="lb-cap"></span><button class="tbl alt" data-lb="1">Berikutnya</button><button class="tbl" data-lb="x">Tutup</button></div></div>`;
      document.body.appendChild(LB);
      LB.addEventListener("click", (e) => {
        const t = e.target.closest("[data-lb]");
        if (e.target === LB || (t && t.dataset.lb === "x")) return tutupLB();
        if (t) geserLB(+t.dataset.lb);
      });
      document.addEventListener("keydown", (e) => {
        if (LB.hidden) return;
        if (e.key === "Escape") tutupLB();
        if (e.key === "ArrowRight") geserLB(1);
        if (e.key === "ArrowLeft") geserLB(-1);
      });
    }
    LB.items = items; LB.i = i; tampilLB(); LB.hidden = false; document.body.style.overflow = "hidden";
    LB.querySelector('[data-lb="x"]').focus();
  }
  function tampilLB() { const s = LB.items[LB.i]; LB.querySelector("img").src = s.src; LB.querySelector("img").alt = s.mod + " slide " + s.no; LB.querySelector(".lb-cap").innerHTML = `<b>${esc(s.mod)} · slide ${s.no}</b> ${esc(s.jdl || "")} <span class="lb-n">${LB.i + 1}/${LB.items.length}</span>`; }
  function geserLB(d) { LB.i = (LB.i + d + LB.items.length) % LB.items.length; tampilLB(); }
  function tutupLB() { LB.hidden = true; document.body.style.overflow = ""; }
  function pasangSlide(box) {
    const items = SLIDE[+box.dataset.sg], strip = box.querySelector(".slide-strip");
    box.addEventListener("click", (e) => {
      const t = e.target.closest("[data-si]");
      if (t) return bukaLB(items, +t.dataset.si);
      const g = e.target.closest("[data-sgeser]");
      if (g) strip.scrollBy({ left: +g.dataset.sgeser * strip.clientWidth * 0.8, behavior: "smooth" });
    });
  }

  const RENDER = {
    teks: (b) => b.html,
    kartu: (b) => `<div class="kartu ${b.kelas || ""}">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}${b.html}</div>`,
    sheet: blokSheet,
    dialog: blokDialog,
    tabel: blokTabel,
    uji: blokUji,
    latihan: blokLatihan,
    rumus: blokRumus,
    alur: (b) => `<div class="alur">${b.item.map((x) => `<div><b>${x.b}</b>${x.isi}${x.small ? `<small>${x.small}</small>` : ""}</div>`).join("")}</div>`,
    pohon: (b) => blokPohon(b),
    mrp: (b) => blokMrp(b),
    ahp: (b) => blokAhp(b),
    peta: (b) => blokPeta(b),
    ubin: (b) => blokUbin(b),
    tahap: (b) => blokTahap(b),
    kalk: (b) => blokKalk(b),
    kode: blokKode,
    gambar: blokGambar,
    mock: blokMock,
    jatim: blokJatim,
    sebar: blokSebar,
    pg: blokPg,
    pasang: blokPasang,
    slide: blokSlide,
    buka: (b) => `<div class="buka">${b.item.map((x, i) => `${i ? '<div class="panah-v" aria-hidden="true"></div>' : ""}<details ${b.terbuka ? "open" : ""}><summary><span class="bk-no">${i + 1}</span><span>${x.judul}</span></summary><div class="bk-isi">${x.html}</div></details>`).join("")}</div>`,
  };
  function bungkus(b) {
    const isi = RENDER[b.t](b);
    if (!b.pr && !b.cs) return isi;
    const chip = [b.pr ? `<span class="chip chip-${b.pr}">${PR[b.pr]}</span>` : "", b.cs && !b.pr ? `<span class="chip chip-cs">Cheat sheet · ${CS[b.cs]}</span>` : ""].join("");
    return `<div class="blk ${b.pr ? "pr-" + b.pr : ""}"><div class="chips">${chip}</div>${isi}</div>`;
  }

  // ---------- peta alir yang bisa diklik ----------
  function blokPeta(b) {
    let h = `<div class="kartu peta-k">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}<div class="peta">`;
    b.kolom.forEach((k) => {
      h += `<div class="peta-kol"><div class="peta-jd">${k.judul}</div>`;
      k.node.forEach((n, i) => {
        if (i) h += `<div class="panah-v" aria-hidden="true"></div>`;
        h += `<a class="simpul-p ${n.bentuk === "tanya" ? "tanya" : ""} ${n.p === "O" ? "pr-O" : ""}" href="#${n.ke}"><b>${n.t}</b>${n.sub ? `<small>${n.sub}</small>` : ""}${n.p ? `<span class="chip chip-${n.p}">${PR[n.p]}</span>` : ""}</a>`;
      });
      h += `</div>`;
    });
    return h + `</div>${b.cat ? `<div class="j cat-p">${b.cat}</div>` : ""}</div>`;
  }

  // ---------- ubin: visual teori yang bisa diklik ----------
  function blokUbin(b) {
    const id = "u" + Math.random().toString(36).slice(2, 8);
    let h = `<div class="kartu ubin-k" id="${id}">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}`;
    if (b.atas) h += `<div class="ubin-atas">${b.atas}</div>`;
    h += `<div class="ubin ubin-${b.susun || "grid"}">`;
    if (b.susun === "roda" && b.pusat) h += `<div class="ubin-pusat">${b.pusat}</div>`;
    b.item.forEach((x, i) => {
      if (i && b.susun === "rantai") h += `<span class="panah-h" aria-hidden="true">→</span>`;
      h += `<button class="ub ${i === (b.awal || 0) ? "aktif" : ""}" data-ub="${i}" style="${b.susun === "tangga" ? `width:${55 + (45 * i) / Math.max(1, b.item.length - 1)}%` : ""}"><b>${x.k}</b>${x.sub ? `<small>${x.sub}</small>` : ""}</button>`;
    });
    h += `</div>`;
    if (b.bawah) h += `<div class="ubin-atas">${b.bawah}</div>`;
    h += `<div class="ubin-isi" aria-live="polite">${b.item[b.awal || 0].isi}</div>`;
    UBIN[id] = b;
    return h + `</div>`;
  }
  const UBIN = {};

  // ---------- tabel bertahap umum ----------
  const TAHAP = {};
  function blokTahap(b) {
    TAHAP[b.id] = b;
    let h = `<div class="tahap kartu" data-id="${b.id}">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}`;
    h += `<div class="mrp-atas"><div class="mrp-kendali">
      <button class="tbl alt" data-m="nol">Ke awal</button>
      <button class="tbl alt" data-m="mundur">◀ Mundur</button>
      <button class="tbl" data-m="maju">Maju ▶</button>
      <button class="tbl alt" data-m="semua">Isi semua</button></div><div class="mrp-ket" aria-live="polite"></div></div>`;
    h += `<div class="gulir"><table class="t tahap-t"><thead><tr>${b.head.map((x) => `<th>${x}</th>`).join("")}</tr></thead><tbody>`;
    b.rows.forEach((r, i) => {
      h += `<tr class="${(b.sorot || []).includes(i) ? "sorot" : ""}">${r.map((c, j) => (j < (b.lab || 1) ? `<th class="kiri">${c}</th>` : `<td data-c="${i},${j}" class="${c === null ? "mati" : ""}"></td>`)).join("")}</tr>`;
    });
    h += `</tbody></table></div>${b.cat ? `<div class="j" style="margin-top:12px">${b.cat}</div>` : ""}</div>`;
    return h;
  }
  function pasangTahap(box) {
    const b = TAHAP[box.dataset.id];
    const L = b.langkah;
    box._i = 0;
    const tampil = () => {
      const i = box._i, isi = Object.assign({}, b.isi0 || {});
      for (let k = 0; k < i; k++) Object.assign(isi, L[k].isi);
      box.querySelectorAll("td[data-c]").forEach((td) => {
        const c = td.dataset.c;
        td.innerHTML = isi[c] !== undefined ? isi[c] : "";
        td.classList.toggle("bawa", (b.isi0 || {})[c] !== undefined);
        td.classList.remove("baru", "sumber");
      });
      const ket = box.querySelector(".mrp-ket");
      if (i === 0) ket.innerHTML = `<div class="mrp-hit">Awal · ${L.length} langkah</div><div>${b.awal || "Tekan <b>Maju</b> untuk mengisi sel satu per satu. Sel baru kuning, sel yang dipakai untuk menghitungnya berbingkai hijau."}</div>`;
      else {
        const s = L[i - 1];
        Object.keys(s.isi).forEach((c) => box.querySelector(`td[data-c="${c}"]`)?.classList.add("baru"));
        (s.src || []).forEach((c) => box.querySelector(`td[data-c="${c}"]`)?.classList.add("sumber"));
        ket.innerHTML = `<div class="mrp-hit">Langkah ${i} dari ${L.length}${s.judul ? " · " + s.judul : ""}</div><div>${s.ket}</div>`;
      }
      box.querySelector('[data-m="mundur"]').disabled = i === 0;
      box.querySelector('[data-m="maju"]').disabled = i === L.length;
      ketikMath(box.querySelector(".mrp-ket"));
      ketikMath(box.querySelector("tbody"));
    };
    box.addEventListener("click", (e) => {
      const m = e.target.closest("[data-m]");
      if (!m) return;
      const a = m.dataset.m;
      if (a === "nol") box._i = 0;
      if (a === "mundur") box._i = Math.max(0, box._i - 1);
      if (a === "maju") box._i = Math.min(L.length, box._i + 1);
      if (a === "semua") box._i = L.length;
      tampil();
    });
    tampil();
  }

  // ---------- kalkulator geser ----------
  const KALK = {};
  const fmtK = (x, f, d) => {
    if (!isFinite(x)) return "–";
    const dd = d === undefined ? 2 : d;
    const t = (v) => (v < 0 ? "−" : "") + Math.abs(v).toLocaleString("id-ID", { minimumFractionDigits: dd, maximumFractionDigits: dd });
    if (f === "rp") return "Rp" + t(x);
    if (f === "usd") return "$" + t(x);
    if (f === "pct") return t(x * 100) + "%";
    return t(x);
  };
  function blokKalk(b) {
    const id = "k" + Math.random().toString(36).slice(2, 8);
    KALK[id] = b;
    let h = `<div class="kartu kalk" id="${id}">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}<div class="kalk-var">`;
    b.var.forEach((v) => {
      h += `<label class="kv"><span>${v.l}</span><input type="range" min="${v.min}" max="${v.max}" step="${v.step}" value="${v.v}" data-n="${v.n}" aria-label="${v.l}"><output data-o="${v.n}"></output></label>`;
    });
    h += `</div>${b.grafik ? `<div class="kalk-graf"></div>` : ""}<div class="kpi kalk-out"></div>${b.cat ? `<div class="j">${b.cat}</div>` : ""}</div>`;
    return h;
  }
  function pasangKalk(box) {
    const b = KALK[box.id];
    const hitung = () => {
      const V = {};
      box.querySelectorAll("input[data-n]").forEach((x) => (V[x.dataset.n] = +x.value));
      b.var.forEach((v) => (box.querySelector(`[data-o="${v.n}"]`).textContent = fmtK(V[v.n], v.fmt, v.d)));
      const ev = (f, ext) => { const S = Object.assign({}, V, ext || {}); return Function(...Object.keys(S), "return " + f)(...Object.values(S)); };
      box.querySelector(".kalk-out").innerHTML = b.out.map((o) => { const x = ev(o.f); return `<div><b>${o.teks ? ev(o.teks) : fmtK(x, o.fmt, o.d)}</b><span>${o.l}</span></div>`; }).join("");
      if (b.grafik) {
        const g = b.grafik, W = 560, Hh = 230, pl = 64, pr = 18, pt = 26, pb = 36;
        const x0 = g.xmin, x1 = g.xmax, n = 60;
        const ser = g.garis.map((s) => { const pts = []; for (let i = 0; i <= n; i++) { const x = x0 + ((x1 - x0) * i) / n; pts.push([x, ev(s.f, { [g.x]: x })]); } return pts; });
        const ys = ser.flat().map((p) => p[1]); const y0 = Math.min(0, ...ys), y1 = Math.max(...ys) * 1.05;
        const X = (x) => pl + ((x - x0) / (x1 - x0)) * (W - pl - pr), Y = (y) => Hh - pb - ((y - y0) / (y1 - y0)) * (Hh - pt - pb);
        const warna = ["var(--k1)", "var(--k2)", "var(--k3)"];
        let svg = `<svg viewBox="0 0 ${W} ${Hh}" role="img" aria-label="${g.judul || "grafik"}"><rect x="${pl}" y="${pt}" width="${W - pl - pr}" height="${Hh - pt - pb}" fill="none" stroke="var(--sf2)"/>`;
        for (let i = 0; i <= 4; i++) { const yv = y0 + ((y1 - y0) * i) / 4; svg += `<line x1="${pl}" x2="${W - pr}" y1="${Y(yv)}" y2="${Y(yv)}" stroke="var(--sf2)"/><text x="${pl - 6}" y="${Y(yv) + 4}" text-anchor="end" class="ax">${fmtK(yv / (g.skala || 1), "", 0)}</text>`; }
        for (let i = 0; i <= 4; i++) { const xv = x0 + ((x1 - x0) * i) / 4; svg += `<text x="${X(xv)}" y="${Hh - pb + 16}" text-anchor="middle" class="ax">${fmtK(xv / (g.skalax || 1), "", 0)}</text>`; }
        ser.forEach((pts, i) => { svg += `<polyline fill="none" stroke="${warna[i]}" stroke-width="2.4" points="${pts.map((p) => X(p[0]) + "," + Y(p[1])).join(" ")}"/>`; const l = pts[pts.length - 1]; svg += `<text x="${X(l[0]) - 4}" y="${Y(l[1]) - 8}" text-anchor="end" class="lbl-g" fill="${warna[i]}">${g.garis[i].l}</text>`; });
        const xc = V[g.x]; if (xc >= x0 && xc <= x1) { svg += `<line x1="${X(xc)}" x2="${X(xc)}" y1="${pt}" y2="${Hh - pb}" stroke="var(--mu)" stroke-dasharray="4 4"/>`; ser.forEach((pts, i) => { svg += `<circle cx="${X(xc)}" cy="${Y(ev(g.garis[i].f, { [g.x]: xc }))}" r="5" fill="${warna[i]}" stroke="var(--sf)" stroke-width="2"/>`; }); }
        svg += `<text x="${(pl + W - pr) / 2}" y="${Hh - 4}" text-anchor="middle" class="ax">${g.xl || ""}</text><text x="${pl}" y="16" class="ax">${g.yl || ""}</text></svg>`;
        box.querySelector(".kalk-graf").innerHTML = svg;
      }
    };
    box.addEventListener("input", hitung);
    hitung();
  }
  function pasangUbin(box) {
    const b = UBIN[box.id];
    box.addEventListener("click", (e) => {
      const u = e.target.closest("[data-ub]");
      if (!u) return;
      box.querySelectorAll(".ub").forEach((x) => x.classList.toggle("aktif", x === u));
      const isi = box.querySelector(".ubin-isi");
      isi.innerHTML = b.item[+u.dataset.ub].isi;
      ketikMath(isi);
    });
  }
  function ketikMath(el) { if (el && window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise([el]).catch(() => {}); }

  // ---------- blok MRP, pohon, AHP ----------
  // pohon struktur produk
  function blokPohon(b) {
    const item = b.item;
    const hit = {};
    const hitung = (k) => { hit[k] = (hit[k] || 0) + 1; (item[k].anak || []).forEach(([a]) => hitung(a)); };
    b.akar.forEach(hitung);
    const node = (k, q, lv) => {
      const it = item[k];
      const dua = hit[k] > 1 && b.sorot !== false;
      let h = `<li><span class="simpul ${dua ? "dua" : ""}"><b>${esc(k)}</b> ${esc(it.nama)}${q !== null ? ` <i>(${esc(q)})</i>` : ""}<small>L${lv}${it.llc !== undefined && it.llc !== lv ? " · kode level " + it.llc : ""}</small></span>`;
      if (it.anak && it.anak.length) h += `<ul>${it.anak.map(([a, qq]) => node(a, qq, lv + 1)).join("")}</ul>`;
      return h + "</li>";
    };
    let h = `<div class="kartu pohon-k">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}<div class="gulir"><div class="pohon">${b.akar.map((k) => `<ul>${node(k, null, 0)}</ul>`).join("")}</div></div>`;
    if (b.cat) h += `<div class="j" style="margin-top:10px">${b.cat}</div>`;
    return h + "</div>";
  }

  // tabel MRP sel demi sel
  const MRP = {};
  function blokMrp(b) {
    MRP[b.id] = b;
    const N = b.minggu;
    const kol = [];
    if (b.pd) kol.push(["0", "Lewat"]);
    if (b.awal) kol.push(["0a", "Awal"]);
    for (let t = 1; t <= N; t++) kol.push([String(t), String(t)]);
    let h = `<div class="mrp kartu" data-id="${b.id}">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}`;
    h += `<div class="mrp-atas"><div class="mrp-kendali">
      <button class="tbl alt" data-m="nol" title="Kembali ke awal">${b.isi0 ? "Ke awal" : "Lembar kosong"}</button>
      <button class="tbl alt" data-m="mundur" aria-label="Langkah sebelumnya">◀ Mundur</button>
      <button class="tbl" data-m="maju" aria-label="Langkah berikutnya">Maju ▶</button>
      <button class="tbl alt" data-m="barang">Selesaikan barang ini</button>
      <button class="tbl alt" data-m="semua">Isi semua</button></div>`;
    h += `<div class="mrp-loncat">${b.barang.map((x) => `<button data-loncat="${esc(x.kode)}">${esc(x.kode)} · ${esc(x.nama)}</button>`).join("")}</div>`;
    h += `<div class="mrp-ket" aria-live="polite"></div></div>`;
    h += `<div class="gulir"><table class="mrp-t"><thead><tr><th class="brg"><span class="pjg">Barang</span><span class="pdk">#</span></th><th class="brs"><span class="pjg">Keterangan</span><span class="pdk">Baris</span></th>${kol.map((c) => `<th class="${c[1] === "Lewat" ? "lewat" : ""}">${c[1]}</th>`).join("")}</tr></thead><tbody>`;
    b.barang.forEach((x, xi) => {
      const brs = x.baris ? b.baris.filter(([r]) => x.baris.includes(r)) : b.baris;
      brs.forEach(([r, lab], ri) => {
        h += `<tr class="${ri === 0 ? "awal-brg" : ""} ${xi % 2 ? "ganjil" : ""}">`;
        if (ri === 0) h += `<th class="brg" rowspan="${brs.length}"><b>${esc(x.kode)}<span class="nm"> · ${esc(x.nama)}</span></b><small>${esc(x.info)}</small><small>Level ${x.lv}</small></th>`;
        h += `<th class="brs"><span class="pjg">${lab}</span><span class="pdk" title="${lab}">${r}</span></th>`;
        kol.forEach(([c]) => {
          let t = c === "0a" ? "0" : c;
          let id = `${x.kode}-${r}-${t}`;
          if (c === "0" && r !== "POL") id = "";
          if (c === "0a" && r !== "OH") id = "";
          h += `<td ${id ? `data-c="${esc(id)}"` : 'class="mati"'}></td>`;
        });
        h += "</tr>";
      });
    });
    h += `</tbody></table></div>`;
    h += `<div class="mrp-kode">${b.baris.map(([r, lab]) => `<b>${r}</b> ${lab}`).join(" · ")}</div>`;
    if (b.cat) h += `<div class="j" style="margin-top:12px">${b.cat}</div>`;
    return h + "</div>";
  }
  function pasangMrp(box) {
    const b = MRP[box.dataset.id];
    box._i = 0;
    const L = b.langkah;
    const tampil = () => {
      const i = box._i;
      const isi = {};
      for (let k = 0; k < i; k++) Object.assign(isi, L[k].isi);
      const nol = b.isi0 || {};
      box.querySelectorAll("td[data-c]").forEach((td) => {
        const c = td.dataset.c;
        td.textContent = isi[c] !== undefined ? isi[c] : nol[c] !== undefined ? nol[c] : "";
        td.classList.toggle("bawa", nol[c] !== undefined);
        td.classList.remove("baru", "sumber");
      });
      const ket = box.querySelector(".mrp-ket");
      if (i === 0) {
        ket.innerHTML = b.isi0 ? `<div class="mrp-hit">Awal · ${L.length} langkah</div><div>Sel hijau muda sudah terisi, yaitu hasil catatan MRP yang dibawa ke tabel ini. Tekan <b>Maju</b> untuk mengisi baris biaya satu per satu. Sel baru diberi warna kuning, sel yang dipakai untuk menghitungnya diberi bingkai hijau.</div>`
          : `<div class="mrp-hit">Lembar kosong · ${L.length} langkah</div><div>Kerangka tabel sudah siap seperti di kertas. Tekan <b>Maju</b> untuk mengisi sel satu per satu, urut barang dari level paling atas. Sel baru diberi warna kuning, sel yang dipakai untuk menghitungnya diberi bingkai hijau.</div>`;
      } else {
        const s = L[i - 1];
        Object.keys(s.isi).forEach((c) => { const td = box.querySelector(`td[data-c="${c}"]`); if (td) td.classList.add("baru"); });
        (s.src || []).forEach((c) => { const td = box.querySelector(`td[data-c="${c}"]`); if (td) td.classList.add("sumber"); });
        ket.innerHTML = `<div class="mrp-hit">Langkah ${i} dari ${L.length} · ${esc(s.judul)}</div><div>${s.ket}</div>`;
      }
      box.querySelectorAll("[data-loncat]").forEach((x) => {
        const cur = i > 0 ? L[i - 1].barang : null;
        x.classList.toggle("aktif", x.dataset.loncat === cur);
      });
      box.querySelector('[data-m="mundur"]').disabled = i === 0;
      box.querySelector('[data-m="maju"]').disabled = i === L.length;
      const baru = box.querySelector("td.baru");
      if (baru && box._gulir) {
        const atas = box.querySelector(".mrp-atas").getBoundingClientRect().bottom + 8;
        const rb_ = baru.getBoundingClientRect();
        if (rb_.top < atas) window.scrollBy({ top: rb_.top - atas - 40, behavior: "smooth" });
        else if (rb_.bottom > innerHeight - 10) window.scrollBy({ top: rb_.bottom - innerHeight + 60, behavior: "smooth" });
        const g = baru.closest(".gulir"), r = baru.getBoundingClientRect(), gr = g.getBoundingClientRect();
        if (r.right > gr.right - 10 || r.left < gr.left + 160) g.scrollBy({ left: r.left - gr.left - gr.width / 2, behavior: "smooth" });
      }
    };
    box.addEventListener("click", (e) => {
      const m = e.target.closest("[data-m]");
      const lc = e.target.closest("[data-loncat]");
      box._gulir = true;
      if (lc) {
        const k = lc.dataset.loncat;
        const j = L.findIndex((s) => s.barang === k);
        box._i = j + 1;
      } else if (m) {
        const a = m.dataset.m;
        if (a === "nol") box._i = 0;
        if (a === "mundur") box._i = Math.max(0, box._i - 1);
        if (a === "maju") box._i = Math.min(L.length, box._i + 1);
        if (a === "semua") box._i = L.length;
        if (a === "barang") {
          const cur = box._i > 0 ? L[box._i - 1].barang : L[0].barang;
          let j = box._i;
          while (j < L.length && L[j].barang === cur) j++;
          box._i = Math.max(j, 1);
        }
      } else return;
      tampil();
    });
    box.addEventListener("keydown", (e) => {
      if (e.key === "ArrowRight") { box._i = Math.min(L.length, box._i + 1); box._gulir = true; tampil(); }
      if (e.key === "ArrowLeft") { box._i = Math.max(0, box._i - 1); box._gulir = true; tampil(); }
    });
    box.tabIndex = 0;
    tampil();
  }

  // AHP interaktif
  const SKALA = [[1 / 9, "1/9"], [1 / 7, "1/7"], [1 / 5, "1/5"], [1 / 3, "1/3"], [1, "1"], [3, "3"], [5, "5"], [7, "7"], [9, "9"]];
  const pecah = (x) => { const f = SKALA.find(([v]) => Math.abs(v - x) < 1e-6); return f ? f[1] : angka(x, 2); };
  const AHP = {};
  function blokAhp(b) {
    AHP[b.id] = b;
    return `<div class="kartu ahp" data-id="${b.id}">${b.judul ? `<div class="jdl">${b.judul}</div>` : ""}<div class="ahp-isi"></div></div>`;
  }
  function pasangAhp(box) {
    const b = AHP[box.dataset.id];
    const n = b.nama.length;
    const A = b.A.map((r) => r.slice());
    const gambar = () => {
      const col = A[0].map((_, j) => A.reduce((s, r) => s + r[j], 0));
      const Nn = A.map((r) => r.map((x, j) => x / col[j]));
      const w = Nn.map((r) => r.reduce((s, x) => s + x, 0) / n);
      const Aw = A.map((r) => r.reduce((s, x, j) => s + x * w[j], 0));
      const lam = Aw.reduce((s, x, i) => s + x / w[i], 0) / n;
      const RI = { 3: 0.58, 4: 0.9, 5: 1.12, 6: 1.24, 7: 1.32 }[n] || 0;
      const ci = (lam - n) / (n - 1), cr = RI ? ci / RI : 0;
      const nm = b.singkat || b.nama;
      let h = `<div class="lbl">Langkah 1 · Matriks perbandingan berpasangan (ubah sel di atas diagonal)</div><div class="gulir"><table class="t"><thead><tr><th></th>${nm.map((x) => `<th>${esc(x)}</th>`).join("")}</tr></thead><tbody>`;
      A.forEach((r, i) => {
        h += `<tr><th>${esc(b.nama[i])}</th>`;
        r.forEach((x, j) => {
          if (j > i) h += `<td><select data-ij="${i},${j}" aria-label="${esc(b.nama[i])} dibanding ${esc(b.nama[j])}">${SKALA.map(([v, t]) => `<option value="${v}" ${Math.abs(v - x) < 1e-6 ? "selected" : ""}>${t}</option>`).join("")}</select></td>`;
          else h += `<td class="${i === j ? "diag" : "bawah-d"}">${pecah(x)}</td>`;
        });
        h += "</tr>";
      });
      h += `<tr class="sorot"><th>Jumlah kolom</th>${col.map((x) => `<td>${angka(x, 2)}</td>`).join("")}</tr></tbody></table></div>`;
      h += `<div class="lbl" style="margin-top:14px">Langkah 2 dan 3 · Normalisasi (sel ÷ jumlah kolomnya), bobot = rata-rata baris</div><div class="gulir"><table class="t"><thead><tr><th></th>${nm.map((x) => `<th>${esc(x)}</th>`).join("")}<th>Bobot</th><th>Urutan</th></tr></thead><tbody>`;
      const urut = w.map((x, i) => [x, i]).sort((a, c) => c[0] - a[0]).map((x) => x[1]);
      Nn.forEach((r, i) => { h += `<tr class="${urut[0] === i ? "sorot" : ""}"><th>${esc(b.nama[i])}</th>${r.map((x) => `<td>${angka(x, 3)}</td>`).join("")}<td><b>${angka(w[i], 3)}</b></td><td>${urut.indexOf(i) + 1}</td></tr>`; });
      h += `</tbody></table></div>`;
      h += `<div class="kpi"><div><b>${angka(lam, 3)}</b><span>λ maks</span></div><div><b>${angka(ci, 3)}</b><span>CI = (λ − n)/(n − 1)</span></div><div><b>${angka(cr, 3)}</b><span>CR = CI/RI, RI = ${angka(RI, 2)}</span></div><div><b class="${cr <= 0.1 ? "naik" : "turun"}">${cr <= 0.1 ? "Konsisten" : "Belum konsisten"}</b><span>syarat CR ≤ 0,1</span></div></div>`;
      box.querySelector(".ahp-isi").innerHTML = h + (b.cat ? `<div class="j">${b.cat}</div>` : "");
    };
    box.addEventListener("change", (e) => {
      const s = e.target.closest("select[data-ij]");
      if (!s) return;
      const [i, j] = s.dataset.ij.split(",").map(Number);
      A[i][j] = +s.value; A[j][i] = 1 / +s.value;
      gambar();
    });
    gambar();
  }

  // ---------- halaman ----------
  function renderNav(aktif) {
    const hit = LANGKAH.filter((l) => l.no && (!modeP || l.p !== "O"));
    const total = hit.length;
    const sdh = hit.filter((l) => selesai.has(l.id)).length;
    let h = `<div class="kemajuan">${sdh} dari ${total} langkah${modeP ? " prioritas" : ""} selesai<div class="batang"><i style="width:${(100 * sdh) / total}%"></i></div></div>`;
    K.babak.forEach((b) => {
      h += `<div class="nav-babak"><a href="#${b.langkah[0].id}">${b.judul}</a><ol>`;
      b.langkah.forEach((l) => {
        h += `<li class="${l.p === "O" ? "nav-o" : ""}"><a href="#${l.id}" class="${l.id === aktif ? "aktif" : ""} ${selesai.has(l.id) ? "selesai" : ""}"><span class="no">${l.no}</span><span>${l.judul}${l.p ? ` <i class="bd bd-${l.p}" title="${PR[l.p]}">${l.p}</i>` : ""}</span></a></li>`;
      });
      h += "</ol></div>";
    });
    $("#samping").innerHTML = h;
  }

  function render() {
    const id = (location.hash || "#peta").slice(1);
    const L = cari(id);
    const i = LANGKAH.indexOf(L);
    const tampak = (l) => !modeP || l.p !== "O";
    let prev = null, next = null;
    for (let j = i - 1; j >= 0; j--) if (tampak(LANGKAH[j])) { prev = LANGKAH[j]; break; }
    for (let j = i + 1; j < LANGKAH.length; j++) if (tampak(LANGKAH[j])) { next = LANGKAH[j]; break; }
    let h = `<div class="kepala"><h1>${L.judul}</h1>${L.meta || L.p ? `<div class="meta">${L.p ? `<span class="chip chip-${L.p}">${PR[L.p]}</span> ` : ""}${L.meta || ""}</div>` : ""}</div>`;
    if (modeP && L.p === "O") h += `<div class="kartu info-o j">Langkah ini bertanda Opsional dan sedang disembunyikan dari menu karena Mode prioritas menyala. Isinya tetap bisa dibaca di sini.</div>`;
    if (L.kenapa) h += `<div class="kenapa j">${L.kenapa}</div>`;
    (L.blok || []).forEach((b) => { h += bungkus(b); });
    h += `<div class="bawah">${prev ? `<a class="tbl alt" href="#${prev.id}">Sebelumnya</a>` : "<span></span>"}
      <div class="tengah">${L.no ? `<button class="tbl ${selesai.has(L.id) ? "alt" : ""}" data-selesai>${selesai.has(L.id) ? "Sudah ditandai selesai" : "Tandai selesai lalu lanjut"}</button>` : ""}</div>
      ${next ? `<a class="tbl" href="#${next.id}">Lanjut: ${next.no || ""} ${next.judul}</a>` : "<span></span>"}</div>`;
    const isi = $("#isi");
    // koma desimal di dalam LaTeX ditulis {,} supaya tidak dibaca pemisah
    if (sep === ";") h = h.replace(/<code>(=[^<]*)<\/code>/g, (m, f) => "<code>" + f.replace(/,/g, ";") + "</code>");
    h = h.replace(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g, (m) => m.replace(/(\d),(\d)/g, "$1{,}$2"));
    isi.innerHTML = h;
    renderNav(L.id);
    document.body.classList.remove("menu-buka");
    isi.querySelectorAll(".mrp").forEach(pasangMrp);
    isi.querySelectorAll(".ahp").forEach(pasangAhp);
    isi.querySelectorAll(".tahap").forEach(pasangTahap);
    isi.querySelectorAll(".kalk").forEach(pasangKalk);
    isi.querySelectorAll(".ubin-k").forEach(pasangUbin);
    isi.querySelectorAll(".kode-k").forEach(pasangKode);
    isi.querySelectorAll(".gbr").forEach(pasangGambar);
    isi.querySelectorAll(".mock-k").forEach(pasangMock);
    isi.querySelectorAll(".jatim").forEach(pasangJatim);
    isi.querySelectorAll(".sebar").forEach(pasangSebar);
    isi.querySelectorAll(".pg-k").forEach(pasangPg);
    isi.querySelectorAll(".pasang").forEach(pasangPasang);
    isi.querySelectorAll(".slide-k").forEach(pasangSlide);
    requestAnimationFrame(() => setTimeout(() => isi.querySelectorAll(".mark").forEach((m) => m.classList.add("on")), 120));
    const ketik = () => window.MathJax && MathJax.typesetPromise ? MathJax.typesetPromise([isi]).catch(() => {}) : setTimeout(ketik, 200);
    ketik();
    window.scrollTo(0, 0);
    document.title = (L.no ? L.no + " " : "") + L.judul + " · " + K.merek;
  }

  // ---------- event ----------
  document.addEventListener("click", (e) => {
    const td = e.target.closest("td.f, td[data-k]");
    if (td) {
      const buku = td.closest(".buku");
      buku.querySelectorAll("td.pilih").forEach((x) => x.classList.remove("pilih"));
      td.classList.add("pilih");
      $(".nm", buku).textContent = td.dataset.a;
      $(".rm", buku).textContent = td.dataset.f ? fmtRumus(td.dataset.f) : td.dataset.v;
      $(".ket-sel", buku).innerHTML = td.dataset.k || (td.dataset.f ? "Hasilnya " + td.dataset.v : "");
      return;
    }
    if (e.target.closest("[data-cek]")) {
      const box = e.target.closest(".soal");
      let raw = box.querySelector("input").value.replace(/[%$]|Rp/gi, "").replace(/\s/g, "").replace("−", "-");
      if (/^-?\d{1,3}(\.\d{3})+(,\d+)?$/.test(raw)) raw = raw.replace(/\./g, "");
      raw = raw.replace(",", ".");
      const x = parseFloat(raw), k = parseFloat(box.dataset.k), tol = parseFloat(box.dataset.tol);
      const out = box.querySelector(".hasil-cek");
      if (isNaN(x)) { out.textContent = "Isi angkanya dulu."; return; }
      const ok = Math.abs(x - k) <= tol;
      out.innerHTML = (ok ? `<span class="naik">Benar.</span> ` : `<span class="turun">Belum pas.</span> `) + box.dataset.jw;
      return;
    }
    if (e.target.closest("[data-selesai]")) {
      const id = (location.hash || "#peta").slice(1);
      const L = cari(id);
      if (selesai.has(L.id)) selesai.delete(L.id); else selesai.add(L.id);
      simpan.set(KUNCI + "-selesai", [...selesai]);
      const i = LANGKAH.indexOf(L);
      if (selesai.has(L.id) && LANGKAH[i + 1]) location.hash = LANGKAH[i + 1].id; else render();
      return;
    }
    if (e.target.closest("#tbl-menu")) document.body.classList.toggle("menu-buka");
  });
  const skP = document.getElementById("sk-prio");
  if (skP) {
    skP.checked = modeP;
    document.body.classList.toggle("mode-p", modeP);
    skP.addEventListener("change", () => { modeP = skP.checked; simpan.set(KUNCI + "-modep", modeP); document.body.classList.toggle("mode-p", modeP); render(); });
  }
  window.addEventListener("beforeprint", () => document.querySelectorAll("details").forEach((d) => (d.open = true)));
  window.addEventListener("hashchange", render);
  render();
}
