"""Writes the source-of-truth CSV files. Every share is calculated from numerator and denominator where the filing gives both."""
import re, csv, pathlib
D = pathlib.Path(__file__).resolve().parents[1] / "data"
S = {  # id: (title, url)
 "mphG22": ("Mphasis group overview, year to March 2022", "https://www.mphasis.com/content/dam/mphasis-com/global/en/investors/financial-results/2022/q4-group-overview-mda.pdf"),
 "mphG24": ("Mphasis group overview, year to March 2024", "https://www.mphasis.com/content/dam/mphasis-com/global/en/investors/financial-results/2024/q4-group-overview-mda.pdf"),
 "mphG26": ("Mphasis group overview, year to March 2026", "https://www.mphasis.com/content/dam/mphasis-com/global/en/investors/financial-results/2026/q4-group-overview-mda.pdf"),
 "ltmR23": ("LTIMindtree results, year to March 2023", "https://www.businesswire.com/news/home/20230427005570/en"),
 "ltmC26": ("LTM earnings call, 23 Apr 2026", "https://nsearchives.nseindia.com/corporate/LTI_29042026130252_Intimationtostockexchanges2.pdf"),
 "witR22": ("Wipro results, year to March 2022, Form 6-K", "https://www.sec.gov/Archives/edgar/data/1123799/000119312522138676/d356816dex991.htm"),
 "witR26": ("Wipro results, year to March 2026, Form 6-K", "https://www.sec.gov/Archives/edgar/data/1123799/000119312526161792/d92697dex991.htm"),
 "infyR22": ("Infosys US dollar accounts, year to March 2022", "https://www.infosys.com/investors/reports-filings/quarterly-results/2021-2022/q4/documents/ifrs-usd-earnings-release.pdf"),
 "infyR26": ("Infosys results, year to March 2026", "https://www.infosys.com/investors/reports-filings/quarterly-results/2025-2026/q4/documents/ifrs-usd-press-release.pdf"),
 "mck": ("Business Insider on McKinsey, 17 Nov 2025", "https://finance.yahoo.com/news/ai-reshaping-mckinsey-makes-money-195132745.html"),
 "bir22": ("Birlasoft annual report, year to March 2022", "https://www.birlasoft.com/sites/default/files/resources/downloads/investors/birlasoft-limited-annual-report-2021-22.pdf"),
 "bir26": ("Birlasoft annual report, year to March 2026", "https://www.birlasoft.com/sites/default/files/resources/downloads/investors/annual-reports/annual-report-2025-26.pdf"),
 "kpit22": ("KPIT investor update, year to March 2023, with 2022", "https://www.bseindia.com/xml-data/corpfiling/AttachHis/feeb52b4-97a7-4b9d-95c8-b1eb9317591e.pdf"),
 "kpit26": ("KPIT investor update, year to March 2026", "https://www.bseindia.com/xml-data/corpfiling/AttachHis/106e8aaa-64bd-40f1-91f1-9c3daa4b9b8d.pdf"),
 "ltts22": ("LTTS investor release, year to March 2022", "https://www.ltts.com/system/files/2022-04/LTTS-Q4FY22-Investor-Release.pdf"),
 "ltts26": ("LTTS investor release, year to March 2026", "https://www.ltts.com/system/files/2026-04/Q4FY26_Investor_Release.pdf"),
 "hap22": ("Happiest Minds fact sheet, September 2022 quarter", "https://www.bseindia.com/xml-data/corpfiling/AttachHis/c2db27b3-7e58-4d1e-add0-d84835e043a2.pdf"),
 "hap26": ("Happiest Minds fact sheet, year to March 2026", "https://www.bseindia.com/xml-data/corpfiling/AttachHis/fb87716e-e340-4051-8bf6-86c5a15bfc35.pdf"),
 "cigniti": ("Coforge completes its Cigniti purchase, DataQuest India", "https://www.dqindia.com/news/coforge-completes-acquisition-of-cigniti-technologies-11784421"),
 "wns12": ("WNS Form 20-F, fiscal 2012", "https://www.sec.gov/Archives/edgar/data/1356570/000119312512185018/d338186d20f.htm"),
 "wns15": ("WNS Form 20-F, fiscal 2015", "https://www.sec.gov/Archives/edgar/data/0001356570/000119312515171216/d905427d20f.htm"),
 "wns17": ("WNS Form 20-F, fiscal 2017", "https://www.sec.gov/Archives/edgar/data/0001356570/000119312517217859/d369012d20f.htm"),
 "ctsh18": ("Cognizant Q4 2018 results presentation", "https://cognizant.q4cdn.com/123993165/files/doc_presentations/2018/q4-earnings-presentation.pdf"),
 "ctsh19": ("Cognizant 2019 Form 10-K", "https://cognizant.q4cdn.com/123993165/files/doc_financials/2019/q4/cognizant-2019-10k.pdf"),
 "ctshK": ("Cognizant Form 10-K, 2022", "https://www.sec.gov/Archives/edgar/data/1058290/000105829023000027/R47.htm"),
 "ctsh25": ("Cognizant 2025 Form 10-K, revenue by contract type", "https://www.sec.gov/Archives/edgar/data/1058290/000105829026000008/R48.htm"),
 "ctshQ3": ("Cognizant Form 10-Q, September 2026", "https://www.sec.gov/Archives/edgar/data/1058290/000105829026000041/R24.htm"),
 "ctshAR23": ("Cognizant 2023 annual report", "https://www.cognizant.com/en_us/about/documents/2023-annual-report.pdf"),
 "ctshAR24": ("Cognizant 2024 annual report", "https://cognizant.q4cdn.com/123993165/files/doc_financials/2024/ar/CTSH-2024-Annual-Report_Final2.pdf"),
 "ctshAR25": ("Cognizant 2025 annual report", "https://cognizant.q4cdn.com/123993165/files/doc_financials/2025/ar/2025_Annual_Report_Final.pdf"),
 "ctshJPM": ("Cognizant at the J.P. Morgan conference, 18 May 2026", "https://stockanalysis.com/stocks/ctsh/transcripts/666780-j-p-morgan-54th-annual-global-technology-media-and-communications-conference/"),
 "ctshBMO": ("Cognizant at the BMO conference, 12 Nov 2026", "https://stockanalysis.com/stocks/ctsh/transcripts/794470-bmo-capital-technology-and-innovation-leaders-conference/"),
 "ctshCall": ("Cognizant Q3 2026 earnings call transcript", "https://cognizant.q4cdn.com/123993165/files/doc_earnings/2026/q3/transcript/Transcript_CTSHQ3-2026-Earnings-Call.pdf"),
 "infy25": ("Infosys Form 20-F, fiscal 2025", "https://www.sec.gov/Archives/edgar/data/1067491/000095017025091925/infy-20250331.htm"),
 "infy26": ("Infosys Form 20-F, fiscal 2026", "https://www.sec.gov/Archives/edgar/data/1067491/000119312526270520/infy-20260331.htm"),
 "infy22": ("Infosys Form 20-F, fiscal 2022", "https://www.sec.gov/Archives/edgar/data/1067491/000156459022023521/infy-20f_20220331.htm"),
 "infyH1": ("Infosys Form 6-K, September 2026 quarter", "https://www.sec.gov/Archives/edgar/data/0001067491/000106749126000044/exv99w07.htm"),
 "wit21": ("Wipro Form 20-F, fiscal 2021", "https://www.sec.gov/Archives/edgar/data/1123799/000119312521186704/Financial_Report.xlsx"),
 "wit22": ("Wipro Form 20-F, fiscal 2022", "https://www.sec.gov/Archives/edgar/data/1123799/000119312522170560/Financial_Report.xlsx"),
 "wit23": ("Wipro Form 20-F, fiscal 2023", "https://www.sec.gov/Archives/edgar/data/1123799/000095017023023911/Financial_Report.xlsx"),
 "wit24": ("Wipro accounts, March 2024", "https://www.wipro.com/content/dam/nexus/en/investor/quarterly-results/2023-2024/q4fy24/consolidated-financial-statement-q4fy24.pdf"),
 "wit24K": ("Wipro Form 20-F, fiscal 2024", "https://www.sec.gov/Archives/edgar/data/1123799/000095017024063468/Financial_Report.xlsx"),
 "wit26": ("Wipro accounts, March 2026", "https://www.wipro.com/content/dam/nexus/en/investor/quarterly-results/2025-2026/q4fy26/consolidated-financial-statement-q4fy26.pdf"),
 "mph21": ("Mphasis annual report 2021", "https://www.mphasis.com/content/dam/mphasis-com/global/en/home/mphasis-annual-report-2021.pdf"),
 "mph22": ("Mphasis annual report 2022", "https://www.mphasis.com/content/dam/mphasis-com/global/en/investors/annual-reports/mphasis-annual-report-2022.pdf"),
 "ltm23": ("LTIMindtree consolidated accounts, fiscal 2023", "https://www.ltm.com/content/dam/ltimcorporatewebsite/annual-reports-2023/pdfs/ltm-financials.pdf"),
 "ltm26": ("LTM consolidated accounts, fiscal 2026", "https://ltm.com/content/dam/ltimcorporatewebsite/annual-report-2026/ltm-limited-iar-2025-26-consolidated-financial-statements.pdf"),
 "wns18": ("WNS Form 20-F, fiscal 2018", "https://www.sec.gov/Archives/edgar/data/1356570/000119312518165444/d519691d20f.htm"),
 "wns22": ("WNS Form 20-F, fiscal 2022", "https://www.sec.gov/Archives/edgar/data/1356570/000119312522153033/d22278d20f.htm"),
 "hclO22": ("HCLTech investor release, 12 Oct 2022", "https://www.hcltech.com/sites/default/files/document/open/quarter-results/2022-10/HCLTech_Q2_FY23_Investor_Release.pdf"),
 "hcl26": ("HCLTech investor release, 21 Apr 2026", "https://www.hcltech.com/sites/default/files/document/open/quarter-results/2026-04/hcltech-q4-fy26-investor-release.pdf"),
 "cap25": ("Capgemini 2025 consolidated accounts", "https://investors.capgemini.com/en/file/30106?download=1"),
 "tm26": ("Tech Mahindra annual report 2025-26", "https://insights.techmahindra.com/investors/tml-integrated-annual-report-fy-2025-26.pdf"),
 "mph24": ("Mphasis annual report 2024", "https://www.mphasis.com/content/dam/mphasis-com/global/en/investors/annual-reports/2024/mphasis-annual-report-2024.pdf"),
 "mph25": ("Mphasis annual report 2025", "https://www.mphasis.com/content/dam/mphasis-com/global/en/investors/annual-reports/2025/mphasis-annual-report-2025.pdf"),
 "mph26": ("Mphasis annual report 2026", "https://www.mphasis.com/content/dam/mphasis-com/global/en/investors/annual-reports/2026/mphasis-annual-report-2026.pdf"),
 "mphCFO": ("Mphasis CFO presentation, 27 May 2026", "https://www.mphasis.com/content/dam/mphasis-com/global/en/investors/financial-results/2027/Mphasis-Financial-Perspectives.pdf"),
 "cofF22": ("Coforge fact sheet, year to March 2022", "https://www.coforge.com/hubfs/Factsheet-Q4FY22.pdf"),
 "cofF23": ("Coforge results, year to March 2023", "https://www.coforge.com/hubfs/Press-Release-Intimation-Q4.pdf"),
 "cofF24": ("Coforge results, year to March 2024", "https://www.coforge.com/hubfs/Press_Release_Intimation_May_02_2024.pdf"),
 "cofF26": ("Coforge results, year to March 2026, with 2025", "https://nsearchives.nseindia.com/corporate/COFORGE_05052026163751_Press_releaseMay05.pdf"),
 "cofQ2": ("Coforge results, September 2024 quarter, with and without Cigniti", "https://nsearchives.nseindia.com/corporate/COFORGE_22102024235618_PR_Intimation.pdf"),
 "cofAR22": ("Coforge annual report 2021-22", "https://www.coforge.com/hubfs/Coforge-Annual-Report-FY%202021-22.pdf"),
 "cofAR26": ("Coforge annual report 2025-26", "https://www.bseindia.com/xml-data/corpfiling/Attachhis/b6778798-69aa-4fea-b818-8182497957b3.pdf"),
 "hfsS": ("HFS Research with EY, 15 Jul 2026: Stop buying AI like labor", "https://www.hfsresearch.com/research/stop-buying-ai-like-labor/"),
 "cof23": ("Coforge fact sheet, December 2022 quarter", "https://www.coforge.com/hubfs/Fact-Sheet-Q3FY23.pdf"),
 "cof24": ("Coforge fact sheet, December 2023 quarter", "https://nsearchives.nseindia.com/corporate/COFORGE_22012024154546_PressRelease.pdf"),
 "cof26": ("Coforge fact sheet, December 2025 quarter", "https://www.coforge.com/hubfs/Intimation-of-Press-Release-Fact-Sheet-Web-Presentation.pdf"),
 "cof27": ("Coforge fact sheet, September 2026 quarter", "https://nsearchives.nseindia.com/corporate/COFORGE_23102026162532_2FactSheetWebPresentationF.pdf"),
 "cofQ2c": ("Coforge earnings call transcript, 23 Oct 2026", "https://investors.coforge.com/hubfs/Coforge-Limited-Earnings-Call-Transcript-Q2FY27-October-23-2026.pdf"),
 "cofQ1": ("Coforge earnings call transcript, 28 Jul 2026", "https://investors.coforge.com/hubfs/Coforge_Q1FY27%20Earnings%20Conference%20Call%20Transcript.pdf"),
 "cofCall": ("Coforge earnings call, 23 Oct 2026", "https://stockanalysis.com/quote/nse/COFORGE/transcripts/716255-q2-26-27/"),
 "ltm25": ("LTIMindtree consolidated accounts, fiscal 2025", "https://www.ltm.com/annual-report-2025/pdfs/ltm-ir-2024-25-consolidated-financial-statements.pdf"),
 "glob20": ("Globant Form 20-F, 2020", "https://www.sec.gov/Archives/edgar/data/1557860/000110465921029294/glob-20201231.htm"),
 "glob21": ("Globant Form 20-F, 2021", "https://www.sec.gov/Archives/edgar/data/1557860/000162828022004280/glob-20211231.htm"),
 "glob24": ("Globant 2024 audited accounts", "https://filecache.investorroom.com/mr5ir_globant/687/download/3.%20IFRS%202024%20Financial%20Statements%20and%20Audit%20Report.pdf"),
 "glob25": ("Globant 2025 audited accounts", "https://filecache.investorroom.com/mr5ir_globant/796/download/3.%20IFRS%202025%20Financial%20Statements%20and%20Audit%20Report.pdf"),
 "glob25K": ("Globant Form 20-F, 2025", "https://www.sec.gov/Archives/edgar/data/1557860/000162828026012910/glob-20251231.htm"),
 "glob23R": ("Globant 2023 full-year results", "https://investors.globant.com/2024-02-15-Globant-Reports-2023-Fourth-Quarter-and-Full-Year-Financial-Results"),
 "globQ2": ("Globant Q2 2026 earnings call", "https://www.fool.com/earnings/call-transcripts/2026/08/20/globant-glob-q2-2026-earnings-call-transcript/"),
 "globQ3": ("Globant Q3 2026 results, Form 6-K", "https://www.sec.gov/Archives/edgar/data/0001557860/000110465926130143/tm2630201d1_ex99-1.htm"),
 "epamK": ("EPAM Form 10-K, 2022", "https://www.sec.gov/Archives/edgar/data/1352010/000135201023000013/epam-20221231.htm"),
 "epam20": ("EPAM Form 10-K, 2020", "https://www.sec.gov/Archives/edgar/data/1352010/000135201021000010/Financial_Report.xlsx"),
 "gut": ("Globant buys a majority of GUT, 28 Nov 2023", "https://www.globant.com/news/globant-shakes-creative-and-tech-industries-acquiring-gut-cannes-lions-2023s-independent"),
 "iteris": ("Globant buys Iteris, 28 Dec 2023", "https://www.globant.com/news/globant-acquires-brazilian-consultancy-iteris"),
 "epam24": ("EPAM Form 10-K, 2024", "https://www.sec.gov/Archives/edgar/data/1352010/000135201025000007/epam-20241231.htm"),
 "epam23": ("EPAM Form 10-K, 2023", "https://www.sec.gov/Archives/edgar/data/1352010/000135201024000008/epam-20231231.htm"),
 "epam25": ("EPAM Form 10-K, 2025", "https://www.sec.gov/Archives/edgar/data/1352010/000135201026000015/epam-20251231.htm"),
 "epamQ3": ("EPAM Form 10-Q, September 2026", "https://www.sec.gov/Archives/edgar/data/0001352010/000135201026000052/epam-20260930.htm"),
 "dava22": ("Endava Form 20-F, fiscal 2022", "https://www.sec.gov/Archives/edgar/data/1656081/000165608122000042/dava-20220630.htm"),
 "dava24": ("Endava fiscal 2024 accounts, Form 6-K", "https://investors.endava.com/sec-filings/content/0001656081-24-000035/signedfy24ukplcstats.htm"),
 "dava25": ("Endava Form 20-F, fiscal 2025", "https://investors.endava.com/sec-filings/content/0001656081-25-000039/dava-20250630.htm"),
 "dava22AR": ("Endava annual report, fiscal 2022", "https://investors.endava.com/_assets/_9974cdf9a5549e1a400ad785209084b2/endava/db/2843/26947/file/ENDAVA_PLC_annual_report_FY22_-_FINAL.pdf"),
 "davaR": ("Endava Form 6-K, 28 Oct 2026, restatement notice", "https://investors.endava.com/sec-filings/content/0001193125-26-435193/0001193125-26-435193.pdf"),
 "gdyn22": ("Grid Dynamics Form 10-K, 2022", "https://www.sec.gov/Archives/edgar/data/1743725/000162828023005637/gdyn-20221231.htm"),
 "gdyn25": ("Grid Dynamics Form 10-K, 2025", "https://www.sec.gov/Archives/edgar/data/1743725/000174372526000007/gdyn-20251231.htm"),
 "gdyn23R": ("Grid Dynamics 2023 full-year results", "https://www.businesswire.com/news/home/20240222291677/en/Grid-Dynamics-Reports-Fourth-Quarter-and-Full-Year-2023-Financial-Results"),
 "gdynQ3": ("Grid Dynamics Form 10-Q, September 2026", "https://www.sec.gov/Archives/edgar/data/0001743725/000174372526000031/gdyn-20260930.htm"),
 "wns20": ("WNS Form 20-F, fiscal 2020", "https://www.sec.gov/Archives/edgar/data/1356570/000119312520131094/Financial_Report.xlsx"),
 "wns21": ("WNS Form 20-F, fiscal 2021", "https://www.sec.gov/Archives/edgar/data/1356570/000119312521161742/Financial_Report.xlsx"),
 "wns25": ("WNS Form 10-K, fiscal 2025", "https://www.sec.gov/Archives/edgar/data/1356570/000119312525118506/d897405d10k.htm"),
 "wnsDeck": ("Capgemini slides on buying WNS, 7 Jul 2025", "https://investors.capgemini.com/en/file/29174?download=1"),
 "wnsDeal": ("Capgemini press release on buying WNS, 7 Jul 2025", "https://www.capgemini.com/at-de/wp-content/uploads/sites/11/2025/07/Capgemini_-_2025-07-07_-_Capgemini_to_acquire_WNS_to_create_a_global_leader_in_Intelligent_Operations.pdf"),
 "lunon": ("Lunon: the pricing unit moves first (Sep 2026)", "https://lunon.ai/insights/from-ai-pilot-to-operating-system"),
 "g25": ("Genpact Q2 2025 earnings call", "https://www.marketscreener.com/news/genpact-q2-fy25-earnings-call-transcript-ce7c5edddb88f523"),
 "g26": ("Genpact Q2 2026 earnings call", "https://stockanalysis.com/stocks/g/transcripts/662817-q2-2026/"),
 "g26k": ("Genpact Q2 2026 call key points", "https://www.gurufocus.com/stock/G/transcripts/9014887"),
 "g26q": ("Genpact Form 10-Q, September 2026", "https://www.sec.gov/Archives/edgar/data/0001398659/000139865926000019/g-20260930.htm"),
 "g26c3": ("Genpact Q3 2026 earnings call", "https://stockanalysis.com/stocks/g/transcripts/726867-q3-2026/"),
 "g26q3": ("Genpact Q3 2026 results, Form 8-K", "https://www.sec.gov/Archives/edgar/data/0001398659/000139865926000017/genpactltdexhibit991q326.htm"),
 "hcl19": ("HCLTech investor release, March 2019", "https://www.bseindia.com/xml-data/corpfiling/AttachHis/91e64142-9ba8-496c-8f1a-2a10451c33c6.pdf"),
 "hcl21b": ("Broker note quoting HCLTech's March 2021 release", "https://www.barodaetrade.com/Reports/HCLTechnologies-Q4FY21ResultReview23Apr21-Research.pdf"),
 "hcl22": ("HCLTech investor release, March 2022", "https://www.hcltech.com/sites/default/files/document/open/quarter-results/2022-09/HCL_Tech_Q4_FY22_Investor_Release.pdf"),
 "hcl24": ("HCLTech investor release, March 2024", "https://www.hcltech.com/sites/default/files/document/open/quarter-results/2024-04/HCLTech_Q4_FY24_Investor_Release.pdf"),
 "hcl25": ("HCLTech investor release, March 2025", "https://www.hcltech.com/sites/default/files/document/open/quarter-results/2025-05/HCLTech_Q4_FY25_Investor_Release.pdf"),
 "tcs15": ("TCS annual report 2014-15", "https://www.tcs.com/content/dam/tcs/investor-relations/financial-statements/2014-15/ar/TCS%20Annual%20Report%202014-2015.pdf"),
 "tcs26": ("TCS accounts, December 2025", "https://www.tcs.com/content/dam/tcs/investor-relations/financial-statements/2025-26/q3/IFRS/Condensed%20Consolidated,%20Unaudited%20-%20USD.pdf"),
 "tcsR": ("Reuters, 20 Aug 2026: AI reshapes India's IT contracts", "https://finance.yahoo.com/technology/ai/articles/ai-reshapes-indias-services-sector-230207528.html"),
 "acn": ("Accenture Q1 fiscal 2027 earnings call, 17 Dec 2026", "https://investor.accenture.com/~/media/files/a/accenture-v4/investors/earnings-reports/2027/accenture-first-quarter-fiscal-2027-conference-call-transcript.pdf"),
 "cra": ("CRA International annual report, fiscal 2025", "https://www.sec.gov/Archives/edgar/data/1053706/000110465926068215/tm263078d2_ars.pdf"),
 "mms": ("Maximus Form 10-K, fiscal 2026", "https://www.sec.gov/Archives/edgar/data/0001032220/000103222026000056/mms-20260930.htm"),
 "cint": ("CI&T Q3 2026 results, Form 6-K", "https://www.sec.gov/Archives/edgar/data/0001868995/000129281426005237/cintfs3q26_6k.htm"),
 "cintQ2": ("CI&T Q2 2026 earnings call", "https://www.fool.com/earnings/call-transcripts/2026/08/19/cit-cint-q2-2026-earnings-call-transcript/"),
 "encora": ("Coforge: Encora acquisition closed, 23 Apr 2026", "https://news.coforge.com/newsroom/press-release/coforge-announces-the-successful-closure-of-the-encora-acquisition"),
 "capco": ("Wipro Form 6-K, 4 Mar 2021: agreement to buy Capco", "https://www.sec.gov/Archives/edgar/data/1123799/000119312521071440/d37375dex991.htm"),
 "off": ("Offshore.dev: why outcome contracts fail", "https://offshore.dev/blog/outcome-based-contracts-are-winning-on-paper-and-failing-in-practice-here-is-the-gap-nobody-fixes"),
 "cintC": ("CI&T Q3 2026 earnings call", "https://www.fool.com/earnings/call-transcripts/2026/11/12/cit-cint-q3-2026-earnings-call-transcript/"),
 "cint22": ("CI&T full-year 2022 results", "https://www.nasdaq.com/press-release/cit-reports-strong-fourth-quarter-and-full-year-2022-results-2023-03-08"),
 "cint25": ("CI&T full-year 2025 results, Form 6-K", "https://www.sec.gov/Archives/edgar/data/1868995/000129281426000796/cintfs4q25_6k.htm"),
 "g22": ("Genpact Form 10-K, 2022", "https://www.sec.gov/Archives/edgar/data/1398659/000139865923000009/g-20221231.htm"),
 "g25K": ("Genpact Form 10-K, 2025", "https://www.sec.gov/Archives/edgar/data/1398659/000139865926000004/g-20251231.htm"),
 "fin": ("Intercom help: Fin outcomes", "https://www.intercom.com/help/en/articles/8205718-fin-ai-agent-outcomes"),
 "zen": ("Zendesk help: automated resolution tiers", "https://support.zendesk.com/hc/en-us/articles/9570369117338-About-automated-resolution-tiers"),
 "zenP": ("Zendesk prices, checked 16 Nov 2026 (OpenCX)", "https://www.open.cx/blog/zendesk-ai-pricing"),
 "sf": ("Salesforce Agentforce pricing page", "https://www.salesforce.com/agentforce/pricing/"),
 "gh": ("GitHub: Copilot is moving to usage-based billing", "https://blog.github.com/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/"),
 "gem": ("Google Gemini API pricing page", "https://aistudio.google.com/docs/pricing"),
 "hfs": ("HFS Research, 17 Dec 2026: define the outcome", "https://www.hfsresearch.com/research/outcome-ai-pricing-define/"),
 "nrp": ("North Ridge Partners: how outsourcing is priced", "https://www.northridgepartners.com/content-news/ai-is-changing-the-way-outsourcing-is-bought-sold-and-priced"),
 "fut": ("Future Processing: structuring an IT contract", "https://www.future-processing.com/blog/performance-based-contracting-how-to-structure-an-it-contract/"),
}
# firm, label, x (year position), numerator, denominator, share (only if no amounts), grade, source
M = []
def r(f, lab, x, n=None, d=None, s=None, g="A", src=""): M.append([f, lab, x, n, d, s if s is not None else round(100*n/d, 4), g, src])
for lab,n,d,src in [("2018",5966,16125,"ctsh18"),("2019",6090,16783,"ctsh19"),("2020",6125,16652,"ctshK"),("2021",7337,18507,"ctshK"),("2022",8299,19428,"ctshK"),("2023",8664,19353,"ctsh25"),("2024",9028,19736,"ctsh25"),("2025",10010,21108,"ctsh25")]: r("Cognizant",lab,int(lab),n,d,src=src)
r("Cognizant","Jan–Sep 2026",2026,8167,16558,src="ctshQ3")
for y,s,src in [(2020,53,"infy22"),(2021,53,"infy22"),(2022,53,"infy22"),(2023,52,"infy25"),(2024,53,"infy25"),(2025,54,"infy25"),(2026,54,"infy26")]: r("Infosys",f"FY{y}",y,s=s,src=src)
r("Infosys","Apr–Sep 2026",2026.5,s=54,src="infyH1")
for y,n,d,src in [(2019,350048,350048+221317,"wit21"),(2020,369330,369330+229220,"wit22"),(2021,379287,379287+232480,"wit23"),(2022,454555,784761,"wit24K"),(2023,501204,898829,"wit24"),(2024,501947,893476,"wit24"),(2025,480920,888192,"wit26"),(2026,481768,919300,"wit26")]: r("Wipro",f"FY{y}",y,n,d,src=src)
for y,n,d,src in [(2020,23051.57,88238.25,"mph21"),(2021,24794.45,96920.37,"mph22"),(2022,32923.43,118611.20,"mph22"),(2023,41970.48,138429.83,"mph24"),(2024,42095.60,133340.05,"mph24"),(2025,45434.08,142233.68,"mph25"),(2026,70927,160101,"mph26")]: r("Mphasis",f"FY{y}",y,n,d,src=src)
for lab,x,s,src in [("FY2021",2021,54.0,"cofF22"),("FY2022",2022,54.0,"cofF22"),("FY2023",2023,52.0,"cofF23"),("FY2024",2024,50.4,"cofF24"),("FY2025",2025,46.2,"cofF26"),("FY2026",2026,46.9,"cofF26"),("Sep 2026 qtr",2026.7,40.5,"cof27")]: r("Coforge",lab,x,s=s,src=src)
for y,n,d,src in [(2022,174884,261087,"ltm23"),(2023,219346,331830,"ltm23"),(2024,234224+9062,355170,"ltm25"),(2025,264207+7793,380081,"ltm26"),(2026,291906+16396,423076,"ltm26")]: r("LTM",f"FY{y}",y,n,d,src=src)  # fixed price, maintenance, products: one line until fiscal 2023
r("Globant","2018",2018,s=17.4,src="glob20")
for y,n,d,src in [(2019,106386,659325,"glob20"),(2020,107033,814139,"glob21"),(2021,218846,1297078,"glob21")]: r("Globant",str(y),y,n,d,src=src)
r("Globant","2022",2022,273344,1780243,src="glob24")
for y,n,d in [(2023,383867,2095939),(2024,606860,2415689),(2025,686358,2454877)]: r("Globant",str(y),y,n,d,src="glob25")
for y,n,d,src in [(2020,352012,2659478,"epam20"),(2021,529396,3758144,"epamK"),(2022,560467,4824698,"epamK"),(2023,579230,4690540,"epam25"),(2024,797231,4727940,"epam25"),(2025,1063210,5457056,"epam25")]: r("EPAM",str(y),y,n,d,src=src)
r("EPAM","Jul–Sep 2026",2026,315811,1426430,src="epamQ3")
for y,n,d,src in [(2020,45184,350950,"dava22"),(2021,109214,446298,"dava22"),(2022,131900,654757,"dava22"),(2023,148496,794733,"dava24"),(2024,127425,740756,"dava24"),(2025,772255-593537,772255,"dava25")]: r("Endava",f"FY{y}",y,n,d,src=src)
for y,n,d,src in [(2020,5705,111283,"gdyn22"),(2021,16354,211280,"gdyn22"),(2022,24566,310482,"gdyn22"),(2023,29991,312910,"gdyn25"),(2024,21460,350571,"gdyn25"),(2025,30521,411827,"gdyn25")]: r("Grid Dynamics",str(y),y,n,d,src=src)
r("Grid Dynamics","Jan–Sep 2026",2026,23394,326558,src="gdynQ3")
# outsourcing and stopped series (own measures, kept apart from the ten)
for y,s in [(2016,73.0),(2017,71.8)]: r("WNS (billed by headcount)",f"FY{y}",y,s=s,src="wns18")
for y,n,d,src in [(2018,473899,757956,"wns20"),(2019,522436,809120,"wns20"),(2020,615765,928258,"wns20"),(2021,592868,912643,"wns21"),(2022,703440,1109800,"wns22"),(2023,829330,1224262,"wns25"),(2024,942273,1323365,"wns25")]: r("WNS (billed by headcount)",f"FY{y}",y,n,d,src=src)
for y,s in [(2025,73.5)]: r("WNS (billed by headcount)",f"FY{y}",y,s=s,src="wns25")
for lab,x,s,src in [("Apr–Jun 2025",2025.4,46,"g25"),("Apr–Jun 2026",2026.4,50,"g26"),("Jul–Sep 2026",2026.6,55,"g26c3")]: r("Genpact (not billed by headcount)",lab,x,s=s,g="B",src=src)
for lab,y,s,g,src in [("Mar 2018 qtr",2018,61.6,"A","hcl19"),("Mar 2019 qtr",2019,63.7,"A","hcl19"),("Mar 2020 qtr",2020,68.3,"C","hcl21b"),("Mar 2021 qtr",2021,67.7,"A","hcl22"),("Mar 2022 qtr",2022,63.6,"A","hcl22")]: r("HCLTech (managed services and fixed price)",lab,y,s=s,g=g,src=src)
for y,s in [(2014,51.96),(2015,52.02)]: r("TCS",f"FY{y}",y,s=s,src="tcs15")
for y,n,d in [(2023,113983,623976),(2024,126657,687414),(2025,130552,751583)]: r("CRA International (consulting reference)",f"FY{y}",y,n,d,src="cra")
# gross margin: firm, base label, base, latest label, latest, sources, basis
G = [
 ["Cognizant","2022",35.9,"2025",33.7,"A","ctshAR23","ctshAR25","Before depreciation and amortisation"],
 ["Globant","2022",37.6,"2025",35.0,"A","glob23R","glob25K","As reported under IFRS"],
 ["EPAM","2022",round(100-100*3.287/4.824698,1),"2025",28.8,"A","epam23","epam25","Before depreciation and amortisation"],
 ["Endava","FY2022",33.3,"FY2025",25.1,"A","dava22AR","dava25","As reported under IFRS"],
 ["Grid Dynamics","2022",38.8,"2025",34.6,"A","gdyn23R","gdyn25","As reported under US GAAP"],
 ["Infosys","FY2022",32.6,"FY2026",30.2,"A","infy22","infy26","As reported under IFRS"],
 ["Wipro","FY2022",round(100*235062/790934,1),"FY2026",round(100*270048/926240,1),"B","wit22","wit26","Calculated: revenue minus cost of revenues"],
 ["Mphasis","FY2022",27.4,"FY2026",28.4,"A","mphG22","mphG26","As the company reports it. In the year fixed price jumped, it slipped from 28.7% to 28.4%"],
 ["Coforge","FY2022",32.0,"FY2026",33.8,"A","cofF22","cofF26","As the company reports it"],
 ["CI&T","2022",36.9,"2025",33.8,"A","cint22","cint25","Adjusted gross margin, as the company reports it"],
 ["Genpact","2022",round(100-100*2834.8/4371.172,1),"2025",36.0,"B","g22","g25K","2022 calculated from filed revenue and cost; 2025 as reported. Genpact credits operating leverage, not pricing"],
]
# revenue, for growth: firm, base label, base, latest label, latest, years between, unit, grade, sources, note
W = [
 ["Mphasis","FY2022",1593.0,"FY2026",1796.4,4,"US$ million","A","mphG22","mphG26",""],
 ["Globant","2022",1780.243,"2025",2454.877,3,"US$ million","A","glob24","glob25",""],
 ["EPAM","2022",4824.698,"2025",5457.056,3,"US$ million","A","epamK","epam25",""],
 ["LTM","FY2022",round(4105.7/1.172,1),"FY2026",4760,4,"US$ million","B","ltmR23","ltmC26","2022 worked back from the company's stated 17.2% growth in the year to March 2023"],
 ["Cognizant","2022",19428,"2025",21108,3,"US$ million","A","ctshK","ctsh25",""],
 ["Endava","FY2022",654.757,"FY2025",772.255,3,"GBP million","A","dava22","dava25","In pounds, the currency it reports in"],
 ["Infosys","FY2022",16311,"FY2026",20158,4,"US$ million","A","infyR22","infyR26",""],
 ["Grid Dynamics","2022",310.482,"2025",411.827,3,"US$ million","A","gdyn22","gdyn25",""],
 ["Wipro","FY2022",10355.9,"FY2026",10478.1,4,"US$ million","A","witR22","witR26","IT services segment"],
 ["Coforge","FY2022",866.5,"FY2026",1870.3,4,"US$ million","A","cofF22","cofF26","Growth includes Cigniti, which it bought"],
]
# outcome-based and transaction-based revenue, in each company's own words: series, period, year, share, grade, source
U = [["WNS outcome-based",f"FY{y}",y,s,"A",src] for y,s,src in [(2011,.5,"wns12"),(2012,1.4,"wns12"),(2013,1.1,"wns15"),(2014,.9,"wns15"),(2015,1.1,"wns17"),(2016,.7,"wns17"),(2017,.3,"wns17")]]
U += [["WNS others, with outcome-based inside",f"FY{y}",y,s,"A",src] for y,s,src in [(2018,5.8,"wns18"),(2021,5.0,"wns22"),(2022,4.6,"wns22"),(2024,round(100*55970/1323365,1),"wns25"),(2025,round(100*33947/1314942,1),"wns25")]]
U += [["Cognizant transaction or volume-based",str(y),y,round(100*n/d,4),"A",src] for y,n,d,src in [(2022,1950,19428,"ctshK"),(2023,1801,19353,"ctsh25"),(2024,1782,19736,"ctsh25"),(2025,1949,21108,"ctsh25")]]
U += [["Mphasis transaction-based",f"FY{y}",y,s,"A",src] for y,s,src in [(2022,round(100*18924/118611,4),"mphG22"),(2023,round(100*18464/138430,4),"mphG24"),(2024,round(100*13579/133340,4),"mphG24"),(2025,10.0,"mphG26"),(2026,8.4,"mphG26")]]
# four more firms that publish the split, added to test whether the ten were a lucky pick: firm, kind, FY2022 share, FY2026 share, FY2022 and FY2026 revenue in US$ million, grade, sources, note
X = [
 ["KPIT","Automotive software, India",55.2,65.4,328.3,724.8,"A","kpit22","kpit26","It fell to 47.4% in the year to March 2023 before it rose."],
 ["LTTS","Engineering services, India",30.3,33.5,880,1320.8,"A","ltts22","ltts26","The 2026 share covers continuing operations only."],
 ["Happiest Minds","IT services, India",24.4,26.5,146.6,260.3,"A","hap22","hap26","An earlier fact sheet put 2022 at 26.0%. Either way the change is small."],
 ["Birlasoft","IT services, India",58.6,round(100*28354.44/53099.58,1),555.2,597.5,"A","bir22","bir26","Fixed price and fixed monthly work share one line."],
]
used={m[-1] for m in M}|{x for g in G for x in g[6:8]}|{x for g in W for x in g[8:10]}|{u[-1] for u in U}|{x for g in X for x in g[7:9]}
import sys; sys.path.insert(0,str(D.parent/"src")); import content as C
def walk(o):
    if isinstance(o,dict): o=list(o.values())
    if isinstance(o,(list,tuple)):
        for x in o: yield from walk(x)
    else: yield o
used|={x for n in ("FIRMS","COG","CLAIMS","SHOWN","TAGS","APART","CHECKS","CALLS") for x in walk(getattr(C,n)) if isinstance(x,str)}|{"lunon","wnsDeal","wns25","cigniti","mck","hfsS","wnsDeck","cofQ2","cofAR22","cofAR26"}
S={k:v for k,v in S.items() if k in used}
def w(name, head, rows):
    with open(D/name,"w",newline="",encoding="utf-8") as f: c=csv.writer(f); c.writerow(head); c.writerows(rows)
def kind(u):
    has=lambda *a: any(x in u for x in a)
    if has("stockanalysis","fool.com","gurufocus","marketscreener"): return "Call transcript"
    if has("yahoo.com"): return "News report"
    if has("dqindia","hfsresearch","northridge","future-processing","offshore.dev","lunon","barodaetrade","open.cx"): return "Research or third party"
    if has("sec.gov","nseindia","bseindia","sec-filings"): return "Filing"
    return "Company document"
host=lambda u: re.sub(r"^www\.","",u.split("/")[2])
# what each source is, the period or event it covers, and the day it was filed or published (SEC index, or the date in the title; empty when the document does not show one)
FILED={"witR22":"2022-05-03","witR26":"2026-04-17","wns12":"2012-04-26","wns15":"2015-05-05","wns17":"2017-06-29","ctshK":"2023-02-15","ctsh25":"2026-02-12","ctshQ3":"2026-10-29","infy25":"2025-07-01","infy26":"2026-06-15","infy22":"2022-06-17","infyH1":"2026-10-28","wit21":"2021-06-09","wit22":"2022-06-09","wit23":"2023-05-24","wit24K":"2024-05-22","wns18":"2018-05-16","wns22":"2022-05-17","glob20":"2021-02-26","glob21":"2022-02-28","glob25K":"2026-02-27","globQ3":"2026-11-19","epamK":"2023-02-24","epam20":"2021-02-25","epam23":"2024-02-22","epam25":"2026-02-26","epamQ3":"2026-11-05","dava22":"2022-10-31","gdyn22":"2023-02-28","gdyn25":"2026-03-05","gdynQ3":"2026-10-30","wns20":"2020-05-01","wns21":"2021-05-14","wns25":"2025-05-13","g26q":"2026-11-06","g26q3":"2026-11-05","cra":"2026-05-29","mms":"2026-11-19","cint":"2026-11-12","capco":"2021-03-05","cint25":"2026-03-11","g22":"2023-03-01","g25K":"2026-02-26"}
MON={m:i for i,m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(),1)}
def day(t):
    m=re.search(r"(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w* (20\d\d)",t); return f"{m[3]}-{MON[m[2]]:02d}-{int(m[1]):02d}" if m else ""
def evidence(k,t,knd):
    if k in("gh","fin","zen","zenP","sf","gem"): return "Public price page"
    if k in("hfs","hfsS"): return "Analyst survey"
    if knd=="Call transcript" or re.search(r"call transcript|earnings call|conference",t,re.I): return "Said by the company"
    return {"Filing":"Filed by the company","Company document":"Published by the company","News report":"Reported by a news outlet"}.get(knd,"Third party")
def covers(t):
    m=re.search(r"(year to \w+ 20\d\d|fiscal 20\d\d|\d{1,2} \w{3,9} 20\d\d|(?:January|February|March|April|May|June|July|August|September|October|November|December) 20\d\d(?: quarter)?|Q[1-4] 20\d\d|20\d\d-\d\d|20\d\d)",t); return m[1] if m else ""
w("sources.csv",["id","title","url","kind","publisher_site","evidence","period_or_event","published"],[[k,*v,kind(v[1]),host(v[1]),evidence(k,v[0],kind(v[1])),covers(v[0]) or ("price checked 1 January 2027" if evidence(k,v[0],kind(v[1]))=="Public price page" else "no date shown"),FILED.get(k) or day(v[0])] for k,v in S.items()])
# Coforge by quarter, as filed, and the one quarter it also filed without Cigniti: fixed price, % of revenue
w("coforge_cigniti.csv",["period","scope","fixed_price_pct","source_id"],[["2022-03","as filed",53.1,"cofF22"],["2023-09","as filed",49.3,"cofQ2"],["2024-06","as filed",50.4,"cofQ2"],["2024-09","as filed",42.5,"cofQ2"],["2024-09","without Cigniti",49.0,"cofQ2"],["2025-03","as filed",46.7,"cofF26"],["2025-09","as filed",45.9,"cof27"],["2026-03","as filed",46.3,"cofF26"],["2026-06","as filed",43.0,"cof27"],["2026-09","as filed",40.5,"cof27"]])
# EPAM what-if: take out all revenue from the companies it bought, as if every dollar were fixed price. US$ thousand
w("epam_without_purchases.csv",["year","fixed_price","revenue","bought_revenue","how","pct_without","source_id"],[[2024,797231,4727940,12200+53700+32600,"First Derivative 12.2M, NEORIS 53.7M, three other 2024 purchases 32.6M",round(100*(797231-98500)/(4727940-98500),1),"epam25"],[2025,1063210,5457056,round(.092*4727940),"9.2 points of 2025 growth came from purchases closed in late 2024, first twelve months only, so the result is an upper limit",round(100*(1063210-.092*4727940)/(5457056-.092*4727940),1),"epam25"]])
# WNS: three figures for one year. Amounts in US$ thousand, from the revenue table of its fiscal 2025 report
w("wns_three_numbers.csv",["where","fiscal_year","pct","words_in_the_source","how","billed_by_headcount","revenue","source_id"],[["report text",2025,28.8,"non-linear pricing models","stated by WNS","","","wns25"],*[["report table",y,round(100*(1-a/b),1),"all revenue not billed by full-time equivalent","calculated here: 1 minus headcount revenue / total",a,b,"wns25"] for y,a,b in((2025,966205,1314942),(2024,942273,1323365))],["report table, without repair payments",2025,23.7,"all revenue not billed by full-time equivalent, of revenue less repair payments","calculated here: 100 minus the filed 76.3","","","wns25"],["Capgemini slides",2025,24,"non-FTE-based revenue","stated by Capgemini; a footnote says its WNS revenue is revenue less repair payments","","","wnsDeck"]])
# WNS files its headcount share on two totals: all revenue, and revenue less what it pays to car repairers. US$ million and filed percentages
w("wns_without_repair_payments.csv",["fiscal_year","revenue_usd_m","repair_payments_usd_m","headcount_pct_of_revenue","headcount_pct_without_repair_payments","source_id"],[[2016,562.2,31.2,73.0,77.3,"wns18"],[2017,602.5,24.1,71.8,74.8,"wns18"],[2018,758.0,17.0,62.5,64.0,"wns18"],[2021,912.6,43.9,65.0,68.2,"wns22"],[2022,1109.8,83.0,63.4,68.5,"wns22"],[2024,1323.4,39.1,71.2,73.4,"wns25"],[2025,1314.9,49.4,73.5,76.3,"wns25"]])
how=lambda m:"calculated: amount / total" if m[3] not in("",None) and m[4] not in("",None) else {"A":"percentage filed or reported by the company","B":"said by management","C":"third party"}[m[6]]
w("contract_mix.csv",["firm","period","x","amount","total","share_pct","grade","source_id","unit","measure","how","line_in_latest_filing","share_of"],[[*m,C.UNIT.get(m[0],"") if m[3] not in("",None) else "",C.MEAS.get(m[0],"Fixed price" if m[0] in C.FIRMS or m[0]=="TCS" else re.sub(r".*\((.*)\)",r"\1",m[0])),how(m),C.LINE.get(m[0],""),"revenue without product sales" if m[0]=="Wipro" else "as published by the company" if m[0].startswith(("HCLTech","TCS")) else "total revenue"] for m in M])
w("gross_margin.csv",["firm","base_period","base_pct","latest_period","latest_pct","grade","source_base","source_latest","basis"],G)
w("revenue.csv",["firm","base_period","base","latest_period","latest","years","unit","grade","source_base","source_latest","note"],W)
w("more_firms.csv",["firm","kind","fy2022_pct","fy2026_pct","fy2022_revenue_usd_m","fy2026_revenue_usd_m","grade","source_2022","source_2026","note"],X)
w("outcome_and_transaction.csv",["series","period","year","share_pct","grade","source_id"],U)
print(len(S),"sources",len(M),"mix rows",len(G),"margin rows")
# The same years as a second filing gives them: proves that years taken from different documents are counted the same way
w("second_filing.csv",["firm","period","amount_or_pct","total","second_filing","url"],[
 ["Cognizant", "2018", 5966, 16125, "Form 10-K, 2019", "https://www.sec.gov/Archives/edgar/data/1058290/000105829020000008/ctsh20191231-10k.htm"],
 ["Cognizant", "2019", 6090, 16783, "Form 10-K, 2020", "https://www.sec.gov/Archives/edgar/data/1058290/000105829021000031/ctsh-20201231.htm"],
 ["Cognizant", "2020", 6125, 16652, "Form 10-K, 2020", "https://www.sec.gov/Archives/edgar/data/1058290/000105829021000031/ctsh-20201231.htm"],
 ["Cognizant", "2022", 8299, 19428, "Form 10-K, 2023", "https://www.sec.gov/Archives/edgar/data/1058290/000105829024000017/ctsh-20231231.htm"],
 ["Cognizant", "2023", 8664, 19353, "Form 10-K, 2023", "https://www.sec.gov/Archives/edgar/data/1058290/000105829024000017/ctsh-20231231.htm"],
 ["EPAM", "2020", 352012, 2659478, "Form 10-K, 2021", "https://www.sec.gov/Archives/edgar/data/1352010/000135201022000020/epam-20211231.htm"],
 ["EPAM", "2021", 529396, 3758144, "Form 10-K, 2021", "https://www.sec.gov/Archives/edgar/data/1352010/000135201022000020/epam-20211231.htm"],
 ["EPAM", "2022", 560467, 4824698, "Form 10-K, 2023", "https://www.sec.gov/Archives/edgar/data/1352010/000135201024000008/epam-20231231.htm"],
 ["EPAM", "2023", 579230, 4690540, "Form 10-K, 2023", "https://www.sec.gov/Archives/edgar/data/1352010/000135201024000008/epam-20231231.htm"],
 ["Globant", "2019", 106386, 659325, "Form 20-F, 2021", "https://www.sec.gov/Archives/edgar/data/1557860/000162828022004280/glob-20211231.htm"],
 ["Globant", "2020", 107033, 814139, "Form 20-F, 2022", "https://www.sec.gov/Archives/edgar/data/1557860/000162828023005607/glob-20221231.htm"],
 ["Globant", "2021", 218846, 1297078, "Form 20-F, 2022", "https://www.sec.gov/Archives/edgar/data/1557860/000162828023005607/glob-20221231.htm"],
 ["Globant", "2022", 273344, 1780243, "Form 20-F, 2023", "https://www.sec.gov/Archives/edgar/data/1557860/000162828024008037/glob-20231231.htm"],
 ["Globant", "2023", 383867, 2095939, "Form 20-F, 2023", "https://www.sec.gov/Archives/edgar/data/1557860/000162828024008037/glob-20231231.htm"],
 ["Endava", "FY2022", 131900, 654757, "Form 20-F, fiscal 2023", "https://www.sec.gov/Archives/edgar/data/1656081/000165608123000041/dava-20230630.htm"],
 ["Endava", "FY2023", 148496, 794733, "Form 20-F, fiscal 2023", "https://www.sec.gov/Archives/edgar/data/1656081/000165608123000041/dava-20230630.htm"],
 ["Endava", "FY2024", 127425, 740756, "Form 20-F, fiscal 2025", "https://www.sec.gov/Archives/edgar/data/1656081/000165608125000039/dava-20250630.htm"],
 ["Grid Dynamics", "2022", 24566, 310482, "Form 10-K, 2023", "https://www.sec.gov/Archives/edgar/data/1743725/000162828024007971/gdyn-20231231.htm"],
 ["Grid Dynamics", "2023", 29991, 312910, "Form 10-K, 2023", "https://www.sec.gov/Archives/edgar/data/1743725/000162828024007971/gdyn-20231231.htm"],
 ["Infosys", "FY2021", 53, "", "Form 20-F, fiscal 2023", "https://www.sec.gov/Archives/edgar/data/1067491/000095017023028187/infy-20230331.htm"],
 ["Infosys", "FY2022", 53, "", "Form 20-F, fiscal 2023", "https://www.sec.gov/Archives/edgar/data/1067491/000095017023028187/infy-20230331.htm"],
 ["Infosys", "FY2023", 52, "", "Form 20-F, fiscal 2023", "https://www.sec.gov/Archives/edgar/data/1067491/000095017023028187/infy-20230331.htm"],
 ["Infosys", "FY2025", 54, "", "Form 20-F, fiscal 2026", "https://www.sec.gov/Archives/edgar/data/1067491/000119312526270520/infy-20260331.htm"],
 ["Infosys", "FY2026", 54, "", "Form 6-K, April 2026", "https://www.sec.gov/Archives/edgar/data/1067491/000106749126000018/exv99w07.htm"],
 ["Mphasis", "FY2022", 32923.43, 118611.2, "Consolidated accounts, year to March 2023", "https://www.mphasis.com/content/dam/mphasis-com/global/en/investors/financial-results/2023/q4-consolidated-financial-statements-group.pdf"],
 ["Mphasis", "FY2023", 41970.48, 138429.83, "Consolidated accounts, year to March 2023", "https://www.mphasis.com/content/dam/mphasis-com/global/en/investors/financial-results/2023/q4-consolidated-financial-statements-group.pdf"],
 ["Coforge", "FY2022", 54.0, "", "Results, year to March 2023", "https://www.coforge.com/hubfs/Press-Release-Intimation-Q4.pdf"],
 ["Coforge", "FY2023", 52.0, "", "Results, year to March 2024", "https://www.coforge.com/hubfs/Press_Release_Intimation_May_02_2024.pdf"],
 ["Wipro", "FY2020", 369330, 598550, "Form 20-F, fiscal 2021", "https://www.sec.gov/Archives/edgar/data/1123799/000119312521186704/Financial_Report.xlsx"],
 ["Wipro", "FY2021", 379287, 611767, "Form 20-F, fiscal 2021", "https://www.sec.gov/Archives/edgar/data/1123799/000119312521186704/Financial_Report.xlsx"],
 ["Wipro", "FY2022", 454555, 784761, "Form 20-F, fiscal 2023", "https://www.sec.gov/Archives/edgar/data/1123799/000095017023023911/wit-20230331.htm"],
 ["Wipro", "FY2023", 501204, 898829, "Form 20-F, fiscal 2023", "https://www.sec.gov/Archives/edgar/data/1123799/000095017023023911/wit-20230331.htm"],
 ["Wipro", "FY2024", 501947, 893476, "Form 20-F, fiscal 2025", "https://www.sec.gov/Archives/edgar/data/1123799/000095017025076303/wit-20250331.htm"],
 ["Wipro", "FY2025", 480920, 888192, "Form 20-F, fiscal 2025", "https://www.sec.gov/Archives/edgar/data/1123799/000095017025076303/wit-20250331.htm"],
 ["Wipro", "FY2026", 481768, 919300, "Form 20-F, fiscal 2026", "https://www.sec.gov/Archives/edgar/data/1123799/000119312526253514/wit-20260331.htm"],
 ["Coforge","FY2024",50.4,"","Fact sheet, year to March 2025","https://www.coforge.com/hubfs/Q4_FY25_Fact_Sheet.pdf"],
 ["LTM","FY2023",219346,331830,"Annual report 2023-24","https://ltm.com/content/dam/ltimcorporatewebsite/annual-report/pdf/Integrated-Annual-Report-FY-2023-24.pdf"],
 ["LTM","FY2024",243286,355170,"Annual report 2023-24","https://ltm.com/content/dam/ltimcorporatewebsite/annual-report/pdf/Integrated-Annual-Report-FY-2023-24.pdf"],
 ["LTM","FY2025",272000,380081,"Consolidated accounts 2024-25","https://www.ltm.com/annual-report-2025/pdfs/ltm-ir-2024-25-consolidated-financial-statements.pdf"],
 ["Mphasis","FY2021",24794.45,96920.37,"Consolidated accounts, year to March 2021","https://www.mphasis.com/content/dam/mphasis-com/global/en/investors/financial-results/2021/consolidated-financial-statements-group-q4-2021.pdf"],
 ["Mphasis","FY2024",42095.6,133340.05,"Consolidated accounts, year to March 2025","https://www.mphasis.com/content/dam/mphasis-com/global/en/investors/financial-results/2025/q4-consolidated-financial-statements-group.pdf"],
 ["Mphasis","FY2025",45434.08,142233.68,"Consolidated accounts, year to March 2025","https://www.mphasis.com/content/dam/mphasis-com/global/en/investors/financial-results/2025/q4-consolidated-financial-statements-group.pdf"]])
# Three worked examples: the whole contract table as printed in each filing, opened again on 2 January 2027. An empty value means the filing has no such line that year
E = [
 ("Cognizant", "US$ million", [("2022","ctshK"),("2025","ctsh25")], [("Time-and-materials",9179,9149),("Fixed-price",8299,10010),("Transaction or volume-based",1950,1949),("Total",19428,21108)]),
 ("WNS", "% of revenue", [("Fiscal 2012","wns12"),("Fiscal 2017","wns17"),("Fiscal 2018","wns18")], [("Full-time-equivalent","51.2","71.8","62.5"),("Transaction","38.5","17.7","18.7"),("Subscription","","","7.8"),("Fixed price","5.4","4.5","5.2"),("Outcome-based","1.4","0.3","no line"),("Others","3.5","5.7","5.8")]),
 ("Grid Dynamics", "US$ thousand", [("2022","gdyn22"),("2025","gdyn25")], [("Time-and-material",285916,378899),("Fixed-fee",24566,30521),("Other revenues","",2407),("Total",310482,411827)]),
]
w("worked_examples.csv",["example","unit","line","period","value","source_id"],[[k,u,ln[0],p,ln[i+1],s] for k,u,ps,lns in E for ln in lns for i,(p,s) in enumerate(ps)])
