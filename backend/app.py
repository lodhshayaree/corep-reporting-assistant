import re
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi import Body

from schema import CorepRequest
from validator import validate
from rag import retrieve

from openpyxl import Workbook
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet

app = FastAPI(title="COREP Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------
# calculation
# -----------------------
def extract(text, key):
    m = re.search(rf"£?(\d+)\s*m.*{key}", text, re.I)
    return int(m.group(1)) if m else 0


def calculate(s):
    cet1 = extract(s, "Common Equity Tier 1")
    at1 = extract(s, "Additional Tier 1")
    t2 = extract(s, "Tier 2")

    total = cet1 + at1 + t2

    return cet1, at1, t2, total


# -----------------------
# API
# -----------------------
@app.post("/generate")
def generate(req: CorepRequest):
    cet1, at1, t2, total = calculate(req.scenario)

    return {
        "CET1": cet1,
        "AT1": at1,
        "Tier2": t2,
        "TotalOwnFunds": total,
        "rules_used": retrieve(req.question),
        "validation_errors": validate({
            "CET1": cet1,
            "AT1": at1,
            "Tier2": t2,
            "TotalOwnFunds": total
        })
    }


# -----------------------
# Excel Export
# -----------------------
@app.post("/export/excel")
def export_excel(data: dict = Body(...)):
    from openpyxl import Workbook
    from fastapi.responses import FileResponse

    template = data.get("template", {})

    wb = Workbook()
    ws = wb.active
    ws.title = "COREP"

    ws.append(["Field", "Value"])

    for k, v in template.items():
        ws.append([k, v])

    path = "corep_report.xlsx"
    wb.save(path)

    return FileResponse(
        path,
        filename="corep_report.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
# -----------------------
# PDF Export
# -----------------------
@app.post("/export/pdf")
def export_pdf(data: dict = Body(...)):
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet
    from fastapi.responses import FileResponse

    template = data.get("template", {})

    path = "corep_report.pdf"

    styles = getSampleStyleSheet()
    elements = []

    doc = SimpleDocTemplate(path)

    elements.append(Paragraph("COREP Report", styles["Heading1"]))
    elements.append(Spacer(1, 20))

    for k, v in template.items():
        elements.append(Paragraph(f"{k}: {v}", styles["BodyText"]))

    doc.build(elements)

    return FileResponse(path, filename="corep_report.pdf")
