"""Babak 2 R Shiny + Leaflet."""
from k_umum import *

TEMPLATE = r'''#
# This is a Shiny web application. You can run the application by clicking
# the 'Run App' button above.
#
# Find out more about building applications with Shiny here:
#
#    https://shiny.posit.co/
#

library(shiny)

# Define UI for application that draws a histogram
ui <- fluidPage(

    # Application title
    titlePanel("Old Faithful Geyser Data"),

    # Sidebar with a slider input for number of bins
    sidebarLayout(
        sidebarPanel(
            sliderInput("bins",
                        "Number of bins:",
                        min = 1,
                        max = 50,
                        value = 30)
        ),

        # Show a plot of the generated distribution
        mainPanel(
           plotOutput("distPlot")
        )
    )
)

# Define server logic required to draw a histogram
server <- function(input, output) {

    output$distPlot <- renderPlot({
        # generate bins based on input$bins from ui.R
        x    <- faithful[, 2]
        bins <- seq(min(x), max(x), length.out = input$bins + 1)

        # draw the histogram with the specified number of bins
        hist(x, breaks = bins, col = 'darkgray', border = 'white',
             xlab = 'Waiting time to next eruption (in mins)',
             main = 'Histogram of waiting times')
    })
}

# Run the application
shinyApp(ui = ui, server = server)
'''

MTCARS = r'''library(shiny)

ui <- fluidPage(
  titlePanel("Eksplorasi Data mtcars"),
  sidebarLayout(
    sidebarPanel(
      selectInput("var", "Pilih variabel", choices = names(mtcars)),
      sliderInput("bins", "Jumlah bins", min = 5, max = 30, value = 10)
    ),
    mainPanel(
      plotOutput("hist"),
      verbatimTextOutput("ringkas")
    )
  )
)

server <- function(input, output) {
  output$hist <- renderPlot({
    hist(mtcars[[input$var]], breaks = input$bins,
         col = "#2e5b44", border = "white",
         main = paste("Histogram", input$var), xlab = input$var)
  })
  output$ringkas <- renderPrint({
    summary(mtcars[[input$var]])
  })
}

shinyApp(ui = ui, server = server)
'''

PETA = r'''library(shiny)
library(leaflet)
library(sf)

jatim <- st_read("jatim_2025.shp")

ui <- fluidPage(
  titlePanel("Peta Jawa Timur 2025"),
  sidebarLayout(
    sidebarPanel(
      selectInput("var", "Pilih variabel", choices = c("MISKIN", "IPM"))
    ),
    mainPanel(
      leafletOutput("peta", height = 500)
    )
  )
)

server <- function(input, output) {
  output$peta <- renderLeaflet({
    nilai <- jatim[[input$var]]
    pal <- colorNumeric("YlOrRd", domain = nilai)
    leaflet(jatim) %>%
      addTiles() %>%
      addPolygons(fillColor = pal(nilai), fillOpacity = 0.8,
                  color = "white", weight = 1,
                  label = paste0(jatim$KABKOTA, ": ", nilai)) %>%
      addLegend(pal = pal, values = nilai, title = input$var)
  })
}

shinyApp(ui = ui, server = server)
'''

DASBOR = open("/home/claude/evd/_build/app_jatim.R").read()

LAYOUT = {
    "sidebar": r'''ui <- fluidPage(
  titlePanel("Judul"),
  sidebarLayout(
    sidebarPanel(  ),   # input di kiri
    mainPanel(  )       # output di kanan
  )
)''',
    "grid": r'''ui <- fluidPage(
  fluidRow(
    column(4, plotOutput("a")),   # lebar 4 dari 12
    column(8, plotOutput("b"))    # lebar 8 dari 12
  )
)''',
    "tab": r'''mainPanel(
  tabsetPanel(
    tabPanel("Peta", leafletOutput("peta")),
    tabPanel("Grafik", plotOutput("hist")),
    tabPanel("Tabel", tableOutput("tabel"))
  )
)''',
    "navbar": r'''ui <- navbarPage("Dasbor Jatim",
  tabPanel("Peta", leafletOutput("peta")),
  tabPanel("Data", tableOutput("tabel"))
)''',
    "dash": r'''library(shinydashboard)
ui <- dashboardPage(
  dashboardHeader(title = "Sales"),
  dashboardSidebar(
    sidebarMenu(
      menuItem("Overview", tabName = "overview"),
      menuItem("Data", tabName = "data")
    )
  ),
  dashboardBody(
    fluidRow(
      valueBoxOutput("revenue"),
      box(plotOutput("trend"), width = 8)
    )
  )
)''',
}


def babak():
    sl1 = L("sh-logika", "UI, server, dan ID di Shiny", "Prioritas · slide 6, 8, 10–12",
            f"Semua app Shiny punya tiga bagian. UI mengatur tampilan, server menghitung, dan <code>shinyApp()</code> menyatukan keduanya. {mark('Yang menyambungkan UI dan server hanyalah nama ID, dan nama itu harus sama persis termasuk huruf besar kecil')}.",
            [
                ubin([
                    ("USER", "browser", "<p class='j'>Pengguna menggeser slider atau memilih menu. Nilai widget dikirim ke server dengan nama <code>inputId</code>.</p>"),
                    ("SERVER", "sesi R", "<p class='j'>R menjalankan ulang hanya kode <code>render*()</code> yang memakai input tersebut. Inilah yang disebut reaktif.</p>"),
                    ("OUTPUT", "browser", "<p class='j'>Hasil (plot, tabel, teks, peta) dikirim balik ke tempat <code>*Output()</code> di UI dengan <code>outputId</code> yang sama.</p>"),
                ], judul="Siklus satu kali interaksi, klik tiap kotak", susun="rantai"),
                pasang([
                    ('sliderInput("bins", ...)', "input$bins", "Widget di UI bernama <code>bins</code>, dibaca di server sebagai <code>input$bins</code>. Kalau di UI ditulis <code>\"Bins\"</code>, server mendapat NULL dan histogram error."),
                    ('selectInput("var", ...)', "input$var", "Menu pilihan bernama <code>var</code>. Nilainya teks, misalnya <code>\"MISKIN\"</code>, jadi dipakai sebagai <code>data[[input$var]]</code>, bukan <code>data$input$var</code>."),
                    ('plotOutput("distPlot")', 'output$distPlot <- renderPlot({ })', "Tempat plot di UI bernama <code>distPlot</code>. Server mengisinya lewat <code>output$distPlot</code>, dan fungsi pengisinya harus <code>renderPlot</code>."),
                    ('tableOutput("tabel")', 'output$tabel <- renderTable({ })', "Pasangan untuk tabel. <code>*Output</code> dan <code>render*</code> harus satu jenis."),
                    ('leafletOutput("peta")', 'output$peta <- renderLeaflet({ })', "Pasangan untuk peta Leaflet, dari paket leaflet."),
                ], judul="Klik kotak, pasangannya ikut menyala", kiri="UI (tampilan)", kanan="server (hitungan)"),
                kode('''library(shiny)

ui <- fluidPage(        # tampilan
  ...
)

server <- function(input, output) {   # hitungan
  ...
}

shinyApp(ui = ui, server = server)    # satukan, lalu jalankan''', judul="Kerangka yang selalu sama (slide 9–12)",
                     cat=[("library(shiny)", "Selalu muat paket di baris paling atas. Paket lain (leaflet, sf, dplyr, shinydashboard) ditambah di sini juga."),
                          ("ui <-", "UI berisi fungsi tata letak, widget input, dan tempat output."),
                          ("server <-", "Server selalu fungsi dengan dua argumen, input dan output."),
                          ("shinyApp", "Baris terakhir app.R. Tanpa baris ini tombol Run App tidak muncul.")]),
                kartu("Ada di slide · Wajib diingat", ul([
                    "<b>Ada di slide 9</b>: dua cara menyimpan app, satu file <code>app.R</code> atau dua file <code>ui.R</code> + <code>server.R</code>. Pilih satu file supaya ringkas.",
                    "<b>Ada di slide 12</b>: kalimat IDs must match exactly.",
                    "<b>Wajib diingat</b>: input dibaca di dalam <code>render*({ })</code>. Membaca <code>input$var</code> di luar render atau reactive memunculkan error <i>Can't access reactive value outside of reactive consumer</i>.",
                ]), "catat"),
            ], p="P")

    sl2 = L("sh-baru", "Membuat app lewat RStudio (tanpa mengetik dari nol)", "Prioritas · dites di laptop Regi",
            f"RStudio bisa membuatkan app contoh yang langsung jalan. {mark('Mulai dari template ini lalu ganti isinya, jauh lebih cepat dan minim salah ketik')} dibanding mengetik ulang dari slide.",
            [
                gambar("shiny-menu", "Menu File → New File di RStudio", titik=[(10, 3, "<b>File</b> di menu paling atas, lalu <b>New File</b> dan arahkan ke kanan."), (90, 28, "<b>Shiny Web App...</b> di daftar sebelah kanan, tepat di bawah R Notebook.")], lebar=420),
                gambar("shiny-baru", "Dialog New Shiny Web Application", titik=[(70, 20, "<b>Application name</b>: nama folder app, tanpa spasi, minimal 4 huruf, misalnya <code>easJatim</code>. Nama ini juga menjadi bagian link."),
                                                                                (51, 36, "<b>Single File (app.R)</b> tetap dipilih."),
                                                                                (56, 67, "<b>Create within directory</b> tidak bisa diketik. Klik <b>Browse...</b> lalu pilih folder kerja yang berisi data soal."),
                                                                                (74, 80, "<b>Create</b>. RStudio membuat folder baru berisi app.R contoh Old Faithful.")], lebar=560),
                kode(TEMPLATE, judul="Isi app.R bawaan RStudio (Old Faithful)", sorot=["titlePanel", "sliderInput(", "plotOutput", "renderPlot", "faithful", "input$bins", "shinyApp("],
                     cat=[("library(shiny)", "Muat paket. Tambahkan <code>library(leaflet)</code>, <code>library(sf)</code>, atau <code>library(dplyr)</code> di bawahnya kalau perlu."),
                          ("titlePanel", "Judul halaman. Ganti sesuai soal."),
                          ("sliderInput(", "Widget slider dengan ID <code>bins</code>. Bisa diganti <code>selectInput</code> dan lainnya (slide 17)."),
                          ("plotOutput", "Tempat plot dengan ID <code>distPlot</code>. Ganti ke <code>leafletOutput</code> atau <code>tableOutput</code> sesuai kebutuhan."),
                          ("renderPlot", "Isi plot. ID setelah <code>output$</code> harus sama dengan ID di <code>plotOutput</code>."),
                          ("faithful", "Data contoh <code>faithful</code>. Di sinilah data soal masuk."),
                          ("input$bins", "<code>input$bins</code> membaca nilai slider."),
                          ("shinyApp(", "Penyatu UI dan server.")]),
                gambar("shiny-template", "Setelah Create, app.R terbuka dengan tombol Run App dan Publish di kanan atas editor",
                       titik=[(80, 7, "<b>Run App</b>: menjalankan app di jendela baru. Jalankan setiap kali selesai mengubah kode."), (92, 7, "<b>Publish</b> (ikon biru): mengirim app ke shinyapps.io.")], lebar=620),
                jebak(["Tombol Run App hanya muncul kalau file bernama <code>app.R</code> dan berisi <code>shinyApp(...)</code>.",
                       "Selama app berjalan, console RStudio sibuk (tanda STOP merah di kanan atas console). Hentikan dengan tombol STOP atau Esc sebelum mengetik perintah lain.",
                       "Kalau soal memberi data, salin file data ke folder app yang dibuat RStudio. Baca dengan nama file saja, misalnya <code>read.csv(\"data.csv\")</code>, bukan path lengkap <code>C:/...</code>."]),
            ], p="P")

    sl3 = L("sh-widget", "Widget input dan pasangan output", "Prioritas · slide 15–20",
            "Mengganti widget dan output adalah pekerjaan paling sering saat memodifikasi template. Tabel berikut menyalin isi slide dalam bentuk yang langsung bisa ditempel.",
            [
                tabel(["Widget (UI)", "Contoh siap tempel", "Nilai di server"], [
                    ["selectInput", '<code>selectInput("var", "Pilih variabel", choices = c("MISKIN", "IPM"))</code>', "teks"],
                    ["sliderInput", '<code>sliderInput("bins", "Jumlah bins", min = 5, max = 30, value = 10)</code>', "angka"],
                    ["sliderInput rentang", '<code>sliderInput("ipm", "Rentang IPM", min = 65, max = 86, value = c(65, 86))</code>', "dua angka, <code>input$ipm[1]</code> dan <code>input$ipm[2]</code>"],
                    ["numericInput", '<code>numericInput("n", "Jumlah baris", value = 10)</code>', "angka"],
                    ["radioButtons", '<code>radioButtons("jenis", "Jenis", choices = c("Kota", "Kabupaten"))</code>', "teks"],
                    ["checkboxGroupInput", '<code>checkboxGroupInput("pilih", "Wilayah", choices = c("A", "B"))</code>', "vektor teks"],
                    ["checkboxInput", '<code>checkboxInput("label", "Tampilkan label", value = TRUE)</code>', "TRUE/FALSE"],
                    ["textInput", '<code>textInput("judul", "Judul grafik")</code>', "teks"],
                    ["dateRangeInput", '<code>dateRangeInput("tgl", "Periode")</code>', "dua tanggal"],
                ], judul="Widget standar (slide 17)", kiri=[1]),
                tabel(["Isi", "Di UI", "Di server"], [
                    ["Plot base R / ggplot", "<code>plotOutput(\"id\")</code>", "<code>renderPlot({ })</code>"],
                    ["Tabel", "<code>tableOutput(\"id\")</code>", "<code>renderTable({ })</code>"],
                    ["Tabel interaktif (DT)", "<code>DTOutput(\"id\")</code>", "<code>renderDT({ })</code>"],
                    ["Teks pendek", "<code>textOutput(\"id\")</code>", "<code>renderText({ })</code>"],
                    ["Output print (summary)", "<code>verbatimTextOutput(\"id\")</code>", "<code>renderPrint({ })</code>"],
                    ["Peta Leaflet", "<code>leafletOutput(\"id\")</code>", "<code>renderLeaflet({ })</code>"],
                    ["Plotly", "<code>plotlyOutput(\"id\")</code>", "<code>renderPlotly({ })</code>"],
                    ["Kotak angka shinydashboard", "<code>valueBoxOutput(\"id\")</code>", "<code>renderValueBox({ valueBox(...) })</code>"],
                ], judul="Pasangan *Output() dan render*() (slide 18–19, 24)"),
                pg([
                    ("Di UI tertulis <code>plotOutput(\"grafik\")</code>. Pasangan di server yang benar adalah ...",
                     ["<code>output$grafik &lt;- renderPlot({ ... })</code>", "<code>output$plot &lt;- renderPlot({ ... })</code>", "<code>input$grafik &lt;- renderPlot({ ... })</code>", "<code>output$grafik &lt;- renderTable({ ... })</code>"], 0,
                     "ID harus sama (<code>grafik</code>), wadahnya <code>output$</code>, dan jenis render harus cocok dengan jenis output (plot dengan renderPlot).", None),
                    ("Kode berikut error <i>argument 'x' must be numeric</i>. Penyebabnya ...",
                     ["selectInput tidak boleh di sidebarPanel", "<code>mtcars$input$var</code> mencari kolom bernama input, gunakan <code>mtcars[[input$var]]</code>", "hist tidak bisa dipakai di Shiny", "ID var terlalu pendek"], 1,
                     "<code>input$var</code> berisi teks nama kolom. Untuk mengambil kolom dari teks, pakai kurung siku ganda <code>data[[input$var]]</code>.", 'output$hist <- renderPlot({\n  hist(mtcars$input$var)\n})'),
                    ("Ingin menampilkan <code>summary()</code> persis seperti di console. Pasangan yang tepat ...",
                     ["<code>textOutput</code> + <code>renderText</code>", "<code>verbatimTextOutput</code> + <code>renderPrint</code>", "<code>tableOutput</code> + <code>renderTable</code>", "<code>plotOutput</code> + <code>renderPrint</code>"], 1,
                     "renderPrint menangkap hasil print, dan verbatimTextOutput menampilkannya dengan font console (slide 29 langkah 5).", None),
                ]),
            ], p="P")

    sl4 = L("sh-mtcars", "Latihan slide 29, dasbor mtcars", "Prioritas · contoh soal paling mirip",
            "Slide 29 adalah latihan resmi dari dosen, jadi pola soal EAS kemungkinan besar mirip. Bandingkan dengan template RStudio, perubahannya hanya lima tempat.",
            [
                tabel(["Langkah slide 29", "Dari template", "Menjadi"], [
                    ["1. fluidPage + sidebarLayout", "sudah ada", "ganti judul"],
                    ["2. selectInput var", "tambah baris di sidebarPanel", '<code>selectInput("var", "Pilih variabel", choices = names(mtcars))</code>'],
                    ["3. sliderInput bins", "<code>sliderInput(\"bins\", ...)</code> sudah ada", "ubah min, max, value"],
                    ["4. hist di renderPlot", "<code>x &lt;- faithful[, 2]</code>", "<code>hist(mtcars[[input$var]], breaks = input$bins)</code>"],
                    ["5. summary", "tidak ada", "<code>verbatimTextOutput(\"ringkas\")</code> + <code>renderPrint</code>"],
                    ["Bonus deploy", "tidak ada", "Publish (halaman 2.8)"],
                ], judul="Selisih template dan latihan", kiri=[1, 2]),
                kode(MTCARS, judul="app.R latihan mtcars, siap salin", sorot=["selectInput", "sliderInput", "verbatimTextOutput", "hist(", "summary("],
                     cat=[("selectInput", "<code>names(mtcars)</code> mengisi pilihan dengan semua nama kolom."),
                          ("sliderInput", "Slider jumlah bins."),
                          ("verbatimTextOutput", "Tempat ringkasan ditaruh di bawah plot dalam mainPanel yang sama."),
                          ("hist(", "<code>mtcars[[input$var]]</code> mengambil kolom sesuai pilihan."),
                          ("main = paste", "Judul histogram ikut berubah dengan <code>paste()</code>."),
                          ("summary(", "<code>summary()</code> lima angka ringkasan plus mean.")]),
                rangkum(["Struktur selalu library, ui, server, shinyApp.", "Input yang memilih kolom dipakai lewat <code>[[ ]]</code>.", "Setiap output di UI butuh satu baris <code>output$id &lt;- render*()</code> di server."]),
            ], p="P")

    sl5 = L("sh-layout", "Lima pilihan tata letak dasbor", "Opsional · slide 22–23",
            "Kalau soal meminta dasbor, pilih tata letak dulu. Klik tiap kotak untuk melihat kerangka kodenya.",
            [
                ubin([
                    ("sidebarLayout", "input kiri, output kanan", f"<pre class='kode mini'><code>{LAYOUT['sidebar']}</code></pre><p class='j'>Bawaan template. Paling aman.</p>"),
                    ("fluidRow + column", "grid 12 kolom", f"<pre class='kode mini'><code>{LAYOUT['grid']}</code></pre><p class='j'>Jumlah lebar dalam satu baris maksimal 12.</p>"),
                    ("tabsetPanel", "tab dalam satu halaman", f"<pre class='kode mini'><code>{LAYOUT['tab']}</code></pre><p class='j'>Cocok untuk memisah peta, grafik, tabel tanpa halaman baru.</p>"),
                    ("navbarPage", "banyak halaman", f"<pre class='kode mini'><code>{LAYOUT['navbar']}</code></pre><p class='j'>Menggantikan fluidPage sebagai pembungkus terluar.</p>"),
                    ("shinydashboard", "header, sidebar, body", f"<pre class='kode mini'><code>{LAYOUT['dash']}</code></pre><p class='j'>Kode ini persis di slide 23. Butuh <code>library(shinydashboard)</code>. Komponen <code>box()</code> dan <code>valueBox</code> membuat tampilan seperti dasbor sungguhan.</p>"),
                ], judul="Klik untuk melihat kerangka", susun="grid"),
                kartu("Paket bantu (slide 24)", ul(["<b>shinydashboard</b>: dashboardPage, valueBox, box.", "<b>bslib</b>: tema Bootstrap modern, card, sidebar.", "<b>plotly</b>: grafik interaktif, <code>plotlyOutput</code>.", "<b>DT</b>: tabel bisa dicari dan diurutkan, <code>DTOutput</code>.", "<b>leaflet</b>: peta interaktif, <code>leafletOutput</code>.", "<b>shinyWidgets</b>: input tambahan seperti picker dan switch (belum terpasang di laptop, hindari)."])),
            ], p="O")

    sl6 = L("sh-peta", "Peta Leaflet untuk data Jatim (wajib hafal)", "Prioritas · tidak ada di slide",
            f"Materi ujian menyebut R Shiny + Leaflet, tapi slide hanya memuat nama <code>leafletOutput()</code>. {mark('Dua belas baris di bawah ini adalah satu-satunya bagian yang perlu dihafal')}, sisanya bisa disalin dari slide.",
            [
                ubin([
                    ("st_read()", "baca shapefile", "<p class='j'><code>jatim &lt;- st_read(\"jatim_2025.shp\")</code>. Paket sf. Kelima file (.shp, .shx, .dbf, .prj, .cpg) harus ada di folder app.</p>"),
                    ("colorNumeric()", "palet warna", "<p class='j'><code>pal &lt;- colorNumeric(\"YlOrRd\", domain = nilai)</code>. Membuat fungsi yang mengubah angka menjadi warna. Palet lain: <code>\"Blues\"</code>, <code>\"Greens\"</code>, <code>\"viridis\"</code>.</p>"),
                    ("leaflet(jatim)", "kanvas peta", "<p class='j'>Membuat peta kosong yang tahu datanya jatim.</p>"),
                    ("addTiles()", "peta dasar", "<p class='j'>Menambah latar OpenStreetMap. Tanpa baris ini poligon tetap tampil, hanya tanpa latar.</p>"),
                    ("addPolygons()", "isi wilayah", "<p class='j'><code>fillColor = pal(nilai)</code> mewarnai, <code>label</code> memunculkan nama saat kursor di atas wilayah, <code>color</code> dan <code>weight</code> mengatur garis batas.</p>"),
                    ("addLegend()", "legenda", "<p class='j'><code>addLegend(pal = pal, values = nilai, title = input$var)</code>.</p>"),
                ], judul="Rantai pipe Leaflet, klik tiap bagian", susun="rantai"),
                kode(PETA, judul="Peta Jatim minimal, siap salin", sorot=["library(leaflet)", "library(sf)", "st_read", "leafletOutput", "renderLeaflet", "nilai <-", "pal <-", "leaflet(jatim)", "addTiles", "addPolygons", "color = \"white\"", "label =", "addLegend"],
                     cat=[("library(leaflet)", "Paket leaflet. Operator <code>%&gt;%</code> ikut tersedia dari paket ini."),
                          ("library(sf)", "Paket sf untuk membaca shapefile."),
                          ("st_read", "Dibaca sekali di luar server supaya tidak diulang tiap interaksi."),
                          ("leafletOutput", "Tempat peta dengan tinggi 500 piksel."),
                          ("nilai <-", "Ambil kolom sesuai pilihan menu."),
                          ("pal <-", "Palet angka ke warna."),
                          ("addPolygons", "Pewarnaan per wilayah dan label nama."),
                          ("addLegend", "Legenda dengan judul variabel yang dipilih.")]),
                pg([
                    ("Peta tampil abu-abu semua tanpa warna. Bagian yang paling mungkin lupa ...",
                     ["<code>fillColor = pal(nilai)</code> di addPolygons", "<code>addTiles()</code>", "<code>library(shiny)</code>", "<code>height = 500</code>"], 0,
                     "Tanpa fillColor, addPolygons memakai warna bawaan biru tipis. Palet harus dipanggil sebagai fungsi, <code>pal(nilai)</code>.", None),
                    ("Error <i>Cannot open \"jatim_2025.shp\"</i> saat Run App. Penyebabnya ...",
                     ["File shapefile tidak satu folder dengan app.R", "Paket leaflet belum dimuat", "addLegend salah posisi", "Variabel MISKIN tidak ada"], 0,
                     "Shiny menjalankan app dari folder app.R. Salin kelima file shapefile ke folder itu.", None),
                ]),
            ], p="P")

    sl7 = L("sh-dasbor", "Dasbor lengkap Jatim (sudah dites jalan)", "Prioritas · contoh gabungan",
            f"Kode ini menggabungkan shinydashboard (slide 23), widget (slide 17), Leaflet, dan dplyr. {mark('Sudah dijalankan dan di-publish dari laptop Regi malam ini')}, jadi bisa dipakai sebagai acuan bentuk akhir.",
            [
                gambar("shiny-jalan", "Hasil Run App di laptop Regi", titik=[(14, 13, "<b>selectInput</b> memilih MISKIN atau IPM."), (14, 23, "<b>sliderInput</b> rentang IPM, menyaring wilayah lewat dplyr."),
                                                                               (40, 13, "<b>valueBox</b> rata-rata, nilai tertinggi beserta nama wilayah, dan jumlah wilayah."), (60, 55, "<b>Leaflet</b> dengan label nama saat kursor di atas wilayah."),
                                                                               (88, 50, "<b>Histogram</b> variabel terpilih."), (60, 90, "<b>Tabel</b> diurutkan dari nilai terbesar.")], lebar=620),
                kode(DASBOR, judul="app.R dasbor Jatim, siap salin", sorot=["reactive(", "filter(IPM"],
                     cat=[("library(shinydashboard)", "shinydashboard untuk dashboardPage, box, dan valueBox."),
                          ("st_read", "<code>quiet = TRUE</code> menyembunyikan pesan st_read."),
                          ("sliderInput", "Slider rentang, nilainya dua angka."),
                          ("reactive(", "<code>reactive()</code> menyimpan data yang sudah disaring supaya dipakai banyak output. Dipanggil dengan kurung, <code>data_pilih()</code>."),
                          ("filter(IPM", "Filter dplyr memakai dua ujung slider."),
                          ("valueBox(round", "valueBox butuh dua argumen, nilai dan keterangan."),
                          ("which.max", "<code>which.max</code> mencari baris dengan nilai tertinggi, lalu nama wilayahnya diambil."),
                          ("hist(data_pilih", "Histogram base R dengan warna sendiri."),
                          ("st_drop_geometry", "<code>st_drop_geometry()</code> membuang kolom peta supaya tabel rapi."),
                          (".data[[", "<code>.data[[input$var]]</code> cara dplyr memakai nama kolom dari input.")]),
                pr(kartu("Kalau lupa reactive()", "<p class='j'>reactive tidak ada di slide. Jalan aman tanpa reactive adalah menulis ulang filter di setiap render, misalnya <code>d &lt;- jatim %&gt;% filter(IPM &gt;= input$ipm[1] &amp; IPM &lt;= input$ipm[2])</code> di awal tiap <code>render*()</code>. Hasilnya sama, kodenya sedikit lebih panjang.</p>", "catat"), "P"),
            ], p="P")

    sl8 = L("sh-publish", "Publish ke shinyapps.io dan atasi error", "Prioritas · dites, error ditemukan",
            f"Tombol Publish di laptop Regi memang sempat gagal. {mark('Penyebabnya batas waktu upload 10 detik, dan solusinya satu baris di console')}. Urutan di bawah mengikuti yang terbukti berhasil.",
            [
                gambar("shiny-publish", "Klik Publish di jendela app atau di editor, muncul dialog ini", titik=[(25, 50, "Semua file di folder app tercentang, termasuk shapefile. Biarkan."), (75, 32, "Akun <b>rengginangregi: shinyapps.io</b> sudah tersambung."), (75, 63, "<b>Title</b> menjadi nama link. Tanpa spasi, minimal 4 karakter."), (76, 94, "<b>Publish</b>. Proses di tab Deploy, 2–5 menit.")], lebar=620),
                gambar("shiny-gagal", "Error yang muncul di tab Deploy pada percobaan pertama", lebar=760),
                kode('''options(rsconnect.http.timeout = 300)
rsconnect::deployApp("nama_folder_app", appName = "nama_app")''', judul="Jalan keluar yang terbukti berhasil, ketik di Console",
                     cat=[("options(", "Menaikkan batas waktu dari 10 detik menjadi 300 detik."), ("deployApp", "Deploy lewat kode, sama seperti slide 27. Jalankan dari folder induk, atau ganti dengan path folder app.")]),
                gambar("shiny-sukses", "Hasil setelah timeout dinaikkan, link langsung tertulis di akhir", lebar=760),
                tabel(["Gejala", "Penyebab", "Solusi"], [
                    ["Timeout was reached, Connection timed out after 10000 ms", "Upload lama, batas 10 detik", "<code>options(rsconnect.http.timeout = 300)</code> lalu deploy ulang"],
                    ["Console tidak merespons saat diketik", "App masih berjalan (Listening on http://127.0.0.1)", "Klik STOP merah di console, baru ketik"],
                    ["Error di halaman web setelah publish, tapi lokal jalan", "Path data absolut atau file data tidak ikut", "Pakai nama file saja dan pastikan file tercentang di dialog Publish"],
                    ["there is no package called ...", "Paket dipakai tanpa <code>library()</code> di app.R", "Tambah <code>library(paket)</code> di baris atas app.R"],
                    ["You have reached the maximum number of applications", "Akun gratis maksimal 5 app", "Hapus app lama di dashboard shinyapps.io atau Archive"],
                    ["Belum ada akun di dialog", "Token belum disambungkan", "Slide 27: <code>rsconnect::setAccountInfo(name, token, secret)</code> dari menu Account, Tokens"],
                ], judul="Error yang mungkin muncul", kiri=[0, 1, 2]),
                catat("<p class='j'>Link yang ditempel ke PPT berbentuk <code>https://rengginangregi.shinyapps.io/nama_app/</code>. Buka link itu di browser dulu sampai dasbor tampil, baru salin.</p>"),
            ], p="P")

    return dict(judul="Babak 2 · R Shiny + Leaflet", nomor="2", langkah=[sl1, sl2, sl3, sl4, sl5, sl6, sl7, sl8])
