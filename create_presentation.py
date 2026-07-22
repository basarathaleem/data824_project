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
        "Background and Literature Review",
        [
            "Chronic diseases are important public health problems in the United States.",
            "CDC describes CDI as surveillance data for tracking chronic diseases and risk factors.",
            "Public health professionals, researchers, and policymakers can use CDI data at national and state levels.",
            "The indicators use standardized definitions so places can be compared.",
            CDC_LINK,
        ],
    ),
    (
        "Data Source",
        [
            "Source: CDC U.S. Chronic Disease Indicators from Data.gov.",
            "The data are downloaded as data.csv.",
            "CDI combines estimates from surveys, vital records, and administrative data.",
            "The file has 398,793 rows, 19 topics, 108 questions, 55 locations, and years from 2015 to 2023.",
            DATA_LINK,
        ],
    ),
    (
        "Project Steps Required",
        [
            "Literature review: CDC CDI background and purpose.",
            "Design: simple Shiny app with filters and tabs.",
            "Data collection: CSV downloaded from Data.gov.",
            "Data analysis: compare indicators by state, year, and group.",
            "Data presentation: Shiny app and PowerPoint presentation.",
        ],
    ),
    (
        "Project Goal",
        [
            "Create a Shiny app for exploring chronic disease indicators.",
            "Let users filter by topic, question, year, value type, and population group.",
            "Show clear charts and tables that support basic public health analysis.",
        ],
    ),
    (
        "What the Application Does",
        [
            "The app lets users choose one chronic disease indicator at a time.",
            "Users can compare locations, view a map, look at trends, and compare population groups.",
            "Users should expect an exploratory tool, not a prediction model.",
        ],
    ),
    (
        "Design",
        [
            "Sidebar filters control the selected topic, question, value type, year, and group.",
            "Tabs keep the app organized and easy to use.",
            "Dropdowns update based on valid data choices.",
            "The design stays focused on the final project instructions.",
        ],
    ),
    (
        "Data Collection and Preparation",
        [
            "The CSV file was downloaded from Data.gov.",
            "Keep the columns needed for the app.",
            "Convert values and confidence limits to numeric fields.",
            "Remove rows without numeric data values for charts.",
            "Save a cleaned RDS file so the app loads faster.",
        ],
    ),
    (
        "Data Analysis",
        [
            "The analysis uses filtering, grouping, summarizing, and visualization.",
            "The app compares selected indicators across locations.",
            "The app shows average trends over time.",
            "The app compares values across available population groups.",
        ],
    ),
    (
        "Data Presentation in the App",
        [
            "Overview tab: basic dataset summary.",
            "State Comparison tab: top locations for the selected indicator.",
            "Map tab: selected indicator values shown on a U.S. map.",
            "Trend tab: average values over time.",
            "Population Groups tab: group comparison chart.",
            "Data tab: searchable filtered data table.",
        ],
    ),
    (
        "Visualization 1: State Comparison",
        [
            "The bar chart ranks locations for the selected indicator.",
            "This helps identify states or territories with higher values.",
            "Users can change the topic, question, year, and group.",
        ],
    ),
    (
        "Visualization 2: Map Dashboard",
        [
            "The map shows selected indicator values across U.S. states.",
            "Darker colors show higher values for the selected measure.",
            "This helps users see geographic patterns quickly.",
        ],
    ),
    (
        "Visualization 3: Trend Over Time",
        [
            "The line chart shows the average value over years for the selected indicator.",
            "This helps show whether the indicator is increasing, decreasing, or staying similar.",
        ],
    ),
    (
        "Visualization 4: Population Groups",
        [
            "The bar chart compares average values across groups such as sex, age, or race and ethnicity.",
            "This helps show possible differences between groups.",
        ],
    ),
    (
        "Insights From the App",
        [
            "Users can see which locations have higher values for a selected indicator.",
            "Users can see whether an indicator changes across available years.",
            "Users can see whether population groups differ for the same indicator.",
            "These insights can support public health discussion and planning.",
        ],
    ),
    (
        "Visualization Principles",
        [
            "Use chart types that match the question.",
            "Keep labels simple and readable.",
            "Use filters so users can focus on one question at a time.",
            "Avoid unnecessary visual clutter.",
        ],
    ),
    (
        "Main Story",
        [
            "Chronic disease indicators are not the same everywhere.",
            "The app helps users compare states, years, and population groups.",
            "This can support public health discussion and planning.",
        ],
    ),
    (
        "Limitations",
        [
            "Some indicators have missing values or footnotes.",
            "Not every question is available for every year or group.",
            "The app shows patterns, but it does not prove causes.",
        ],
    ),
    (
        "Links",
        [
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
            paragraph.font.size = Pt(24)

    slide.shapes.title.text_frame.paragraphs[0].font.size = Pt(36)
    slide.shapes.title.text_frame.paragraphs[0].font.bold = True

prs.save(OUTPUT_FILE)
print(f"Created {OUTPUT_FILE}")
