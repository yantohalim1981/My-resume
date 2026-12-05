import streamlit as st
from PIL import Image
from pathlib import Path

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="Your Name | Resume",
    page_icon="📄",
    layout="wide"
)

# -----------------------------
# PATH SETTINGS
# -----------------------------
current_dir = Path(__file__).parent if "__file__" in locals() else Path.cwd()

profile_pic_path = current_dir / "profile_photo.jpg"
resume_file_path = current_dir / "resume.pdf"

# -----------------------------
# PERSONAL INFORMATION
# Replace the sample details below
# -----------------------------
NAME = "Yanto Halim"
ROLE = "ACMV/HVAC Engineer"
LOCATION = "Singapore"
EMAIL = "yanto9898@gmail.com"
PHONE = "+65 9236 0888"
LINKEDIN = "https://www.linkedin.com/in/yourprofile"
GITHUB = "#"
WEBSITE = "#"

ABOUT_ME = """
Mechanical Engineer with over 15 years of experience in ACMV/HVAC system engineering, project management, and
technical sales across Singapore and Southeast Asia. Proven expertise in HVAC system design, load calculations, and
commissioning for large-scale commercial, industrial, and government projects. Strong track record in managing
multidisciplinary teams, winning government tenders, and delivering compliant, high-performance HVAC solutions. Familiar
with BCA, NEA, and SGBC regulatory frameworks.
"""

# -----------------------------
# SKILLS
# Edit based on your profile
# -----------------------------
TECHNICAL_SKILLS = [
    "Cooling Load Calculation",
    "HVAC / ACMV system design",
    "Chiller plant, AHU, FCU, VRV/VRF system selection",
    "Microsoft Excel",
    "PowerPoint"
   
]

PROFESSIONAL_SKILLS = [
    "Communication",
    "Problem Solving",
    "Team Collaboration",
    "Time Management",
    "Leadership",
    "Customer Service"
]

LANGUAGES = [
    "English",
    "Mandarin",
    "Malay"

]

# -----------------------------
# WORK EXPERIENCE
# -----------------------------
EXPERIENCE = [
    {
        "title": "Business Development Manager",
        "company": "Halim Brother's Pte Ltd",
        "location": "Singapore",
        "period": "Jun 2020 - Mar 2026",
        "details": [
            "Led business development for government and state-linked commodity contracts (coal and nickel) across Southeast Asia",
            "Developed and executed go-to-market strategies for government tenders — including RFP responses, technical proposals, and commercial presentations",
            "Cultivated long-term institutional relationships with senior government stakeholders to sustain contract pipelines and secure repeat awards."
        ]
    },
    {
        "title": "System Engineer - Consultant Sales",
        "company": "Daikin Airconditioning Singapore Pte Ltd",
        "location": "Singapore",
        "period": "Apr 2012 - Mar 2018",
        "details": [
            "Provided technical consulting on HVAC system design, equipment selection, and specifications (Spec-In) for commercial and institutional projects.",
            "Liased with consultants, architects, and developers on project design briefs, technical compliance, and value- engineering opportunities.",
            "Conducted technical seminars and product training sessions across five markets; prepared competitive bidding strategies to improve win rates.",
            "Managed technical liaison and after-sales support for key government agencies: NEA, LTA, SMRT, NLB, HDB, and MOE.",
            "Oversaw product registration for NEA Tick Label and SGBC Green Products certification schemes, ensuring full regulatory compliance.",
            "Conducted lobbying and relationship-building activities with technical associations including BCA, SGBC, ASHRAE, IES, and ACES.",
            "Organised industry seminars and institutional outreach programmes with polytechnics and ITE to advance HVAC sector awareness."
        ]
    },
    {
        "title": "Service Engineer",
        "company": "Natural Cool Airconditioning & Engineering Pte Ltd",
        "location": "Singapore",
        "period": "May 2007 - Apr 2012",
        "details": [
            "Managed ACMV service and maintenance contracts for major commercial and government clients; led a team of 40 technicians and 4 supervisors.",
            "Prepared contract proposals, renewal agreements, and scope-of-work documents; resolved service complaints and escalations effectively.",
            "Coordinated with clients, sub-contractors, and suppliers for preventive maintenance, repair, and system improvement works.",
            "Designed and implemented the department's technical training programme; produced monthly performance reports across all service teams.",
            "Led preparation of tender documents, cost estimations, and technical proposals for ACMV service contracts — achieving a strong conversion rate with major public-sector clients.",
            "Successfully secured contracts with: Singapore Polytechnic, SBS Transit (LRT), ExxonMobil (Jurong Island), Keppel Energy, CPF Board, Total Petrochemical, Monetary Authority of Singapore (MAS), Keppel FELS, and National University of Singapore (NUS).",
            "Authored Risk Assessments, Work Instructions, and PPE Checklists across all assigned HVAC systems.",
            "Conducted regular SOP reviews and compliance inspections in line with MOM and industry safety standards."
        ]


    }
]

# -----------------------------
# EDUCATION
# -----------------------------
EDUCATION = [
    {
        "degree": "Bachelor Degree in Mechcanical Engineering",
        "school": "National University of Singapore",
        "period": "2002 - 2005"
    },
    {
        "degree": "Diploma in Mechcanical Engineering",
        "school": "Ngee Ann Polytechnic",
        "period": "1998 - 2001"
    }
]

# -----------------------------
# CERTIFICATIONS
# -----------------------------
CERTIFICATIONS = [
    "Certification for Green Mark Managers (GMM) — BCA — Apr 2017",
    "WSQ - Microsoft Excel and Power Point (2010) - 2016",
    "WSQ - Select VRV Air-Conditioning System - 2012",
    "WSQ - Apply Fundamental Design Principles of Chilled Water System - 2012"
    "Risk Management Course (BizSAFE Level 2 Equivalent) — Mar 2009",
    "Industry Trainer Module — Certificate in Coaching Skills — Dec 2008",
    "ISO 9001:2000 Internal Auditor Training Course — Jul 2008",
    "Building Construction Safety Supervisor Course — Jun 2008",
    "Metal Scaffolding Erector Course — Apr 2009"
]

# -----------------------------
# CUSTOM CSS DESIGN
# -----------------------------
st.markdown("""
<style>
    .stApp {
        background-color: #FFFFFF;
        color: #334155;
        font-family: 'Segoe UI', sans-serif;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        padding-left: 3rem;
        padding-right: 3rem;
        max-width: 1200px;
    }

    h1 {
        color: #0F172A;
        font-size: 42px;
        font-weight: 700;
        margin-bottom: 0.3rem;
    }

    h2 {
        color: #0F172A;
        font-size: 28px;
        font-weight: 650;
        margin-bottom: 1rem;
        margin-top: 0.5rem;
    }

    h3 {
        color: #1E293B;
        font-size: 22px;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }

    p, li, div {
        color: #334155;
        font-size: 16px;
        line-height: 1.7;
    }

    .hero-subtitle {
        font-size: 22px;
        color: #475569;
        font-weight: 500;
        margin-bottom: 1rem;
    }

    .info-line {
        font-size: 16px;
        color: #64748B;
        margin-bottom: 0.4rem;
    }

    .section-card {
    background: #F5F9FF;
    padding: 18px;
    border-radius: 12px;
    margin-bottom: 16px;
    border: 1px solid #DCE8F5;
    box-shadow: 0 2px 6px rgba(37, 99, 235, 0.04);
    }


    .small-text {
        color: #64748B;
        font-size: 15px;
        margin-top: -5px;
        margin-bottom: 10px;
    }

    .tag {
        display: inline-block;
        background-color: #DBEAFE;
        color: #1D4ED8;
        padding: 8px 14px;
        margin: 6px 8px 6px 0;
        border-radius: 999px;
        font-size: 14px;
        font-weight: 500;
        border: 1px solid #BFDBFE;
    }

    .contact-box {
        background-color: #EFF6FF;
        color: #0F172A;
        padding: 32px;
        border-radius: 18px;
        text-align: center;
        border: 1px solid #BFDBFE;
        margin-top: 10px;
    }

    .contact-box a {
        color: #25deeb;
        text-decoration: none;
        font-weight: 600;
    }

    a {
        color: #25deeb;
        text-decoration: none;
    }

    a:hover {
        color: #1D4ED8;
    }

    hr {
        border: none;
        height: 1px;
        background-color: #E2E8F0;
        margin-top: 1.5rem;
        margin-bottom: 1.5rem;
    }

    /* Download button styling */
    div.stDownloadButton > button {
        background-color: #25deeb;
        color: white;
        border: none;
        padding: 0.6rem 1.2rem;
        font-size: 16px;
        font-weight: 600;
        border-radius: 10px;
        transition: all 0.3s ease;
    }

    div.stDownloadButton > button:hover {
        background-color: #1D4ED8;
        color: white;
        border: none;
    }

    div.stDownloadButton > button:focus {
        box-shadow: none;
        outline: none;
    }
</style>
""", unsafe_allow_html=True)
# -----------------------------
# HEADER SECTION
# -----------------------------
col1, col2 = st.columns([1, 2])

with col1:
    st.write("")
    st.write("")
    st.write("")
    st.write("")

    left_space, photo_col, right_space = st.columns([1, 3, 1])

    with photo_col:
        if profile_pic_path.exists():
            image = Image.open(profile_pic_path)
            st.image(image, width=300)
        else:
            st.info("Add your profile photo as 'profile_photo.jpg' in the project folder.")

with col2:
    st.title(NAME)
    st.subheader(ROLE)
    st.write(f"📍 {LOCATION}")
    st.write(f"📧 {EMAIL}")
    st.write(f"📞 {PHONE}")
    st.write(f"🔗 [LinkedIn]({LINKEDIN}) | [GitHub]({GITHUB}) | [Website]({WEBSITE})")

    if resume_file_path.exists():
        with open(resume_file_path, "rb") as pdf_file:
            PDFbyte = pdf_file.read()

        st.download_button(
            label="📄 Download My Resume",
            data=PDFbyte,
            file_name="Your_Name_Resume.pdf",
            mime="application/octet-stream"
        )
    else:
        st.warning("Add your resume PDF named resume.pdf in this folder.")

st.divider()

# -----------------------------
# ABOUT ME
# -----------------------------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.header("About Me")
st.write(ABOUT_ME)
st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# SKILLS
# -----------------------------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.header("Skills")

skill_col1, skill_col2, skill_col3 = st.columns(3)

with skill_col1:
    st.subheader("Technical Skills")
    for skill in TECHNICAL_SKILLS:
        st.markdown(f'<span class="tag">{skill}</span>', unsafe_allow_html=True)

with skill_col2:
    st.subheader("Professional Skills")
    for skill in PROFESSIONAL_SKILLS:
        st.markdown(f'<span class="tag">{skill}</span>', unsafe_allow_html=True)

with skill_col3:
    st.subheader("Languages")
    for language in LANGUAGES:
        st.markdown(f'<span class="tag">{language}</span>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# EXPERIENCE
# -----------------------------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.header("Work Experience")

for job in EXPERIENCE:
    st.subheader(f"{job['title']} | {job['company']}")
    st.markdown(f"<p class='small-text'>{job['location']} | {job['period']}</p>", unsafe_allow_html=True)
    for detail in job["details"]:
        st.write(f"- {detail}")
    st.write("")

st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# EDUCATION
# -----------------------------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.header("Education")

for edu in EDUCATION:
    st.subheader(edu["degree"])
    st.write(f"**{edu['school']}**")
    st.markdown(f"<p class='small-text'>{edu['period']}</p>", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# CERTIFICATIONS
# -----------------------------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.header("Certifications")

for cert in CERTIFICATIONS:
    st.write(f"✅ {cert}")

st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# CONTACT SECTION
# -----------------------------
st.markdown("""
<div class="contact-box">
    <h2 style="color:red;">Let's Connect</h2>
    <p>I am open to job opportunities, collaborations, and professional networking.</p>
    <p>Email: <a href="mailto:your.email@example.com">your.email@example.com</a></p>
    <p>LinkedIn: <a href="https://www.linkedin.com/in/yourprofile">linkedin.com/in/yourprofile</a></p>
</div>
""", unsafe_allow_html=True)
