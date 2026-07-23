# This file cleans the CDC Chronic Disease Indicators data for the app.

library(dplyr)
library(readr)
library(stringr)

# These are the input and output files.
raw_file <- "data.csv"
clean_file <- "clean_cdi.rds"

# Stop if the raw data file is not in this folder.
if (!file.exists(raw_file)) {
  stop("Download data.csv from Data.gov and place it in the final_project folder.")
}

# These are the columns needed for the dashboard.
keep_cols <- c(
  "YearStart",
  "YearEnd",
  "LocationAbbr",
  "LocationDesc",
  "DataSource",
  "Topic",
  "Question",
  "DataValueUnit",
  "DataValueType",
  "DataValue",
  "DataValueAlt",
  "LowConfidenceLimit",
  "HighConfidenceLimit",
  "StratificationCategory1",
  "Stratification1",
  "DataValueFootnote",
  "LocationID",
  "TopicID",
  "QuestionID"
)

# Read the raw file, keep useful columns, and clean the values.
cdi <- read_csv(raw_file, show_col_types = FALSE) %>%
  select(any_of(keep_cols)) %>%
  mutate(
    YearStart = as.integer(YearStart),
    YearEnd = as.integer(YearEnd),
    DataValueAlt = as.numeric(DataValueAlt),
    LowConfidenceLimit = as.numeric(LowConfidenceLimit),
    HighConfidenceLimit = as.numeric(HighConfidenceLimit),
    Topic = str_squish(Topic),
    Question = str_squish(Question),
    LocationDesc = str_squish(LocationDesc),
    StratificationCategory1 = if_else(is.na(StratificationCategory1) | StratificationCategory1 == "", "Overall", StratificationCategory1),
    Stratification1 = if_else(is.na(Stratification1) | Stratification1 == "", "Overall", Stratification1)
  ) %>%
  # Keep rows that can be used in charts.
  filter(!is.na(DataValueAlt), !is.na(YearStart), !is.na(LocationDesc))

# Save the smaller cleaned file so the app loads faster.
saveRDS(cdi, clean_file)

message("Saved cleaned data to ", clean_file)
