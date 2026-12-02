# Requirements baseline

Audience: instructors, fellow students and prospective collaborators. Goals: understand Isakhmet's education and interests, assess a project contribution, and find GitHub. Scope: a static trilingual public portfolio. Exclusions: accounts, booking, analytics and data collection. Risks: translation drift, oversharing, unsupported claims and hosting issues.

## Functional requirements

- FR-01 Show the owner’s name and introduction.
- FR-02 Navigate to the primary sections.
- FR-03 Provide all primary content in Kazakh, Russian and English.
- FR-04 Preserve the current section when switching languages.
- FR-05 Present KBTU, Dostyq school and current coursework.
- FR-06 Describe the Gym team project and the owner’s contribution.
- FR-07 Show skills, hobbies, achievements and goals.
- FR-08 Provide a GitHub contact link and privacy statement.

## Non-functional requirements

- NFR-01 Fit desktop and mobile widths from 320px without horizontal scrolling.
- NFR-02 Use predictable names and consistent navigation in all locales.
- NFR-03 Support keyboard navigation, visible focus, semantic landmarks and correct page language.
- NFR-04 Publish only approved profile content. Use no forms, analytics or tracking.
- NFR-05 Use HTTPS at release and avoid credentials or secrets in published files.
- NFR-06 Serve static assets without third-party runtime dependencies. Keep translations separate from the shared template.

## Acceptance criteria

| Story | Given | When | Then |
|---|---|---|---|
| US-01 As a visitor I want to understand who owns the site | AC-01 The home page is loaded | I read the introduction | The name and student profile are visible |
| US-02 As an instructor I want to see the education record | AC-02 I am at the top | I follow Education | I see KBTU, Dostyq and current subjects |
| US-03 As a multilingual reader I want my preferred language | AC-03 I am at the project section | I select another language | The project section and translated UI appear |
| US-04 As a collaborator I want to understand the owner’s role | AC-04 I am viewing the portfolio | I open Project | Team scope and personal contribution are both stated |
| US-05 As a mobile keyboard user I want readable content | AC-05 The viewport is 320px | I navigate using Tab | The focus is visible and content fits horizontally |
| US-06 As a visitor I want a safe contact path | AC-06 I reach Contact | I follow GitHub | The supplied profile opens and a privacy notice is visible |

## Backlog

1. Iteration 1, highest priority: requirements, sitemap, wireframes, locale pages, navigation and starter content.
2. Iteration 2: verify translations, accessibility and layouts, fix defects, document AI review, collect human feedback and deploy.

Teacher checkpoint feedback: pending actual feedback. Record dates and changes once observed.
