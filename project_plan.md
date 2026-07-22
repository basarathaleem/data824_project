# Capstone Project Plan

## Project Title

U.S. Chronic Disease Indicators Explorer

## Project Goal

The goal is to create a Shiny app that helps users explore chronic disease indicators across U.S. states, years, and population groups.

The app is meant for a simple public health presentation. A user can choose an indicator and see how values differ by location, time, and population group.

## Literature Review and Background

The CDC describes Chronic Disease Indicators as surveillance indicators for chronic diseases and their risk factors. CDC says CDI data can be used by public health professionals, researchers, and policymakers to track chronic disease and risk factors at national and state levels.

CDI combines estimates from surveys, vital records, and administrative data. The indicators use standardized definitions so that comparisons can be made across national and state levels.

CDC CDI page:

https://www.cdc.gov/cdi/about/index.html

## Data

The data file is `data.csv`, downloaded from Data.gov:

https://catalog.data.gov/dataset/u-s-chronic-disease-indicators

The dataset comes from the CDC U.S. Chronic Disease Indicators. It includes chronic disease topics, questions, years, locations, values, confidence limits, and stratification groups.

In this file there are 398,793 rows, 19 topics, 108 questions, 55 locations, and years from 2015 to 2023.

## Data Collection

The data were downloaded as a CSV file from Data.gov and saved as `data.csv`. The raw file is kept locally because it is large. The GitHub repository includes the cleaned file `clean_cdi.rds` and the script used to create it.

## App Design

The app will have six simple parts:

1. Overview of the dataset
2. State comparison chart
3. Map dashboard
4. Time trend chart
5. Population group comparison
6. Searchable data table

## Data Analysis

The analysis is based on filtering and summarizing the CDI data. The app does not try to prove causes. It helps users compare selected indicators across locations, years, and groups.

## Analysis Questions

The app will help answer these questions:

1. Which states have higher or lower values for a selected chronic disease indicator?
2. How do selected indicators change over time?
3. Do results differ by sex, age, race and ethnicity, or overall group?
4. Which topics and questions are available in the dataset?

## Course Skills Used

- Module 01: ggplot layers, aesthetics, scales, and themes
- Module 02: filtering, grouping, summarizing, and piping
- Module 03: exploratory data analysis
- Module 04: comparing two variables
- Module 05: faceting and multiple variables
- Module 06: time series and heat map style thinking
- Module 09: query-style filtering and data selection
- Module 11: reporting with R Markdown ideas
- Module 12: Shiny app development and GitHub
- Module 13: missing data awareness
- Module 15: comparing patterns across groups

## Visualizations

The app will use a small set of visualizations that match the project instructions:

1. Bar chart for state comparison
2. Map dashboard for geographic comparison
3. Line chart for trends over time
4. Bar chart for population group comparison
5. Data table for detailed review

## Data Presentation

The Shiny app presents the data through a small number of tabs. This keeps the product simple and focused on the assignment instructions.

The PowerPoint presentation explains the background, data source, app design, analysis, visualizations, principles, story, limitations, GitHub repository, and product link.

## Presentation Story

The story of the project is that chronic disease burden is not the same across all states and groups. The Shiny app lets users select a condition, compare places, and look for differences over time or by population group.

## Final Deliverables

- Shiny app: `app.R`
- Data preparation script: `data_prep.R`
- Project plan: `project_plan.md`
- PowerPoint presentation: `presentation/capstone_presentation_updated.pptx`
- GitHub repository link: https://github.com/basarathaleem/data824_project
- Product Development link: https://github.com/basarathaleem/data824_project

## Requirement Checklist

- Literature review: covered in the background section
- Design: covered in the app design section
- Data collection: covered in the data collection section
- Data analysis: covered in the data analysis section
- Data presentation: covered in the Shiny app and PowerPoint
- App description: covered in the README and presentation
- Data source: CDC and Data.gov links included
- GitHub deployment: repository link included
