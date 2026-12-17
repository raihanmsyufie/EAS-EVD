library(shiny)
library(shinydashboard)
library(leaflet)
library(sf)
library(dplyr)

jatim <- st_read("jatim_2025.shp", quiet = TRUE)

ui <- dashboardPage(
  dashboardHeader(title = "Jawa Timur 2025"),
  dashboardSidebar(
    selectInput("var", "Pilih variabel", choices = c("MISKIN", "IPM")),
    sliderInput("ipm", "Rentang IPM", min = 65, max = 86, value = c(65, 86))
  ),
  dashboardBody(
    fluidRow(
      valueBoxOutput("rata"),
      valueBoxOutput("maks"),
      valueBoxOutput("jumlah")
    ),
    fluidRow(
      box(leafletOutput("peta"), width = 8),
      box(plotOutput("hist"), width = 4)
    ),
    fluidRow(box(tableOutput("tabel"), width = 12))
  )
)

server <- function(input, output) {
  data_pilih <- reactive({
    jatim %>% filter(IPM >= input$ipm[1] & IPM <= input$ipm[2])
  })

  output$rata <- renderValueBox({
    valueBox(round(mean(data_pilih()[[input$var]]), 2), paste("Rata-rata", input$var))
  })
  output$maks <- renderValueBox({
    d <- data_pilih()
    valueBox(max(d[[input$var]]), d$KABKOTA[which.max(d[[input$var]])], color = "red")
  })
  output$jumlah <- renderValueBox({
    valueBox(nrow(data_pilih()), "Kabupaten/kota", color = "green")
  })

  output$peta <- renderLeaflet({
    d <- data_pilih()
    nilai <- d[[input$var]]
    pal <- colorNumeric("YlOrRd", domain = nilai)
    leaflet(d) %>%
      addTiles() %>%
      addPolygons(fillColor = pal(nilai), fillOpacity = 0.8,
                  color = "white", weight = 1,
                  label = paste0(d$KABKOTA, ": ", nilai)) %>%
      addLegend(pal = pal, values = nilai, title = input$var)
  })

  output$hist <- renderPlot({
    hist(data_pilih()[[input$var]], col = "#2e5b44", border = "white",
         main = paste("Histogram", input$var), xlab = input$var)
  })

  output$tabel <- renderTable({
    data_pilih() %>%
      st_drop_geometry() %>%
      select(KABKOTA, MISKIN, IPM) %>%
      arrange(desc(.data[[input$var]]))
  })
}

shinyApp(ui = ui, server = server)
