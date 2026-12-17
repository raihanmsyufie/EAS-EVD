"""Babak 3 dplyr."""
from k_umum import *


def babak():
    d1 = L("dp-verb", "Kata kerja dplyr untuk baris, kolom, dan ringkasan", "Prioritas · slide 3–17",
           f"dplyr menyediakan satu fungsi untuk satu pekerjaan. {mark('Hafalkan kelompoknya, sintaks lengkapnya tinggal disalin dari slide')}.",
           [
               ubin([
                   ("Baris", "slide 4–8", tabel_html(["Fungsi", "Kerja"], [["<code>filter()</code>", "baris yang memenuhi syarat"], ["<code>distinct()</code>", "buang duplikat"], ["<code>slice(3:9)</code>", "baris berdasarkan posisi"], ["<code>slice_min / slice_max</code>", "baris nilai terkecil atau terbesar"], ["<code>slice_sample()</code>", "baris acak"], ["<code>arrange(desc(x))</code>", "urutkan"], ["<code>add_row()</code>", "tambah baris"]], kiri=[1])),
                   ("Kolom", "slide 9–11", tabel_html(["Fungsi", "Kerja"], [["<code>select()</code>", "pilih kolom, hasil tabel"], ["<code>pull()</code>", "ambil satu kolom sebagai vektor"], ["<code>starts_with / ends_with / contains</code>", "pilih banyak kolom sekaligus"], ["<code>relocate()</code>", "pindah urutan kolom"], ["<code>rename(BARU = lama)</code>", "ganti nama"]], kiri=[1])),
                   ("Kolom baru", "slide 12–14", tabel_html(["Fungsi", "Kerja"], [["<code>mutate()</code>", "tambah kolom, kolom lama tetap"], ["<code>transmute()</code>", "tambah kolom, sisanya dibuang"], ["<code>if_else(), case_when()</code>", "kategori dari syarat"], ["<code>lag(), lead(), cumsum()</code>", "geser dan kumulatif"], ["<code>min_rank(), dense_rank()</code>", "peringkat"]], kiri=[1])),
                   ("Ringkasan", "slide 15–17", tabel_html(["Fungsi", "Kerja"], [["<code>summarise()</code>", "satu baris ringkasan"], ["<code>group_by()</code>", "ringkasan per kelompok"], ["<code>count(x)</code>", "frekuensi tiap nilai"], ["<code>n(), mean(), sd(), median()</code>", "fungsi di dalam summarise"], ["<code>%&gt;%</code>", "sambung langkah"]], kiri=[1])),
               ], judul="Empat kelompok fungsi, klik tiap kotak"),
               tabel(["Operator", "Arti", "Operator", "Arti"], [["<code>==</code>", "sama dengan", "<code>!is.na(x)</code>", "tidak missing"], ["<code>!=</code>", "tidak sama", "<code>%in%</code>", "anggota vektor"], ["<code>&gt;  &gt;=</code>", "lebih besar (sama)", "<code>&amp;</code>", "dan"], ["<code>&lt;  &lt;=</code>", "lebih kecil (sama)", "<code>|</code>", "atau"], ["<code>between(x, a, b)</code>", "a ≤ x ≤ b", "<code>!</code>", "bukan"]], judul="Operator di dalam filter (slide 5)"),
               kode('''library(dplyr)
library(sf)

jatim <- st_read("jatim_2025.shp")
data <- st_drop_geometry(jatim)        # buang kolom peta

# 1. wilayah dengan kemiskinan di atas 15%, urut dari terbesar
data %>%
  filter(MISKIN > 15) %>%
  arrange(desc(MISKIN))

# 2. tambah kolom jenis, lalu rata-rata per jenis
data %>%
  mutate(jenis = if_else(grepl("Kota", KABKOTA), "Kota", "Kabupaten")) %>%
  group_by(jenis) %>%
  summarise(n = n(), rata_miskin = mean(MISKIN), rata_ipm = mean(IPM))''', judul="Latihan dplyr dengan data ujian",
                    cat=[("st_drop_geometry", "Tanpa ini, setiap hasil membawa kolom geometry yang panjang."),
                         ("filter(MISKIN > 15)", "Hasilnya 4 baris, yaitu Sampang 20,61, Bangkalan 18,25, Sumenep 17,02, Probolinggo 16,31."),
                         ("mutate(jenis", "<code>grepl(\"Kota\", KABKOTA)</code> bernilai TRUE untuk nama yang mengandung kata Kota."),
                         ("summarise(n", "Hasilnya 29 kabupaten (rata-rata kemiskinan 10,92%, IPM 74,09) dan 9 kota (4,86% dan 82,42).")]),
               tabel(["jenis", "n", "rata_miskin", "rata_ipm"], [["Kabupaten", "29", "10,92", "74,09"], ["Kota", "9", "4,86", "82,42"]], judul="Output perintah 2 (dibulatkan 2 desimal)"),
               catat("<p class='j'>Kemiskinan kabupaten rata-rata sekitar dua kali kota (10,92% lawan 4,86%), sejalan dengan IPM kabupaten yang lebih rendah (74,09 lawan 82,42).</p>"),
               pg([
                   ("Perintah untuk mengambil kolom KABKOTA dan IPM saja adalah ...", ["<code>filter(data, KABKOTA, IPM)</code>", "<code>select(data, KABKOTA, IPM)</code>", "<code>pull(data, KABKOTA, IPM)</code>", "<code>arrange(data, KABKOTA, IPM)</code>"], 1, "select memilih kolom dan hasilnya tetap tabel. filter memilih baris.", None),
                   ("Hasil <code>mtcars %&gt;% group_by(cyl) %&gt;% summarise(avg = mean(mpg))</code> berbentuk ...", ["satu baris", "tiga baris, satu per nilai cyl", "32 baris", "satu angka"], 1, "group_by memecah data per nilai cyl (4, 6, 8), lalu summarise membuat satu baris per kelompok.", None),
                   ("Bedanya mutate dan transmute ...", ["mutate menghapus kolom lama", "transmute hanya menyimpan kolom baru", "keduanya sama", "transmute untuk baris"], 1, "Slide 12, mutate mempertahankan semua kolom lama, transmute hanya kolom yang dibuat.", None),
               ]),
           ], p="P")

    d2 = L("dp-join", "Menggabung tabel (join)", "Opsional · slide 18–23",
           "Join dipakai kalau data soal terpisah di dua tabel dengan kolom kunci yang sama, misalnya data kemiskinan dan data lain per kabupaten.",
           [
               ubin([
                   ("left_join", "semua baris x", "<p class='j'>Semua baris tabel kiri dipertahankan, pasangan dari kanan ditempel, yang tidak berpasangan menjadi NA. Paling sering dipakai.</p>"),
                   ("right_join", "semua baris y", "<p class='j'>Kebalikan left_join.</p>"),
                   ("inner_join", "yang cocok saja", "<p class='j'>Hanya baris yang ada di kedua tabel.</p>"),
                   ("full_join", "semua baris", "<p class='j'>Gabungan semua baris kedua tabel.</p>"),
                   ("semi_join", "x yang punya pasangan", "<p class='j'>Menyaring x tanpa menambah kolom y.</p>"),
                   ("anti_join", "x tanpa pasangan", "<p class='j'>Berguna mencari wilayah yang namanya tidak cocok.</p>"),
               ], judul="Enam join, klik tiap kotak"),
               kode('''band_members %>% left_join(band_instruments, by = "name")
band_members %>% full_join(band_instruments2, by = c("name" = "artist"))''', judul="Pola sintaks (slide 19 dan contoh kelas)",
                    cat=[("left_join", "<code>by</code> menyebut kolom kunci."), ("full_join", "Kalau nama kolom kunci berbeda, pakai <code>c(\"kiri\" = \"kanan\")</code>.")]),
           ], p="O")
    return dict(judul="Babak 3 · Manipulasi data dplyr", nomor="3", langkah=[d1, d2])
