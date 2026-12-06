from __future__ import annotations

import json
import streamlit as st
from research import research_competitor
from planner import generate_plan

st.set_page_config(page_title="AI Business Plan Generator", page_icon="📊", layout="wide")

st.title("📊 AI Business Plan Generator")
st.caption("Turn a business idea into a structured plan, supported by public competitor-page research.")

with st.sidebar:
    st.header("How it works")
    st.markdown("1. Describe your business.\n2. Add competitor URLs (optional).\n3. Research public pages.\n4. Generate and download your plan.")
    st.info("Never enter API keys or confidential data into the form. Configure keys in the local .env file.")
    st.caption("Competitor page extraction is limited to public HTML pages and may be incomplete.")

with st.form("business_profile"):
    st.subheader("1. Business profile")
    col1, col2 = st.columns(2)
    with col1:
        business_name = st.text_input("Business name", placeholder="e.g. Green Basket")
        industry = st.text_input("Industry", placeholder="e.g. Sustainable grocery")
        location = st.text_input("Target location", placeholder="e.g. Indore, India")
        audience = st.text_input("Target customers", placeholder="e.g. Urban households")
    with col2:
        budget = st.text_input("Starting budget", placeholder="e.g. INR 5,00,000")
        business_model = st.selectbox("Business model", ["Product sales", "Subscription", "Services", "Marketplace", "Retail", "Other"])
        stage = st.selectbox("Business stage", ["Idea", "Research", "Pre-launch", "Operating"])
        differentiator = st.text_input("Potential differentiator", placeholder="What could make this business stand out?")
    idea = st.text_area("Describe the business idea", height=130, placeholder="What problem do you solve? What do you offer?")
    goals = st.text_area("Goals and constraints (optional)", height=90)
    competitor_urls_text = st.text_area(
        "Competitor website URLs (one per line, optional)",
        height=110,
        placeholder="https://example.com\nhttps://competitor.example",
        help="Only enter public pages you are authorized to access. Up to 5 URLs.",
    )
    submitted = st.form_submit_button("Research and generate business plan", type="primary", use_container_width=True)

if submitted:
    if not business_name.strip() or not industry.strip() or not idea.strip():
        st.error("Please enter a business name, industry, and business idea.")
        st.stop()
    urls = [line.strip() for line in competitor_urls_text.splitlines() if line.strip()]
    if len(urls) > 5:
        st.error("Please provide no more than 5 competitor URLs.")
        st.stop()
    profile = {
        "business_name": business_name.strip(),
        "industry": industry.strip(),
        "location": location.strip(),
        "audience": audience.strip(),
        "budget": budget.strip(),
        "business_model": business_model,
        "stage": stage,
        "differentiator": differentiator.strip(),
        "idea": idea.strip(),
        "goals": goals.strip(),
    }
    with st.spinner("Researching public competitor pages..."):
        research = [research_competitor(url).to_dict() for url in urls]
    st.session_state["profile"] = profile
    st.session_state["research"] = research
    with st.spinner("Drafting your business plan..."):
        plan, mode = generate_plan(profile, research)
    st.session_state["plan"] = plan
    st.session_state["mode"] = mode

if "plan" in st.session_state:
    st.divider()
    st.subheader("2. Competitor research")
    st.caption("Research results are page extracts, not independently verified market facts.")
    for item in st.session_state.get("research", []):
        with st.expander(f"{item.get('title') or item['url']} — {item['status']}"):
            st.write(item.get("description") or item.get("error") or "No meta description found.")
            if item.get("headings"):
                st.write("**Page headings:** " + " · ".join(item["headings"]))
            if item.get("excerpt"):
                st.write(item["excerpt"][:1800])
            st.markdown(f"[Open source page]({item['url']})")
    st.subheader("3. Generated business plan")
    st.caption(st.session_state.get("mode", ""))
    st.markdown(st.session_state["plan"])
    st.download_button(
        "⬇️ Download business plan (Markdown)",
        data=st.session_state["plan"],
        file_name="business-plan.md",
        mime="text/markdown",
        use_container_width=True,
    )
    with st.expander("View research data (JSON)"):
        st.code(json.dumps(st.session_state.get("research", []), indent=2), language="json")
