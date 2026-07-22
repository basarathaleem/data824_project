from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

TITLE = "U.S. Chronic Disease Indicators Explorer"
GITHUB_LINK = "https://github.com/basarathaleem/data824_project"
DATA_LINK = "https://catalog.data.gov/dataset/u-s-chronic-disease-indicators"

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
        "Background",
        [
            "Chronic diseases are important public health problems in the United States.",
            "The burden can be different by state, year, and population group.",
            "A simple app can make the CDC data easier to explore.",
        ],
    ),
    (
        "Data Source",
        [
            "Source: CDC U.S. Chronic Disease Indicators from Data.gov.",
            "Local file: data.csv.",
            "The file has 398,793 rows, 19 topics, 108 questions, 55 locations, and years from 2015 to 2023.",
            DATA_LINK,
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
        "App Features",
        [
            "Overview of the dataset.",
            "State comparison chart.",
            "Trend over time chart.",
            "Population group comparison.",
            "Searchable data table.",
        ],
    ),
    (
        "Data Preparation",
        [
            "Keep the columns needed for the app.",
            "Convert values and confidence limits to numeric fields.",
            "Remove rows without numeric data values for charts.",
            "Save a cleaned RDS file so the app loads faster.",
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
        "Visualization 2: Trend Over Time",
        [
            "The line chart shows the average value over years for the selected indicator.",
            "This helps show whether the indicator is increasing, decreasing, or staying similar.",
        ],
    ),
    (
        "Visualization 3: Population Groups",
        [
            "The boxplot compares values across groups such as sex, age, or race and ethnicity.",
            "This helps show possible differences between groups.",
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
            "Product Development: Shiny app files are included in the repository.",
            f"Data source: {DATA_LINK}",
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

prs.save("presentation/capstone_presentation.pptx")
print("Created presentation/capstone_presentation.pptx")
