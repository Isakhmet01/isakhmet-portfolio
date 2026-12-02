# Design

Sitemap: Kazakh home, Russian home and English home. Each has Introduction, Education, Project, About and Contact anchors.

Desktop wireframe: [Name | Navigation | Language] / [Introduction | KBTU photo] / [Education | Coursework] / [Featured project] / [Skills | Interests and goals] / [Contact].
Mobile wireframe: [Name | Languages] / [Wrapped navigation] / [Introduction] / [KBTU photo] / [Education] / [Coursework] / [Project] / [Skills] / [Interests and goals] / [Contact].

Static HTML pages share CSS and a small script. A Python build reads separate localized content and emits UTF-8 documents with correct page language and metadata. The script preserves the current anchor when a visitor switches language. No browser storage, database or third-party runtime.

Decisions:
1. Pre-render each language so all translated content and metadata load with or without JavaScript. Three HTML outputs must be regenerated when shared markup changes.
2. Use a static site and link to the approved GitHub profile. This is portable to InfinityFree and avoids contact-form data storage, with GitHub as the single external contact path.

Privacy and ethics: public content includes the approved name, education, coursework, interests, achievements, goals and GitHub. Omit personal contacts, grades, credentials, private records and third-party photos. Describe the Gym project as ongoing team work and attribute only verified or owner-reported contributions. Owner review is needed to catch inaccurate or biased translations. Keep hosting and GitHub authentication private. The owner supplied a KBTU exterior photo and a Gym Booking System demo screenshot for publication. Photo authorship and third-party rights in the demo imagery have not been independently verified.

