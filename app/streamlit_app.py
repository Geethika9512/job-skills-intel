"""Streamlit UI: demand dashboard + resume matcher.

Run:  streamlit run app/streamlit_app.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import sys
from pathlib import Path

import duckdb
import plotly.express as px
import streamlit as st

from jsi.analytics import co_occurrence, monthly_trend, top_skills
from jsi.matcher import match
from jsi.resume_parser import extract_resume_text
from jsi.skills import SkillExtractor

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


st.set_page_config(page_title="Job Market Skills Intelligence", layout="wide")


@st.cache_resource
def get_con():
    return duckdb.connect("data/jsi.duckdb", read_only=True)


@st.cache_resource
def get_extractor():
    return SkillExtractor()


con = get_con().cursor()
tab_demand, tab_match = st.tabs(["Skill demand", "Resume matcher"])

with tab_demand:
    roles = ["All"] + con.execute("SELECT DISTINCT role FROM jobs ORDER BY 1").df().role.tolist()
    cities = ["All"] + con.execute("SELECT DISTINCT city FROM jobs ORDER BY 1").df().city.tolist()
    c1, c2, c3 = st.columns(3)
    role = c1.selectbox("Role", roles)
    city = c2.selectbox("City", cities)
    n = c3.slider("Top N skills", 5, 30, 15)

    top = top_skills(con, None if role == "All" else role, None if city == "All" else city, n)
    total = con.execute("SELECT COUNT(*) FROM jobs").fetchone()[0]
    st.metric("Postings in database", f"{total:,}")
    fig = px.bar(top.sort_values("pct_of_postings"), x="pct_of_postings", y="skill",
                 color="category", orientation="h",
                 labels={"pct_of_postings": "% of postings", "skill": ""})
    st.plotly_chart(fig, use_container_width=True)

    picked = st.multiselect("Trend for skills", top.skill.tolist(), default=top.skill.tolist()[:3])
    if picked:
        trend = monthly_trend(con, picked)
        st.plotly_chart(px.line(trend, x="month", y="pct", color="skill", markers=True,
                                labels={"pct": "% of postings"}), use_container_width=True)

    st.subheader("Skills that appear together")
    st.dataframe(co_occurrence(con, min_count=5).head(20), use_container_width=True)

with tab_match:
    st.write("Upload a resume (PDF or TXT) and paste a job description.")

    up = st.file_uploader("Resume", type=["pdf", "txt"])
    jd = st.text_area("Job description", height=200)

    if st.button("Score match", disabled=not (up and jd)):

        if up.name.lower().endswith(".pdf"):
            try:
                cv_text = extract_resume_text(up)
            except ValueError as e:
                st.error(str(e))
                st.stop()
        else:
            cv_text = up.read().decode("utf-8", errors="ignore")

        if not cv_text.strip():
            st.error("No readable text found in the uploaded resume.")
            st.stop()

        extractor = get_extractor()
        r = match(cv_text, jd, extractor)

        a, b, c = st.columns(3)
        a.metric("Fit score", f"{r.score}/100")
        b.metric("Skill coverage", f"{r.skill_coverage}%")
        c.metric("Text similarity", f"{r.text_similarity}%")

        st.success("Matched: " + (", ".join(r.matched) or "none"))
        st.warning("Missing: " + (", ".join(r.missing) or "none"))