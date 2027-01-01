# The Billable Unit

**Is AI changing what clients pay for, or only what vendors say? And when the price is fixed, who keeps the saving?**

**Live page:** https://lokpriye96.github.io/the-billable-unit/

![How many of these ten IT firms moved toward fixed price?](docs/social-card.png)

Independent research on public data by Utkarsh Saxena. Ten IT services firms, 2018 to 2026, each compared with its own past: Cognizant, Coforge, Endava, EPAM, Globant, Grid Dynamics, Infosys, LTM, Mphasis and Wipro.

## What it finds

| # | Finding | Evidence |
|---|---|---|
| 1 | **There is no market-wide move.** Since 2022, the share of revenue at a fixed price went up by 4 points or more at five of the ten, went down at two, and stayed about the same at three. Four more firms give the same answer: of fourteen, six went up, five stayed about the same, three went down. | `data/contract_mix.csv`, `data/more_firms.csv` |
| 2 | **Only two of the five moves have no simpler reason.** Cognizant was already climbing, LTM's rise is maintenance work, and Globant had just bought two companies. That leaves EPAM in 2024 and Mphasis in the year to March 2026. | The page, *So is it AI?* |
| 3 | **Moving to fixed price brought no clear gain in growth or margin.** Ranked by pricing move, the firms show no link with revenue growth (−0.15) or with gross margin (−0.03). Of the ten, the fastest grower and the slowest both moved away from fixed price. | `data/revenue.csv`, `data/gross_margin.csv` |
| 4 | **Vendors show no sign of keeping the saving yet.** Gross margin fell at seven of the nine IT firms where it can be measured. | `data/gross_margin.csv` |
| 5 | **The one outcome-pricing record I found stayed small.** WNS, an outsourcer, published its outcome-based share: 1.4% of revenue at the peak in fiscal 2012 (1.7% without repair payments), 0.3% in fiscal 2017. In fiscal 2018 it moved the line into "Others". | `data/near_outcome.csv` |
| 6 | **Paying per finished item, one step below an outcome, also has a smaller share now.** From 16.0% to 8.4% of revenue at Mphasis and from 10.0% to 9.2% at Cognizant, the two of the ten that file it separately. | `data/near_outcome.csv` |

**So what:** do not judge a vendor's AI pricing by its fixed-price share. Ask what the price counts, whether the fee falls if the result is missed, and who confirms the result.

## What you can do on the page

- Guess first, then see what the filings show.
- Move the cut-off and watch the verdict change.
- Change a contract and see who keeps the saving.
- Place six real price tags by what they charge for.
- Test any deal: outcome contract, or only the label?
- Vote on six close calls before reading mine.

## Method

- **Four kinds of evidence, kept apart.** Filed: company accounts. Said: calls and interviews. Charged: public price pages. Ground: comments on my own posts.
- **Grades.** A: filed or reported by the company. B: said by the company, or calculated from its numbers. C: from a third party.
- **Starting point.** The last reporting year before ChatGPT could matter: calendar 2022, or the year to March or June 2022. Coforge uses its December 2021 quarter.
- **Dates.** Every company claim carries the exact date it was made and was re-checked at source on 1 January 2027.

- **Why these ten.** They publish how clients pay, with a 2022 starting point and a later full year. TCS, Accenture, HCLTech and Capgemini do not. Birlasoft, Happiest Minds, KPIT and LTTS were added afterwards as a test of the choice.

## Limits

- A rise in fixed price does not prove AI caused it, and fixed price is not outcome pricing.
- Ten firms are not the whole market and can hide a weak link. Leaving out any one firm keeps the growth score between −0.43 and 0.17.
- Labels differ between firms, so levels are not compared. LTM's line is everything not billed by the hour; its purely fixed-price work fell from 13.7% to 7.4% of revenue. Counted that way the ten read four up, three little changed, three down.
- The 4-point cut-off is a choice. At 5 points on full-year figures the split is four up, two down, four little changed.
- Growth is as reported and includes companies bought. Wages, currency and acquisitions also move margins.
- McKinsey says about a quarter of its fees depend on results. It is private and no accounts were found that show the split, so the claim is shown but not counted.
- Revenue moves later than new contracts, so a shift in new deals may not show yet.
- WNS is one outsourcer before today's AI. Its record is a warning, not a forecast.
- No interviews were held for this version.
- **Tested and dropped:** five large firms seem to be meeting near half fixed price. Measured the same way, most of that pattern disappears.

## How it is checked

| Check | What it proves |
|---|---|
| `tests/test_numbers.py` | Recomputes every share, headline and score, and proves each tracked fact sits on one tab only |
| `tests/look.py` | Uses every control at desktop and phone size, light and dark, and fails on errors or sideways scrolling |
| `tools/check_links.py` | Opens every source link, on each change and every Monday. A dead page fails the check; sites that refuse robots, such as sec.gov, are listed to open by hand |
| `tools/check_live.py` | Proves the live site serves exactly the files in `docs/`, after each publish and daily |

Rebuild: `python3 src/make_data.py && python3 src/build.py && python3 tests/test_numbers.py`

## How this was built

- **AI assistance, disclosed.** I built this project with an AI assistant.
- **My role:** the business question, the scope, the standards (public data only, every number sourced, limits stated), and responsibility for every published claim.
- **The AI assistant's role:** finding sources, entering figures, writing the code, and drafting the text, including first drafts of the six judgement calls.

Earlier work: [AI competitive intelligence tracker](https://lokpriye96.github.io/ai-ci-tracker/) · [GenAI services market analytics](https://lokpriye96.github.io/genai-services-market-analytics/)

## Licence

Content: [CC BY-NC-ND 4.0](LICENSE-CONTENT.md). Code: [MIT](LICENSE-CODE). Public information only. Independent work, not commissioned or paid for by any company named. Not investment, legal or contract advice.
