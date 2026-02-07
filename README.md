# 📊 COREP Reporting Assistant

A simple web application that generates a **COREP Own Funds report** from a banking capital scenario and allows exporting the results to:

✅ Excel (.xlsx)  
✅ PDF (.pdf)

This project was built for academic/assignment purposes to demonstrate:
- FastAPI backend development
- React frontend integration
- File generation (Excel + PDF)
- API communication

---

# 🧰 Tech Stack

## Backend
- Python
- FastAPI
- Uvicorn
- openpyxl (Excel export)
- reportlab (PDF export)

## Frontend
- React (Vite)
- Axios

---

# 🚀 VERY SIMPLE RUN 
## Step 1 — Start Backend
pip install -r requirements.txt
Open terminal:
cd backend
uvicorn main:app --reload
running on http://127.0.0.1:8000

## Step 1 — Start Backend
new terminal
cd frontend
npm install
npm run dev