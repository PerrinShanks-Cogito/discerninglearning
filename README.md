# Discerning Learning

The published pages from the **Discerning Learning** WordPress site
(perrinshanks.com), migrated to a [Jekyll](https://jekyllrb.com/) static site.
It can be hosted on **Netlify** or **GitHub Pages**; the code lives here on GitHub.

## What was migrated

| Page | URL | Source file |
| --- | --- | --- |
| Home | `/` | `index.html` |
| My Approach | `/my-approach/` | `_pages/my-approach.html` |
| Design Thinking | `/knowledge-management/` | `_my_approach/` |
| 5 Moments of Learning Need | `/5-moments-of-learning-need/` | `_my_approach/` |
| No Training Training | `/no-training-training/` | `_my_approach/` |
| Data Work (was Data Discoveries) | `/data-work/` | `_pages/data-work.html` |
| Hypothesis test selection road map | `/hypothesis-test-selection-road-map/` | `_data_work/` |
| Statistics Glossary | `/statistics-glossary/` | `_data_work/` |
| Videos | `/video-2/` | `_pages/video.html` |
| Midlife Musings (blog index) | `/blog/` | `_pages/blog.html` |
| Blog posts (17) | `/YYYY/MM/DD/slug/` | `_posts/` |
| Category archives | `/category/analytics/` etc. | `_pages/category/` |
| About | `/about/` | `_pages/about.md` |

URLs match the WordPress ones (pages and posts), so existing links keep
working. There is also an RSS feed at `/feed.xml`. The old
`/blog-2/`, `/blog-3/`, `/colibri-wp/` and `/data-discoveries/` pages redirect
to their new homes.

Not migrated: the template placeholder **Contact** page (sample address and
email), the empty **Test** and **Blog 2** pages, and the H5P **xAPI Test** and
**SMART drag-and-drop** pages, whose content lives inside the WordPress H5P
plugin. The original About page was also a template placeholder, so the new
About page uses your own intro text from the site.

## Editing

- Pages are Markdown files in `_pages/`. Edit the text and commit.
- To write a new blog post, add `_posts/YYYY-MM-DD-your-title.md` starting
  with front matter like:

  ```yaml
  ---
  title: "My new post"
  categories: [Reflections]
  ---
  ```

  Optionally add an `excerpt:` line for the summary shown on the blog cards.
- My Approach and Data Work entries work the same way: add
  `_my_approach/YYYY-MM-DD-your-title.md` or
  `_data_work/YYYY-MM-DD-your-title.md` with a `title:`. Add a
  `description:` line for the summary on the cards. The newest three are
  shown on the home page and all of them on `/my-approach/` or `/data-work/`.
- Add images with a plain path from the repo root, e.g.
  `![Alt text](/assets/images/my-picture.png)`. They show in GitHub's file
  preview, and `_plugins/asset_baseurl.rb` fixes the path when the site is
  built for GitHub Pages.
- The menu is in `_data/navigation.yml`.
- Site title, author and the LinkedIn link in the header are in
  `_config.yml`.
- The search box in the header searches every page and post. To leave a page
  out of the results, add `search: false` to its front matter.
- Styles are in `assets/css/main.scss`.

## Publishing from Word

You can write in Word and let GitHub do the rest — no commands needed.

1. On GitHub, open the folder for what you're writing and choose
   **Add file → Upload files**:
   - `word/midlife-musings` for a **blog post** (Midlife Musings)
   - `word/my-approach` for a **My Approach** entry
   - `word/data-work` for a **Data Work** entry
   - `word/pages` for a stand-alone **page**
2. Drag in your `.docx` and click **Commit changes**.

A document uploaded anywhere else in `word` (including `word` itself) isn't
converted: the Action fails and its log names the file, so move it into one
of the folders above.

The **Convert Word documents** GitHub Action then runs Pandoc on GitHub's
servers, turns the document into Markdown in `_posts/`, `_my_approach/`,
`_data_work/` or `_pages/`, saves any pictures under `assets/images/uploads/word/`, and commits the result.
GitHub Pages redeploys automatically afterwards (and Netlify rebuilds on the
new commit). Watch progress on the repo's **Actions** tab.

- **Title:** the document's Title (File → Info → Properties in Word), or a
  heading at the very top of the document, or else the file name.
- **Headings:** use Word's built-in heading styles. Heading 1 becomes a
  section heading on the page, Heading 2 a sub-heading, and so on. Text that
  is only made bold or bigger by hand stays ordinary text.
- **Date:** start the file name with a date, e.g.
  `2025-07-04 Lean machine.docx`; otherwise the post is dated the day it is
  first converted.
- **Web address:** comes from the file name, e.g. `word/pages/My Page.docx`
  becomes `/my-page/`.
- **Updating:** upload a new version with the same file name and the same
  post or page is updated. Front matter you added by hand (e.g.
  `categories:` or `excerpt:`) is kept; the body is replaced.
- To re-convert every document, go to **Actions → Convert Word documents →
  Run workflow**. To run it on your own computer instead:
  `./scripts/word-to-markdown.sh` (needs Pandoc).

## Landmark Numbers

`/landmark-numbers/` (`_pages/landmark-numbers.html`) introduces reference
numbers for putting other figures in context, an idea from Tim Harford's *How
to Make the World Add Up*, with two tiles: the UK and its nations, and the NHS.
The NHS overview, `/landmark-numbers/nhs/` (`_pages/landmark-numbers-nhs.html`),
leads to the three NHS pages below; `_data/landmark_nhs_pages.yml` lists them and
their sections for the jump menu (`_includes/landmark-nav.html`, shared with the
UK pages), and `_includes/nhs-setup.html` holds the figures they share. The NHS costs
page, `/landmark-numbers/nhs-costs/` (`_pages/landmark-numbers-nhs-costs.html`),
reads `_data/landmark_ncc.json`, which
`scripts/landmark_numbers/update_ncc.py` builds from NHS England's latest
National Cost Collection: national averages compared with Guy's and St Thomas'
(provider code RJ1), plus the trust's cost index. The performance page,
`/landmark-numbers/nhs-performance/` (`_pages/landmark-numbers-nhs-performance.html`),
reads `_data/landmark_performance.json`, which
`scripts/landmark_numbers/update_performance.py` builds from NHS England's public
data gateway: eight waiting-time measures for GSTT, England and the ten
Shelford Group teaching hospitals. The NHS in numbers page,
`/landmark-numbers/nhs-in-numbers/` (`_pages/landmark-numbers-nhs-in-numbers.html`),
combines the cost collection figures with curated figures in
`_data/landmark_nhs.json` (budget, population, workforce, GP appointments and the
waiting list), each with its period and source. Its Capacity section reads
`_data/landmark_beds.json`, which `scripts/landmark_numbers/update_beds.py` builds
from NHS England's quarterly bed statistics (KH03): beds open overnight by type,
how full they are, day-only beds, the same quarter a year earlier and the long-run
fall since 1987/88. The OECD comparison of beds per 1,000 people is a curated
figure in `landmark_nhs.json` (`oecd_beds`). Its per-day, per-person and "1 in" figures are calculated on the page. `_includes/thousands.html` formats
numbers with commas. The UK and its nations section is an overview page,
`/landmark-numbers/uk-and-nations/` (`_pages/landmark-numbers-uk-and-nations.html`), with six topic pages
under it (`_pages/landmark-numbers-uk-*.html`): people, economy, defence, energy, food, and law and order.
All of them read `_data/landmark_uk.json`: curated figures for the UK, England, Scotland, Wales and
Northern Ireland in `groups`, plus UK-wide figures in `uk_only`, each with its period and source.
On the economy page, the `gdp` group holds each nation's GDP and the share of output from key
sectors, and `uk_only.gdp` holds UK GDP, output by sector, growth by sector and industry since 2019,
the Industrial Strategy's priority sectors and the ten largest FTSE 100 companies
(`uk-gdp.html`, `uk-growth.html`, `uk-companies.html`).
`_data/landmark_uk_pages.yml` lists the topic pages and their sections, which drive the jump menu
(`_includes/uk-nav.html`) and the overview tiles. Each topic is built from includes: `uk-table.html`
draws a nations table (shading the highest and lowest rate; measures marked `"count": true` aren't
shaded), and `uk-energy.html`, `uk-food.html`, `uk-justice.html` and the like draw the rest.
Sources are numbered with `uk-src.html` and listed at the end of each section by `uk-src-list.html`.
`_includes/fmt.html` formats the numbers.

To refresh the figures, go to **Actions → Refresh landmark numbers → Run
workflow**, or change `_data/landmark_refresh.txt`. The Action fetches the
latest costs, waiting times and bed figures, commits the JSON files to main (it always updates the "last checked"
date) and the site redeploys. A quarterly Claude scheduled task starts it by
pushing a change to that file on a `claude/landmark-refresh...` branch, then
checks the result and reports what changed. Those branches can be deleted.
The same task checks the curated figures in `_data/landmark_nhs.json` and
`_data/landmark_uk.json` for newer
releases and opens a pull request when it finds any, so you can review them before
they go live.

## Images

Images are stored under `assets/images/uploads/`. `scripts/fetch-images.sh`
downloads any missing ones from the WordPress site (the list is in
`scripts/wp-images.txt`), and both deploy setups run it on every build.
The **Fetch WordPress images** GitHub Action does this for you: it runs the
script on GitHub and commits any missing images. It runs automatically when
the image list changes, and you can start it any time from the repo's
**Actions** tab → **Fetch WordPress images** → **Run workflow**. To do it by
hand instead:

```sh
./scripts/fetch-images.sh
git add assets/images && git commit -m "Add images from WordPress"
```

## Run locally

Needs Ruby 3.x. (Or open the repo in GitHub Codespaces — the dev container has
Jekyll ready.)

```sh
bundle install
./scripts/fetch-images.sh
bundle exec jekyll serve
```

Then open http://localhost:4000.

## Deploy to Netlify

1. In Netlify, choose **Add new site → Import an existing project** and pick
   this GitHub repo.
2. Netlify reads `netlify.toml`, so the build command
   (`./scripts/fetch-images.sh && bundle exec jekyll build`) and publish
   directory (`_site`) are filled in for you. Click **Deploy**.
3. Optional: under **Domain management**, add your custom domain.

## Deploy to GitHub Pages

1. Merge this branch into `main`.
2. In the repo on GitHub, go to **Settings → Pages** and set **Source** to
   **GitHub Actions**.
3. The workflow in `.github/workflows/pages.yml` builds and deploys on every
   push to `main`. The site appears at
   `https://<your-username>.github.io/discerninglearning/` (the workflow sets
   the base URL for you), or at your custom domain if you add one under
   **Settings → Pages**.

## Moving perrinshanks.com off WordPress

All published pages and posts are now here, with the same URLs. Commit the
images first (see above), then point the perrinshanks.com DNS at Netlify or
GitHub Pages. Comments and email subscriptions from WordPress are not carried
over.
