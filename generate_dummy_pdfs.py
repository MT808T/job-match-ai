from reportlab.pdfgen import canvas
import os

def create_pdf(filename, text):
    c = canvas.Canvas(filename)
    y = 800
    for line in text.split('\n'):
        c.drawString(100, y, line)
        y -= 20
    c.save()

resume1_text = """
John Doe
Data Scientist

Experience:
- Senior Data Scientist at Tech Corp (2018-Present)
  - Built predictive models reducing churn by 15%.
  - Deployed models on AWS using Docker.
- Data Analyst at Data Inc (2015-2018)
  - SQL reporting and dashboarding in Tableau.

Skills: Python, SQL, TensorFlow, AWS, Git.
Education: MS in Computer Science.
"""

resume2_text = """
Jane Smith
Graphic Designer

Experience:
- Senior Designer at Creative Studio (2019-Present)
  - Designed marketing materials and logos.
  - Managed client relationships.

Skills: Photoshop, Illustrator, InDesign, HTML/CSS.
Education: BA in Fine Arts.
"""

os.makedirs("data/resumes", exist_ok=True)
create_pdf("data/resumes/resume_john_doe.pdf", resume1_text)
create_pdf("data/resumes/resume_jane_smith.pdf", resume2_text)

print("Dummy PDFs created.")
