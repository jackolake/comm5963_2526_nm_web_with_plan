# CUHK MSc in New Media — Flask Revamp

A modern, recruitment-focused Flask website for the **MSc in New Media** at **The Chinese University of Hong Kong**.

This version keeps the essential programme facts from the official site and reorganizes them into a cleaner multi-page experience using **Flask**, **Jinja templates**, and **Tailwind CSS via CDN**.

## Pages

- `/` — Home
- `/program` — Programme structure, goals, and curriculum snapshot
- `/faculty` — Faculty context, teaching profile, and official links
- `/admissions` — Requirements, application notes, fees, and FAQs
- `/student-life` — Class rhythm, campus experience, and photo-rich storytelling
- `/contact` — Official contact details and next-step links

## Project Structure

```text
app.py
requirements.txt
Dockerfile
.dockerignore
README.md
static/
  css/site.css
  images/nm-mark.svg
templates/
  base.html
  index.html
  program.html
  faculty.html
  admissions.html
  student_life.html
  contact.html
tests/
  test_routes.py
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Quick Test

```bash
python -m unittest tests/test_routes.py
```

## Run

```bash
python app.py
```

## Run with Docker (Gunicorn)

```bash
docker build -t cuhk-nm-site .
docker run --rm -p 8000:8000 cuhk-nm-site
```

Then open:

```text
http://127.0.0.1:8000
```

Then open:

```text
http://127.0.0.1:5000
```

## Notes

- Tailwind is loaded from the CDN for a simple Flask-only setup.
- The site uses a mix of official programme facts and supplementary remote photography for a more visual, recruitment-friendly presentation.
- Admissions dates and fees shown in the design are labeled as the published values from the official source page and should be rechecked for each intake.
