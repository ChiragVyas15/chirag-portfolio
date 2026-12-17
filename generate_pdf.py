from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_RIGHT


def build_pdf(filename="Chirag_Vyas_Resume.pdf"):
    """Generate a single-page ATS-friendly resume PDF matching Chirag Vyas's latest profile."""
    left_right_margin = 22
    top_bottom_margin = 16

    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=left_right_margin,
        rightMargin=left_right_margin,
        topMargin=top_bottom_margin,
        bottomMargin=top_bottom_margin,
    )

    story = []

    PRIMARY = colors.HexColor("#0F2942")
    SECONDARY = colors.HexColor("#1E56A0")
    TEXT_DARK = colors.HexColor("#1A202C")
    TEXT_MUTED = colors.HexColor("#4A5568")
    LINE_COLOR = colors.HexColor("#CBD5E0")

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=17.5,
        leading=19.5,
        textColor=PRIMARY,
        alignment=TA_CENTER,
    )

    subtitle_style = ParagraphStyle(
        "DocSubTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9.2,
        leading=11,
        textColor=SECONDARY,
        alignment=TA_CENTER,
    )

    contact_style = ParagraphStyle(
        "ContactText",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.0,
        leading=10.2,
        textColor=TEXT_DARK,
        alignment=TA_CENTER,
    )

    section_heading = ParagraphStyle(
        "SectionHeading",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9.4,
        leading=11.5,
        textColor=PRIMARY,
        spaceBefore=0,
        spaceAfter=0,
    )

    body_bold = ParagraphStyle(
        "BodyBold",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.4,
        leading=10.6,
        textColor=TEXT_DARK,
    )

    body_regular = ParagraphStyle(
        "BodyRegular",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.0,
        leading=10.2,
        textColor=TEXT_DARK,
        spaceAfter=1.5,
    )

    bullet_style = ParagraphStyle(
        "BulletText",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7.9,
        leading=9.9,
        textColor=TEXT_DARK,
        leftIndent=8,
        spaceAfter=1.2,
    )

    right_align_date = ParagraphStyle(
        "RightDate",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.0,
        leading=10.2,
        textColor=TEXT_MUTED,
        alignment=TA_RIGHT,
    )

    table_header = ParagraphStyle(
        "TableHeader",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=7.9,
        leading=9.8,
        textColor=PRIMARY,
    )

    table_cell = ParagraphStyle(
        "TableCell",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7.9,
        leading=9.8,
        textColor=TEXT_DARK,
    )

    table_cell_center = ParagraphStyle(
        "TableCellCenter",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7.9,
        leading=9.8,
        textColor=TEXT_DARK,
        alignment=TA_CENTER,
    )

    def add_section_header(title):
        p = Paragraph(title.upper(), section_heading)
        hr = HRFlowable(width="100%", thickness=0.75, color=PRIMARY, spaceBefore=1, spaceAfter=2.5)
        story.append(Spacer(1, 2.5))
        story.append(p)
        story.append(hr)

    # HEADER
    story.append(Paragraph("CHIRAG VYAS", title_style))
    story.append(Spacer(1, 1))
    story.append(
        Paragraph(
            "M.Tech in Artificial Intelligence &amp; Data Science | Aspiring Machine Learning Engineer / Data Scientist",
            subtitle_style,
        )
    )
    story.append(Spacer(1, 2))

    contact_line = (
        '<a href="mailto:chiragvyas2705@gmail.com"><font color="#1E56A0"><u>chiragvyas2705@gmail.com</u></font></a> &nbsp;|&nbsp; '
        "+91 6376541865 &nbsp;|&nbsp; "
        "IIIT Kota, Rajasthan &nbsp;|&nbsp; "
        '<a href="https://www.linkedin.com/in/chiragvyass/"><font color="#1E56A0"><u>linkedin.com/in/chiragvyass</u></font></a> &nbsp;|&nbsp; '
        '<a href="https://github.com/ChiragVyas15"><font color="#1E56A0"><u>github.com/ChiragVyas15</u></font></a>'
    )
    story.append(Paragraph(contact_line, contact_style))
    story.append(Spacer(1, 2))

    # CAREER OBJECTIVE
    add_section_header("Career Objective")
    story.append(
        Paragraph(
            "Machine Learning Engineer / Data Scientist role applying hands-on ML, deep learning, NLP and RAG/LLM experience, "
            "and shipping models as FastAPI services in Docker containers, to build production-grade, data-driven solutions.",
            body_regular,
        )
    )

    # ACADEMIC DETAILS
    add_section_header("Academic Details")
    acad_data = [
        [
            Paragraph("<b>Degree / Program</b>", table_header),
            Paragraph("<b>Institute / University</b>", table_header),
            Paragraph("<b>Year</b>", table_header),
            Paragraph("<b>CGPA / %</b>", table_header),
        ],
        [
            Paragraph("M.Tech (AI &amp; Data Science)", table_cell),
            Paragraph("IIIT Kota, Rajasthan", table_cell),
            Paragraph("2025 – Present", table_cell_center),
            Paragraph("Pursuing", table_cell_center),
        ],
        [
            Paragraph("B.E. (Electronics &amp; Comm.)", table_cell),
            Paragraph("M.B.M. University, Jodhpur", table_cell),
            Paragraph("2020 – 2024", table_cell_center),
            Paragraph("8.00 / 10", table_cell_center),
        ],
        [
            Paragraph("Class XII (RBSE)", table_cell),
            Paragraph("Apex Senior Secondary School, Jodhpur", table_cell),
            Paragraph("2019 – 2020", table_cell_center),
            Paragraph("87.40 %", table_cell_center),
        ],
        [
            Paragraph("Class X (RBSE)", table_cell),
            Paragraph("A.V.M. Senior Secondary School", table_cell),
            Paragraph("2017 – 2018", table_cell_center),
            Paragraph("91 %", table_cell_center),
        ],
    ]

    acad_table = Table(acad_data, colWidths=[150, 240, 90, 88])
    acad_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F0F4F8")),
                ("TEXTCOLOR", (0, 0), (-1, 0), PRIMARY),
                ("ALIGN", (0, 0), (-1, -1), "LEFT"),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 1.8),
                ("TOPPADDING", (0, 0), (-1, -1), 1.8),
                ("GRID", (0, 0), (-1, -1), 0.5, LINE_COLOR),
            ]
        )
    )
    story.append(acad_table)

    # EXPERIENCE & RESEARCH
    add_section_header("Experience & Research")

    exp1_left = Paragraph("<b>Teaching Assistant, AI &amp; Data Science Lab</b> | IIIT Kota", body_bold)
    exp1_right = Paragraph("2025 – Present", right_align_date)
    t_exp1 = Table([[exp1_left, exp1_right]], colWidths=[430, 138])
    t_exp1.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("PADDING", (0, 0), (-1, -1), 0)]))
    story.append(t_exp1)
    story.append(
        Paragraph(
            "• Conduct lab sessions for M.Tech AI &amp; DS students, guiding PyTorch/TensorFlow experiments, debugging, data preprocessing and evaluation workflows.",
            bullet_style,
        )
    )

    exp2_left = Paragraph("<b>Mentor, Coding &amp; DSA Program</b> | GeeksforGeeks (GFG) Student Chapter", body_bold)
    exp2_right = Paragraph("2024 – Present", right_align_date)
    t_exp2 = Table([[exp2_left, exp2_right]], colWidths=[430, 138])
    t_exp2.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("PADDING", (0, 0), (-1, -1), 0)]))
    story.append(t_exp2)
    story.append(
        Paragraph(
            "• Mentored 100+ students in DSA and competitive programming through doubt-clearing sessions, live code reviews and mock technical assessments.",
            bullet_style,
        )
    )

    res_left = Paragraph("<b>Research Scholar, Ongoing Publications</b> | IIIT Kota", body_bold)
    res_right = Paragraph("2025 – Present", right_align_date)
    t_res = Table([[res_left, res_right]], colWidths=[430, 138])
    t_res.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("PADDING", (0, 0), (-1, -1), 0)]))
    story.append(t_res)
    story.append(
        Paragraph(
            "• <b>Paper 1, Hybrid Supervised &amp; Unsupervised Model:</b> combining clustering/autoencoder representation learning with supervised classifiers to improve accuracy and anomaly detection.",
            bullet_style,
        )
    )
    story.append(
        Paragraph(
            "• <b>Paper 2, LLM-Based Automated Resume Checker:</b> studying fine-tuning, RAG and prompt engineering for multi-criteria resume screening, ATS score prediction and keyword optimization.",
            bullet_style,
        )
    )

    # FEATURED PROJECTS
    add_section_header("Featured Projects")

    projects = [
        {
            "title": "ML Model Serving API | FastAPI + Docker",
            "domain": "MLOps",
            "bullet": "Built a FastAPI service exposing trained spam, churn and fraud models through /predict endpoints with Pydantic request validation and auto-generated Swagger docs, containerized with Docker for reproducible deployment.",
            "tech": "Python, FastAPI, Uvicorn, Pydantic, Docker, Git/GitHub, Scikit-Learn",
        },
        {
            "title": "ResumeIQ | LLM-Based Resume Screening & ATS Evaluation",
            "domain": "LLM",
            "bullet": "Scores resumes against target JDs with Llama-3 / GPT models and structured Pydantic output parsing, highlights missing keywords and suggests section rewrites.",
            "tech": "Python, LangChain, Llama-3 / OpenAI API, Pydantic, Streamlit",
        },
        {
            "title": "Enterprise DocQuery | RAG-Based Knowledge Retrieval",
            "domain": "RAG",
            "bullet": "RAG framework for natural-language querying over multi-format enterprise PDFs using recursive chunking, SentenceTransformer embeddings, FAISS indexing and page citations.",
            "tech": "Python, LangChain, FAISS / ChromaDB, SentenceTransformers, Streamlit",
        },
        {
            "title": "SpamShield | NLP Text Classifier",
            "domain": "NLP",
            "bullet": "TF-IDF spam/phishing detector; Logistic Regression and Naive Bayes reached 98.4% accuracy, deployed as a real-time Streamlit app.",
            "tech": "Python, Scikit-Learn, NLTK, Pandas, Streamlit",
        },
        {
            "title": "Customer Retention AI | Deep Learning ANN",
            "domain": "DL",
            "bullet": "Multi-layer ANN in TensorFlow/Keras predicting churn probability, with one-hot encoding, StandardScaler, Adam optimizer and binary cross-entropy loss.",
            "tech": "Python, TensorFlow, Keras, Scikit-Learn, Streamlit",
        },
        {
            "title": "FraudShield AI | Real-Time Credit Card Fraud Detection",
            "domain": "ML",
            "bullet": "End-to-end fraud detection handling severe class imbalance with SMOTE, deployed as a Streamlit dashboard for live and batch scoring.",
            "tech": "Python, Scikit-Learn, Imbalanced-Learn, Streamlit",
        },
    ]

    for p in projects:
        story.append(
            Paragraph(
                f"<b>{p['title']}</b> <font color='#1E56A0'>[{p['domain']}]</font>",
                body_bold,
            )
        )
        story.append(
            Paragraph(
                f"• {p['bullet']} <i>Tech: {p['tech']}</i>",
                bullet_style,
            )
        )

    # TECHNICAL SKILLS & CERTIFICATIONS
    add_section_header("Technical Skills & Certifications")
    story.append(Paragraph("• <b>Programming &amp; DSA:</b> Python, C, C++, SQL | 1600+ problems on GeeksforGeeks, LeetCode 3-Star", bullet_style))
    story.append(Paragraph("• <b>Machine Learning &amp; AI:</b> Supervised &amp; Unsupervised Learning, Feature Engineering, Hyperparameter Tuning, Model Optimization", bullet_style))
    story.append(Paragraph("• <b>Deep Learning:</b> ANN, CNN, Transformers | TensorFlow, Keras, PyTorch", bullet_style))
    story.append(Paragraph("• <b>NLP, RAG &amp; LLMs:</b> LLM Fine-Tuning &amp; Prompting, RAG Pipelines, LangChain, FAISS, ChromaDB, SentenceTransformers, TF-IDF", bullet_style))
    story.append(Paragraph("• <b>Backend &amp; Deployment:</b> FastAPI, REST APIs, Docker, Streamlit, Model Serialization (Joblib/Pickle)", bullet_style))
    story.append(Paragraph("• <b>Libraries &amp; Tools:</b> Scikit-Learn, XGBoost, Pandas, NumPy, Matplotlib, Seaborn, Jupyter", bullet_style))
    story.append(Paragraph("• <b>Version Control &amp; OS:</b> Git, GitHub, Linux Administration (<b>RHCSA Certified</b>)", bullet_style))

    doc.build(story)
    print(f"PDF successfully generated: {filename}")


if __name__ == "__main__":
    build_pdf()
