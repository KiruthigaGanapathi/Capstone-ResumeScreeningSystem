"""
Script to generate PDF resume samples for testing
"""
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from pathlib import Path

def create_resume_pdf(filename, content_dict):
    """Create a PDF resume from structured content"""
    pdf_path = Path(__file__).parent / filename
    doc = SimpleDocTemplate(str(pdf_path), pagesize=letter,
                            rightMargin=0.75*inch, leftMargin=0.75*inch,
                            topMargin=0.75*inch, bottomMargin=0.75*inch)
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor='#2C3E50',
        spaceAfter=6,
        alignment=TA_CENTER
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=10,
        textColor='#7F8C8D',
        spaceAfter=12,
        alignment=TA_CENTER
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=12,
        textColor='#2980B9',
        spaceAfter=6,
        spaceBefore=12,
        borderWidth=0,
        borderColor='#2980B9',
        borderPadding=0,
    )
    
    # Build story
    story = []
    
    # Name
    story.append(Paragraph(content_dict['name'], title_style))
    story.append(Paragraph(content_dict['title'], subtitle_style))
    story.append(Paragraph(content_dict['contact'], subtitle_style))
    story.append(Spacer(1, 0.2*inch))
    
    # Professional Summary
    if 'summary' in content_dict:
        story.append(Paragraph("PROFESSIONAL SUMMARY", heading_style))
        story.append(Paragraph(content_dict['summary'], styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
    
    # Technical Skills
    if 'skills' in content_dict:
        story.append(Paragraph("TECHNICAL SKILLS", heading_style))
        story.append(Paragraph(content_dict['skills'], styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
    
    # Experience
    if 'experience' in content_dict:
        story.append(Paragraph("PROFESSIONAL EXPERIENCE", heading_style))
        for exp in content_dict['experience']:
            story.append(Paragraph(f"<b>{exp['title']} | {exp['company']}</b>", styles['Normal']))
            story.append(Paragraph(f"<i>{exp['period']}</i>", styles['Normal']))
            for item in exp['items']:
                story.append(Paragraph(f"• {item}", styles['Normal']))
            story.append(Spacer(1, 0.1*inch))
    
    # Education
    if 'education' in content_dict:
        story.append(Paragraph("EDUCATION", heading_style))
        story.append(Paragraph(content_dict['education'], styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
    
    # Certifications
    if 'certifications' in content_dict:
        story.append(Paragraph("CERTIFICATIONS", heading_style))
        for cert in content_dict['certifications']:
            story.append(Paragraph(f"• {cert}", styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
    
    # Projects
    if 'projects' in content_dict:
        story.append(Paragraph("PROJECTS", heading_style))
        for proj in content_dict['projects']:
            story.append(Paragraph(f"<b>{proj['name']}</b>", styles['Normal']))
            for item in proj['items']:
                story.append(Paragraph(f"• {item}", styles['Normal']))
            story.append(Spacer(1, 0.05*inch))
    
    doc.build(story)
    print(f"✓ Created: {filename}")

# Resume 1: High Match - Senior Python Backend Developer
resume1 = {
    'name': 'JOHN DOE',
    'title': 'Senior Software Engineer',
    'contact': 'john.doe@email.com | (555) 123-4567 | github.com/johndoe',
    'summary': 'Experienced Software Engineer with 6 years of expertise in backend development using Python, FastAPI, and cloud technologies. Proven track record of building scalable microservices and RESTful APIs. Strong problem-solving skills and passionate about clean code and best practices.',
    'skills': '<b>Programming Languages:</b> Python, JavaScript, SQL<br/><b>Frameworks:</b> FastAPI, Django, Flask<br/><b>Databases:</b> PostgreSQL, MySQL, MongoDB<br/><b>Cloud &amp; DevOps:</b> AWS (EC2, S3, RDS), Docker, Git, Linux<br/><b>Tools:</b> Redis, Nginx, Postman, Swagger<br/><b>Other:</b> RESTful APIs, Microservices, Agile, TDD',
    'experience': [
        {
            'title': 'Senior Software Engineer',
            'company': 'ABC Tech Solutions',
            'period': 'January 2020 - Present',
            'items': [
                'Designed and developed RESTful APIs using FastAPI serving 1M+ daily requests',
                'Implemented microservices architecture reducing system latency by 40%',
                'Optimized PostgreSQL queries improving application response time by 35%',
                'Built CI/CD pipelines using GitHub Actions for automated testing and deployment',
                'Mentored 3 junior developers on Python best practices and code reviews'
            ]
        },
        {
            'title': 'Software Engineer',
            'company': 'XYZ Digital Services',
            'period': 'June 2018 - December 2019',
            'items': [
                'Developed backend services using Django and Django REST Framework',
                'Designed database schemas for multiple client projects',
                'Implemented authentication and authorization using JWT',
                'Deployed applications on AWS EC2 with Docker containers'
            ]
        }
    ],
    'education': 'Bachelor of Science in Computer Science<br/>University of Technology | Graduated: 2016 | GPA: 3.7/4.0',
    'certifications': [
        'AWS Certified Developer - Associate (2021)',
        'Python Institute Certified Associate Python Programmer (2019)'
    ],
    'projects': [
        {
            'name': 'E-Commerce Backend System',
            'items': [
                'Built scalable e-commerce backend using FastAPI and PostgreSQL',
                'Implemented payment gateway integration with Stripe',
                'Handled 10,000+ concurrent users during peak hours'
            ]
        }
    ]
}

# Resume 2: Frontend Developer (Low Match for Backend role)
resume2 = {
    'name': 'SARAH JOHNSON',
    'title': 'Frontend Developer',
    'contact': 'sarah.johnson@email.com | (555) 987-6543 | sarahjohnson.dev',
    'summary': 'Creative Frontend Developer with 4 years of experience building responsive and user-friendly web applications. Specialized in React, TypeScript, and modern CSS frameworks. Passionate about creating intuitive user experiences and writing clean, maintainable code.',
    'skills': '<b>Programming Languages:</b> JavaScript, TypeScript, HTML5, CSS3<br/><b>Frameworks &amp; Libraries:</b> React, Next.js, Redux, Vue.js<br/><b>Styling:</b> Tailwind CSS, Material-UI, Styled Components, SASS<br/><b>Tools:</b> Git, Webpack, npm, Figma, Adobe XD<br/><b>Testing:</b> Jest, React Testing Library, Cypress',
    'experience': [
        {
            'title': 'Frontend Developer',
            'company': 'Digital Creative Agency',
            'period': 'March 2021 - Present',
            'items': [
                'Developed responsive web applications using React and TypeScript',
                'Collaborated with designers to implement pixel-perfect UI components',
                'Optimized application performance reducing load time by 50%',
                'Integrated RESTful APIs and GraphQL endpoints',
                'Created reusable component library used across 5+ projects'
            ]
        },
        {
            'title': 'Junior Frontend Developer',
            'company': 'WebSolutions Co.',
            'period': 'June 2019 - February 2021',
            'items': [
                'Built interactive web pages using HTML, CSS, and JavaScript',
                'Maintained and updated existing React applications',
                'Fixed bugs and improved cross-browser compatibility'
            ]
        }
    ],
    'education': 'Bachelor of Science in Web Design &amp; Development<br/>State University | Graduated: 2018 | GPA: 3.6/4.0',
    'certifications': [
        'Meta Frontend Developer Professional Certificate (2022)',
        'JavaScript Algorithms and Data Structures - freeCodeCamp (2020)'
    ],
    'projects': [
        {
            'name': 'E-Commerce Website',
            'items': [
                'Built full-featured shopping platform using Next.js and Stripe',
                'Responsive design with Tailwind CSS'
            ]
        }
    ]
}

# Resume 3: Partial Match - Junior Developer
resume3 = {
    'name': 'MICHAEL CHEN',
    'title': 'Software Developer',
    'contact': 'michael.chen@email.com | (555) 234-5678 | github.com/mchen',
    'summary': 'Motivated Software Developer with 3 years of experience in backend development. Proficient in Python and web frameworks with a growing interest in cloud technologies and DevOps practices.',
    'skills': '<b>Programming Languages:</b> Python, JavaScript, Java<br/><b>Frameworks:</b> Flask, Django, Express.js<br/><b>Databases:</b> MySQL, SQLite, PostgreSQL<br/><b>Tools:</b> Git, Docker (basic), Linux, VS Code<br/><b>Other:</b> REST APIs, Unit Testing, Agile',
    'experience': [
        {
            'title': 'Software Developer',
            'company': 'Small Tech Company',
            'period': 'July 2021 - Present',
            'items': [
                'Developed web applications using Flask and Django',
                'Created RESTful APIs for mobile applications',
                'Wrote SQL queries and managed MySQL databases',
                'Participated in code reviews and team meetings',
                'Worked in Agile environment with 2-week sprints'
            ]
        },
        {
            'title': 'Junior Developer',
            'company': 'Local Startup',
            'period': 'June 2020 - June 2021',
            'items': [
                'Built internal tools using Python scripts',
                'Maintained existing web applications',
                'Learned Git version control and team collaboration'
            ]
        }
    ],
    'education': 'Bachelor of Science in Information Technology<br/>Community College | Graduated: 2020 | GPA: 3.4/4.0',
    'certifications': [
        'Python Programming Certificate (2020)'
    ],
    'projects': [
        {
            'name': 'Blog Platform',
            'items': [
                'Created simple blog using Flask and SQLite',
                'User authentication and post management'
            ]
        }
    ]
}

# Resume 4: DevOps Engineer (Medium Match)
resume4 = {
    'name': 'ALEX RODRIGUEZ',
    'title': 'DevOps Engineer',
    'contact': 'alex.rodriguez@email.com | (555) 456-7890 | linkedin.com/in/alexrodriguez',
    'summary': 'Results-driven DevOps Engineer with 5 years of experience in cloud infrastructure, CI/CD automation, and container orchestration. Expert in AWS, Kubernetes, and infrastructure as code. Passionate about building reliable, scalable systems.',
    'skills': '<b>Cloud Platforms:</b> AWS (EC2, S3, Lambda, RDS, CloudFormation), Azure<br/><b>Containers &amp; Orchestration:</b> Docker, Kubernetes, Helm, EKS<br/><b>CI/CD:</b> Jenkins, GitLab CI, GitHub Actions, ArgoCD<br/><b>Infrastructure as Code:</b> Terraform, Ansible, CloudFormation<br/><b>Monitoring:</b> Prometheus, Grafana, ELK Stack, CloudWatch<br/><b>Languages:</b> Python, Bash, YAML, Go',
    'experience': [
        {
            'title': 'DevOps Engineer',
            'company': 'CloudTech Inc.',
            'period': 'February 2020 - Present',
            'items': [
                'Managed Kubernetes clusters serving 500+ microservices',
                'Automated infrastructure provisioning using Terraform reducing deployment time by 70%',
                'Implemented GitOps workflow using ArgoCD',
                'Built CI/CD pipelines for 50+ applications',
                'Reduced cloud costs by 35% through resource optimization',
                'Participated in 24/7 on-call rotation'
            ]
        },
        {
            'title': 'Systems Engineer',
            'company': 'Tech Solutions LLC',
            'period': 'June 2018 - January 2020',
            'items': [
                'Deployed applications on AWS using Docker containers',
                'Created monitoring dashboards using Grafana and Prometheus',
                'Automated server provisioning with Ansible',
                'Managed PostgreSQL and MongoDB databases'
            ]
        }
    ],
    'education': 'Bachelor of Science in Computer Engineering<br/>State University | Graduated: 2018',
    'certifications': [
        'AWS Certified Solutions Architect - Professional (2022)',
        'Certified Kubernetes Administrator (CKA) (2021)',
        'HashiCorp Certified: Terraform Associate (2020)'
    ],
    'projects': [
        {
            'name': 'Multi-Cloud Infrastructure',
            'items': [
                'Designed hybrid cloud architecture using AWS and Azure',
                'Implemented disaster recovery with RTO &lt; 1 hour'
            ]
        }
    ]
}

# Resume 5: Data Scientist
resume5 = {
    'name': 'EMILY MARTINEZ',
    'title': 'Data Scientist',
    'contact': 'emily.martinez@email.com | (555) 789-0123 | github.com/emartinez',
    'summary': 'Innovative Data Scientist with 4 years of experience in machine learning, statistical analysis, and data visualization. Skilled in Python, TensorFlow, and cloud-based ML platforms. Published researcher with expertise in NLP and deep learning.',
    'skills': '<b>Languages:</b> Python, R, SQL<br/><b>ML Frameworks:</b> TensorFlow, PyTorch, scikit-learn, Keras<br/><b>Data Analysis:</b> pandas, numpy, scipy, statsmodels<br/><b>Visualization:</b> matplotlib, seaborn, Plotly, Tableau<br/><b>Cloud ML:</b> AWS SageMaker, Google Cloud AI Platform<br/><b>Other:</b> NLP, Deep Learning, Computer Vision, A/B Testing',
    'experience': [
        {
            'title': 'Senior Data Scientist',
            'company': 'AI Innovations Corp',
            'period': 'March 2021 - Present',
            'items': [
                'Built and deployed ML models improving customer retention by 25%',
                'Developed NLP pipeline for sentiment analysis processing 1M+ reviews',
                'Led A/B testing framework used across 10+ product teams',
                'Mentored 2 junior data scientists',
                'Published 3 papers in ML conferences'
            ]
        },
        {
            'title': 'Data Scientist',
            'company': 'Analytics Plus',
            'period': 'July 2019 - February 2021',
            'items': [
                'Created predictive models using Random Forest and XGBoost',
                'Analyzed large datasets (10TB+) using Apache Spark',
                'Designed and conducted statistical experiments',
                'Built real-time recommendation engine'
            ]
        }
    ],
    'education': 'Master of Science in Data Science<br/>Stanford University | Graduated: 2019<br/>Bachelor of Science in Mathematics<br/>UC Berkeley | Graduated: 2017',
    'certifications': [
        'TensorFlow Developer Certificate (2021)',
        'AWS Certified Machine Learning - Specialty (2020)'
    ],
    'projects': [
        {
            'name': 'Image Classification System',
            'items': [
                'Built CNN model achieving 95% accuracy on custom dataset',
                'Deployed on AWS using SageMaker'
            ]
        }
    ]
}

if __name__ == "__main__":
    print("Generating PDF resumes...\n")
    
    create_resume_pdf("resume_john_doe_backend.pdf", resume1)
    create_resume_pdf("resume_sarah_johnson_frontend.pdf", resume2)
    create_resume_pdf("resume_michael_chen_junior.pdf", resume3)
    create_resume_pdf("resume_alex_rodriguez_devops.pdf", resume4)
    create_resume_pdf("resume_emily_martinez_datascience.pdf", resume5)
    
    print(f"\n✅ All PDF resumes created successfully in: {Path(__file__).parent}")
    print("\nTest Scenarios:")
    print("1. resume_john_doe_backend.pdf + job_description_sample.txt = HIGH MATCH (85-90%)")
    print("2. resume_sarah_johnson_frontend.pdf + job_description_sample.txt = LOW MATCH (20-30%)")
    print("3. resume_michael_chen_junior.pdf + job_description_sample.txt = PARTIAL MATCH (50-65%)")
    print("4. resume_alex_rodriguez_devops.pdf + job_description_devops.txt = HIGH MATCH (85-90%)")
    print("5. resume_emily_martinez_datascience.pdf + job_description_data_scientist.txt = HIGH MATCH (85-90%)")
