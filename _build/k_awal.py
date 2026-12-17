"""Halaman Peta dan Babak 1 (strategi ujian, indeks slide, kesiapan laptop)."""
from k_umum import *


def halaman_peta():
    kol = [
        ("R Shiny", [("Logika UI dan server", "ID harus sama persis", "sh-logika", "P", None),
                     ("Membuat app dari RStudio", "New File, Shiny Web App", "sh-baru", "P", None),
                     ("Widget dan render", "input$ lawan output$", "sh-widget", "P", None),
                     ("Peta Leaflet Jatim", "tidak ada di slide", "sh-peta", "P", None),
                     ("Sudah jalan di laptop?", "Run App", "sh-dasbor", "P", "tanya"),
                     ("Publish ke shinyapps.io", "salin link ke PPT", "sh-publish", "P", None)]),
        ("GDS", [("Pilih grafik sesuai pesan", "5 tujuan", "gds-konsep", "P", None),
                 ("Sambungkan Google Sheets", "salin data Jatim", "gds-data", "P", None),
                 ("Susun dasbor di editor", "Setup dan Style", "gds-editor", "P", None),
                 ("Share link", "Anyone with the link", "gds-share", "P", None)]),
        ("GeoDa", [("Buka shapefile", "38 wilayah", "gd-buka", "P", None),
                   ("Peta tematik dan EDA", "Quantile, Box Map", "gd-peta", "P", None),
                   ("Bobot Queen", "jatim_q.gal", "gd-bobot", "P", None),
                   ("Moran's I", "999 permutasi", "gd-moran", "P", None),
                   ("OLS dan uji LM", "Classic + weights", "gd-ols", "P", None),
                   ("LM signifikan?", "lag, error, atau OLS", "gd-pilih", "P", "tanya")]),
        ("Tableau", [("Dimensi dan measure", "biru lawan hijau", "tb-konsep", "O", None),
                     ("Ruang kerja", "Rows, Columns, Marks", "tb-ruang", "O", None),
                     ("Dashboard dan share", ".twbx atau Public", "tb-dasbor", "O", None)]),
    ]
    blok = [
        cerita("EAS EVD berbentuk praktik di laptop selama 120 menit. Soal diambil dari classroom, jawaban dikumpulkan sebagai PowerPoint, dan di dalam PowerPoint itu wajib ada <b>link dashboard GDS</b> dan <b>link R Shiny</b>. Selama ujian yang boleh dibuka hanya PPT dosen dan software, jadi kode dan catatan buatan sendiri tidak bisa dipakai.",
               f"Karena itu web ini dipakai untuk latihan malam ini. {mark('Tujuannya Regi tahu kode atau langkah mana yang tinggal disalin dari slide, dan bagian kecil mana yang harus diingat sendiri')}. Setiap halaman materi punya kotak <b>Ada di slide</b> dan kotak <b>Wajib diingat</b>."),
        peta(kol, "Peta besar, klik kotak untuk lompat ke halamannya",
             cat="Kotak bergaris putus adalah titik keputusan. Langkah Tableau bertanda Opsional karena cukup sampai paham dasar. Nyalakan <b>Mode prioritas</b> di atas untuk menyembunyikan yang Opsional."),
        tabel(["Software", "Yang dikumpulkan", "Bahan di laptop", "Status tes 17 Desember"], [
            ["R Shiny + Leaflet", "Link shinyapps.io di PPT", "R 4.5.2, RStudio, paket shiny, shinydashboard, leaflet, sf, dplyr, rsconnect", "App uji berhasil di-publish setelah timeout dinaikkan"],
            ["GDS (Looker Studio)", "Link report di PPT", "Browser, akun Google", "Belum dites, cek login Google sebelum ujian"],
            ["GeoDa", "Screenshot + interpretasi di PPT", "GeoDa, shapefile jatim_2025", "Step 1 sampai 6 dijalankan, angka cocok dengan web ini"],
            ["Tableau", "Screenshot (link Public kalau diminta)", "Tableau 2026.3 dan Tableau Public", "Terpasang"],
        ], judul="Ringkasan ujian dan kesiapan laptop", kiri=[2, 3]),
        kartu("Cara pakai web ini", ul([
            "Menu kiri berisi langkah bernomor. Tombol <b>Tandai selesai lalu lanjut</b> menyimpan progres di browser ini.",
            "Setiap halaman materi dibuka dengan <b>strip slide dosen</b> yang dibahas, lengkap dengan nomor slidenya. Klik gambar untuk memperbesar, panah kiri dan kanan untuk pindah slide. Bentuk slide ini yang dicari di PPT saat ujian.",
            "Kotak kode punya tombol <b>Salin kode</b>. Baris bertanda angka oranye bisa diklik untuk melihat penjelasan barisnya.",
            "Gambar dengan titik bernomor adalah tangkapan layar asli dari laptop Regi. Klik titiknya untuk melihat apa yang diklik.",
            "Tiruan layar GDS dan Tableau bisa diklik per bagian. Peta Jawa Timur bisa diganti variabel dan klasifikasinya.",
            "Halaman <b>Jalur kilat</b> di akhir berisi urutan kerja 120 menit, cocok dibaca ulang besok pagi.",
        ])),
    ]
    return dict(id="peta", judul="Peta EAS Eksplorasi dan Visualisasi Data", meta="Mulai dari sini", kenapa="", blok=blok)


def babak_strategi():
    L1 = L("strategi", "Strategi 120 menit dan isi PPT jawaban", "Prioritas",
           f"Dua link (GDS dan Shiny) adalah syarat pengumpulan, jadi {mark('link diamankan lebih dulu, baru analisis yang butuh tulisan panjang')}.",
           [
               tabel(["Menit", "Kerjakan", "Kenapa urutannya begini"], [
                   ["0–10", "Baca semua soal, buat file PPT jawaban (judul, satu slide per soal), simpan dengan nama sesuai aturan", "Tahu bobot tiap software sebelum mulai"],
                   ["10–45", "R Shiny: New Shiny Web App, ganti isi sesuai soal, Run App, Publish, salin link ke PPT", "Publish butuh 3–5 menit build di server, bisa ditinggal sambil kerja yang lain"],
                   ["45–70", "GDS: upload data ke Google Sheets, susun chart dan control, Share link, tempel ke PPT", "Link kedua yang wajib"],
                   ["70–100", "GeoDa: peta, Moran, regresi, screenshot, tulis interpretasi", "Paling banyak teks, angka tinggal dibaca"],
                   ["100–110", "Tableau atau dplyr kalau ada di soal", "Bagian paling ringan"],
                   ["110–120", "Cek link dibuka di jendela samaran, simpan PPT, upload", "Batas upload 09.30 tepat"],
               ], judul="Alokasi waktu yang disarankan", kiri=[1, 2]),
               ubin([
                   ("Slide 1", "Identitas", "<p class='j'>Judul EAS EVD, nama, NRP, kelas. Satu slide saja.</p>"),
                   ("Slide link", "GDS dan Shiny", "<p class='j'>Satu slide khusus berisi dua link aktif, ditulis lengkap dengan <code>https://</code>. Taruh di awal supaya dosen langsung menemukannya. Tambahkan screenshot kecil tiap dasbor.</p>"),
                   ("Slide per soal", "screenshot + jawaban", "<p class='j'>Satu soal satu atau dua slide. Isinya screenshot output, lalu dua sampai empat poin interpretasi. Untuk GeoDa, tulis angka kunci (Moran's I, p-value, R², p-value LM) di poin.</p>"),
                   ("Slide kode", "opsional", "<p class='j'>Kalau soal meminta sintaks, tempel kode sebagai teks (bukan gambar) dengan font monospace kecil.</p>"),
                   ("Slide penutup", "kesimpulan", "<p class='j'>Tiga poin kesimpulan lintas software, misalnya kemiskinan terpusat di Madura, IPM berpengaruh negatif, dan model terpilih.</p>"),
               ], judul="Susunan PPT jawaban, klik tiap kotak", susun="rantai"),
               jebak(["Link Shiny berbentuk <code>https://rengginangregi.shinyapps.io/nama-app/</code>. Link <code>http://127.0.0.1:...</code> dari Run App hanya hidup di laptop sendiri.",
                      "Link GDS yang masih Restricted tidak bisa dibuka dosen. Ubah ke <b>Anyone with the link</b> sebelum disalin.",
                      "Jangan menunggu build shinyapps.io sambil diam. Tinggal kerjakan GDS, lalu cek lagi."]),
           ], p="P")

    idx = [
        ["R Shiny", "4–6", "Apa itu Shiny, alur user, server, output", "Soal teori"],
        ["R Shiny", "9", "app.R satu file lawan ui.R + server.R", "Memilih Single File"],
        ["R Shiny", "10–12", "Kode UI (fluidPage, sidebarLayout, sliderInput, plotOutput), server (renderPlot), shinyApp", "Kerangka app"],
        ["R Shiny", "17", "Daftar widget (selectInput, sliderInput, numericInput, radioButtons, dateInput, dst.)", "Mengganti input"],
        ["R Shiny", "18–20", "Pasangan *Output() dan render*()", "Menambah tabel atau teks"],
        ["R Shiny", "22–24", "sidebarLayout, fluidRow + column, tabsetPanel, navbarPage, shinydashboard, paket bantu (leaflet, DT, plotly)", "Tata letak dasbor"],
        ["R Shiny", "27", "Deploy: setAccountInfo, deployApp", "Cadangan kalau tombol Publish gagal"],
        ["R Shiny", "28", "Cheat sheet resmi Shiny", "Cari fungsi lain"],
        ["R Shiny", "29", "Latihan mtcars (selectInput, sliderInput, hist, summary)", "Contoh soal paling mirip"],
        ["dplyr", "3", "Pipeline filter, mutate, group_by, summarise", "Ringkasan per kelompok"],
        ["dplyr", "4–8", "filter, operator, distinct, slice, arrange", "Memilih baris"],
        ["dplyr", "9–12", "pull, select, relocate, mutate, transmute", "Memilih dan membuat kolom"],
        ["dplyr", "15–17", "rename, summarise, count, pipe %>%", "Merangkum"],
        ["dplyr", "18–23", "Join (left, right, inner, full, semi, anti)", "Menggabung tabel"],
        ["GDS", "5", "4 tujuan visual (comparison, composition, distribution, relationship)", "Soal teori"],
        ["GDS", "15–18", "Blank report, Add data Google Sheets, editor, Add a chart, Add a control", "Langkah klik"],
        ["GDS", "19–23", "Tabel pemilihan grafik per pesan", "Memilih grafik"],
        ["GDS", "24–26", "6 langkah dasbor, do dan don't, sharing", "Soal teori dan share"],
        ["Tableau", "10–16", "Workflow, sumber data, dimensi lawan measure, tipe data", "Soal teori"],
        ["Tableau", "17–20", "Jenis chart dan kegunaannya", "Memilih grafik"],
        ["Tableau", "21–35", "Ruang kerja dan 9 langkah visualisasi", "Langkah klik"],
        ["Tableau", "36–38", "Dashboard, Story, Share (.twbx, Tableau Public)", "Penyelesaian"],
        ["GeoDa", "5–6", "Variabel dataset dan contoh angka", "Cek data"],
        ["GeoDa", "8–10", "Step 1–3: buka data, peta tematik, EDA linking", "Peta dan grafik"],
        ["GeoDa", "12–13", "Step 4–5: Weights Queen, Moran's I, 999 permutasi, aturan keputusan", "Autokorelasi"],
        ["GeoDa", "15–16", "Step 6–7: OLS, uji LM, aturan pilih lag atau error", "Regresi spasial"],
    ]
    L2 = L("indeks", "Indeks slide dosen", "Prioritas",
           f"Saat ujian, waktu habis karena mencari slide. {mark('Tabel ini memetakan setiap kebutuhan ke nomor slide')}, jadi PPT dosen dipakai seperti kamus.",
           [
               tabel(["Modul", "Slide", "Isinya", "Dipakai untuk"], idx, judul="Nomor slide sesuai urutan halaman PPT dosen", kiri=[2, 3]),
               kartu("Yang tidak ada di slide dan harus diingat sendiri", ul([
                   "Kode <b>Leaflet + sf</b> untuk peta. Slide hanya menyebut <code>leafletOutput()</code>. Halaman 2.6 berisi 12 baris yang perlu dihafal.",
                   "Membaca shapefile di R, yaitu <code>st_read(\"jatim_2025.shp\")</code>, dan <code>st_drop_geometry()</code> sebelum membuat tabel.",
                   "Trik <code>options(rsconnect.http.timeout = 300)</code> kalau Publish gagal karena timeout (sudah terbukti di laptop Regi).",
                   "Di GDS, agregasi metrik bawaan adalah <b>Sum</b>. Untuk persen kemiskinan dan IPM ganti ke <b>Average</b>.",
                   "Di GeoDa, Box Map dengan hinge 1,5 menandai Sampang sebagai outlier atas kemiskinan.",
                   "Kalimat interpretasi Moran's I, LM test, dan koefisien IPM (halaman GeoDa).",
               ]), "catat"),
           ], p="P")

    L3 = L("perangkat", "Kesiapan laptop, hasil tes, dan cek pagi", "Prioritas",
           "Semua software sudah dicoba di laptop Regi malam ini. Hasilnya di bawah, termasuk satu error Publish yang sudah ditemukan jalan keluarnya.",
           [
               tabel(["Cek", "Hasil", "Catatan"], [
                   ["Paket R (shiny, shinydashboard, leaflet, sf, dplyr, rsconnect, DT, plotly, bslib)", "Semua terpasang", "shiny 1.15.0, rsconnect 1.12.0"],
                   ["Akun shinyapps.io di RStudio", "rengginangregi tersambung", "Tidak perlu setAccountInfo lagi"],
                   ["File, New File, Shiny Web App", "Jalan", "Kolom directory tidak bisa diketik, pakai Browse"],
                   ["Run App dasbor Jatim", "Jalan", "Peta, kartu angka, histogram, tabel tampil"],
                   ["Tombol Publish", "Gagal pertama kali", "Timeout 10 detik saat upload 5 MB"],
                   ["deployApp dengan timeout 300", "Berhasil", "rengginangregi.shinyapps.io/ujiJatim"],
                   ["GeoDa buka shapefile, Weights, Moran, Regression", "Jalan", "Angka cocok dengan web ini"],
               ], judul="Hasil tes 17 Desember 2026", kiri=[0, 2]),
               buka([
                   ("Malam ini, sekali saja", ul(["Buka <code>lookerstudio.google.com</code> di Brave, pastikan sudah login akun Google yang mau dipakai.",
                                                  "Buka Tableau Public sekali, login akun Tableau kalau soal meminta link Public.",
                                                  "Biarkan app uji di shinyapps.io, atau hapus dari dashboard shinyapps.io kalau kuota app gratis (5 app) hampir penuh."])),
                   ("Pagi sebelum 07.30", ul(["Laptop dicas penuh, koneksi internet stabil (Publish dan GDS butuh internet).",
                                               "Buka RStudio, PowerPoint, GeoDa, dan browser lebih dulu supaya tidak loading lama.",
                                               "Siapkan folder kerja kosong, misalnya <code>EAS EVD</code> di Desktop, tempat menyimpan app dan data dari soal."])),
                   ("Saat soal dibuka", ul(["Unduh data soal ke folder kerja. Untuk Shiny, data harus satu folder dengan app.R.",
                                            "Cek kuota app shinyapps.io kalau Publish menolak app baru."])),
               ], terbuka=True),
           ], p="P")
    return dict(judul="Babak 1 · Strategi ujian", nomor="1", langkah=[L1, L2, L3])
