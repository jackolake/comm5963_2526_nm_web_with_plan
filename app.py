from datetime import date

from flask import Flask, render_template

app = Flask(__name__, template_folder='templates', static_folder='static')


SITE = {
    "program_name": "MSc in New Media",
    "school": "School of Journalism and Communication",
    "university": "The Chinese University of Hong Kong",
    "tagline": "A postgraduate experience for future digital strategists, media innovators, and communication professionals.",
    "apply_url": "https://www.gs.cuhk.edu.hk/page/ApplicationforAdmission",
    "graduate_school_url": "https://www.gs.cuhk.edu.hk/",
    "official_program_url": "https://pg.com.cuhk.edu.hk/pgp_nm/",
    "contact_email": "com_pg@cuhk.edu.hk",
    "address_lines": [
        "Room 206-207, Humanities Building",
        "New Asia College",
        "The Chinese University of Hong Kong",
    ],
    "social_links": {
        "Facebook": "https://www.facebook.com/cuhkcom",
        "Instagram": "https://www.instagram.com/cuhkjlm/",
        "YouTube": "http://www.youtube.com/user/CUHKJLMCOM",
        "LinkedIn": "https://www.linkedin.com/company/cuhkjlm/",
    },
}

NAV_ITEMS = [
    {"endpoint": "home", "label": "Home"},
    {"endpoint": "program", "label": "Program"},
    {"endpoint": "faculty", "label": "Faculty"},
    {"endpoint": "admissions", "label": "Admissions"},
    {"endpoint": "student_life", "label": "Student Life"},
    {"endpoint": "contact", "label": "Contact"},
]

PROGRAM_FACTS = [
    {"label": "Study modes", "value": "1-year full-time or 2-year part-time"},
    {"label": "Minimum load", "value": "24 units"},
    {"label": "Teaching language", "value": "Required courses in English"},
    {"label": "Class rhythm", "value": "Core classes commonly in evenings or Saturdays"},
]

PROGRAM_GOALS = [
    "Build a broad understanding of interpersonal, organizational, computer-mediated, and intercultural communication in digital contexts.",
    "Understand the social, economic, cultural, legal, and ethical implications of new media.",
    "Learn to conduct audience and content research for strategic communication and campaign evaluation.",
    "Develop practical skills in multimedia design, development, interface thinking, and data analytics.",
    "Apply creative digital solutions to business, training, and customer communication challenges.",
]

REQUIRED_COURSES = [
    "COMM 5520 — Applied Communication Research",
    "COMM 5942 — New Communication Technologies: Trends and Impacts",
    "COMM 5950 — New Media Content Development",
    "COMM 5980 — New Media Ecology",
]

ELECTIVE_AREAS = [
    "Media management",
    "Media ethics and law",
    "Globalization and communication",
    "Online and mobile journalism",
    "Topical studies in communication",
]

RECOMMENDED_ELECTIVE = "COMM 5963 — New Media & Computing"

FACULTY_MEMBERS = [
    {
        "name": "Prof. Hsuan-ting CHEN",
        "role": "Programme Director",
        "profile_url": "https://www.com.cuhk.edu.hk/peoples/chen-hsuan-ting-2/",
        "image_url": "https://pg.com.cuhk.edu.hk/pgp_nm/images/teacher/page3-img4.jpg",
    },
    {
        "name": "Prof. YANG Tian",
        "role": "Deputy Programme Director",
        "profile_url": "https://www.com.cuhk.edu.hk/peoples/yang-tian/",
        "image_url": "https://pg.com.cuhk.edu.hk/pgp_nm/images/teacher/yang.jpg",
    },
    {
        "name": "Prof. Michael C.M. CHAN",
        "role": "Full-time Professor",
        "profile_url": "https://www.com.cuhk.edu.hk/peoples/chan-michael-c-m-2/",
        "image_url": "https://pg.com.cuhk.edu.hk/pgp_nm/images/teacher/page3-img2.jpg",
    },
    {
        "name": "Prof. Oliver N.K. CHAN",
        "role": "Full-time Professor",
        "profile_url": "https://www.com.cuhk.edu.hk/peoples/channgaikeung/",
        "image_url": "https://pg.com.cuhk.edu.hk/pgp_nm/images/teacher/oliver.jpg",
    },
    {
        "name": "Ms. NGAI Joni",
        "role": "Full-time Lecturer",
        "profile_url": "https://www.com.cuhk.edu.hk/peoples/ngai-joni-y-l/",
        "image_url": "https://pg.com.cuhk.edu.hk/pgp_nm/images/teacher/page3-img10.jpg",
    },
]

PART_TIME_LECTURERS = [
    {
        "name": "Mr. JI Jingtao",
        "image_url": "https://pg.com.cuhk.edu.hk/pgp_nm/images/teacher/JIjingtao.jpg",
    },
    {
        "name": "Mr. LAM Ringo",
        "image_url": "https://pg.com.cuhk.edu.hk/pgp_nm/images/teacher/ringo.jpg",
    },
    {
        "name": "Mr. LIU Jackie",
        "image_url": "https://pg.com.cuhk.edu.hk/pgp_nm/images/teacher/jacky.jpg",
    },
    {
        "name": "Mr. LO Augustine",
        "image_url": "https://pg.com.cuhk.edu.hk/pgp_nm/images/teacher/page3-img9.jpg",
    },
    {
        "name": "Ms. NGAI Jane",
        "image_url": "https://pg.com.cuhk.edu.hk/pgp_nm/images/teacher/jane.jpg",
    },
    {
        "name": "Mr. Pushkar SANE",
        "image_url": "https://pg.com.cuhk.edu.hk/pgp_nm/images/teacher/sane.jpg",
    },
    {
        "name": "Ms. WONG Elina",
        "image_url": "https://pg.com.cuhk.edu.hk/pgp_nm/images/teacher/page3-elina.jpg",
    },
]

ADMISSION_REQUIREMENTS = [
    "Meet the Graduate School admission requirements of CUHK.",
    "Satisfy the English language requirement through recognized examinations or prior English-medium study.",
    "Submit a statement of purpose in English connecting study plans to career objectives.",
    "Provide undergraduate transcripts and two recommendation letters, including one academic reference.",
]

FAQ_ITEMS = [
    {
        "question": "What language are classes taught in?",
        "answer": "Most required and many elective courses are taught in English. Depending on availability, some electives may be offered in Cantonese or Putonghua.",
    },
    {
        "question": "When are classes usually scheduled?",
        "answer": "With some exceptions, core courses and postgraduate-level electives are commonly arranged on weekday evenings or Saturdays.",
    },
    {
        "question": "Where do classes take place?",
        "answer": "Classes are typically held around CUHK, with many sessions at New Asia College and some at Chung Chi College, both accessible by campus shuttle from University Station.",
    },
    {
        "question": "Who is the programme designed for?",
        "answer": "The programme welcomes working professionals and aspiring graduates from disciplines such as humanities, social sciences, business, natural sciences, engineering, and education.",
    },
]


@app.context_processor
def inject_site_globals():
    return {
        "site": SITE,
        "nav_items": NAV_ITEMS,
        "current_year": date.today().year,
    }


@app.route('/')
def home():
    return render_template(
        'index.html',
        active_page='home',
        page_title='Home',
        program_facts=PROGRAM_FACTS,
        featured_goals=PROGRAM_GOALS[:3],
    )


@app.route('/program')
def program():
    return render_template(
        'program.html',
        active_page='program',
        page_title='Program',
        program_facts=PROGRAM_FACTS,
        program_goals=PROGRAM_GOALS,
        required_courses=REQUIRED_COURSES,
        elective_areas=ELECTIVE_AREAS,
        recommended_elective=RECOMMENDED_ELECTIVE,
    )


@app.route('/faculty')
def faculty():
    return render_template(
        'faculty.html',
        active_page='faculty',
        page_title='Faculty',
        faculty_members=FACULTY_MEMBERS,
        part_time_lecturers=PART_TIME_LECTURERS,
    )


@app.route('/admissions')
def admissions():
    return render_template(
        'admissions.html',
        active_page='admissions',
        page_title='Admissions',
        admission_requirements=ADMISSION_REQUIREMENTS,
        faq_items=FAQ_ITEMS,
    )


@app.route('/student-life')
def student_life():
    return render_template(
        'student_life.html',
        active_page='student_life',
        page_title='Student Life',
    )


@app.route('/contact')
def contact():
    return render_template(
        'contact.html',
        active_page='contact',
        page_title='Contact',
    )


if __name__ == '__main__':
    app.run(debug=True)
