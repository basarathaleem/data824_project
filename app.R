library(shiny)
library(dplyr)
library(readr)
library(ggplot2)
library(plotly)
library(DT)
library(tidyr)
library(stringr)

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

ui <- fluidPage(
  titlePanel("U.S. Chronic Disease Indicators Explorer"),

  sidebarLayout(
    sidebarPanel(
      selectInput("topic", "Topic", choices = sort(unique(cdi$Topic))),
      uiOutput("question_ui"),
      selectInput("value_type", "Value type", choices = sort(unique(cdi$DataValueType))),
      uiOutput("year_ui"),
      selectInput("strat_cat", "Population group", choices = sort(unique(cdi$StratificationCategory1))),
      uiOutput("strat_ui"),
      width = 3
    ),

    mainPanel(
      tabsetPanel(
        tabPanel("Overview", br(), verbatimTextOutput("overview")),
        tabPanel("State Comparison", br(), plotlyOutput("state_plot", height = "650px")),
        tabPanel("Trend", br(), plotlyOutput("trend_plot", height = "500px")),
        tabPanel("Population Groups", br(), plotlyOutput("group_plot", height = "500px")),
        tabPanel("Data", br(), DTOutput("data_table"))
      ),
      width = 9
    )
  )
)

server <- function(input, output, session) {
  topic_data <- reactive({
    cdi %>% filter(.data$Topic == input$topic)
  })

  output$question_ui <- renderUI({
    selectInput("question", "Question", choices = sort(unique(topic_data()$Question)))
  })

  question_data <- reactive({
    req(input$question)
    topic_data() %>% filter(.data$Question == input$question)
  })

  output$year_ui <- renderUI({
    selectInput("year", "Year", choices = sort(unique(question_data()$YearStart), decreasing = TRUE))
  })

  output$strat_ui <- renderUI({
    req(input$strat_cat)
    values <- question_data() %>%
      filter(.data$StratificationCategory1 == input$strat_cat) %>%
      pull(.data$Stratification1) %>%
      unique() %>%
      sort()

    selectInput("strat", "Group", choices = values)
  })

  filtered_data <- reactive({
    req(input$question, input$value_type, input$year, input$strat_cat, input$strat)

    question_data() %>%
      filter(
        .data$DataValueType == input$value_type,
        .data$YearStart == input$year,
        .data$StratificationCategory1 == input$strat_cat,
        .data$Stratification1 == input$strat
      )
  })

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

  output$state_plot <- renderPlotly({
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

    p <- ggplot(plot_data, aes(x = .data$YearStart, y = .data$average_value)) +
      geom_line(color = "darkgreen", linewidth = 1) +
      geom_point(color = "darkgreen", size = 2) +
      labs(x = "Year", y = paste("Average", input$value_type), title = "Average Trend Over Time") +
      theme_minimal()

    ggplotly(p)
  })

  output$group_plot <- renderPlotly({
    req(input$question, input$value_type, input$year, input$strat_cat)

    plot_data <- question_data() %>%
      filter(
        .data$DataValueType == input$value_type,
        .data$YearStart == input$year,
        .data$StratificationCategory1 == input$strat_cat
      )

    p <- ggplot(plot_data, aes(x = .data$Stratification1, y = .data$DataValueAlt, fill = .data$Stratification1)) +
      geom_boxplot(show.legend = FALSE) +
      labs(x = "Group", y = input$value_type, title = "Comparison by Population Group") +
      theme_minimal() +
      theme(axis.text.x = element_text(angle = 35, hjust = 1))

    ggplotly(p)
  })

  output$data_table <- renderDT({
    filtered_data() %>%
      select(
        .data$YearStart,
        .data$LocationDesc,
        .data$Topic,
        .data$Question,
        .data$DataValueType,
        .data$DataValueAlt,
        .data$StratificationCategory1,
        .data$Stratification1,
        .data$DataValueFootnote
      ) %>%
      datatable(options = list(pageLength = 10, scrollX = TRUE))
  })
}

shinyApp(ui, server)
