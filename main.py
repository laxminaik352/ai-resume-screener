import streamlit as st
from agent import analyze_resume

st.set_page_config(page_title="AI Resume Screener", page_icon="📄", layout="wide")

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');


/* ---------- Global Font ---------- */

html, body, [class*="css"]{
    font-family:'Poppins',sans-serif;
}


/* ---------- Main Background ---------- */

.stApp{

 background:
linear-gradient(
    90deg,
    #2563eb,
    #38bdf8,
    #60a5fa
);


/* ---------- Animated Border ---------- */

.stApp::before{

    content:"";

    position:fixed;

    inset:0;

padding:3px;
    background:
    linear-gradient(
        90deg,
        #38bdf8,
        #8b5cf6,
        #ec4899,
        #22c55e,
        #38bdf8
    );

    background-size:400% 400%;

    animation:borderMove 8s linear infinite;


    -webkit-mask:
    linear-gradient(#fff 0 0) content-box,
    linear-gradient(#fff 0 0);

    -webkit-mask-composite:xor;

    pointer-events:none;

    z-index:999;

}


@keyframes borderMove{

0%{
background-position:0% 50%;
}

50%{
background-position:100% 50%;
}

100%{
background-position:0% 50%;
}

}


/* ---------- Main Container ---------- */

.block-container{

    background:
    rgba(219,234,254,0.25);

    backdrop-filter:blur(20px);

    padding:40px;

    border-radius:25px;

    margin-top:25px;

    margin-bottom:25px;

    box-shadow:
    0 20px 50px rgba(15,23,42,.25);

    border:
    1px solid rgba(125,211,252,0.5);

}


/* ---------- Title ---------- */

.title{

    font-size:46px;

    font-weight:800;

    text-align:center;

    color:#ffffff;

}


.subtitle{

    font-size:18px;

    text-align:center;

    color:#cbd5e1;

    margin-bottom:35px;

}


/* ---------- Cards ---------- */

.card{

    background:
    rgba(255,255,255,0.12);

    backdrop-filter:blur(12px);

    padding:25px;

    border-radius:20px;

    border:
    1px solid rgba(255,255,255,0.25);

    box-shadow:
    0 15px 35px rgba(0,0,0,.25);

    transition:.3s;

    color:#000000;

}


.card:hover{

    transform:translateY(-6px);

    border-color:#38bdf8;

    box-shadow:
    0 25px 50px rgba(56,189,248,.25);

}


/* ---------- File Upload ---------- */

[data-testid="stFileUploader"]{

    background:
    rgba(255,255,255,0.1);

    border:
    3px dashed #38bdf8;

    border-radius:18px;

    padding:20px;

}


/* File uploader text */

[data-testid="stFileUploader"] * {

    color:#000000 !important;

}



/* ---------- Text Area ---------- */

textarea{

    background:#ffffff !important;

    color:#000000 !important;

    border-radius:15px !important;

    border:
    2px solid #64748b !important;

}


textarea::placeholder{

    color:#555555 !important;

}


textarea:focus{

    border:
    2px solid #38bdf8 !important;

}



/* ---------- Button ---------- */

.stButton>button{

    width:100%;

    height:60px;

    font-size:18px;

    font-weight:700;

    border:none;

    border-radius:15px;

    background:
    linear-gradient(
        90deg,
        #7c3aed,
        #2563eb
    );

    color:white;

    transition:.3s;

}


.stButton>button:hover{

    transform:scale(1.03);

    box-shadow:
    0 15px 35px rgba(124,58,237,.5);

}



/* ---------- Skill Tags ---------- */

.skill{

    display:inline-block;

    padding:8px 16px;

    margin:5px;

    background:#0ea5e9;

    color:white !important;

    border-radius:25px;

    font-weight:600;

}



.missing{

    display:inline-block;

    padding:8px 16px;

    margin:5px;

    background:#ef4444;

    color:white !important;

    border-radius:25px;

    font-weight:600;

}



/* ---------- Recommendation ---------- */

.rec{

    background:
    rgba(34,197,94,.15);

    padding:14px;

    margin:10px 0;

    border-left:
    6px solid #22c55e;

    border-radius:12px;

    color:#000000 !important;

}



/* ---------- Normal Text ---------- */

label,
.stMarkdown,
p,
span,
div[data-testid="stMarkdownContainer"] {

    color:#000000 !important;

}


/* ---------- Keep Headings White ---------- */

.title,
h1,
h2,
h3,
h4 {

    color:#ffffff !important;

}


/* ---------- Metric ---------- */

[data-testid="stMetricValue"]{

    color:#000000 !important;

}


[data-testid="stMetricLabel"]{

    color:#000000 !important;

}


/* ---------- Alert Boxes ---------- */

[data-testid="stAlert"]{

    color:#000000 !important;

}


</style>

""", unsafe_allow_html=True)
st.markdown("<div class='title'>📄 AI Resume Screener</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Upload your resume and compare it against a Job Description using AI.</div>", unsafe_allow_html=True)

c1,c2=st.columns(2)
c1,c2=st.columns(2)

with c1:
    st.markdown("""
    <div class='card'>
    <h4>📁 Upload Resume</h4>
    """, unsafe_allow_html=True)

    resume = st.file_uploader(
        "Upload Resume",
        type=["pdf","png","jpg","jpeg"],
        label_visibility="collapsed"
    )

    st.markdown("</div>", unsafe_allow_html=True)


with c2:
    st.markdown("""
    <div class='card'>
    <h4>💼 Job Description</h4>
    """, unsafe_allow_html=True)

    jd = st.text_area(
        "Job Description",
        height=220,
        placeholder="Paste the Job Description here...",
        label_visibility="collapsed"
    )

    st.markdown("</div>", unsafe_allow_html=True)

if st.button("🚀 Analyze Resume"):
    if not (resume and jd):
        st.warning("Please upload a resume and enter the job description.")
    else:
        with st.spinner("Analyzing Resume..."):
            result=analyze_resume(resume,jd)
        st.success("Analysis Complete!")
        a,b=st.columns([2,1])
        with a:
            st.info(result["name"])
        with b:
            st.metric("Resume Match",f'{result["match"]}%')
        st.progress(result["match"]/100)
        st.subheader(result["status"])
        x,y=st.columns(2)
        with x:
            st.markdown("### ✅ Matching Skills")
            for s in result["matching_skills"]:
                st.markdown(f"<span class='skill'>{s}</span>",unsafe_allow_html=True)
        with y:
            st.markdown("### ❌ Missing Skills")
            for s in result["missing_skills"]:
                st.markdown(f"<span class='missing'>{s}</span>",unsafe_allow_html=True)
        st.subheader("📌 Verdict")
        st.info(result["verdict"])
        st.subheader("📝 Reason")
        st.warning(result["reason"])
        st.subheader("💡 Recommendations")
        recs=[]
        if "Python" in result["missing_skills"]: recs.append("Learn Python Programming.")
        if "Machine Learning" in result["missing_skills"]: recs.append("Build Machine Learning Projects.")
        if "Deep Learning" in result["missing_skills"]: recs.append("Learn Deep Learning.")
        if "Git" in result["missing_skills"]: recs.append("Learn Git & GitHub.")
        recs += ["Add real-world projects.","Include certifications.","Improve resume formatting.","Quantify achievements."]
        for r in recs:
            st.markdown(f"<div class='rec'>✅ {r}</div>",unsafe_allow_html=True)
        st.success(f"Overall Resume Match: {result['match']}%")