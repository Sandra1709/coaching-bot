"""Creates the made-up sample brochure used by the demo."""
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

PAGES = [
    ["Sunrise Coaching Centre (sample, fictional)",
     "Courses offered",
     "We teach Maths and Science for classes 8 to 10.",
     "We teach Physics, Chemistry and Maths for classes 11 and 12.",
     "A spoken English course runs for 3 months.",
     "Each batch has a maximum of 25 students."],
    ["Fees",
     "Classes 8 to 10: Rs 1,500 per month.",
     "Classes 11 and 12: Rs 2,500 per month.",
     "Spoken English: Rs 4,000 for the full course.",
     "Admission fee: Rs 500, paid once.",
     "Siblings get a 10 percent discount on monthly fees."],
    ["Timings",
     "Classes 8 to 10: Monday to Friday, 5 pm to 7 pm.",
     "Classes 11 and 12: Monday to Saturday, 7 am to 9 am.",
     "Spoken English: Saturday and Sunday, 10 am to 12 noon.",
     "The office is open from 9 am to 8 pm. Sunday is a holiday for the office."],
    ["Admission and contact",
     "Admission needs the last mark sheet and two passport size photos.",
     "A free demo class is available for every new student.",
     "Tests are held every second Saturday and results are shared with parents.",
     "Fees once paid are not refunded after 7 days.",
     "Visit the front desk to register."],
]

pdf = canvas.Canvas("data/brochure.pdf", pagesize=A4)
for lines in PAGES:
    y = 780
    for line in lines:
        pdf.drawString(60, y, line)
        y -= 24
    pdf.showPage()
pdf.save()
