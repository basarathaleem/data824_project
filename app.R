library(shiny)
library(dplyr)
library(readr)
library(ggplot2)
library(plotly)
library(DT)
library(tidyr)
library(stringr)

# This loads the cleaned data for the app.
load_cdi_data <- function() {
  if (file.exists("clean_cdi.rds")) {
    return(readRDS("clean_cdi.rds"))
  }

  if (!file.exists("data.csv")) {
    stop("data.csv is missing. Download it from Data.gov and place it in this folder.")
  }

  source("data_prep.R", local = TRUE)
  readRDS("clean_cdi.rds")
}

cdi <- load_cdi_data()

# This is the page layout and the filters users see.
ui <- fluidPage(
  titlePanel("U.S. Chronic Disease Indicators Explorer"),

  sidebarLayout(
    sidebarPanel(
      selectInput("topic", "Topic", choices = sort(unique(cdi$Topic))),
      uiOutput("question_ui"),
      uiOutput("value_type_ui"),
      uiOutput("year_ui"),
      uiOutput("strat_cat_ui"),
      uiOutput("strat_ui"),
      width = 3
    ),

    mainPanel(
      tabsetPanel(
        tabPanel("Overview", br(), verbatimTextOutput("overview")),
        tabPanel("State Comparison", br(), plotlyOutput("state_plot", height = "650px")),
        tabPanel("Map", br(), plotlyOutput("map_plot", height = "650px")),
        tabPanel("Trend", br(), plotlyOutput("trend_plot", height = "500px")),
        tabPanel("Population Groups", br(), plotlyOutput("group_plot", height = "500px")),
        tabPanel("Data", br(), DTOutput("data_table"))
      ),
      width = 9
    )
  )
)

# This controls what the app does after the user makes choices.
server <- function(input, output, session) {
  # Start with the selected topic.
  topic_data <- reactive({
    cdi %>% filter(.data$Topic == input$topic)
  })

  # Show only questions that belong to the selected topic.
  output$question_ui <- renderUI({
    questions <- sort(unique(topic_data()$Question))
    selectInput("question", "Question", choices = questions, selected = questions[1])
  })

  # Keep only rows for the selected question.
  question_data <- reactive({
    req(input$question)
    topic_data() %>% filter(.data$Question == input$question)
  })

  # Show value types that work for the selected question.
  output$value_type_ui <- renderUI({
    value_types <- question_data() %>%
      filter(!is.na(.data$DataValueType), .data$DataValueType != "") %>%
      pull(.data$DataValueType) %>%
      unique() %>%
      sort()

    selectInput("value_type", "Value type", choices = value_types, selected = value_types[1])
  })

  # Keep only rows for the selected value type.
  value_type_data <- reactive({
    req(input$value_type)
    question_data() %>% filter(.data$DataValueType == input$value_type)
  })

  # Show years that exist for the selected value type.
  output$year_ui <- renderUI({
    years <- sort(unique(value_type_data()$YearStart), decreasing = TRUE)
    selectInput("year", "Year", choices = years, selected = years[1])
  })

  # Keep only rows for the selected year.
  year_data <- reactive({
    req(input$year)
    value_type_data() %>% filter(.data$YearStart == as.integer(input$year))
  })

  # Show the population group options for the selected year.
  output$strat_cat_ui <- renderUI({
    strat_categories <- year_data() %>%
      filter(!is.na(.data$StratificationCategory1), .data$StratificationCategory1 != "") %>%
      pull(.data$StratificationCategory1) %>%
      unique() %>%
      sort()

    selectInput("strat_cat", "Population group", choices = strat_categories, selected = strat_categories[1])
  })

  # Show the group choices inside the selected population group.
  output$strat_ui <- renderUI({
    req(input$strat_cat)
    values <- year_data() %>%
      filter(.data$StratificationCategory1 == input$strat_cat) %>%
      pull(.data$Stratification1) %>%
      unique() %>%
      sort()

    selectInput("strat", "Group", choices = values, selected = values[1])
  })

  # This is the final filtered data used by most tabs.
  filtered_data <- reactive({
    req(input$question, input$value_type, input$year, input$strat_cat, input$strat)

    year_data() %>%
      filter(
        .data$StratificationCategory1 == input$strat_cat,
        .data$Stratification1 == input$strat
      )
  })

  # This gives a quick summary of the data and current choices.
  output$overview <- renderPrint({
    cat("Dataset summary\n")
    cat("Rows:", nrow(cdi), "\n")
    cat("Years:", min(cdi$YearStart), "to", max(cdi$YearStart), "\n")
    cat("Topics:", n_distinct(cdi$Topic), "\n")
    cat("Questions:", n_distinct(cdi$Question), "\n")
    cat("Locations:", n_distinct(cdi$LocationDesc), "\n")
    cat("\nCurrent selection\n")
    cat("Topic:", input$topic, "\n")
    cat("Question:", input$question, "\n")
  })

  # This chart shows the top locations for the selected indicator.
  output$state_plot <- renderPlotly({
    validate(need(nrow(filtered_data()) > 0, "No data are available for this selection."))

    plot_data <- filtered_data() %>%
      arrange(desc(.data$DataValueAlt)) %>%
      slice_head(n = 25) %>%
      mutate(LocationDesc = reorder(.data$LocationDesc, .data$DataValueAlt))

    p <- ggplot(plot_data, aes(x = .data$LocationDesc, y = .data$DataValueAlt, text = paste(.data$LocationDesc, .data$DataValueAlt))) +
      geom_col(fill = "steelblue") +
      coord_flip() +
      labs(x = "State or territory", y = input$value_type, title = "Top 25 Locations") +
      theme_minimal()

    ggplotly(p, tooltip = "text")
  })

  # This map shows state values for the selected indicator.
  output$map_plot <- renderPlotly({
    validate(need(nrow(filtered_data()) > 0, "No map data are available for this selection."))

    map_data <- filtered_data() %>%
      filter(nchar(.data$LocationAbbr) == 2) %>%
      group_by(.data$LocationAbbr, .data$LocationDesc) %>%
      summarise(DataValueAlt = mean(.data$DataValueAlt, na.rm = TRUE), .groups = "drop")

    validate(need(nrow(map_data) > 0, "No state map data are available for this selection."))

    plot_ly(
      map_data,
      type = "choropleth",
      locationmode = "USA-states",
      locations = ~LocationAbbr,
      z = ~DataValueAlt,
      text = ~paste(LocationDesc, "<br>", input$value_type, ": ", round(DataValueAlt, 2)),
      colorscale = "Blues",
      marker = list(line = list(color = "white", width = 1)),
      colorbar = list(title = input$value_type)
    ) %>%
      layout(
        title = "Map Dashboard",
        geo = list(scope = "usa", projection = list(type = "albers usa"))
      )
  })

  # This chart shows the average value over time.
  output$trend_plot <- renderPlotly({
    req(input$strat_cat, input$strat)

    plot_data <- question_data() %>%
      filter(
        .data$DataValueType == input$value_type,
        .data$StratificationCategory1 == input$strat_cat,
        .data$Stratification1 == input$strat
      ) %>%
      group_by(.data$YearStart) %>%
      summarise(average_value = mean(.data$DataValueAlt, na.rm = TRUE), .groups = "drop")

    validate(need(nrow(plot_data) > 0, "No trend data are available for this selection."))

    p <- ggplot(plot_data, aes(x = .data$YearStart, y = .data$average_value)) +
      geom_line(color = "darkgreen", linewidth = 1) +
      geom_point(color = "darkgreen", size = 2) +
      labs(x = "Year", y = paste("Average", input$value_type), title = "Average Trend Over Time") +
      theme_minimal()

    ggplotly(p)
  })

  # This chart compares the selected population groups.
  output$group_plot <- renderPlotly({
    req(input$question, input$value_type, input$year, input$strat_cat)

    plot_data <- question_data() %>%
      filter(
        .data$DataValueType == input$value_type,
        .data$YearStart == input$year,
        .data$StratificationCategory1 == input$strat_cat
      ) %>%
      group_by(.data$Stratification1) %>%
      summarise(average_value = mean(.data$DataValueAlt, na.rm = TRUE), .groups = "drop")

    validate(need(nrow(plot_data) > 0, "No group data are available for this selection."))

    p <- ggplot(plot_data, aes(x = .data$Stratification1, y = .data$average_value, fill = .data$Stratification1)) +
      geom_col(show.legend = FALSE) +
      labs(x = "Group", y = input$value_type, title = "Comparison by Population Group") +
      theme_minimal() +
      theme(axis.text.x = element_text(angle = 35, hjust = 1))

    ggplotly(p)
  })

  # This table shows the rows behind the charts.
  output$data_table <- renderDT({
    validate(need(nrow(filtered_data()) > 0, "No data are available for this selection."))

    filtered_data() %>%
      select(all_of(c(
        "YearStart",
        "LocationDesc",
        "Topic",
        "Question",
        "DataValueType",
        "DataValueAlt",
        "StratificationCategory1",
        "Stratification1",
        "DataValueFootnote"
      ))) %>%
      datatable(options = list(pageLength = 10, scrollX = TRUE))
  })
}

shinyApp(ui, server)
