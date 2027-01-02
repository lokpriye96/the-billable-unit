"""Words, claims and judgement, kept apart from the filed numbers. s = source ids. Every fact lives in one place only."""
UNIT = {"Cognizant":"US$ million","Wipro":"INR million","Mphasis":"INR million","LTM":"INR million","Globant":"US$ thousand","EPAM":"US$ thousand","Endava":"GBP thousand","Grid Dynamics":"US$ thousand","WNS (billed by headcount)":"US$ thousand","CRA International (consulting reference)":"US$ thousand"}
MEAS = {"LTM":"Not billed hourly","Grid Dynamics":"Fixed fee","Wipro":"Fixed + volume","Coforge":"Fixed + transactions"}  # the company's own label where it is not plain fixed price
FIRMS = {  # kind, short note, sources, judgement call index
 "Mphasis": ("IT services, India", "Fixed price only. Transaction-based work is a separate line.", ["mph26"], None),
 "Globant": ("Software engineering, Latin America and US", "Fixed price as filed.", ["glob25"], 2),
 "EPAM": ("Software engineering, US", "Fixed price as filed. It includes maintenance and support contracts.", ["epam25","epamQ3"], 1),
 "Cognizant": ("IT services, US", "Fixed price only. Transaction or volume-based work is a separate line.", ["ctshQ3"], 0),
 "LTM": ("IT services, India", "The line is everything not billed by the hour, maintenance and product sales included. Without product sales, the rise is at least 4.8 points.", ["ltm23","ltm26"], None),
 "Endava": ("Software engineering, UK", "The line stops at June 2025. Endava will restate later quarters and says the year to June 2025 is not affected.", ["dava25","davaR"], 5),
 "Infosys": ("IT services, India", "Filed in whole percentages, so small moves stay hidden.", ["infyH1"], None),
 "Grid Dynamics": ("Software engineering, US", "Share of hourly plus fixed-fee revenue. Even its fixed-fee revenue is recorded by the hours worked.", ["gdyn25","gdynQ3"], None),
 "Wipro": ("IT services, India", "Fixed price and volume work share one line. Product sales, under 1% of revenue since 2022, are left out in every year. Capco, bought in 2021, is a consulting firm.", ["wit26","capco"], 3),
 "Coforge": ("IT services, India", "This line also holds fixed-monthly, transaction-based and outcome-based work. Between its 2022 and 2026 accounts, fixed-capacity work moved from this line to the hourly one. The September 2026 quarter includes Encora, added from 1 May 2026; the full-year view leaves it out. From the year to March 2025, a business sold in April 2025 is left out, which moves the share by 0.2 points.", ["cofAR22","cofAR26","cof27","encora"], 4),
}
COG = [  # who, when, parts, tap-for-detail, grade, sources
 ("The CEO","18 May 2026",[["fixed",50],["outcome",10],["unstated",40]],"He said the mix is 50% fixed price and 10% outcome-based. He did not say what the total is, so it may not be revenue.","B",["ctshJPM"]),
 ("The CEO, again","29 Oct 2026",[["both",58],["unstated",42]],"On the results call he put fixed price and transaction work together, at nearly 58% of revenue.","B",["ctshCall"]),
 ("The CFO","12 Nov 2026",[["fixed",58],["tiny",1],["unstated",41]],"An analyst said about 58% of revenue was fixed price. He agreed it is fixed price, not outcome-based, and called outcome-based a \u201cvery tiny percentage\u201d. The filing puts fixed price at 49.3%. It reaches 58.2% only with transaction or volume-based work, which is how the CEO had described it two weeks earlier. So he may have meant both. Cognizant has not confirmed that.","B",["ctshBMO"]),
 ("The filing","Jan\u2013Sep 2026",[["fixed",49.3],["trans",8.9],["tm",41.8]],"Three lines that add to 100%. None is called outcome.","A",["ctshQ3"]),
]
CLAIMS = [  # firm, date, claim, status, due, visual, tap-for-detail, sources, type of source
 dict(f="CI&T",d="11 Aug 2026",c="Gross margin will keep improving",st="Kept so far",due="",v=["two",32.4,36.6,"Apr\u2013Jun","Jul\u2013Sep"],t="The CFO said it would improve over the coming quarters. Adjusted gross margin rose in the first one. The company credits its new ways of charging; the filing does not separate that effect.",s=["cintQ2","cint"],k="Call transcript and company filing"),
 dict(f="Genpact",d="5 Nov 2026",c="2026 gross margin of about 36.9%",st="Open",due="Feb 2027",v=["target",36.9,38.0,"target","Jul\u2013Sep"],t="July to September came in above the full-year target. The year is graded when annual results arrive.",s=["g26q3","g26q"],k="Company filings"),
 dict(f="Globant",d="19 Nov 2026",c="AI Pods above $130M a year by December",st="Open",due="Feb 2027",v=["progress",106.6,130],t="AI Pods are Globant's subscription to AI-led teams. The figure is a yearly run rate based on July to September 2026.",s=["globQ3"],k="Company filing"),
 dict(f="Coforge",d="23 Oct 2026",c="AI savings will show in January\u2013March margins",st="Open",due="May 2027",v=["wait"],t="The CFO said AI savings in fixed-price contracts will start to show in margins for the quarter ending March 2027.",s=["cofCall"],k="Call transcript"),
 dict(f="Mphasis",d="27 May 2026",c="Outcome-based deals drove the jump in fixed price",st="Partly shown",due="",v=["hidden",31.9,44.3],t="This is management's explanation. Fixed price did jump in the year to March 2026. How much of it depends on an outcome is not filed.",s=["mphCFO","mph26"],k="Company documents"),
 dict(f="TCS",d="20 Aug 2026",c="About 80% of business-services contracts use outcome measures",st="Cannot be tested",due="",v=["rings",80],t="The CEO told Reuters this about finance, HR and other business services. Recent accounts do not split revenue by contract type, so there is nothing to set it against.",s=["tcsR","tcs26"],k="News wire (Reuters) and company accounts"),
]
SHOWN = [  # firm, group, last figure, note, sources
 ("Cognizant","files","","",["ctshQ3"]),("Coforge","files","","",["cof27"]),("Endava","files","","",["dava25"]),("EPAM","files","","",["epamQ3"]),("Globant","files","","",["glob25"]),
 ("Grid Dynamics","files","","",["gdyn25"]),("Infosys","files","","",["infyH1"]),("LTM","files","","",["ltm26"]),("Mphasis","files","","",["mph26"]),("Wipro","files","","",["wit26"]),
 ("TCS","stopped","52.0% fixed price, year to March 2015","Recent accounts split revenue by service, industry and country only.",["tcs15","tcs26"]),
 ("HCLTech","stopped","63.6% managed services and fixed price, March 2022 quarter","The table was gone by the October 2022 release, before ChatGPT launched, and is not in the April 2026 release.",["hcl22","hclO22","hcl26"]),
 ("Accenture","bookings","Over 65% fixed price, September to November 2026","That is a share of bookings, not revenue, and it includes outcome-based work without separating it.",["acn"]),
 ("Capgemini","none","","Its 2025 accounts describe the types of contract it signs but give no amounts.",["cap25"]),
 ("Tech Mahindra","none","","Its 2025-26 annual report splits revenue by service and industry, not by contract.",["tm26"]),
]
LADDER = [("Effort","Hours or people"),("Scope","An agreed piece of work"),("Access","A seat or licence"),("Usage","Minutes, actions, credits"),("Output","Something finished"),("Outcome","The client's own result")]
TAGS = [  # name, label on the tag, price, step, catch, grade, sources
 ("GitHub Copilot","per user","$19",2,"The seat comes with credits. Since 1 June 2026 heavy use costs extra.","B",["gh"]),
 ("Intercom Fin","per \u201coutcome\u201d","$0.99",4,"If the customer goes quiet after an answer, it still counts, unless they come back within 48 hours.","B",["fin"]),
 ("Gemini Live Duplex 1","per minute","$0.09",3,"Silence is billed while the line is open. Standby is a separate, cheaper rate.","B",["gem"]),
 ("Zendesk AI agents","per resolution","$1.50",4,"Since 18 May 2026 a second AI check must confirm the request was solved. $2.00 without a commitment.","C",["zen","zenP"]),
 ("Salesforce Agentforce","per action","$0.10",3,"The same page also sells $2 a conversation, and a $5 user licence that needs credits on top.","B",["sf"]),
]
APART = ("Maximus","Maximus defines this as payment based on metrics, such as the number of calls, assessments and enrolments, or on reaching a milestone. Its employment contracts typically have outcome-based payments, tied to people finding lasting work. I found no figure that separates the two. It is a contractor's revenue, not the price of an AI product, so it is kept apart from the five.","A",["mms"])
READY = [(68,"expect to sign an AI contract within 12 months that is priced on outcomes, usage or shared risk"),(19,"have redesigned how they buy"),(13,"have one company-wide way to judge AI proposals")]
CHECKS = [  # key, question, options, why, sources
 ("counts","What does the meter count?",["Hours","Usage","Finished units","Client's own result"],"Only the last one is an outcome. The rest are fair prices, but for something else.",[]),
 ("risk","Does the fee fall if the result is missed?",["Yes","No"],"Put only part of the fee at risk. One source suggests 10% to 30%; full risk on a short job scares good vendors away.",["fut","off"]),
 ("judge","Who confirms the result?",["Client or third party","Vendor"],"A vendor should not mark its own work.",["hfs","off"]),
 ("base","Was the starting point measured first?",["Yes","No"],"Without it, nobody can prove what changed.",["hfs","off","nrp"]),
 ("dep","Are the client's duties written down?",["Yes","No"],"Late data or approvals can sink a fair deal.",["fut","off"]),
 ("exit","Is there a review or exit point?",["Yes","No"],"Agree at the start what happens after repeated misses.",["hfs","off"]),
]
CALLS = [  # tab, question, options, index of the call, headline, why, what would change it, chart
 dict(k="Cognizant",q="Did AI cause Cognizant's rise?",o=["Yes","Not proven","No"],a=1,h="Not proven. It was already rising.",w="Almost the same gain in the four years before 2022 as in the time since.",x="A filing or a client saying AI changed the contract.",g="pace",s=["ctsh18","ctshK","ctshQ3"]),
 dict(k="EPAM",q="Did EPAM earn its rise, or buy it?",o=["Earned it","Bought it","Depends on the year"],a=2,h="It depends on the year. 2024 holds in the hardest test. 2025 does not.",w="The orange bar assumes every dollar from the companies it bought was fixed price, and takes it out. | 2024 is still above the year before. 2025 is not, even at its upper limit of 12.5%. | EPAM does not split bought revenue by contract type, so how much of the 2024 rise is its own is not confirmed. | The 2026 rise came after those deals.",x="EPAM splitting acquired revenue by contract type.",g="worst",s=["epam25","epamQ3"]),
 dict(k="Globant",q="Is Globant's 2024 jump real?",o=["Yes","No","Leave it open"],a=2,h="Left open.",w="Two companies bought just before the jump counted for a full year in 2024.",x="Revenue by contract type for the companies it bought.",g="deals",s=["glob25","gut","iteris"]),
 dict(k="Wipro",q="Did AI push Wipro's share down?",o=["Yes","Not shown","No"],a=1,h="Not shown. It was already falling before ChatGPT.",w="Before ChatGPT: the share fell 4.1 points in the year to March 2022. Wipro had bought Capco, a consulting firm, in 2021. | Since then: 5.5 more points in four years. | AI: it may have added to the later fall. The accounts neither show it nor rule it out.",x="Wipro, or a client, linking the change to AI.",g="wipro",s=["wit21","wit22","wit23","wit26","capco"]),
 dict(k="Coforge",q="Did AI push Coforge's share down?",o=["Yes","Not shown","No"],a=1,h="Not shown. Buying Cigniti explains part of the fall.",w="Before any of this: it slipped from 53.1% to 50.4%. I found no reason given. | Cigniti: it took the share to 42.5% in one quarter. Without Cigniti it was 49.0%. | Encora, added in May 2026: the share went from 46.3% in March to 40.5% in September. Encora is large enough to explain all of that, but its own split is not published. | A change in counting: between 2022 and 2026 its yearly accounts moved fixed-capacity work to the hourly line. The effect is not given. | AI: it may have played a part. The accounts neither show it nor rule it out.",x="Coforge filing the share without the companies it bought, or explaining the change.",g="coforge",s=["cofF22","cofQ2","cofF26","cof27","encora","cofQ1","cofQ2c","cofAR22","cofAR26"]),
 dict(k="Endava",q="How far can Endava's numbers be used?",o=["All of them","To June 2025","Not at all"],a=1,h="To June 2025, and no further.",w="The company has said later accounts will be restated.",x="The restated accounts.",g="stop",s=["dava25","davaR"]),
 dict(k="The big one",q="Does more fixed price mean outcome pricing?",o=["Yes","No"],a=1,h="No. Outcome work can sit inside fixed price, with no figure of its own.",w="Coforge, for one, counts outcome-based work in its fixed-price line. In July 2026 its CEO said 6% to 7% of revenue came from outcome-based contracts. The accounts do not show that number. So the same fixed-price share can mean two different deals.",x="Any large vendor filing outcome work as its own line.",g="files",s=["cofAR26","cofQ1","ctshQ3","acn"]),
]
ROLES = [  # role, one line, button, where it goes, three questions to take to a meeting
 ("I buy","Write the AI saving into the renewal clause now.","Test a renewal date","verdict","sim",["Does your fee fall if our result is missed?","Who confirms the result: you, us or a third party?","In which year do we reopen the price, and how much of the AI saving comes back to us?"]),
 ("I sell","File outcome work as its own number.","See who shows theirs","said","who",["Which outcome number can we show a client from our own accounts?","If we call a deal outcome-based, does our fee fall when the client's result is missed?","When AI cuts our work, who keeps the saving under each contract we sign?"]),
 ("I set prices","Ask what is counted before what it costs.","See what prices count","meter","ladder",["What exactly does our price count: hours, usage, finished units or the client's result?","Was the starting point measured before we promised a result?","How much of our fee are we ready to lose if the result is missed?"])]
SAID4 = [  # company, date, number as said, size of the ring, share of what, detail, grade, sources
 ("McKinsey","November 2025","25%",25,"of its fees","McKinsey's UK managing partner told reporters this in London: about 25% of global fees. Some fixed cost parts remain in these fees. McKinsey's head of technology and AI said the model did not start because of AI. It is a private firm, and I found no accounts that show the split.","C",["mck"]),
 ("Cognizant","18 May 2026","10%",10,"of its mix","The CEO said the mix is 50% fixed price and 10% outcome-based. He did not say what the total is. The filing has three contract lines, and none is called outcome.","B",["ctshJPM","ctshQ3"]),
 ("Coforge","28 July 2026","6\u20137%",6.5,"of its revenue","The CEO said outcome-based contracts bring in 6% to 7% of revenue, at the current rate. The accounts count outcome-based work inside the fixed-price line and give no figure for it.","B",["cofQ1","cofAR26"]),
 ("TCS","20 August 2026","80%",80,"of business-services contracts","The CEO told Reuters that about 80% of these contracts use outcome measures. That is a count of contracts in one part of the company, not a share of revenue. Recent accounts do not split revenue by contract type.","C",["tcsR","tcs26"])]
ASKV = {  # firm: is it AI, in short; one question a client or an investor can ask
 "Mphasis":("Not explained yet","How much of last year's 12.4-point jump in fixed price is paid only if the client's result is met?"),
 "Globant":("Left open: it bought two companies","How much of your 2024 jump in fixed price came from GUT and Iteris?"),
 "EPAM":("2024 is not explained yet","How much of your fixed-price work came with the companies you bought in 2024?"),
 "LTM":("Another reason: maintenance work grew","Your purely fixed-price work fell from 13.7% to 7.4% of revenue. What took its place?"),
 "Cognizant":("Not proven: it was already rising","Is the 10% your CEO calls outcome-based the same as your transaction work?"),
 "Endava":("Little change to explain","When will you file the split for the periods after June 2025?"),
 "Infosys":("Little change to explain","Your fixed-price share is 54%. How much of it is at risk if the client's result is missed?"),
 "Grid Dynamics":("Little change to explain","Your fixed-fee share is 7.4%. When AI cuts the hours on the rest, does the client's bill fall too?"),
 "Wipro":("Not shown: it was falling before ChatGPT","What took your fixed-price and volume share from 57.9% to 52.4% since 2022?"),
 "Coforge":("Not shown: it bought Cigniti","What is your fixed-price share without Encora?")}
