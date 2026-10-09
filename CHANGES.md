# What changed from the Readymag site

## Fixed from the snag list
- **Mobile Work page links**: every project now links to its own page (most pointed to /schick/).
- **Misplaced blocks**: Role/Team/Services sit together after the images on every case study (Book/Shop and Vacancy had parts thousands of pixels away; Mate Fertility's overlapped images).
- **Footer**: one consistent footer on every page, year updates automatically (was a mix of 2023, 2024 and 2026, and some footers floated mid-page or off the bottom).
- **Nav**: "Info" is linked on every page (RCA's wasn't).
- **Typos**: "Artist Statement", "its creation", double space in RCA, "Partners & Spade" (mobile had "Partner's").
- **Vacancy statement**: uses the mobile wording ("Vacancy is *my* physical…"). The rest of Andy's text is unchanged.
- **Sleepy Jones role**: Creative Producer everywhere (mobile said Junior Designer). Confirmed by Harlee.
- **Uncommon Flowers**: added to the Work grid (it was live but unlinked).
- **Template page**: not carried over.
- **The 5 oversized images** from the Figma file are included normally.

## New
- One responsive layout instead of separate desktop/phone versions; it scales with the window like before and switches to the phone layout under 768px.
- Previous/next project links at the end of each case study.
- Current page underlined in the nav.
- Page titles, descriptions and share previews (Open Graph images) for every page; sitemap, robots.txt, favicon, 404 page.
- Images: web-optimised WebP (≈18 MB total vs ≈600 MB originals), correct size served per screen, lazy-loaded below the fold.
- Accessibility: skip link, keyboard focus outlines, headings, image alt text (generic for now — worth improving).
- Phone body text is 13px (was 11px) for readability.
- Clearer hierarchy: project titles are larger (38px desktop, 28px phone) and set in Neue Haas Grotesk Display Medium, labels and dates are grey, paragraphs have more line spacing, the empty band above the divider is halved and the Work grid rows sit closer together.
- Old /work/ address redirects to the home page, so existing links still work.

## Not done yet / decisions for you
- Adobe Fonts kit ID (see README).
- Google Analytics is off (`content/site.json`).
- Image alt text is generic ("Schick — project image 3"); descriptive text would help accessibility and search.
- The Info page's hidden "Education" section from Readymag wasn't carried over.
