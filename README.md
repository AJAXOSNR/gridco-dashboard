# GRIDCo Project Dashboard (Streamlit)

A modern, dynamic web dashboard for GRIDCo Power Transmission projects.
Inspired by your reference web-app design, built entirely in Python with Streamlit.

## ✨ What you get

- **Dashboard page** with 5 colored KPI cards, project list with progress bars + status pills, and 4 live charts
- **5 slicers on the dashboard** (Region, Status, Contractor, Category, Phase) — all KPIs, charts, and the project list filter together when you click any slicer
- **Project Manager page** — create new projects or update existing ones. Every new project appears on the dashboard instantly
- **Weekly Updates page** — log weekly progress per project. The dashboard reflects the new progress immediately
- **Risks** and **Delays** pages for tracking issues
- **Data persists** in `gridco_data.xlsx` so your inputs survive restarts
- **Mobile-responsive**, works on tablets

## 🚀 Run locally (3 steps)

```bash
# 1. Install dependencies (one time)
pip install -r requirements.txt

# 2. Run the app
streamlit run app.py

# 3. Browser opens at http://localhost:8501 automatically
```

That's it. No accounts, no setup, no cloud.

## ☁️ Deploy free to the internet (5 minutes)

1. Put `app.py` and `requirements.txt` in a GitHub repo (private is fine)
2. Go to https://streamlit.io/cloud → Sign in with GitHub
3. Click **New app** → pick your repo → **Deploy**
4. Get a public URL (e.g. `yourapp.streamlit.app`) to share with your team

## 🧪 How everything stays in sync

The dashboard, KPIs, charts, and project list all read from the **same in-memory dataframe**.

- When you create a new project → the projects table grows by 1 → the dashboard's KPI counter, project list, and charts all reflect it instantly.
- When you log a weekly update → the project's progress field updates → the percentage shown on the dashboard, the data bar, and the average-progress KPI all change together.
- When you adjust a slicer → only that view filters; the underlying data is untouched.

Data is auto-saved to `gridco_data.xlsx` every time you submit. You can open this file in Excel if you want to inspect or bulk-edit.

## 🐛 Troubleshooting

| Issue | Fix |
|---|---|
| "ModuleNotFoundError: streamlit" | Run `pip install -r requirements.txt` |
| Browser doesn't open | Manually visit http://localhost:8501 |
| Changes don't appear | Click the menu (top right) → "Rerun" |
| Excel file locked | Close Excel before saving from the app |
