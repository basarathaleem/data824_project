# Capstone Project Plan

## Project Title

U.S. Chronic Disease Indicators Explorer

## Project Goal

The goal is to create a Shiny app that helps users explore chronic disease indicators across U.S. states, years, and population groups.

## Data

The data file is `data.csv`, downloaded from Data.gov:

https://catalog.data.gov/dataset/u-s-chronic-disease-indicators

The dataset comes from the CDC U.S. Chronic Disease Indicators. It includes chronic disease topics, questions, years, locations, values, confidence limits, and stratification groups.

In this file there are 398,793 rows, 19 topics, 108 questions, 55 locations, and years from 2015 to 2023.

## App Design

The app will have five simple parts:

1. Overview of the dataset
2. State comparison chart
3. Time trend chart
4. Population group comparison
5. Searchable data table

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
2. Line chart for trends over time
3. Boxplot for population group comparison
4. Data table for detailed review

## Presentation Story

The story of the project is that chronic disease burden is not the same across all states and groups. The Shiny app lets users select a condition, compare places, and look for differences over time or by population group.

## Final Deliverables

- Shiny app: `app.R`
- Data preparation script: `data_prep.R`
- Project plan: `project_plan.md`
- PowerPoint presentation: `presentation/capstone_presentation.pptx`
- GitHub repository link
