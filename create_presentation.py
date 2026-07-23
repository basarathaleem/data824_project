from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

TITLE = "U.S. Chronic Disease Indicators Explorer"
GITHUB_LINK = "https://github.com/basarathaleem/data824_project"
DATA_LINK = "https://catalog.data.gov/dataset/u-s-chronic-disease-indicators"
CDC_LINK = "https://www.cdc.gov/cdi/about/index.html"
OUTPUT_FILE = "presentation/capstone_presentation_updated.pptx"

slides = [
    (
        TITLE,
        [
            "DATA 824 Capstone Project",
            "Basarat Mohammed",
            "Shiny app using CDC chronic disease data",
        ],
    ),
    (
        "Background, Literature Review, and Data Source",
        [
            "Chronic diseases such as heart disease, cancer, diabetes, asthma, COPD, and depression affect many communities in the United States.",
            "These conditions are useful to study because they can differ by state, year, and population group.",
            "CDC describes CDI as surveillance data for tracking chronic diseases, risk factors, and prevention-related indicators.",
            "CDI is useful for public health professionals, researchers, and policymakers because it supports national and state-level comparison.",
            "The indicators use standardized definitions, which makes comparisons across places more consistent.",
            "The dataset combines estimates from surveys, vital records, and administrative data.",
            "For this project, the data were downloaded from Data.gov as the U.S. Chronic Disease Indicators CSV file.",
            DATA_LINK,
            CDC_LINK,
        ],
    ),
    (
        "Data at a Glance and Coverage",
        [
            "The data are downloaded as data.csv.",
            "Raw CSV rows: 398,793.",
            "Cleaned app data: 272,036 usable rows after numeric filtering.",
            "Years covered: 2015 through 2023.",
            "Locations covered: 55 states, territories, and national-level locations.",
            "Content covered: 19 topics and 108 indicator questions.",
            "Cardiovascular Disease has the largest number of usable records.",
            "Other large topics include Nutrition, Physical Activity, and Weight Status, Health Status, COPD, Alcohol, and Cancer.",
            "The app also includes Diabetes, Mental Health, Immunization, Tobacco, Oral Health, Arthritis, and Non-Medical Factors.",
        ],
    ),
    (
        "Measures, Groups, and Example Questions",
        [
            "Common measures include Crude Prevalence, Age-adjusted Prevalence, Crude Rate, Age-adjusted Rate, and Number.",
            "The app keeps the value type as a filter because indicators use different measurement scales.",
            "Population groups include Race/Ethnicity, Sex, Age, Overall, and Grade.",
            "These filters help users look at possible health differences across groups.",
            "High blood pressure among adults.",
            "Diabetes among adults.",
            "Depression among adults.",
            "Life expectancy at birth.",
            "Influenza vaccination among adults.",
            "Mammography use among women aged 50 to 74 years.",
        ],
    ),
    (
        "Project Requirements and Goal",
        [
            "Literature review: CDC CDI background and purpose.",
            "Design: simple Shiny app with filters and tabs.",
            "Data collection: CSV downloaded from Data.gov.",
            "Data analysis: compare indicators by state, year, and group.",
            "Data presentation: Shiny app and PowerPoint presentation.",
            "Create a Shiny app for exploring chronic disease indicators.",
            "Let users filter by topic, question, year, value type, and population group.",
            "Show clear charts and tables that support basic public health analysis.",
            "Keep the product simple enough for a class presentation but useful enough to explore real data.",
        ],
    ),
    (
        "What the Application Does and Design",
        [
            "The app lets users choose one chronic disease indicator at a time.",
            "Users can compare locations, view a map, look at trends, and compare population groups.",
            "Users should expect an exploratory tool, not a prediction model.",
            "The app is useful for quickly finding patterns before doing deeper statistical analysis.",
            "Sidebar filters control the selected topic, question, value type, year, and group.",
            "Tabs keep the app organized and easy to use.",
            "Dropdowns update based on valid data choices.",
            "The design stays focused on the final project instructions.",
            "This prevents users from selecting combinations that do not exist in the dataset.",
        ],
    ),
    (
        "Data Collection, Preparation, and Analysis",
        [
            "The CSV file was downloaded from Data.gov.",
            "Keep the columns needed for the app.",
            "Convert values and confidence limits to numeric fields.",
            "Remove rows without numeric data values for charts.",
            "Save a cleaned RDS file so the app loads faster.",
            "Keep the raw CSV out of GitHub because it is large, but keep the script that recreates the clean data.",
            "The analysis uses filtering, grouping, summarizing, and visualization.",
            "The app compares selected indicators across locations.",
            "The app shows average trends over time.",
            "The app compares values across available population groups.",
            "The app uses the same selected indicator across charts so the story stays consistent.",
        ],
    ),
    (
        "Data Presentation and Visualizations",
        [
            "Overview tab: basic dataset summary.",
            "State Comparison tab: top locations for the selected indicator.",
            "Map tab: selected indicator values shown on a U.S. map.",
            "Trend tab: average values over time.",
            "Population Groups tab: group comparison chart.",
            "Data tab: searchable filtered data table.",
            "The bar chart ranks locations for the selected indicator.",
            "This helps identify states or territories with higher values.",
            "Users can change the topic, question, year, and group.",
            "The chart focuses on the top 25 locations so the result is readable.",
        ],
    ),
    (
        "Map, Trend, and Population Group Views",
        [
            "The map shows selected indicator values across U.S. states.",
            "Darker colors show higher values for the selected measure.",
            "This helps users see geographic patterns quickly.",
            "The map is useful when state location matters more than ranking alone.",
            "The line chart shows the average value over years for the selected indicator.",
            "This helps show whether the indicator is increasing, decreasing, or staying similar.",
            "The trend view summarizes all available locations for the current selection.",
            "The bar chart compares average values across groups such as sex, age, or race and ethnicity.",
            "This helps show possible differences between groups.",
            "This view supports the project story about public health differences across populations.",
        ],
    ),
    (
        "Insights and Example Findings",
        [
            "Users can see which locations have higher values for a selected indicator.",
            "Users can see whether an indicator changes across available years.",
            "Users can see whether population groups differ for the same indicator.",
            "These insights can support public health discussion and planning.",
            "The same app can be reused for many indicators because the controls are flexible.",
            "A high state value in the bar chart can guide where to look more closely.",
            "The map can show whether high values are clustered in a region or scattered across the country.",
            "The trend chart can show whether average values improved or worsened over available years.",
            "The population group chart can show whether one group has higher average values than another.",
        ],
    ),
    (
        "Visualization Principles and Story",
        [
            "Use chart types that match the question.",
            "Keep labels simple and readable.",
            "Use filters so users can focus on one question at a time.",
            "Avoid unnecessary visual clutter.",
            "Use consistent controls so users can compare the same indicator across tabs.",
            "Chronic disease indicators are not the same everywhere.",
            "The app helps users compare states, years, and population groups.",
            "This can support public health discussion and planning.",
            "The story is about turning a large public dataset into a small, usable decision-support tool.",
        ],
    ),
    (
        "Limitations and Links",
        [
            "Some indicators have missing values or footnotes.",
            "Not every question is available for every year or group.",
            "The app shows patterns, but it does not prove causes.",
            "The app uses averages for trend and group summaries, so detailed state-level variation should still be reviewed in the data table.",
            f"GitHub repository: {GITHUB_LINK}",
            f"Product Development: {GITHUB_LINK}",
            f"Data source: {DATA_LINK}",
            f"CDC CDI background: {CDC_LINK}",
        ],
    ),
]

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

for index, (title, bullets) in enumerate(slides):
    if index == 0:
        layout = prs.slide_layouts[0]
        slide = prs.slides.add_slide(layout)
        slide.shapes.title.text = title
        subtitle = slide.placeholders[1]
        subtitle.text = "\n".join(bullets)
    else:
        layout = prs.slide_layouts[1]
        slide = prs.slides.add_slide(layout)
        slide.shapes.title.text = title
        body = slide.placeholders[1]
        frame = body.text_frame
        frame.clear()
        for i, bullet in enumerate(bullets):
            paragraph = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
            paragraph.text = bullet
            paragraph.level = 0
            paragraph.font.size = Pt(16)

    slide.shapes.title.text_frame.paragraphs[0].font.size = Pt(36)
    slide.shapes.title.text_frame.paragraphs[0].font.bold = True

prs.save(OUTPUT_FILE)
print(f"Created {OUTPUT_FILE}")
