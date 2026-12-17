"""Babak 4 Google Data Studio (Looker Studio)."""
from k_umum import *


def tsv():
    rows = ["KODE\tKABKOTA\tJENIS\tMISKIN\tIPM"]
    for r in H["data"]:
        j = "Kota" if r["KABKOTA"].startswith("Kota") else "Kabupaten"
        rows.append(f"{r['KODE']}\t{r['KABKOTA']}\t{j}\t{r['MISKIN']}\t{r['IPM']}")
    return "\n".join(rows)


def babak():
    g1 = L("gds-konsep", "Memilih grafik sesuai pesan", "Prioritas · slide 4–7, 19–25",
           f"Soal dasbor hampir selalu menilai kecocokan grafik dengan pesannya. {mark('Tentukan dulu pesannya (membandingkan, sebaran, komposisi, hubungan, tren), baru pilih grafik')}.",
           [
               ubin([
                   ("Comparison", "membandingkan", "<p class='j'>Column, bar, line, scatter. Contoh data Jatim, bar chart kemiskinan per kabupaten/kota, diurutkan dari terbesar.</p>"),
                   ("Distribution", "sebaran nilai", "<p class='j'>Histogram, boxplot, KDE. Contohnya sebaran IPM 38 wilayah, menceng kanan sedikit (skewness 0,44).</p>"),
                   ("Breakup of a whole", "komposisi", "<p class='j'>Pie, donut, stacked column/bar. Contohnya porsi kota (9) dan kabupaten (29). Pie dengan banyak irisan dihindari (slide 25).</p>"),
                   ("Relationship", "hubungan", "<p class='j'>Scatter plot, line. Contohnya IPM di sumbu x, kemiskinan di sumbu y, korelasinya −0,82.</p>"),
                   ("Trends", "perubahan waktu", "<p class='j'>Line, area, column. Butuh kolom waktu. Data Jatim hanya satu tahun, jadi tren tidak dipakai.</p>"),
               ], judul="Lima jenis pesan (slide 19–23)", susun="grid"),
               tabel(["Desain", "Ciri"], [["Formal", "resmi, sedikit improvisasi, informasi utama"], ["Popular", "tidak resmi, digabung gambar atau animasi (infografis)"], ["Interactive", "resmi dan pengguna bisa mengatur data yang tampil"]], judul="Tiga desain visual (slide 6)", kiri=[1]),
               buka([
                   ("6 langkah membangun dasbor (slide 24)", ol(["Define the purpose, siapa pembacanya, pertanyaan apa yang dijawab.", "Select the KPIs, beberapa metrik kunci saja.", "Prepare the data, sambungkan, bersihkan, validasi.", "Choose the charts, cocokkan grafik dengan pesan.", "Design the layout, KPI utama di kiri atas, grafik terkait dikelompokkan, filter dan kontrol tanggal.", "Test and share, coba ke pengguna, perbaiki, bagikan."])),
                   ("Do dan don't (slide 25)", tabel_html(["Do", "Don't"], [["Pesan utama dan KPI di kiri atas, terbaca dalam 5 detik", "Semua metrik dijejalkan ke satu halaman"], ["Sederhana, sekitar 5–9 visual per halaman", "Grafik 3D dan pie dengan banyak irisan"], ["Beri konteks (target, periode lalu, % perubahan)", "Angka polos tanpa target atau satuan"], ["Warna sedikit dan bermakna", "Warna pelangi tanpa arti"], ["Judul grafik, satuan, sumber, rentang tanggal", "Sumbu batang terpotong, skala campur"]])),
                   ("Perbandingan tools (slide 7)", tabel_html(["Tool", "Harga", "Bisa dilihat di web"], [["Excel", "bagian dari MS Office", "tidak"], ["Data Studio", "gratis", "ya, protected atau public"], ["Power BI", "langganan", "ya"], ["Tableau", "langganan", "ya"]])),
               ]),
               pg([
                   ("Soal meminta visual untuk menunjukkan apakah wilayah ber-IPM tinggi cenderung kemiskinannya rendah. Grafik paling tepat ...", ["Pie chart", "Scatter chart IPM lawan MISKIN", "Line chart", "Scorecard"], 1, "Pesannya hubungan dua variabel numerik, jadi scatter.", None),
                   ("Membandingkan kemiskinan 38 kabupaten/kota paling jelas dengan ...", ["Bar chart horizontal diurutkan", "Pie chart 38 irisan", "Area chart", "Donut chart"], 0, "Comparison antarkategori memakai bar. Horizontal supaya 38 nama terbaca, diurutkan supaya peringkat terlihat.", None),
                   ("Menurut do and don't, jumlah visual ideal per halaman ...", ["2–3", "5–9", "10–15", "sebanyak mungkin"], 1, "Slide 25 menyebut sekitar 5–9 visual per halaman dengan ruang kosong.", None),
               ]),
           ], p="P")

    g2 = L("gds-data", "Menyambungkan data ke GDS (Looker Studio)", "Prioritas · slide 13–16",
           f"Google Data Studio sekarang bernama Looker Studio, alamatnya <code>lookerstudio.google.com</code> (alamat lama datastudio.google.com otomatis dialihkan). {mark('Cara paling cepat adalah memindahkan data ke Google Sheets lalu memakai konektor Google Sheets')}, sama seperti dataset Superstore di slide.",
           [
               alur([("1", "Google Sheets baru", "sheets.new, beri nama file"), ("2", "Tempel data", "Ctrl+V di sel A1"), ("3", "Looker Studio", "Create, Report"), ("4", "Konektor Google Sheets", "pilih file dan worksheet, Add"), ("5", "Add to report", "editor terbuka")]),
               kode(tsv(), judul="Data Jatim dengan kolom JENIS, salin lalu tempel ke sel A1 Google Sheets", bhs="teks"),
               jebak(["Kalau locale Google Sheets Indonesia, angka bertitik seperti 12.97 bisa terbaca sebagai teks atau tanggal. Cek dulu, buka <b>File, Settings, Locale: United States</b> sebelum menempel, atau ganti titik dengan koma.",
                      "Baris pertama wajib nama kolom. Jangan ada baris kosong di atas header.",
                      "Kalau soal memberi file Excel atau CSV, cara lain adalah <b>Add data, File Upload</b>. Google Sheets tetap lebih aman karena bisa diperbaiki langsung."]),
               mock("repeat(3, 1fr)", [
                   ("1 / 1 / 2 / 2", "Google Sheets", "Konektor yang dipakai", "<p class='j'>Pilih ini, lalu pilih spreadsheet dan worksheet (Sheet1). Centang <b>Use first row as headers</b> tetap aktif, lalu klik <b>Add</b>.</p>"),
                   ("1 / 2 / 2 / 3", "File Upload", "CSV dari laptop", "<p class='j'>Untuk file CSV dari soal. Tunggu sampai status Uploaded, lalu Add.</p>"),
                   ("1 / 3 / 2 / 4", "BigQuery, MySQL, dll.", "slide 12", "<p class='j'>Sumber lain yang disebut di slide. Tidak dipakai di ujian.</p>"),
               ], judul="Jendela Add data to report (tiruan)", bar="Add data to report · Connect to data"),
           ], p="P")

    g3 = L("gds-editor", "Menyusun dasbor di editor", "Prioritas · slide 17–18",
           f"Editor GDS terdiri atas toolbar, kanvas, dan panel kanan. {mark('Setiap chart diatur di panel kanan tab Setup (data) dan Style (tampilan)')}. Klik bagian tiruan di bawah.",
           [
               mock("1fr 2.4fr 1.3fr", [
                   ("1 / 1 / 2 / 4", "Toolbar", "Add page · Add data · <b>Add a chart</b> · <b>Add a control</b> · Text · Image · Theme and layout", "<p class='j'><b>Add a chart</b> memunculkan galeri (Table, Scorecard, Time series, Bar, Pie, Geo, Line, Area, Scatter, Pivot, Bullet, Treemap, Gauge). <b>Add a control</b> memunculkan Drop-down list, Fixed-size list, Input box, Advanced filter, Slider, Checkbox, Date range control.</p>"),
                   ("2 / 1 / 4 / 3", "Kanvas", "Scorecard · Bar chart · Scatter · Tabel · Drop-down", "<p class='j'>Tarik chart ke posisi. Susunan yang disarankan adalah baris atas 3 scorecard (rata-rata MISKIN, rata-rata IPM, jumlah wilayah) dan control filter, baris tengah bar chart dan scatter, baris bawah tabel.</p>"),
                   ("2 / 3 / 3 / 4", "Setup", "Data source · Dimension · Metric · Sort · Filter", "<p class='j'><b>Dimension</b> adalah kolom kategori (KABKOTA, JENIS). <b>Metric</b> adalah angka (MISKIN, IPM). Klik ikon kecil di kiri nama metrik untuk mengganti agregasi <b>SUM</b> menjadi <b>AVG</b>.</p>"),
                   ("3 / 3 / 4 / 4", "Style", "warna · label data · sumbu · trendline", "<p class='j'>Atur warna batang, tampilkan data labels, dan pada scatter chart nyalakan <b>Trendline: Linear</b> untuk menunjukkan arah hubungan.</p>"),
               ], judul="Tiruan editor Looker Studio", baris="auto 150px 150px", bar="Untitled Report · Edit mode"),
               tabel(["Chart", "Setup (Dimension · Metric)", "Pengaturan penting"], [
                   ["Scorecard", "– · MISKIN", "Agregasi AVG, judul Rata-rata kemiskinan (%)"],
                   ["Scorecard", "– · Record Count", "Jumlah wilayah (38)"],
                   ["Bar chart", "KABKOTA · MISKIN", "Sort MISKIN descending, bars 38, data labels"],
                   ["Scatter chart", "KABKOTA · X = IPM, Y = MISKIN", "Style, Trendline Linear"],
                   ["Pie / donut", "JENIS · Record Count", "Komposisi kota lawan kabupaten"],
                   ["Table", "KABKOTA, JENIS · MISKIN, IPM", "Sort MISKIN descending, heatmap opsional"],
                   ["Drop-down list (control)", "Control field JENIS", "Memfilter semua chart di halaman"],
                   ["Slider (control)", "Control field IPM", "Menyaring rentang IPM"],
               ], judul="Resep dasbor Jatim di GDS", kiri=[1, 2]),
               jebak(["Persentase dan indeks tidak boleh dijumlah. Scorecard SUM MISKIN menghasilkan 360,27, angka tanpa arti. Gunakan AVG (9,48).",
                      "Bar chart bawaan hanya menampilkan 10 batang. Naikkan jumlah bars di Setup atau Style.",
                      "Geo chart butuh nama wilayah yang dikenali Google. Nama kabupaten Indonesia sering tidak cocok, jadi untuk peta lebih aman memakai Leaflet di Shiny."]),
           ], p="P")

    g4 = L("gds-share", "Membagikan link GDS", "Prioritas · slide 26",
           f"Link yang ditempel ke PPT harus bisa dibuka dosen tanpa meminta akses. {mark('Ubah General access menjadi Anyone with the link, Viewer')} sebelum menyalin link.",
           [
               mock("repeat(5, 1fr)", [
                   ("1 / 1 / 2 / 2", "Invite people", "email", "<p class='j'>Mengundang orang tertentu lewat email.</p>"),
                   ("1 / 2 / 2 / 3", "Schedule delivery", "kirim berkala", "<p class='j'>Mengirim PDF report terjadwal. Tidak dipakai di ujian.</p>"),
                   ("1 / 3 / 2 / 4", "Get report link", "yang dipakai", "<p class='j'>Klik <b>Share</b> di kanan atas, bagian <b>General access</b> ubah dari Restricted menjadi <b>Anyone with the link</b> dengan peran <b>Viewer</b>, lalu <b>Copy link</b>. Uji link di jendela samaran (Ctrl+Shift+N).</p>"),
                   ("1 / 4 / 2 / 5", "Embed report", "iframe", "<p class='j'>Kode embed untuk website.</p>"),
                   ("1 / 5 / 2 / 6", "Download report", "PDF", "<p class='j'>Unduh PDF. Berguna untuk screenshot di PPT.</p>"),
               ], judul="Lima cara berbagi (slide 26), klik kotaknya", bar="Share ▾", awal=2),
               catat("<p class='j'>Di PPT tulis judul dasbor, link lengkap <code>https://lookerstudio.google.com/reporting/...</code>, satu screenshot halaman dasbor, dan dua sampai tiga kalimat insight. Contoh insight, kemiskinan tertinggi di Sampang (20,61%) dan Bangkalan (18,25%), rata-rata kemiskinan kota 4,86% jauh di bawah kabupaten 10,92%, dan scatter menunjukkan IPM tinggi berpasangan dengan kemiskinan rendah.</p>"),
           ], p="P")
    return dict(judul="Babak 4 · Google Data Studio", nomor="4", langkah=[g1, g2, g3, g4])
