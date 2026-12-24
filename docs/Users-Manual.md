# User's Manual — Meat Price Explorer

For anyone visiting the project site at **schirko.com/scott/meat-prices**. It explains
what each part does, how to use it, and what to do when something doesn't look right.

## What the site is

A data project that answers one question: why do beef, pork and chicken cost what they
do now? It uses free government data (Bureau of Labor Statistics, U.S. Department of
Agriculture, U.S. Drought Monitor), updated monthly. Everything is read-only: there are
no accounts, forms or cookies.

## The front page

| Part | What it shows |
|---|---|
| Header line | The months covered ("2015 to <latest month>") |
| Buttons | Explore the data, Key findings, The presentation, Findings and methods explained, Read the analysis, View code on GitHub |
| Milestone line | How far the project's written plan has got; click it to jump to the Milestones table |
| Four number tiles | Ground beef since 2015, beef after inflation, the beef cow herd since 2019, ranchers' share of each beef dollar |
| The verdict | Whether today's prices are justified, meat by meat |
| Key findings and charts | The main results in plain language |
| The story, as a presentation | View the 14-slide presentation, or download it (see below) |
| The analysis, step by step | Every notebook, in order, with a one-line description |
| Milestones | Each milestone of the plan, its status and the day it was finished |
| More | Findings and methods explained, every decision, data sources, column dictionary, the full plan |

The dark bar at the top of every page has **← Portfolio** (back to the portfolio) and
links to Overview, Explore, Notebooks and Docs.

## The interactive explorer (Explore the data)

1. **Pick a meat:** beef, pork, chicken, or **All meats** (all three as an index, 2015 = 100).
2. **Prices:** "at the time" (what shoppers paid) or **after inflation** (in today's dollars).
3. **Year:** "All years", or one year for a month-by-month view of that year, its events
   and a short note on what happened.
4. **Events:** turn the event markers on or off.
5. **Compare with** (All meats view): add grocery categories such as eggs, dairy or
   groceries overall.
6. **Who gets the dollar:** bars split each pound of beef into the rancher's, packer's and
   store's parts, by year. Tap a year to open it above.

Your choices are kept in the page address, so you can copy the link to share that exact view.

## The presentation

- **View the presentation** opens it in your browser.
- **Downloads:** PDF (read or print), PowerPoint (editable, with speaker notes), Web page
  (one file that works offline), Slide images (every slide as a PNG, in a zip).

## The notebooks

Each notebook page shows the code, its result, then how to read it and what it means.
`/scott/meat-prices/notebooks/` lists them all on one page. They're the full working, for
readers who want to check the method.

## Reading the numbers

- **"After inflation" / "real":** adjusted so every year is in today's dollars. A meat that's
  cheaper after inflation rose less than prices in general.
- **National averages:** your store will differ. The government's ground beef price covers
  regular ground beef; leaner blends, sirloin or organic cost more.
- **Data lag:** each month's prices come out around the middle of the next month.

## When something doesn't work

| Problem | What to do |
|---|---|
| The page still shows last month's data | Hard-refresh (Ctrl+F5). The data updates once a month, after the government releases it. |
| The explorer is blank | Make sure JavaScript is on, and try another browser. |
| A download doesn't start | Try right-click → Save link as. The files are 1–4 MB. |
| A notebook page is slow | Notebook pages hold many charts; give them a few seconds. |
| A number looks wrong | The data sources and every decision are linked under "More"; the notebooks show each calculation. |

## For the owner (updating the site)

Updating the data, the write-ups or the presentation needs a terminal and the project's code:
see Training-Guide.md, section 3 (Monthly refresh) and section 6 (Upkeep).
