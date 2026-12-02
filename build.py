"""Build the three static portfolio pages."""
from html import escape
from pathlib import Path
import json

root = Path(__file__).resolve().parent
site = root / "site"
pages = {"kk": "index.html", "ru": "ru.html", "en": "en.html"}
labels = {"kk": "ҚАЗ", "ru": "РУС", "en": "ENG"}
sections = ("home", "education", "project", "about", "contact")
courses = ("Software Engineering", "Cyber Security", "Basics of Information Systems", "Soft Skills")
skills = ("Python", "Java", "SQL", "HTML", "CSS", "JavaScript", "C++")
content = json.loads((root / "content.json").read_text(encoding="utf-8-sig"))

def entries(values):
    return "".join(f"<li>{escape(value)}</li>" for value in values)

for locale, values in content.items():
    home, education, project, about, contact, skip, role, intro, portrait, school, subjects, summary, contribution, security, tech, interests, github, privacy, choose, portrait_alt, schedule = map(escape, values)
    navigation = "".join(f'<a href="#{section}">{label}</a>' for section, label in zip(sections, (home, education, project, about, contact)))
    switches = "".join(
        f'<a href="{file}" hreflang="{lang}" lang="{lang}"'
        f'{""" aria-current="page" """ if lang == locale else ""}>{labels[lang]}</a>'
        for lang, file in pages.items()
    )
    alternates = "".join(f'<link rel="alternate" hreflang="{lang}" href="{file}">' for lang, file in pages.items())
    document = f"""<!doctype html>
<html lang="{locale}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Isakhmet Musakhan · {role}</title>
<meta name="description" content="{intro}">
{alternates}
<link rel="stylesheet" href="style.css?v=compact-1">
<script src="script.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{skip}</a>
<header><div class="shell header">
<a class="brand" href="#home" aria-label="Isakhmet Musakhan">IM<span>.</span></a>
<nav>{navigation}</nav>
<nav class="languages" aria-label="{choose}">{switches}</nav>
</div></header>
<main id="main" tabindex="-1" class="shell">
<section id="home" class="hero">
<div><p class="eyebrow">{role}</p><h1>Isakhmet<br>Musakhan<span>.</span></h1><p class="intro">{intro}</p><a class="button" href="#project">Gym Booking System</a></div>
<figure class="portrait"><img src="portrait.jpg" width="960" height="1280" alt="{portrait_alt}"><figcaption>{portrait}</figcaption></figure>
</section>
<section id="education"><h2>{education}</h2><div class="grid"><p>{school}</p><div><h3>{subjects}</h3><ul>{entries(courses)}</ul></div></div></section>
<section id="project"><h2>{project}</h2><article class="card"><p class="eyebrow">Basics of Information Systems</p><h3>Gym Booking System</h3><p>{summary}</p><h4>{contribution}</h4><p>{security}</p><ul class="tags">{entries(("Java", "Spring Boot", "PostgreSQL", "Flyway"))}</ul><figure class="project-shot"><a href="gym-schedule.png"><img src="gym-schedule.png" width="1013" height="923" loading="lazy" alt="{schedule}"></a><figcaption>{schedule}</figcaption></figure></article></section>
<section id="about"><h2>{about}</h2><div class="grid"><p>{interests}</p><div><h3>{tech}</h3><ul class="tags">{entries(skills)}</ul></div></div></section>
<section id="contact"><h2>{contact}</h2><a class="button" href="https://github.com/Isakhmet01">{github}</a><p class="privacy">{privacy}</p></section>
</main><footer class="shell">Isakhmet Musakhan</footer>
</body></html>
"""
    (site / pages[locale]).write_text(document, encoding="utf-8")
