"""Babak 6 Tableau dan Babak 7 penutup (jalur kilat, hafalan, pengingat)."""
from k_umum import *


def babak_tableau():
    t1 = L("tb-konsep", "Workflow, dimensi, dan measure", "Opsional · slide 10–20",
           f"Tableau bekerja dalam tiga tahap, Connect, Analyze, Share. {mark('Kunci membaca Tableau adalah membedakan dimensi (biru, kategori) dan measure (hijau, angka)')}.",
           [
               ubin([
                   ("Connect", "sumber data", "<p class='j'>Halaman Start, panel Connect di kiri. Pilih Microsoft Excel, Text file (CSV), atau <b>Spatial file</b> untuk shapefile seperti jatim_2025.shp. Spreadsheet, database relasional, cloud, dan sumber lain bisa dipakai (slide 12).</p>"),
                   ("Analyze", "worksheet", "<p class='j'>Tarik field ke Rows, Columns, Marks, dan Filters di worksheet.</p>"),
                   ("Share", "dashboard atau story", "<p class='j'>Simpan .twb/.twbx, Publish ke Tableau Server (aman), atau Tableau Public (terbuka untuk umum).</p>"),
               ], judul="Workflow (slide 10)", susun="rantai"),
               tabel(["", "Dimensions", "Measures"], [["Warna pill", "biru", "hijau"], ["Isi", "kategori, apa, kapan, siapa", "angka, bisa dihitung"], ["Fungsi", "memecah total menjadi subtotal per kategori", "diagregasi, bawaan SUM, bisa AVG, MEDIAN, COUNT, COUNTD"], ["Contoh Jatim", "KABKOTA, KODE", "MISKIN, IPM"]], judul="Dimensi lawan measure (slide 14–15)", kiri=[1, 2]),
               tabel(["Chart", "Untuk"], [["Line", "tren waktu"], ["Bar", "membandingkan kategori"], ["Heat map, highlight table", "hubungan dua faktor, detail per sel"], ["Treemap", "bagian dari keseluruhan berhierarki"], ["Gantt", "durasi"], ["Bullet", "kinerja lawan target"], ["Scatterplot", "hubungan dua angka"], ["Histogram, box-and-whisker", "distribusi"], ["Symbol map", "total per lokasi"], ["Area (filled) map", "rasio atau persen per wilayah"]], judul="Jenis chart (slide 17–20)", kiri=[1]),
               jebak(["Untuk persen kemiskinan, ganti agregasi SUM menjadi AVG (klik kanan pill, Measure, Average), sama seperti di GDS.", "Area map dipakai untuk rasio seperti persen miskin, symbol map untuk total (slide 20)."]),
           ], p="O")

    t2 = L("tb-ruang", "Ruang kerja Tableau", "Opsional · slide 21–26",
           "Klik setiap bagian tiruan ruang kerja untuk melihat fungsinya.",
           [
               mock("1fr 1fr 3fr", [
                   ("1 / 1 / 4 / 2", "Data pane", "KABKOTA<br>KODE<br>Geometry<br>── <br>IPM<br>MISKIN", "<p class='j'>Daftar semua field dari sumber data (slide 22). Bagian atas dimensi, bagian bawah measure.</p>"),
                   ("1 / 2 / 2 / 3", "Filters", "IPM (range)", "<p class='j'>Menyaring data yang ikut tampil (slide 24). Tarik measure ke sini memunculkan filter rentang.</p>"),
                   ("2 / 2 / 4 / 3", "Marks card", "Automatic ▾<br>Color · Size · Label · Detail · Tooltip", "<p class='j'>Mengatur tipe mark dan menyandikan data ke warna, ukuran, label, dan lainnya (slide 25). Tarik IPM ke Color supaya batang berwarna sesuai IPM.</p>"),
                   ("1 / 3 / 2 / 4", "Columns dan Rows", "Columns: AVG(MISKIN)<br>Rows: KABKOTA", "<p class='j'>Rak yang membentuk struktur visual (slide 23). Measure di Columns dan dimensi di Rows menghasilkan bar horizontal.</p>"),
                   ("2 / 3 / 4 / 4", "View", "bar chart 38 wilayah", "<p class='j'>Area tampilan visual (slide 26). Mulai dengan menjatuhkan field ke tulisan Drop field here.</p>"),
               ], judul="Tiruan worksheet Tableau", baris="70px 70px 110px", bar="Sheet 1 · Show Me di kanan atas"),
           ], p="O")

    langkah = [
        ("Tarik dimensi ke Rows, measure ke Columns", "<p class='j'>Contoh slide: Region dan Total Libraries. Versi Jatim: KABKOTA ke Rows, MISKIN ke Columns, lalu ganti agregasi ke AVG.</p>"),
        ("Tableau menggambar bar chart", "<p class='j'>Mark type Automatic otomatis menjadi Bar.</p>"),
        ("Tarik measure lain ke Color", "<p class='j'>Contoh slide: Expenditures. Versi Jatim: IPM ke Color.</p>"),
        ("Batang berwarna, legenda muncul", "<p class='j'>Legenda warna di kanan view.</p>"),
        ("Tarik measure ke Filters", "<p class='j'>Contoh slide: Total Users. Versi Jatim: IPM, pilih All values, rentang.</p>"),
        ("Filter rentang muncul", "<p class='j'>Klik kanan pill filter, Show Filter, slider tampil di samping view.</p>"),
        ("Geser slider", "<p class='j'>Hanya wilayah dalam rentang yang tersisa.</p>"),
        ("Pilih beberapa field, buka Show Me", "<p class='j'>Ctrl+klik beberapa field, Show Me menyarankan jenis chart yang cocok.</p>"),
        ("Side-by-side bars", "<p class='j'>Contoh slide membandingkan Total Librarians dan Total Libraries per region. Versi Jatim bisa scatter IPM lawan MISKIN.</p>"),
    ]
    t3 = L("tb-langkah", "Sembilan langkah visualisasi", "Opsional · slide 27–35",
           "Langkah di slide memakai data perpustakaan. Kolom kanan memberi padanannya kalau soal memakai data Jatim.",
           [
               buka(langkah),
               kartu("Peta di Tableau dengan shapefile", ol(["Connect, Spatial file, pilih jatim_2025.shp.", "Di Sheet 1, klik ganda <b>Geometry</b>. Peta Jatim langsung tampil.", "Tarik MISKIN ke Color (AVG), KABKOTA ke Detail atau Label.", "Ini area map, cocok untuk persen (slide 20)."])),
           ], p="O")

    t4 = L("tb-dasbor", "Dashboard, Story, dan Share", "Opsional · slide 36–38",
           f"Dashboard menggabungkan beberapa sheet dalam satu tampilan, Story menyusun sheet atau dashboard menjadi alur cerita. {mark('Untuk berbagi, .twbx membawa data di dalam file, sedangkan Tableau Public membuat link tetapi terbuka untuk umum')}.",
           [
               teks(ol(["Buat 2–3 sheet (bar, peta, scatter).", "Klik ikon <b>New Dashboard</b> di bawah, tarik sheet dari panel kiri ke kanvas.", "Pada satu sheet klik ikon corong <b>Use as Filter</b>, klik batang wilayah memfilter sheet lain (slide 36).", "<b>New Story</b> untuk menyusun story point (slide 37).", "Simpan <b>File, Save As .twbx</b> atau di Tableau Public <b>File, Save to Tableau Public</b> (perlu login) untuk mendapat link (slide 38)."])),
               tabel(["Cara share", "Format", "Keamanan"], [["Saved file", ".twb (tanpa data) atau .twbx (dengan data)", "lokal"], ["Tableau Server", "link internal", "aman"], ["Tableau Public", "link publik", "tidak aman, siapa pun bisa melihat"]], judul="Slide 38"),
           ], p="O")
    return dict(judul="Babak 6 · Tableau (dasar)", nomor="6", langkah=[t1, t2, t3, t4])


def babak_penutup():
    k1 = L("kilat", "Jalur kilat 120 menit", "Baca ulang besok pagi",
           "Urutan minimal di ruang ujian. Klik tiap kotak untuk membuka isinya. Saat dicetak semua kotak terbuka.",
           [
               buka([
                   ("PPT jawaban", ul(["Buat file PPT, slide judul dan slide link kosong dulu.", "Satu slide per soal."])),
                   ("R Shiny (target 35 menit)", ul(["File, New File, Shiny Web App, nama tanpa spasi, Browse ke folder kerja, Create.", "Salin data soal ke folder app.", "Ganti judul, widget (slide 17), output (slide 18–19). Untuk peta pakai 12 baris Leaflet.", "Run App sampai jalan. Stop app.", "Di console ketik <code>options(rsconnect.http.timeout = 300)</code>, lalu Publish atau <code>rsconnect::deployApp(\"folder\")</code>.", "Salin link shinyapps.io ke PPT."])),
                   ("GDS (target 25 menit)", ul(["Data ke Google Sheets (cek locale).", "lookerstudio.google.com, Create Report, Google Sheets, Add.", "Scorecard AVG, bar chart diurutkan, scatter dengan trendline, table, drop-down control.", "Share, Anyone with the link, Viewer, Copy link ke PPT."])),
                   ("GeoDa (target 30 menit)", ul(["File, jatim_2025.shp.", "Quantile Map dan Box Map MISKIN, screenshot.", "Tools, Weights Manager, Create, KODE, Queen, simpan jatim_q.", "Space, Univariate Moran's I, MISKIN, Randomization 999.", "Regression, MISKIN ~ IPM, Weights File, Classic, Run.", "Cek LM, pilih model, bandingkan AIC."])),
                   ("Tableau dan dplyr (sisa waktu)", ul(["Di Tableau, Connect, Rows/Columns, Marks Color, Filters, Dashboard, screenshot.", "Di dplyr, filter, mutate, group_by, summarise dari slide 3 dan 17."])),
                   ("Cek akhir", ul(["Buka dua link di jendela samaran.", "Simpan PPT, upload sebelum 09.30."])),
               ]),
               tabel(["Angka kunci", "Nilai"], [["Rata-rata MISKIN", "9,48%"], ["Tertinggi", "Sampang 20,61%"], ["Moran's I MISKIN", "0,3978, pseudo p 0,003"], ["Koefisien IPM (OLS)", "−0,7227"], ["R²", "0,6693"], ["LM-Lag / LM-Error p", "0,166 / 0,078"], ["Model terpilih", "OLS"]], judul="Angka untuk cek cepat (data Jatim 2025)"),
           ], p="P")

    hafal = L("hafalan", "Wajib diingat karena tidak ada di slide", "Prioritas",
              "Ringkasan semua hal yang tidak bisa dicontek dari PPT dosen. Baca sampai bisa menulis ulang tanpa melihat.",
              [
                  kode('''library(leaflet)
library(sf)
jatim <- st_read("jatim_2025.shp")
# di UI
leafletOutput("peta", height = 500)
# di server
output$peta <- renderLeaflet({
  nilai <- jatim[[input$var]]
  pal <- colorNumeric("YlOrRd", domain = nilai)
  leaflet(jatim) %>%
    addTiles() %>%
    addPolygons(fillColor = pal(nilai), fillOpacity = 0.8,
                color = "white", weight = 1,
                label = paste0(jatim$KABKOTA, ": ", nilai)) %>%
    addLegend(pal = pal, values = nilai, title = input$var)
})''', judul="Leaflet + sf"),
                  kode('''options(rsconnect.http.timeout = 300)
rsconnect::deployApp("nama_folder_app", appName = "nama_app")''', judul="Kalau Publish timeout"),
                  kode('''data[[input$var]]                        # kolom dari pilihan menu
st_drop_geometry(jatim)                  # tabel tanpa kolom peta
filter(IPM >= input$ipm[1] & IPM <= input$ipm[2])   # slider rentang''', judul="Potongan kecil yang sering dipakai"),
                  tabel(["Software", "Ingat"], [["GDS", "Agregasi SUM diganti AVG untuk persen dan indeks. Share, Anyone with the link."], ["GDS", "Locale Google Sheets United States supaya desimal titik terbaca angka."], ["GeoDa", "ID Variable KODE. Hapus nama bawaan saat menyimpan .gal."], ["GeoDa", "p-value Moran muncul setelah Randomization 999."], ["GeoDa", "Box Map: Sampang outlier atas MISKIN."], ["Tableau", "Biru dimensi, hijau measure."]], judul="Klik-klik yang mudah terlupa", kiri=[1]),
              ], p="P")

    lupa = L("lupa", "Pengingat kalau lupa atau error", "Prioritas",
             "Tabel cepat dari gejala ke jalan keluar, gabungan semua software.",
             [
                 tabel(["Gejala", "Jalan keluar"], [
                     ["Lupa struktur Shiny", "File, New File, Shiny Web App, template langsung jadi. Atau slide 10–12."],
                     ["Lupa nama widget", "Slide 17, atau cheat sheet slide 28."],
                     ["Lupa pasangan output", "Slide 18–19."],
                     ["Error object not found di Shiny", "Cek ejaan ID dan nama kolom, huruf besar kecil berpengaruh."],
                     ["Error cannot open file", "Data belum disalin ke folder app.R."],
                     ["Console tidak merespons", "App masih berjalan, klik STOP."],
                     ["Publish timeout", "<code>options(rsconnect.http.timeout = 300)</code>, deploy ulang."],
                     ["Peta Leaflet lambat", "Wajar, shapefile 7,7 MB. Tunggu, atau tambah <code>jatim &lt;- st_simplify(jatim, dTolerance = 200)</code> setelah st_read."],
                     ["GDS angka aneh besar", "Agregasi masih SUM."],
                     ["GDS link tidak bisa dibuka orang lain", "Share masih Restricted."],
                     ["GeoDa tombol Create bobot mati", "ID Variable belum dipilih."],
                     ["GeoDa regresi tanpa uji LM", "Weights File belum dicentang."],
                     ["Tableau angka terlalu besar", "Agregasi SUM, ganti AVG."],
                 ], judul="Gejala dan jalan keluar", kiri=[0, 1]),
             ], p="P")
    return dict(judul="Babak 7 · Penutup", nomor="7", langkah=[k1, hafal, lupa])
