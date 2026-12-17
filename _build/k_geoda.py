"""Babak 5 GeoDa (angka dari GeoDa asli 17 Des 2026, dicek silang dengan pysal)."""
from k_umum import *

NAMA = [r["KABKOTA"] for r in H["data"]]
MIS = [r["MISKIN"] for r in H["data"]]
IPM = [r["IPM"] for r in H["data"]]
LAB = H["lisa_MISKIN"]["lab"]
WL = {"HH": "#c0392b", "LL": "#2c5877", "LH": "#9cc3e0", "HL": "#f0a38d", "ns": "#9aa39d"}


def babak():
    b1 = L("gd-buka", "Step 1: membuka shapefile", "Prioritas · slide 5, 8",
           f"Shapefile terdiri atas lima file (.shp, .shx, .dbf, .prj, .cpg) yang {mark('harus berada dalam satu folder')}. GeoDa cukup diarahkan ke file .shp.",
           [
               gambar("geoda-buka", "Jendela Connect to Data Source saat GeoDa dibuka", titik=[(51, 26, "<b>Input file</b>: klik ikon folder di kanan kotak ini."), (38, 50, "Atau tarik file .shp ke kotak Drop files here."), (54, 92, "<b>Connect</b>. Peta langsung tampil.")], lebar=620),
               gambar("geoda-toolbar", "Toolbar utama GeoDa. Menu yang dipakai: Tools (weights), Map, Explore, Space, Regression", lebar=684),
               gambar("geoda-peta", "Peta awal 38 wilayah, legenda (38) di kiri", lebar=420),
               tabel(["Kolom", "Isi", "Tipe"], [["KODE", "kode wilayah BPS (3501–3579)", "angka, dipakai sebagai ID"], ["KABKOTA", "nama kabupaten/kota", "teks"], ["MISKIN", "penduduk miskin (%)", "angka"], ["IPM", "Indeks Pembangunan Manusia", "angka"]], judul="Isi tabel atribut (ikon Table)"),
               tabel(["Variabel", "Rata-rata", "Median", "Standar deviasi", "Min", "Max"], [["MISKIN (%)", "9,48", "8,83", "4,21", "2,86 (Kota Batu)", "20,61 (Sampang)"], ["IPM", "76,06", "75,32", "4,76", "67,23 (Sampang)", "85,65 (Kota Surabaya)"]], judul="Statistik deskriptif 38 wilayah"),
               catat("<p class='j'>Data memuat 38 kabupaten/kota Jawa Timur 2025 tanpa nilai kosong. Rata-rata kemiskinan 9,48% dengan rentang 2,86% (Kota Batu) sampai 20,61% (Sampang).</p>"),
           ], p="P")

    b2 = L("gd-peta", "Step 2: peta tematik Quantile, Natural Breaks, Box Map", "Prioritas · slide 9",
           f"Tiga peta di slide membagi wilayah ke kelas dengan aturan berbeda. {mark('Box Map dipakai khusus untuk mencari outlier')}. Coba ganti variabel dan klasifikasi di peta berikut.",
           [
               jatim(["q5", "nb", "box"], "Peta tematik Jawa Timur 2025 (arahkan kursor ke wilayah)", ket={
                   "q5_MISKIN": "Quantile membagi 38 wilayah ke 5 kelas yang jumlah anggotanya hampir sama. Kelas tertinggi (12,54–20,61%) berisi keempat kabupaten Madura ditambah Pacitan, Probolinggo, Ngawi, dan Tuban. Kelas terendah didominasi kota.",
                   "nb_MISKIN": "Natural Breaks (Jenks) mencari batas yang meminimalkan variasi dalam kelas. Kelas tertinggi (14,14–20,61%) hanya Bangkalan, Sampang, Sumenep, dan Probolinggo.",
                   "box_MISKIN": "Box Map hinge 1,5 memisahkan kuartil dan outlier. Sampang (20,61%) melewati batas atas 20,52% sehingga menjadi <b>outlier atas</b>. Tidak ada outlier bawah.",
                   "q5_IPM": "Pola IPM berkebalikan dengan kemiskinan. Kelas IPM terendah berisi Madura, Probolinggo, Bondowoso, Jember, Lumajang. Kelas tertinggi berisi kota-kota dan Sidoarjo.",
                   "nb_IPM": "Natural Breaks menaruh Bangkalan dan Sampang sendiri di kelas IPM terendah (≤ 68,15).",
                   "box_IPM": "Tidak ada outlier IPM. Seperempat terbawah (< 72,45) adalah Madura dan tapal kuda timur, seperempat teratas (> 79,27) kota-kota besar plus Sidoarjo dan Gresik.",
               }),
               tabel(["Peta", "Menu GeoDa", "Aturan kelas", "Dipakai untuk"], [["Quantile", "Map > Quantile Map, 5", "jumlah anggota tiap kelas sama", "pola umum"], ["Natural Breaks", "Map > Natural Breaks, 5", "batas di celah alami data", "kelompok yang benar-benar beda"], ["Box Map", "Map > Box Map (Hinge=1.5)", "kuartil dan pagar 1,5 × IQR", "mencari outlier"]], judul="Ringkasan tiga peta", kiri=[1]),
               kartu("Jawaban pertanyaan diskusi slide 9", ul([
                   "<b>Kemiskinan tinggi terkonsentrasi</b> di Pulau Madura (Sampang, Bangkalan, Sumenep, Pamekasan) dan wilayah tapal kuda (Probolinggo), ditambah Tuban, Ngawi, Pacitan.",
                   "<b>Posisi Madura</b> selalu di kelas tertinggi kemiskinan dan kelas terendah IPM, dan Sampang adalah outlier atas.",
                   "<b>Pola IPM berkebalikan</b>, karena wilayah miskin cenderung ber-IPM rendah (korelasi −0,82).",
               ]), "catat"),
           ], p="P")

    b3 = L("gd-eda", "Step 3: histogram, box plot, scatter, dan linking", "Prioritas · slide 10",
           f"Di GeoDa semua grafik saling terhubung. {mark('Titik yang diblok di scatter plot ikut tersorot di peta')}, ini yang disebut linking-brushing.",
           [
               dict(t="sebar", x=IPM, y=MIS, nama=NAMA, xl="IPM", yl="MISKIN (%)", garis=[H["ols"]["b"][0], H["ols"]["b"][1]],
                    warna=["var(--k4)" if n in ("Sampang", "Bangkalan", "Sumenep", "Pamekasan") else "var(--k1)" for n in NAMA],
                    judul="Scatter IPM lawan MISKIN (merah = Madura)",
                    cat=f"Garis regresi turun dengan kemiringan {koma(H['ols']['b'][1], 4)}. Titik kanan bawah adalah kota (IPM tinggi, miskin rendah), titik kiri atas adalah Madura."),
               tabel(["Grafik", "Menu", "Yang dibaca"], [["Histogram MISKIN", "Explore > Histogram", "Menceng kanan (skewness 0,66), ekor kanan diisi kabupaten Madura"], ["Box Plot MISKIN", "Explore > Box Plot", "Median 8,83, Q1 6,14, Q3 11,90, Sampang tepat di atas pagar atas"], ["Scatter X = IPM, Y = MISKIN", "Explore > Scatter Plot", "Kemiringan negatif, hubungan kuat"]], judul="Langkah slide 10", kiri=[2]),
               kartu("Cara linking-brushing", ol(["Buka peta dan scatter plot berdampingan.", "Di scatter plot, tarik kotak (klik kiri tahan) mengelilingi titik kiri atas.", "Di peta, wilayah yang sesuai ikut tersorot dan yang lain memudar.", "Screenshot keduanya untuk PPT."])),
               catat("<p class='j'>Distribusi kemiskinan menceng ke kanan karena beberapa kabupaten Madura jauh di atas median. Scatter plot menunjukkan hubungan negatif, wilayah dengan IPM tinggi (kota) cenderung berkemiskinan rendah, sedangkan Madura berada di kiri atas.</p>"),
           ], p="P")

    b4 = L("gd-bobot", "Step 4: matriks pembobot Queen", "Prioritas · slide 12",
           f"Sebelum menghitung autokorelasi, GeoDa perlu tahu siapa bertetangga dengan siapa. {mark('Queen menganggap dua wilayah bertetangga kalau berbagi sisi atau titik sudut')}.",
           [
               gambar("geoda-bobot", "Tools > Weights Manager > Create", titik=[(48, 9, "<b>Select ID Variable</b>: pilih <b>KODE</b>."), (26, 22, "<b>Queen contiguity</b>, Order of contiguity 1."), (43, 92, "<b>Create</b>, lalu simpan sebagai <b>jatim_q</b>. Hapus dulu nama bawaan di kotak File name supaya tidak menjadi jatim_2025jatim_q.")], lebar=560),
               gambar("geoda-bobot-info", "Ringkasan bobot di Weights Manager setelah dibuat", lebar=420),
               jatim(["tetangga"], "Klik satu wilayah untuk melihat tetangga Queen-nya", var=False, ket={"tetangga": "Rata-rata wilayah punya 3,63 tetangga, paling sedikit 1, paling banyak 9 (Malang). Wilayah bertetangga satu adalah Bangkalan (hanya Sampang, karena tidak berbagi batas darat dengan Jawa), Sumenep (hanya Pamekasan), dan enam kota yang dikelilingi satu kabupaten, misalnya Kota Kediri."}),
               tabel(["Pilihan", "Tetangga kalau"], [["Queen", "berbagi sisi atau titik sudut"], ["Rook", "berbagi sisi saja"], ["KNN", "k wilayah terdekat"], ["Distance band", "dalam radius tertentu"]], judul="Jenis pembobot (slide 12)"),
               jebak(["Madura tidak bersentuhan dengan Jawa di peta, jadi jaringan tetangga terpecah dua kelompok. Ini wajar dan tidak membuat analisis gagal, karena tidak ada wilayah tanpa tetangga sama sekali.",
                      "Kalau ID Variable kosong, tombol Create tidak aktif."]),
           ], p="P")

    zx = H["z_MISKIN"]; zy = H["lagz_MISKIN"]
    b5 = L("gd-moran", "Step 5: Moran's I", "Prioritas · slide 13",
           f"Moran's I menjawab pertanyaan utama modul ini, apakah wilayah yang berdekatan cenderung punya nilai mirip. {mark('Hasilnya I = 0,398 dengan pseudo p-value 0,003, jadi kemiskinan Jawa Timur mengelompok secara spasial')}.",
           [
               gambar("geoda-space", "Space > Univariate Moran's I, lalu pilih MISKIN dan bobot jatim_q", titik=[(6, 3, "<b>Univariate Moran's I</b>, item pertama menu Space.")], lebar=260),
               dict(t="sebar", x=zx, y=zy, nama=NAMA, xl="MISKIN (terstandardisasi)", yl="lagged MISKIN", garis=[0, H["moran_MISKIN"]["I"]], nol=True,
                    warna=[WL[x] for x in LAB],
                    judul="Moran scatter plot MISKIN (kemiringan garis = Moran's I)",
                    cat="Sumbu x adalah nilai wilayah sendiri, sumbu y rata-rata tetangganya. Garis putus membagi empat kuadran, kanan atas High-High, kiri bawah Low-Low, kiri atas Low-High, kanan bawah High-Low. Sebagian besar titik di kuadran High-High dan Low-Low, sehingga garis miring positif. Titik merah adalah wilayah High-High yang signifikan (Bangkalan, Sampang, Pamekasan)."),
               gambar("geoda-moran", "Hasil asli GeoDa, Moran's I: 0.398", lebar=480),
               gambar("geoda-acak", "Klik kanan plot > Randomization > 999 Permutations", titik=[(50, 58, "<b>Randomization</b>"), (82, 75, "<b>999 Permutations</b>")], lebar=560),
               gambar("geoda-permutasi", "Hasil 999 permutasi di laptop Regi", lebar=622),
               uji("Template uji Moran's I (MISKIN)", [
                   ("Hipotesis", "H0 tidak ada autokorelasi spasial (pola acak)<br>H1 ada autokorelasi spasial"),
                   ("Tingkat signifikansi", "α = 0,05"),
                   ("Statistik uji", "I = 0,3978, E[I] = −1/(38−1) = −0,0270, z = 3,1897"),
                   ("Pseudo p-value", "0,003 (999 permutasi)"),
                   ("Daerah penolakan", "Tolak H0 jika pseudo p-value < α"),
                   ("Keputusan", "0,003 < 0,05, maka <b>H0 ditolak</b>"),
                   ("Kesimpulan", "Kemiskinan kabupaten/kota Jawa Timur 2025 mengelompok secara spasial. Karena I > E[I], wilayah bertetangga cenderung punya tingkat kemiskinan yang mirip."),
               ]),
               tabel(["Variabel", "Moran's I", "E[I]", "Pseudo p-value", "Keputusan"], [["MISKIN", "0,3978", "−0,0270", "0,003", "Tolak H0, mengelompok"], ["IPM", koma(H["moran_IPM"]["I"], 4), "−0,0270", "≈ 0,001", "Tolak H0, mengelompok"]], judul="Moran's I kedua variabel"),
               jebak(["Pseudo p-value bisa sedikit berbeda tiap kali di-run kalau seed diubah. Nilai terkecil yang mungkin dengan 999 permutasi adalah 0,001.",
                      "Baca nilai I di judul plot, sedangkan p-value hanya muncul setelah Randomization."]),
           ], p="P")

    nl = {k: [NAMA[i] for i in range(38) if LAB[i] == k] for k in ("HH", "LL", "LH", "HL")}
    b6 = L("gd-lisa", "LISA dan letak klaster", "Opsional · agenda slide 11",
           "Moran's I global hanya bilang ada pengelompokan. LISA (Local Moran) menunjukkan lokasinya. Menu Space > Univariate Local Moran's I, centang Cluster Map.",
           [
               jatim(["lisa"], "Peta klaster LISA, 999 permutasi, α = 0,05", ket={
                   "lisa_MISKIN": f"Klaster High-High kemiskinan: {', '.join(nl['HH'])}. Wilayah lain tidak signifikan.",
                   "lisa_IPM": "IPM punya klaster High-High di Gresik dan Kota Surabaya, serta Low-Low di Madura bagian barat dan tapal kuda (Bangkalan, Sampang, Pamekasan, Probolinggo, Bondowoso, Jember, Banyuwangi)."}),
               tabel(["Kelompok", "Arti"], [["High-High (HH)", "wilayah tinggi dikelilingi tetangga tinggi"], ["Low-Low (LL)", "wilayah rendah dikelilingi tetangga rendah"], ["Low-High", "wilayah rendah di tengah tetangga tinggi"], ["High-Low", "wilayah tinggi di tengah tetangga rendah"]], judul="Empat kelompok LISA"),
               jebak(["Hasil LISA di web ini dari pysal. Karena permutasi acak, GeoDa bisa berbeda satu wilayah di batas signifikansi. Selalu tulis angka dari layar GeoDa sendiri."]),
           ], p="O")

    o = H["ols"]
    b7 = L("gd-ols", "Step 6: regresi OLS dan uji dependensi spasial", "Prioritas · slide 15",
           f"Model awal MISKIN = β0 + β1 IPM + ε dijalankan dengan Weights File dicentang. {mark('Centang weights itulah yang memunculkan uji LM untuk memilih model spasial')}.",
           [
               gambar("geoda-regresi", "Regression: Dependent MISKIN, Covariates IPM, Weights File jatim_q, model Classic", titik=[(77, 12, "Pilih MISKIN di kiri lalu klik <b>&gt;</b> atas untuk Dependent Variable."), (75, 21, "Pilih IPM lalu klik <b>&gt;</b> tengah untuk Covariates. Hati-hati, setelah MISKIN dipindah urutan daftar berubah, pastikan yang pindah IPM bukan KODE."), (18, 66, "Centang <b>Weights File</b> jatim_q."), (17, 75, "<b>Classic</b> = OLS."), (14, 95, "<b>Run</b>.")], lebar=460),
               gambar("geoda-ols1", "Bagian atas output OLS di laptop Regi", lebar=760),
               gambar("geoda-ols2", "Bagian bawah output, diagnostik", lebar=760),
               tabel(["Yang dicari", "Angka", "Artinya"], [
                   ["Koefisien IPM", "−0,7227 (p = 0,000)", "IPM naik 1 poin, kemiskinan turun 0,72 poin persen"],
                   ["Konstanta β0", "64,4553", "nilai teoretis saat IPM 0, tidak diinterpretasi"],
                   ["R²", "0,6693", "IPM menjelaskan 66,93% variasi kemiskinan"],
                   ["Uji F", "72,85 (p = 3,57 × 10⁻¹⁰)", "model signifikan"],
                   ["Jarque-Bera", "0,9738 (p = 0,6145)", "residual berdistribusi normal"],
                   ["Breusch-Pagan", "5,1431 (p = 0,0233)", "ada heteroskedastisitas"],
                   ["Moran's I (error)", "0,2412 (p = 0,0293)", "residual masih berautokorelasi"],
                   ["LM (lag)", "1,9164 (p = 0,1663)", "tidak signifikan"],
                   ["LM (error)", "3,1120 (p = 0,0777)", "tidak signifikan pada α = 5%"],
                   ["Robust LM lag / error", "p = 0,9703 / 0,2739", "tidak signifikan"],
                   ["AIC", "177,963", "pembanding model"],
               ], judul="Membaca output OLS", kiri=[2], sorot=[0, 2, 7, 8]),
               uji("Template uji parsial koefisien IPM", [
                   ("Hipotesis", "H0: β1 = 0 (IPM tidak berpengaruh)<br>H1: β1 ≠ 0"),
                   ("Tingkat signifikansi", "α = 0,05"),
                   ("Statistik uji", "t = −8,5352"),
                   ("p-value", "0,0000"),
                   ("Keputusan", "p-value < α, H0 ditolak"),
                   ("Kesimpulan", "IPM berpengaruh signifikan negatif terhadap persentase penduduk miskin."),
               ]),
               uji("Template uji LM (dependensi spasial)", [
                   ("Hipotesis LM-Lag", "H0: ρ = 0 (tidak ada dependensi lag)<br>H1: ρ ≠ 0"),
                   ("Hipotesis LM-Error", "H0: λ = 0 (tidak ada dependensi error)<br>H1: λ ≠ 0"),
                   ("Statistik", "LM-Lag 1,9164 (p = 0,1663); LM-Error 3,1120 (p = 0,0777)"),
                   ("Keputusan", "Keduanya p-value > 0,05, H0 gagal ditolak"),
                   ("Kesimpulan", "Tidak ada dependensi spasial yang signifikan setelah IPM dimasukkan, sehingga model OLS dipertahankan (aturan slide 16 poin 1)."),
               ]),
           ], p="P")

    lg, er = H["lag"], H["err"]
    b8 = L("gd-pilih", "Step 7: memilih OLS, spatial lag, atau spatial error", "Prioritas · slide 16",
           f"Aturan pemilihan di slide berbentuk pohon keputusan. {mark('Untuk data Jatim, LM-Lag dan LM-Error sama-sama tidak signifikan, jadi model terpilih tetap OLS')}. Lag dan error tetap bisa dijalankan sebagai pembanding.",
           [
               buka([
                   ("Lihat LM-Lag dan LM-Error di output OLS", "<p class='j'>p-value LM-Lag 0,1663, LM-Error 0,0777.</p>"),
                   ("Keduanya tidak signifikan?", "<p class='j'>Ya untuk data ini (keduanya > 0,05). <b>Tetap OLS.</b> Kalau hanya satu yang signifikan, pilih model itu.</p>"),
                   ("Keduanya signifikan?", "<p class='j'>Lihat Robust LM-Lag dan Robust LM-Error, pilih yang signifikan atau yang p-value-nya lebih kecil.</p>"),
                   ("Jalankan ulang dengan model terpilih", "<p class='j'>Regression, pilih Spatial Lag atau Spatial Error, Run.</p>"),
                   ("Bandingkan AIC dan log likelihood", "<p class='j'>AIC lebih kecil dan log likelihood lebih besar lebih baik.</p>"),
               ], terbuka=True),
               tabel(["Model", "Koefisien IPM", "Parameter spasial", "Log likelihood", "AIC"], [
                   ["OLS", "−0,7227*", "–", "−86,982", "177,963"],
                   ["Spatial Lag", f"{koma(lg['b'][1], 4)}*", f"ρ = {koma(lg['b'][2], 4)} (p = {koma(lg['p'][2], 4)})", koma(lg["ll"], 3), koma(lg["aic"], 3)],
                   ["Spatial Error", f"{koma(er['b'][1], 4)}*", f"λ = {koma(er['b'][2], 4)} (p = {koma(er['p'][2], 4)})", koma(er["ll"], 3), koma(er["aic"], 3)],
               ], judul="Perbandingan tiga model (* signifikan pada α = 5%)", sorot=[0]),
               tabel(["Model", "Persamaan", "Makna"], [["Spatial Lag", "y = ρWy + Xβ + e", "kemiskinan tetangga ikut memengaruhi"], ["Spatial Error", "y = Xβ + u, u = λWu + e", "ketergantungan ada di faktor yang tidak diamati"]], judul="Dua model spasial (slide 16)"),
               catat("<p class='j'>Uji LM-Lag (p = 0,166) dan LM-Error (p = 0,078) tidak signifikan pada α = 5%, sehingga sesuai aturan pemilihan model OLS dipertahankan. Spatial error memang punya AIC sedikit lebih kecil (175,15 lawan 177,96), tetapi λ tidak signifikan (p = 0,091). Pengelompokan kemiskinan di Madura sebagian besar sudah dijelaskan oleh IPM yang juga rendah dan mengelompok.</p>"),
               pg([
                   ("LM-Lag p = 0,01 dan LM-Error p = 0,20. Model yang dipilih ...", ["OLS", "Spatial Lag", "Spatial Error", "Lihat robust"], 1, "Hanya satu yang signifikan, pilih model itu (slide 16 poin 2).", None),
                   ("LM-Lag p = 0,01, LM-Error p = 0,02, Robust LM-Lag p = 0,40, Robust LM-Error p = 0,03. Model ...", ["Spatial Lag", "Spatial Error", "OLS", "SARMA"], 1, "Keduanya signifikan, jadi lihat versi robust. Yang signifikan Robust LM-Error.", None),
                   ("Moran's I = 0,40 dengan E[I] = −0,027 dan p = 0,003 berarti ...", ["pola acak", "nilai berbeda berdekatan", "nilai mirip mengelompok", "tidak bisa disimpulkan"], 2, "I > E[I] dan signifikan, sesuai tabel aturan slide 13.", None),
               ]),
           ], p="P")
    return dict(judul="Babak 5 · Analisis spasial GeoDa", nomor="5", langkah=[b1, b2, b3, b4, b5, b6, b7, b8])
