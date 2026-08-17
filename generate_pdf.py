import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY

def build_pdf(filename="Chirag_Vyas_Resume.pdf"):
    # 0.3 inch side margins, 0.25 inch top/bottom for crisp single page fit
    left_right_margin = 22
    top_bottom_margin = 18
    
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=left_right_margin,
        rightMargin=left_right_margin,
        topMargin=top_bottom_margin,
        bottomMargin=top_bottom_margin
    )

    story = []
    
    # Palette
    PRIMARY = colors.HexColor("#0F2942")    # Deep Executive Navy
    SECONDARY = colors.HexColor("#1E56A0")  # Professional Slate Blue
    TEXT_DARK = colors.HexColor("#1A202C")  # Dark Slate Charcoal
    TEXT_MUTED = colors.HexColor("#4A5568") # Muted Grey
    LINE_COLOR = colors.HexColor("#CBD5E0") # Light Divider Grey

    styles = getSampleStyleSheet()

    # Custom Typography Styles - Tailored for single page perfection
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=20,
        textColor=PRIMARY,
        alignment=TA_CENTER
    )

    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=11.5,
        textColor=SECONDARY,
        alignment=TA_CENTER
    )

    contact_style = ParagraphStyle(
        'ContactText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.2,
        leading=10.5,
        textColor=TEXT_DARK,
        alignment=TA_CENTER
    )

    section_heading = ParagraphStyle(
        'SectionHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.8,
        leading=12,
        textColor=PRIMARY,
        spaceBefore=0,
        spaceAfter=0
    )

    body_bold = ParagraphStyle(
        'BodyBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.6,
        leading=11,
        textColor=TEXT_DARK
    )

    bullet_style = ParagraphStyle(
        'BulletText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.0,
        leading=10.2,
        textColor=TEXT_DARK,
        leftIndent=8,
        spaceAfter=1.5
    )

    tech_badge_style = ParagraphStyle(
        'TechBadgeText',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.8,
        leading=9.8,
        textColor=SECONDARY,
        leftIndent=8,
        spaceAfter=2
    )

    right_align_date = ParagraphStyle(
        'RightDate',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.2,
        leading=10.5,
        textColor=TEXT_MUTED,
        alignment=TA_RIGHT
    )

    table_header = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.0,
        leading=10,
        textColor=PRIMARY
    )

    table_cell = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.0,
        leading=10,
        textColor=TEXT_DARK
    )

    table_cell_center = ParagraphStyle(
        'TableCellCenter',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.0,
        leading=10,
        textColor=TEXT_DARK,
        alignment=TA_CENTER
    )

    def add_section_header(title):
        p = Paragraph(title.upper(), section_heading)
        hr = HRFlowable(width="100%", thickness=0.75, color=PRIMARY, spaceBefore=1, spaceAfter=3)
        story.append(Spacer(1, 3))
        story.append(p)
        story.append(hr)

    # ----------------------------------------------------
    # HEADER
    # ----------------------------------------------------
    story.append(Paragraph("CHIRAG VYAS", title_style))
    story.append(Spacer(1, 1))
    story.append(Paragraph("M.Tech in Artificial Intelligence & Data Science | AI & ML Specialist", subtitle_style))
    story.append(Spacer(1, 2))

    contact_line = (
        '<b>Email:</b> <a href="mailto:chiragvyas2705@gmail.com"><font color="#1E56A0"><u>chiragvyas2705@gmail.com</u></font></a> &nbsp;|&nbsp; '
        '<b>Phone:</b> +91 6376541865 &nbsp;|&nbsp; '
        '<b>LinkedIn:</b> <a href="https://www.linkedin.com/in/chiragvyass/"><font color="#1E56A0"><u>linkedin.com/in/chiragvyass</u></font></a> &nbsp;|&nbsp; '
        '<b>GitHub:</b> <a href="https://github.com/ChiragVyas15"><font color="#1E56A0"><u>github.com/ChiragVyas15</u></font></a> &nbsp;|&nbsp; '
        '<b>Location:</b> IIIT Kota, Rajasthan'
    )
    story.append(Paragraph(contact_line, contact_style))
    story.append(Spacer(1, 3))

    # ----------------------------------------------------
    # ACADEMIC DETAILS
    # ----------------------------------------------------
    add_section_header("Academic Details")
    
    acad_data = [
        [Paragraph("<b>Degree / Program</b>", table_header), 
         Paragraph("<b>Institute / University</b>", table_header), 
         Paragraph("<b>Year</b>", table_header), 
         Paragraph("<b>CGPA / %</b>", table_header)],
        [Paragraph("M.Tech (AI & Data Science)", table_cell), 
         Paragraph("Indian Institute of Information Technology (IIIT) Kota, Rajasthan", table_cell), 
         Paragraph("2025 – Present", table_cell_center), 
         Paragraph("Pursuing", table_cell_center)],
        [Paragraph("B.E. (Electronics & Comm.)", table_cell), 
         Paragraph("M.B.M. University, Jodhpur, Rajasthan", table_cell), 
         Paragraph("2020 – 2024", table_cell_center), 
         Paragraph("8.00 / 10", table_cell_center)],
        [Paragraph("Class XII (C.B.S.E)", table_cell), 
         Paragraph("Apex Senior Secondary School, Jodhpur", table_cell), 
         Paragraph("2019 – 2020", table_cell_center), 
         Paragraph("91.67 %", table_cell_center)],
    ]
    
    # Total printable width = 612 - 44 = 568pt
    acad_table = Table(acad_data, colWidths=[150, 240, 90, 88])
    acad_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#F0F4F8")),
        ('TEXTCOLOR', (0,0), (-1,0), PRIMARY),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('GRID', (0,0), (-1,-1), 0.5, LINE_COLOR),
    ]))
    story.append(acad_table)

    # ----------------------------------------------------
    # KEY STRENGTHS
    # ----------------------------------------------------
    add_section_header("Key Strengths & Core Competencies")
    story.append(Paragraph("• <b>Technical Foundation:</b> M.Tech in AI & DS (IIIT Kota) + B.E. in ECE — bridging hardware architecture & software for system-level AI problem solving.", bullet_style))
    story.append(Paragraph("• <b>Algorithmic Proficiency:</b> LeetCode 3-Star rated with active GeeksforGeeks practice (1600+ rating), demonstrating strong DSA & analytical capabilities.", bullet_style))
    story.append(Paragraph("• <b>Certified Linux Administrator:</b> RHCSA (Red Hat Certified System Administrator) with hands-on Linux skills for data pipelines & MLOps deployment.", bullet_style))

    # ----------------------------------------------------
    # EXPERIENCE & RESEARCH
    # ----------------------------------------------------
    add_section_header("Experience & Research Scholar")

    # TA Entry
    exp1_left = Paragraph("<b>Teaching Assistant – AI & Data Science Lab</b> | <i>IIIT Kota</i>", body_bold)
    exp1_right = Paragraph("2025 – Present", right_align_date)
    t_exp1 = Table([[exp1_left, exp1_right]], colWidths=[430, 138])
    t_exp1.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('PADDING', (0,0), (-1,-1), 0)]))
    story.append(t_exp1)
    story.append(Paragraph("• Conduct & assist lab sessions for M.Tech AI & DS students; guide hands-on experiments in PyTorch, TensorFlow, and Scikit-Learn.", bullet_style))
    story.append(Paragraph("• Support students in debugging model pipelines, data preprocessing workflows, evaluation metrics, and practical lab assignments.", bullet_style))

    # Mentor Entry
    exp2_left = Paragraph("<b>Mentor – Coding & DSA Program</b> | <i>GeeksforGeeks (GFG) Student Chapter</i>", body_bold)
    exp2_right = Paragraph("2024 – Present", right_align_date)
    t_exp2 = Table([[exp2_left, exp2_right]], colWidths=[430, 138])
    t_exp2.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('PADDING', (0,0), (-1,-1), 0)]))
    story.append(t_exp2)
    story.append(Paragraph("• Mentored 100+ students in Data Structures & Algorithms, competitive programming, and structured problem-solving tracks.", bullet_style))
    story.append(Paragraph("• Conducted regular doubt-clearing sessions, live code reviews, and mock technical assessments for placement readiness.", bullet_style))

    # Research Scholar Entry
    res_left = Paragraph("<b>Research Scholar – Ongoing Publications</b> | <i>IIIT Kota</i>", body_bold)
    res_right = Paragraph("2025 – Present", right_align_date)
    t_res = Table([[res_left, res_right]], colWidths=[430, 138])
    t_res.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('PADDING', (0,0), (-1,-1), 0)]))
    story.append(t_res)
    story.append(Paragraph("• <b>Paper 1 – Hybrid Supervised & Unsupervised Model:</b> Formulating a hybrid model integrating unsupervised clustering/autoencoders for representation learning with supervised classifiers to enhance accuracy & anomaly detection.", bullet_style))
    story.append(Paragraph("• <b>Paper 2 – LLM-Based Automated Resume Checker:</b> Investigating fine-tuning, RAG integration, and domain-specific prompt engineering strategies for multi-criteria resume screening, ATS score prediction, and keyword optimization.", bullet_style))

    # ----------------------------------------------------
    # FEATURED PROJECTS (STRICTLY 5: ML, DL, NLP, RAG, LLM)
    # ----------------------------------------------------
    add_section_header("Featured Projects (ML, DL, NLP, RAG, LLM)")

    projects = [
        {
            "title": "ResumeIQ – LLM-Based Resume Screening & ATS Evaluation System",
            "domain": "LLM",
            "bullets": [
                "Built an intelligent resume evaluation system using Llama-3 / GPT models with structured Pydantic output parsing.",
                "Parses resumes against target JDs, computes ATS match scores, highlights missing technical keywords, and suggests section rewrites."
            ],
            "tech": "Python, LangChain, Llama-3 / OpenAI API, Pydantic, Streamlit"
        },
        {
            "title": "Enterprise DocQuery – RAG-Based Knowledge Retrieval System",
            "domain": "RAG",
            "bullets": [
                "Engineered a Retrieval-Augmented Generation framework for natural language querying over multi-format enterprise PDFs.",
                "Implemented recursive chunking, HuggingFace SentenceTransformer embeddings, FAISS vector indexing, and source page citations."
            ],
            "tech": "Python, LangChain, FAISS / ChromaDB, SentenceTransformers, PyPDF, Streamlit"
        },
        {
            "title": "SpamShield – NLP Text Vectorization & Intent Classifier",
            "domain": "NLP",
            "bullets": [
                "Constructed an NLP binary text classification pipeline detecting spam/phishing messages using TF-IDF feature extraction.",
                "Evaluated Logistic Regression & Naive Bayes classifiers achieving 98.4% accuracy; deployed Streamlit web app for real-time inference."
            ],
            "tech": "Python, Scikit-Learn, NLTK, TF-IDF, Streamlit, Pandas, Pickle"
        },
        {
            "title": "Customer Retention AI – Deep Learning ANN Model",
            "domain": "DL",
            "bullets": [
                "Constructed a multi-layer Artificial Neural Network (ANN) in TensorFlow/Keras to predict customer churn probability.",
                "Applied one-hot encoding & StandardScaler preprocessing; optimized with Adam optimizer and binary cross-entropy loss."
            ],
            "tech": "Python, TensorFlow, Keras, Scikit-Learn, Pandas, NumPy, Streamlit"
        },
        {
            "title": "FraudShield AI – Real-Time Credit Card Fraud Detection System",
            "domain": "ML",
            "bullets": [
                "Built an end-to-end ML fraud detection system handling severe class imbalance via SMOTE oversampling and StandardScaler.",
                "Deployed Streamlit risk assessment dashboard enabling live transaction scoring, adjustable risk thresholds, and batch analysis."
            ],
            "tech": "Python, Scikit-Learn, Streamlit, Imbalanced-Learn, Pandas, NumPy"
        }
    ]

    for p in projects:
        p_title = Paragraph(f"<b>{p['title']}</b> <font color='#1E56A0'>[{p['domain']}]</font>", body_bold)
        story.append(p_title)
        for bullet in p['bullets']:
            story.append(Paragraph(f"• {bullet}", bullet_style))
        story.append(Paragraph(f"<b>Tech:</b> {p['tech']}", tech_badge_style))

    # ----------------------------------------------------
    # TECHNICAL SKILLS
    # ----------------------------------------------------
    add_section_header("Technical Skills & Certifications")
    
    story.append(Paragraph("• <b>Programming & DSA:</b> Python, C, C++, SQL | Data Structures & Algorithms (LeetCode 3-Star Rated, 1600+)", bullet_style))
    story.append(Paragraph("• <b>Machine Learning & AI:</b> Supervised & Unsupervised Learning, Feature Engineering, Hyperparameter Tuning, Model Optimization", bullet_style))
    story.append(Paragraph("• <b>Deep Learning & Neural Nets:</b> ANN, CNN, Transformers | TensorFlow, Keras, PyTorch", bullet_style))
    story.append(Paragraph("• <b>NLP, RAG & LLMs:</b> LLM Fine-Tuning & Prompting, RAG Pipelines, LangChain, FAISS, ChromaDB, SentenceTransformers, TF-IDF", bullet_style))
    story.append(Paragraph("• <b>Libraries & Tools:</b> Scikit-Learn, XGBoost, Pandas, NumPy, Matplotlib, Seaborn, Streamlit", bullet_style))
    story.append(Paragraph("• <b>OS, MLOps & Certifications:</b> Linux Administration (<b>RHCSA Certified</b>), Git, GitHub, Jupyter, Model Serialization (Joblib/Pickle)", bullet_style))

    # Build PDF
    doc.build(story)
    print(f"PDF successfully generated: {filename}")

if __name__ == "__main__":
    build_pdf()
