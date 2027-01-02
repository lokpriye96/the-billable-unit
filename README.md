# The Billable Unit

**Is AI changing what clients pay for, or only what vendors say? And when the price is fixed, who keeps the saving?**

**Live page:** https://lokpriye96.github.io/the-billable-unit/

![How many of these ten IT firms moved toward fixed price?](docs/social-card.png)

Independent research on public data by Utkarsh Saxena. Ten IT services firms, 2018 to 2026, each compared with its own past: Cognizant, Coforge, Endava, EPAM, Globant, Grid Dynamics, Infosys, LTM, Mphasis and Wipro.

## What it finds

| # | Finding | Evidence |
|---|---|---|
| 1 | **Not at every firm.** This is about these ten firms, not the whole market. Since 2022, the share of revenue at a fixed price, or on the nearest line each firm files, went up by 4 points or more at five of the ten, went down at two, and stayed about the same at three. Labels matter a little: of the six firms that publish a plain fixed-price figure, four went up, two stayed about the same and none went down. With four more firms added, six of fourteen went up, five stayed about the same and three went down. | `data/contract_mix.csv`, `data/more_firms.csv` |
| 2 | **Five went up. Three have another likely explanation. Two are not explained yet.** Not explained does not mean AI did it. Cognizant was already rising, LTM's rise is maintenance work, and Globant had just bought two companies. That leaves EPAM in 2024 and Mphasis in the year to March 2026. Mphasis's management credits large outcome-based deals, but files no figure for them. For the two that went down, AI is neither shown nor ruled out: Wipro fell 4.1 points in the year before ChatGPT, and Coforge fell from 50.4% to 42.5% in the quarter it added Cigniti (49.0% without it). | The page, *So is it AI?*; `data/coforge_cigniti.csv` |
| 3 | **The firms that moved most did not clearly do better.** Ranked by pricing move per year, the firms show no clear link with revenue growth (−0.14, ten firms) or with gross margin (−0.27, nine firms). These are Spearman rank scores: +1 means the same order, 0 no link, −1 the opposite order. Ties would share the average rank; there are none. This is a comparison, not proof, and it says nothing about cause. | `data/revenue.csv`, `data/gross_margin.csv` |
| 4 | **The accounts cannot show who keeps the AI saving.** Gross margin fell at seven of the nine IT firms where it can be measured, but wages, currency and purchases move it too. | `data/gross_margin.csv` |
| 5 | **The one outcome-pricing record I found in filings stayed small.** WNS, an outsourcer, published its outcome-based share: 1.4% of revenue at the peak in fiscal 2012 (1.7% without repair payments), 0.3% in fiscal 2017. From fiscal 2018 it sits inside "Others", so its share can no longer be seen. Other firms may offer such contracts; none was found that files them separately. | `data/outcome_and_transaction.csv` |
| 6 | **Transaction-based work also has a smaller share now.** Mphasis prices it per "unit of Output", and output is not the client's outcome. From 16.0% to 8.4% of revenue at Mphasis and from 10.0% to 9.2% at Cognizant, the two of the ten that file it separately. | `data/outcome_and_transaction.csv` |
| 7 | **One company, one year, three numbers.** For fiscal 2025, the text of WNS's report says 28.8% of revenue came from non-linear pricing. The table in the same report gives 26.5% not billed by headcount. Capgemini's slides on buying WNS say 24%. Two of them can be traced. 28.8% is the table's figure for the year before, and WNS does not say why its text gives it for fiscal 2025. 24% leaves repair payments out of revenue, as a footnote in the slides says; on that total the table gives 23.7%. | `data/wns_three_numbers.csv` |
| 8 | **Ask how Cognizant is paid, and you get four answers.** In 2026 its CEO said 50% fixed price and 10% outcome-based, then about 58% for fixed price and transaction work together. Its CFO agreed that about 58% was fixed price. The filing says 49.3%, or 58.2% with transaction work, and has no outcome line. | `src/content.py`, `data/contract_mix.csv` |

**So what:** do not judge a vendor's AI pricing by its fixed-price share. Ask what the price counts, whether the fee falls if the result is missed, and who confirms the result.

## What you can do on the page

- Read the project in 20 seconds: who pays whom, why AI matters, what was checked and what it tries to settle.
- New to IT contracts? One switch explains every chart in plain words: what it means, what it cannot tell you and why it matters. Dotted words show their meaning, and a glossary lists them all.
- Start with one picture of why the contract decides who gains from AI.
- Guess first, then see what the filings show.
- Move the cut-off and watch the verdict change.
- Follow the chain: 10 firms checked, 5 went up, 2 not explained yet, 0 shown to be AI.
- Tap a vendor: its history, whether it is AI, and one question to ask.
- See where the biggest movers rank on growth and margin. They do no better than chance.
- Change a contract and see who keeps the saving, and what each year of waiting costs the client.
- Place five real AI price tags by what they charge for. Maximus, a government contractor, is shown apart: 57% of its revenue is "performance-based", which includes payment per call or milestone, while its employment contracts typically pay on results.
- See four companies that gave an outcome number. None was found in their accounts.
- Test any deal and get one of five levels, from paying for work to an outcome contract.
- Vote on seven close calls before reading mine.
- See what the evidence shows and what it does not prove.
- Copy three questions for your next meeting, or all seven, by role. Each one links back to the finding it comes from.
- Follow three worked examples, Cognizant, WNS and Grid Dynamics, from the line in the filing to the sum, the doubt and the conclusion.

## Method

- **Four kinds of evidence, kept apart.** Filed: company accounts. Said: calls and interviews. Charged: public price pages. Ground: comments on my own posts, which are anecdotes, not proof. Both posts are linked on the page.
- **What this is.** A study of changes in the reported contract mix of ten selected IT services firms. Public information only: filed revenue, what companies say, public price pages and public comments. It cannot show negotiated prices or client invoices.\n- **Grades.** A: filed or reported by the company. B: said by the company, or calculated from its numbers. C: from a third party.
- **Starting point.** 2022 is a reference point, not a year without AI. ChatGPT launched on 30 November 2022. The page uses calendar 2022, or the year to March or June 2022. "Last full year" is twelve months for every firm.
- **Dates.** Every company claim carries the exact date it was made and was re-checked at source on 1 and 2 January 2027.
- **Sources.** `data/sources.csv` gives each source its publisher, type, kind of evidence, the period or event it covers and, where the document shows one, the day it was filed or published. `data/contract_mix.csv` gives each share its amount, total, currency, period, calculation, what it is a share of and the name of the line in the latest filing.\n- **Worked examples.** `data/worked_examples.csv` holds the full contract table as printed in each of the seven filings used.
- **Why these ten.** They publish how clients pay, with a 2022 starting point and a later full year. TCS, HCLTech, Accenture, Capgemini and Tech Mahindra do not publish a comparable split. Birlasoft, Happiest Minds, KPIT and LTTS were added afterwards to test the choice. Fourteen firms are still not a sample of the whole industry.

## Limits

- A rise in fixed price does not prove AI caused it, and fixed price is not outcome pricing.
- A fixed price is how the client pays, not how revenue is counted. Grid Dynamics records even fixed-fee revenue by the hours worked.
- The buyer survey covers 304 executives. Its "outcome-linked" contracts also include pricing on usage and shared risk. All three figures use the same 304 people, but the survey does not show how the answers overlap.
- Ten firms are not the whole market and can hide a weak link. Leaving out any one firm keeps the growth score between −0.42 and 0.18, and the margin score between −0.52 and 0.05. With the total move since 2022 instead of the move per year, the scores are −0.15 and −0.17.
- Labels differ between firms, so levels are not compared. Wipro adds volume work to fixed price. Coforge adds fixed-monthly, transaction-based and outcome-based work, and moved fixed-capacity work to its hourly line between its 2022 and 2026 accounts. LTM's line is everything not billed by the hour; its purely fixed-price work fell from 13.7% to 7.4% of revenue. Counted that way the ten read four up, three little changed, three down.
- The 4-point cut-off is a choice. At 5 points on full-year figures the split is four up, two down, four little changed.
- The main view gives the five Indian firms four years and the others three, because it uses the newest full year. With the same three years for every firm (2022 to 2025), five went up, four stayed about the same and one went down. Three of the five rose by less than 5 points.
- Growth is as reported and includes companies bought. Wages, currency and acquisitions also move margins.
- McKinsey says about a quarter of its fees depend on results. It is private and no accounts were found that show the split, so the claim is shown but not counted.
- Revenue moves later than new contracts, so a shift in new deals may not show yet.
- WNS is one outsourcer before today's AI. Its record is a warning, not a forecast.
- WNS files its headcount share on two totals. From fiscal 2022 to 2025 it rose from 63.4% to 73.5% of all revenue, and from 68.5% to 76.3% without repair payments (`data/wns_without_repair_payments.csv`). The page uses all revenue.
- No interviews were held for this version.
- **Tested and dropped:** five large firms seem to be meeting near half fixed price. Measured the same way, most of that pattern disappears.

## How it is checked

| Check | What it proves |
|---|---|
| `tests/test_numbers.py` | Recomputes every share, headline and score, every number in the plain-words text and every filed table in the worked examples, and proves each tracked fact sits on one tab only |
| `tests/look.py` | Uses every control at desktop and phone size, light and dark, and fails on errors or sideways scrolling |
| `tools/check_links.py` | Opens every source link, on each change and every Monday. A dead page fails the check; sites that refuse robots, such as sec.gov, are listed to open by hand |
| `tools/check_live.py` | Proves the live site serves exactly the files in `docs/`, after each publish and daily |

Rebuild: `python3 src/make_data.py && python3 src/build.py && python3 tests/test_numbers.py`

## How this was built

- **AI assistance, disclosed.** I built this project with an AI assistant.
- **My role:** the business question, the scope, the standards (public data only, every number sourced, limits stated), and responsibility for every published claim.
- **The AI assistant's role:** finding sources, entering figures, writing the code, and drafting the text, including first drafts of the seven judgement calls.

Earlier work: [AI competitive intelligence tracker](https://lokpriye96.github.io/ai-ci-tracker/) · [GenAI services market analytics](https://lokpriye96.github.io/genai-services-market-analytics/)

## Licence

Content: [CC BY-NC-ND 4.0](LICENSE-CONTENT.md). Code: [MIT](LICENSE-CODE). Public information only. Independent work, not commissioned or paid for by any company named. Not investment, legal or contract advice.
