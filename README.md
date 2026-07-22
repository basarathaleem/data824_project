# U.S. Chronic Disease Indicators Explorer

This is a DATA 824 capstone project. The project uses the CDC U.S. Chronic Disease Indicators dataset to create a simple Shiny app for exploring chronic disease data by topic, question, year, state, and population group.

## Data Source

The data come from Data.gov and the CDC:

https://catalog.data.gov/dataset/u-s-chronic-disease-indicators

The dataset includes chronic disease indicators for U.S. states and territories. It includes topics such as asthma, cancer, cardiovascular disease, diabetes, mental health, oral health, and other public health areas.

## What the App Does

The app lets users:

- Select a chronic disease topic and question
- Compare states for a selected year
- View changes over time
- Compare population groups
- Search the filtered data table

## Files

- `app.R`: Shiny app
- `data_prep.R`: Optional data preparation script
- `project_plan.md`: Simple project plan
- `presentation/capstone_presentation.pptx`: PowerPoint presentation

## Data File

The raw file `data.csv` is not included in GitHub because it is large. To run the app locally, download the CSV from the Data.gov link above and place it in this folder as `data.csv`.

## How to Run

Open R or RStudio in this folder and run:

```r
shiny::runApp()
```

Required packages:

```r
install.packages(c("shiny", "dplyr", "readr", "ggplot2", "plotly", "DT", "tidyr", "stringr"))
```

## Project Story

Chronic disease burden is not the same across every state or population group. This app helps users explore where values are higher or lower and whether patterns change over time.
