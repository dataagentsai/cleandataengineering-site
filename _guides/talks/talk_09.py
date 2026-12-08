"""Talk 9: selling and money basics. Content only; _guides/team_talks.py renders it."""
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, person, shape, svg, text


def d_sale():
    steps = [("Understand", "the problem"), ("Show value", "in their words"), ("Ask", "clearly"), ("Follow up", "as promised")]
    b = ""
    for i, (a, c) in enumerate(steps):
        x = 20 + i * 250
        b += box(x, 20, 210, 70, [BLUE, BUTTER, MINT, LAV][i], [a, c], 17)
        if i < 3:
            b += arrow(f"M{x + 212},55 L{x + 246},55")
    b += box(20, 112, 960, 44, ROSE, ["At every step: never promise what you cannot deliver"], 17)
    return svg(170, "Four steps of an honest sale: understand the problem, show value in their words, ask clearly and follow up. "
                    "At every step, never promise what you cannot deliver.", b)


def d_profit_cash():
    b = text(20, 28, "Profit counts what was sold and used this month", 17, "start")
    b += box(20, 42, 270, 60, BLUE, ["sales 600,000"], 17) + text(320, 78, "minus", 16)
    b += box(350, 42, 270, 60, ROSE, ["costs 540,000"], 17) + text(650, 78, "is", 16)
    b += box(680, 42, 300, 60, MINT, ["profit +60,000"], 18)
    b += text(20, 146, "Cash counts what moved in the bank this month", 17, "start")
    b += box(20, 160, 270, 60, BLUE, ["received 400,000"], 17) + text(320, 196, "minus", 16)
    b += box(350, 160, 270, 60, ROSE, ["paid out 540,000"], 17) + text(650, 196, "is", 16)
    b += box(680, 160, 300, 60, BUTTER, ["cash -140,000"], 18)
    return svg(236, "A made-up month. Profit: sales of 600,000 minus costs of 540,000 gives a profit of 60,000. "
                    "Cash: 400,000 received minus 540,000 paid out gives a fall of 140,000.", b)


def d_runway():
    b = text(20, 28, "960,000 in the bank, 120,000 leaving each month", 17, "start")
    for i in range(8):
        x = 20 + i * 120
        b += box(x, 44, 108, 56, MINT if i < 5 else BUTTER if i < 7 else ROSE, [f"month {i + 1}"], 15)
    b += arrow("M974,108 V132") + text(980, 154, "empty", 16, "end")
    b += text(20, 154, "act while the boxes are still green", 16, "start")
    return svg(168, "Eight monthly boxes. Money of 960,000 with 120,000 leaving each month lasts eight months. "
                    "The advice is to act while there are still many months left.", b)


def d_pitch():
    b = person(130, 90) + box(20, 8, 330, 48, BUTTER, ["\"Slide 37: more features!\""], 16)
    b += box(250, 96, 190, 100, "#fff", ["our product", "tour"], 16)
    b += person(780, 90, "flat") + box(600, 8, 380, 48, "#fff", ["\"My problem is late invoices...\""], 16)
    b += shape("M880,90 m-28,0 a28,28 0 1,0 56,0 a28,28 0 1,0 -56,0", "#fff") + shape("M880,72 V90 H894")
    b += shape("M20,196 H980")
    return svg(212, "A seller shows slide 37 about features while the customer, beside a clock, says their problem is late invoices.", b)


def d_promise():
    b = person(110, 100) + box(20, 8, 290, 50, BUTTER, ["\"Sure! All of it by Friday.\""], 16)
    b += person(330, 100, "flat") + text(330, 214, "customer", 15) + text(110, 214, "seller", 15)
    b += shape("M450,10 V220", dash=True)
    for i, t in enumerate(["live sync", "new reports", "mobile app", "migration"]):
        b += box(590, 120 - i * 34, 200, 30, ROSE if i == 3 else "#fff", [t], 15)
    b += shape("M570,154 H810") + person(690, 171, "worry")
    b += box(820, 60, 165, 60, "#fff", ["\"Which", "Friday?\""], 16)
    return svg(268, "A seller cheerfully promises everything by Friday. On the other side a developer holds up a heavy stack of "
                    "work and asks which Friday.", b)


def d_paper():
    b = person(150, 100) + box(30, 8, 270, 50, BUTTER, ["\"Look at our profit!\""], 16)
    for i in range(3):
        b += box(260 + i * 14, 96 - i * 14, 130, 80, "#fff", ["invoice", "unpaid"], 15)
    b += shape("M500,120 H650 L630,190 H520 Z", "#fff") + text(575, 164, "bank: empty", 16)
    b += person(820, 100, "worry") + box(690, 8, 290, 50, "#fff", ["\"Salaries are due today.\""], 16)
    return svg(214, "One person waves unpaid invoices and praises the profit. The bank box is empty and a colleague says "
                    "salaries are due today.", b)


def d_bucket():
    b = shape("M390,60 H610 L580,190 H420 Z", BLUE) + text(500, 130, "our money", 16)
    b += person(170, 90) + box(20, 8, 330, 48, BUTTER, ["\"Ten more customers!\""], 16)
    b += arrow("M215,122 C290,70 360,64 440,68") + text(300, 140, "pour in", 15)
    for x in (455, 500, 545):
        b += shape(f"M{x},192 q-10,18 0,24 q10,-6 0,-24", ROSE)
    b += person(830, 90, "worry") + box(660, 8, 320, 48, "#fff", ["\"Each one costs more", "than it pays.\""], 15)
    return svg(228, "A happy seller pours new customers into a leaking bucket of money. A colleague says each customer costs "
                    "more than they pay.", b)


TALK = {
    "n": 9, "slug": "selling-and-money", "title": "Selling and money basics",
    "description": "Sell honestly and read simple business money: profit is not cash, what one customer earns and costs, and how long the cash lasts.",
    "lede": "A good product still needs someone to say yes, and a team still needs money to last until the customer pays. This talk covers both in plain words. It is general education, not financial, accounting or tax advice. Ask a qualified person before real decisions.",
    "sections": [
        {"h": "Message 1: sell by understanding", "draw": d_sale, "cap": "Selling honestly is mostly listening, then keeping your word.", "paras": [
            "Selling is not pushing. It is finding out whether you can really help, and saying so clearly if you can. If you cannot, say that too.",
            "Anyone in a team may be selling: a developer proposing a change is asking a busy person to spend time or money."],
         "bullets": [
             "Understand the problem first. Ask what happens today and what it costs them.",
             "Show value in their words. \"You told us month end takes four days\" is stronger than a list of features.",
             "Ask clearly. Name the next step, such as a trial with their data on Tuesday.",
             "Follow up when you said you would, even when the news is not good.",
             "Never overpromise. Say what it does, what it does not do and what you do not know."]},
        {"h": "Message 2: profit is not cash", "draw": d_profit_cash, "cap": "Made-up figures, in any currency. The same month, two different answers.", "paras": [
            "Revenue is the value of what you sold in a period. Cost is what you used up to do it and to run the business. Profit is revenue minus cost.",
            "Cash is the money you can spend now. A sale counts as revenue when you deliver, but the customer may pay weeks later. Salaries do not wait.",
            "In the picture, 30 customers are billed 20,000 each this month. The money arriving is from two months ago, when there were only 20 customers. Costs are paid at once. The month is profitable and the bank balance still falls."]},
        {"h": "Message 3: know one customer, and know your months", "draw": d_runway, "cap": "Made-up figures. The number of months is often called the runway.", "paras": [
            "First, one customer. In our made-up business a customer pays 20,000 a month and costs 8,000 a month to serve, so each one leaves 12,000 towards the shared costs.",
            "Winning that customer cost 36,000 in time and travel. It takes three months to earn it back (36,000 divided by 12,000). A customer who leaves after two months has lost you 12,000.",
            "Second, the months. Take 15 customers and 300,000 a month of shared costs such as salaries and rent. Divide the cash by what leaves each month."],
         "table": (["Line, per month, with 15 customers", "Amount"], [
             ("Revenue: 15 times 20,000", "300,000"),
             ("Cost to serve: 15 times 8,000", "120,000"),
             ("Shared costs", "300,000"),
             ("Result: 300,000 minus 120,000 minus 300,000", "loss of 120,000"),
             ("Cash in the bank", "960,000"),
             ("Months the cash lasts: 960,000 divided by 120,000", "8"),
             ("Customers needed to break even: 300,000 divided by 12,000", "25")])},
    ],
    "steps_title": "Five checks for any offer",
    "steps": ["What problem did the customer describe, in their own words?",
              "What can we honestly promise, and what can we not?",
              "What exact next step will we ask them to take?",
              "What does one customer pay, what do they cost, and when does the money arrive?",
              "If nothing changes, how many months does our cash last?"],
    "example": [("The request", "A made-up clinic says: \"Our monthly reports take too long.\""),
                ("Understand", "We ask what happens now. Two people copy numbers by hand for three days."),
                ("Value in their words", "\"You want the three days back before the month-end meeting.\""),
                ("Honest limit", "\"We can automate two of your three reports. The third needs data you do not collect yet.\""),
                ("Clear ask", "\"Will you send last month's files by Friday, and join a 30 minute review next week?\""),
                ("The money check", "We write down the price, our cost to serve, and how many days after the invoice they usually pay.")],
    "traps": [("The product tour", d_pitch, "We talk about our product while the customer is waiting to talk about their problem.", "Ask at least three questions about their problem before showing anything."),
              ("Yes to everything", d_promise, "A quick yes wins the meeting and moves the pain to the people who must deliver.", "Check with whoever will do the work before you promise a date."),
              ("Rich on paper", d_paper, "Profit in a report cannot pay a salary until the money arrives.", "Watch the money coming in and going out, week by week, as well as the profit."),
              ("Filling a leaking bucket", d_bucket, "If each customer costs more than they bring, more customers make it worse.", "Work out one customer before you try to win a hundred.")],
    "action": "Pick one offer, internal or external. Write the problem in the other person's words, one thing you will not promise, and one next step with a date. If you can see the numbers, also work out what one customer pays and costs.",
    "plan": [("2", "Ask who has sold something this month, then show that most of us have"), ("3", "Honest selling, with a short role play of the product tour"),
             ("4", "Profit and cash, using the made-up month"), ("3", "One customer and the months the cash lasts"), ("2", "The traps"), ("1", "The five checks and the action")],
    "free": [("Paul Graham: Default Alive or Default Dead?", "https://www.paulgraham.com/aord.html"),
             ("Free textbook page: how to use SPIN questions in a sales call", "https://saylordotorg.github.io/text_the-power-of-selling/s13-04-how-to-use-spin-selling-in-you.html"),
             ("Interview with Karen Berman on reading business numbers (PDF)", "https://www.business-literacy.com/wp-content/uploads/2014/04/HR.com-Karen-Berman-Financial-Intelligence.pdf")],
}

BOOKS = {}

BOOKS["financial-intelligence"] = {
    "title": "Financial Intelligence",
    "author": "Karen Berman and Joe Knight, with John Case",
    "one": "How people outside finance can read business numbers, question them and use them in daily work.",
    "why": [
        "Many capable people sit in meetings where words such as margin, cash flow and depreciation are used, and they nod. They are expected to know, so they do not ask. In a 2006 interview Karen Berman gave this as one reason managers stay unsure: after a certain level it is awkward to raise your hand and say you do not understand.",
        "The authors argue that this is a gap in teaching and not a gap in talent. Finance has its own language, and much of the arithmetic is addition and subtraction. Berman and Knight later wrote in Harvard Business Review that a representative sample of managers in the United States averaged 38 percent on a basic financial literacy test.",
        "For a software or data team the stakes are practical. We choose tools that cost money every month, estimate projects, hire people and promise delivery dates. Each of these moves a number that somebody else is watching. Understanding that number helps you argue for your work, and see when a plan will not hold.",
        "A revised edition appeared in 2013. The authors teach financial literacy through their own firm, the Business Literacy Institute. This summary is general education. Accounting rules differ between countries, so take real decisions with someone qualified.",
    ],
    "ideas": [
        ("Four skills, not one", [
            "The authors describe financial intelligence as four skills. The first is the foundation: reading the main reports and knowing that profit differs from cash. The second is the art: seeing where judgement and estimates enter. The third is analysis: using ratios and return calculations to find the story in the numbers. The fourth is the big picture: reading results in context, such as the economy, competitors, regulation, customers and technology.",
        ]),
        ("The numbers are partly judgement", [
            "Financial reports look exact. Many of their figures rest on estimates: how long a machine will last, which month a sale belongs to, how to split a shared cost between departments, and which costs count as part of making the product.",
            "The authors are careful here. Estimating is not cheating. Berman said plainly that this is not about fraud. Accountants follow rules and must note important choices. But two honest choices can give two different profits, so a reader should ask what was assumed.",
            "In a data team this is familiar. A dashboard shows one figure, and underneath are decisions about time zones, duplicates, late records and what counts as an active user. Ask finance the same questions you would like users to ask you.",
        ]),
        ("Three reports answer three questions", [
            "The income statement, also called the profit and loss statement, asks whether the business made a profit over a period. The balance sheet asks what the business owns and owes on one date. The cash flow statement asks where money came from and where it went.",
            "One company may use several names for the same report. Berman described a client whose branches, regions and annual report each used a different title for the income statement, and staff thought they were three different things. In the same way, income, earnings and profit usually mean one thing.",
            "The three are connected. A decision that shows on one usually appears on the others. Buying stock, for example, changes what you own and what is in the bank before it changes profit.",
        ]),
        ("Revenue is a promise", [
            "The top line of the income statement is revenue: the value of what was delivered in the period. In business to business work the customer often has 30 or 45 days to pay, or takes longer. So revenue is closer to a promise than to money in the bank. Costs below it are split into the direct cost of making or delivering the product, and operating expenses such as marketing, research and administration.",
            "Profit has levels: after direct costs, after running the business, and after interest and tax too. When someone says a project is profitable, ask which level they mean.",
        ]),
        ("The balance sheet shows whether you can last", [
            "The balance sheet lists assets (what the business owns), liabilities (what it owes) and equity (what is left for the owners). It always balances: assets equal liabilities plus equity.",
            "Managers often skip it, because few lines on it look like their own job. Berman said that bankers and investors may well read it before the income statement, because it speaks about longer term health. It answers where the money came from. Did operations pay for growth, or did a loan?",
        ]),
        ("Profit is not cash", [
            "This is the idea Berman called her favourite to teach. She gave three reasons for the gap. Some large purchases are paid for now but charged against profit a little at a time over years. Revenue is recorded before the customer pays. And costs are matched to the revenue they helped to earn, not to the month the bill was paid.",
            "So a growing business can report profit and still be unable to pay salaries, because it spends to deliver before it collects. Cash can also arrive from places other than operations, such as a loan or the sale of equipment. A healthy business is one whose own work produces cash.",
            "The cash flow statement separates these: cash from operations, from investing (such as buying equipment) and from financing (such as loans). Reading which of the three is carrying the company tells you more than the final balance.",
        ]),
        ("Ratios need a comparison", [
            "A ratio divides one number by another so that it can be compared. Gross margin is gross profit divided by revenue. Days sales outstanding is a measure of how long customers take to pay. Debt to equity compares borrowing with the owners' stake.",
            "One ratio alone says little. Compare it with the same business earlier, with a target and with similar businesses. A trend is usually more telling than a single value. What counts as good also differs between industries, and each ratio inherits the estimates inside its inputs.",
            "In a data team, the habit carries straight over. A pipeline cost of a certain amount means nothing until you ask: per what, and compared with when?",
        ]),
        ("Return on investment is a forecast", [
            "Before spending on a large item, work out all the money that goes out, including installation, training and the cost of changing over. Then estimate the money that will come back or be saved, ideally with the people who will do the work and not only with finance. Payback period tells you how long until the money returns. It is simple but ignores that money later is worth less than money now. Net present value allows for that.",
            "The result is only as good as the forecast. For an engineering team this is the useful warning: a migration that saves money on a slide may not if the old system keeps running beside the new one for a year.",
        ]),
        ("Working capital: cash hidden in daily habits", [
            "Working capital is, roughly, the money tied up while the business turns spending into collected sales. Three things move it: how fast customers pay, how much stock is held, and when suppliers are paid. Collecting sooner, holding less and paying sensibly free cash without a single extra sale. Delaying suppliers too far damages trust and can look like distress.",
            "A software team has little stock but has its own version: work that is finished and not invoiced, and a milestone that cannot be billed because one small item is not signed off. Closing that item may matter more to cash than starting a new feature.",
        ]),
        ("Teach the whole team, again and again", [
            "The authors want financial knowledge spread widely. Their advice is modest and practical. Run a few short sessions of 30 to 60 minutes, one concept each, and repeat them. Hold a weekly meeting on the two or three numbers that show whether your group is doing well, explain where they come from and track the trend. Put them where everyone can see them, and later ask the team to forecast them.",
            "Adults learn by doing the calculation, and nobody should be left embarrassed about what they did not know.",
        ]),
    ],
    "stories": [
        ("The truck that changed the profit", [
            "Berman used this teaching example in an interview. A business buys a truck for 36,000 dollars. Each month it has 10,000 in revenue, 5,000 in direct costs and 3,000 in other expenses.",
            "Charge the whole truck to the first month and that month shows a loss of 34,000. The next month shows a profit of 2,000, as if someone had rescued the company. Nothing about the work changed.",
            "Spread the truck over three years instead, at 1,000 a month, and every month shows a profit of 1,000. Spread it over six years, at 500 a month, and every month shows 1,500. The trucks, the customers and the cash paid are the same in every version. Only the assumption about the truck's useful life moved.",
        ]),
        ("Would you like to know if we can make payroll?", [
            "Berman told a story about her co-author Joe Knight, who was also finance chief of an engineering company that was open about its numbers. When interviewing engineers he would ask whether they wanted to see the financial statements. Candidates would politely say that there was no need.",
            "He would then ask whether they would like to know if the company could pay its salaries. The point lands quickly. The numbers are not a matter for finance alone, because your own pay depends on them.",
        ]),
        ("Sales that were not really sales", [
            "The United States securities regulator brought a case about the appliance maker Sunbeam. It alleged improper accounting from 1996 into early 1998, including revenue recorded that should not have been, among it so-called bill and hold sales, where goods are billed but not yet shipped. It alleged that at least 60 million of the 189 million dollars of pre-tax earnings reported for 1997 came from accounting fraud.",
            "The former chief executive and finance chief settled without admitting or denying the allegations, paid penalties and were barred from leading public companies. Judgement in accounting is normal. This case shows what the regulator said happens when the line is crossed, and why asking when a customer actually pays is a fair question.",
        ]),
    ],
    "swaps_title": "Questions to ask about a number",
    "swaps_head": ["When you hear", "Ask"],
    "swaps": [
        ("\"We made a profit this quarter.\"", "How much of it has been collected as cash?"),
        ("\"This tool costs only a little each month.\"", "What is the total over three years, including the time to run it?"),
        ("\"Margin is down.\"", "Which margin, compared with what, and what changed inside it?"),
        ("\"The project pays for itself in a year.\"", "Which assumptions would have to be wrong for it not to?"),
        ("\"Sales are up.\"", "Are customers paying on time, and is each sale worth having?"),
    ],
    "limits": [
        "It teaches how to read and question numbers. It will not make you an accountant, and it is not advice about your own company, tax or investments.",
        "One reader's review of the 2006 edition found the treatment of investment calculations brief, the text dated in places, and little discussion of the pressures that push firms to bend numbers.",
        "The setting is mainly the United States. Rules and terms differ elsewhere.",
        "The authors run a business that sells financial literacy training, and they favour sharing financial information widely. Their claim that this training improves results rests partly on their own work, and we have not checked the studies.",
        "Sharing numbers has limits. Listed companies may not share some information freely, and salaries of individuals need care.",
        "We found no professional critical review of the book.",
    ],
    "week": [
        "Find one number your team is judged by. Write down where it comes from and one assumption inside it.",
        "Ask someone in finance to walk you through one report for 30 minutes. Bring two questions.",
        "Choose one monthly cost your team controls and work out its yearly total.",
        "For one piece of finished work, find out whether it has been invoiced and paid. If you cannot see this, ask what you can.",
    ],
    "links": [
        ("Interview with Karen Berman, with the truck example (PDF)", "https://www.business-literacy.com/wp-content/uploads/2014/04/HR.com-Karen-Berman-Financial-Intelligence.pdf"),
        ("Excerpt in Harvard Business School Working Knowledge: raising a firm's financial IQ (PDF)", "https://www.business-literacy.com/wp-content/uploads/2015/05/How-to-Raise-Your-Firms-Financial-IQ.pdf"),
        ("The book's preface, on the authors' firm site", "https://www.business-literacy.com/bli-products-services/financial-intelligence-books-comics-old/book-excerpts/"),
        ("A reader's long summary with limitations (2006 edition)", "https://josh-mc3.github.io/Book-Club/financial-intelligence.html"),
        ("The US regulator's release on the Sunbeam settlement", "https://www.sec.gov/enforcement-litigation/litigation-releases/lr-17710"),
        ("Harvard Business Review: Are your people financially literate? (may be paywalled)", "https://hbr.org/2009/10/are-your-people-financially-literate"),
    ],
}

BOOKS["spin-selling"] = {
    "title": "SPIN Selling",
    "author": "Neil Rackham",
    "one": "In large sales, asking the right questions in a useful order does more than clever pitching or pressure.",
    "why": [
        "Neil Rackham studied psychology and went on to research how people behave in negotiations and sales. In 1974 he founded the Huthwaite research group. The book, first published in 1988, reports what his teams saw when they watched real sales calls and counted what happened in them.",
        "According to the publisher, the research covered more than 35,000 sales calls by 10,000 salespeople in 23 countries over 12 years. Its central claim is that habits which work for a small, quick purchase often fail for a large one. A large sale takes several meetings, involves more than one decision maker, carries more risk for the buyer and begins a longer relationship.",
        "Most readers of this page are not salespeople. But proposing a new data platform to your own managers is a large sale in all but name. So is asking another team to change how they send data. Money may not change hands, yet someone must agree to spend effort and take a risk.",
        "The name comes from four kinds of question: Situation, Problem, Implication and Need-payoff.",
    ],
    "ideas": [
        ("A large sale is a different activity", [
            "When someone buys something cheap, they can decide on the spot and a poor choice costs little. A seller who is quick and persuasive may do well. When the purchase is large, the buyer discusses it after you leave, compares it with other uses of the money and worries about being blamed if it fails.",
            "So the seller's job changes. It is less about a brilliant moment and more about helping the buyer think clearly, because the buyer must later explain the decision to others without you in the room.",
        ]),
        ("Investigating matters most", [
            "A call can be seen as four stages: opening, investigating, showing what you can do and agreeing a commitment. The book's research puts the weight on investigating. A short, plain opening that earns permission to ask questions is enough.",
            "One summary reports a related finding: first impressions mattered less than long believed, and the impression made while investigating mattered more. For a technical team this is good news. You do not need to be a smooth talker. You need to be curious and prepared.",
        ]),
        ("Situation questions: few, and after homework", [
            "These gather facts. Which tools do you use? How many people work on this? They are needed, but the buyer gains nothing from answering them. The research linked many situation questions with less successful calls, and found that inexperienced sellers use too many.",
            "Find out what you can before the meeting. In a data team, read the ticket history and look at the existing report before asking someone to describe it.",
        ]),
        ("Problem questions: find the difficulty", [
            "These ask where the trouble is. Where does this process break? What are you unhappy with? They bring out what the book calls implied needs: complaints, irritations and worries.",
            "A complaint is a start and not yet a reason to buy. Many people live with an annoying process for years. The seller who hears a complaint and immediately presents a solution has skipped the part where the buyer decides it is worth fixing.",
        ]),
        ("Implication questions: what does it cost?", [
            "These follow a problem to its effects. When the file arrives late, what happens next? Who has to wait? How often, and what does that cost? A problem that sounded small may turn out to affect several people, or it may turn out not to matter.",
            "The book treats these as especially important in large sales and with decision makers. A purchase makes sense when the problem is serious enough to outweigh the cost and trouble of the fix, and these questions help the buyer weigh the two.",
            "Our caution: the aim is an accurate picture, not fear. If you inflate a problem to frighten someone into agreeing, you are manipulating them. If the honest answer is that it costs very little, accept it. One summary also warns that a long run of these questions can leave the buyer feeling low.",
        ]),
        ("Need-payoff questions: what would better be worth?", [
            "These turn towards the benefit. If the file arrived by eight, what could your team do? Why would that help? The buyer says in their own words what a solution is worth.",
            "When a complaint becomes a clear statement of want, the book calls it an explicit need. One summary reports that in a set of 1,406 larger sales, the successful calls contained about twice as many explicit needs.",
            "The four letters are a guide to what to ask, not a script. Huthwaite itself describes them as a framework and not a rigid sequence. A natural conversation moves back and forth.",
        ]),
        ("Features, advantages and benefits", [
            "A feature is a fact about what you offer: the job runs every hour. An advantage is what that could do in general: the data is fresher. A benefit, in the book's strict sense, meets a need this buyer has stated: you said the morning meeting uses old figures, and this fixes that.",
            "Because of this definition, you cannot offer a benefit before you have found a need. The research associated benefits of this kind with fewer objections, while long lists of features tended to raise concerns about price.",
        ]),
        ("Prevent objections instead of fighting them", [
            "Much sales training teaches clever replies to objections. Rackham's view is that many objections are caused by the seller, who offers a solution before the buyer feels the need for it. The buyer then has a reason to say no.",
            "If objections arrive early, you probably started proposing too soon. If the buyer doubts the value, go back and understand the problem better. In a design review the same pattern appears: when everyone argues with your solution, you may not yet have agreed on the problem.",
        ]),
        ("Ask for a real next step", [
            "The research found that closing techniques, such as assuming the answer is yes or offering a choice of two delivery days, could suit small sales but hurt large ones, where pressure makes buyers careful.",
            "In complex sales most meetings end in neither an order nor a refusal. A free textbook puts the share that end in one of those two at under 10 percent. So judge a meeting by what happens next. An advance means the customer agreed to an action that moves things forward, such as arranging a review with the person who approves the budget. A continuation means everyone was pleasant and nothing specific was agreed.",
            "To close well: check that the main concerns are answered, summarise the benefits, then propose the largest step the customer can realistically take.",
        ]),
        ("Practise one behaviour at a time", [
            "The book gives sensible advice on learning the skill. Choose one behaviour. Try it at least three times before judging it, because it will feel awkward. Count how often you do it before worrying how well. Practise where little is at stake.",
            "For preparation, one summary suggests writing down at least three problems you can solve for this buyer, and then what each of those problems might lead to.",
        ]),
    ],
    "stories": [
        ("How do you watch 35,000 sales calls?", [
            "Rackham has said that people doubt the number, and ask how any research team could sit in on so many meetings. His answer is that the work was built into coaching projects with companies such as Xerox, IBM and Motorola.",
            "Groups of about 20 sales managers each coached three salespeople for three months. The managers first had to learn to record call behaviour accurately, and were tested on it. Each salesperson had one starting call and five more recorded, so one such group produced 360 coded calls. Repeated across many projects, the numbers grew.",
            "He also reports that the first thousand people trained sold 17 percent more than comparison groups. He adds that the gain came from the whole programme of coaching and measurement, and not from four questions alone. That is an honest and useful caveat, and it comes from the interested party himself.",
        ]),
        ("The office with no technician (a textbook example)", [
            "This illustration is from a free sales textbook, not from Rackham's research. A seller learns that a customer has five offices and technical staff in only two of them. Many sellers would at once offer remote support software.",
            "Instead the seller asks how problems at the other three offices are handled. Staff travel there. How often? How long are people stuck while they wait? What does the travel cost? The customer adds it up aloud. Then the seller asks how it would help if half of those problems could be fixed remotely. The customer now describes the value, using facts only the customer had.",
        ]),
        ("The same talk in a data team (made up)", [
            "A developer wants to add automated tests to a pipeline and has asked twice. The lead said there was no time.",
            "The third time, the developer asks questions. When were wrong figures last sent out? Who noticed? What happened that day? The lead remembers two people spending a day rechecking and an apology to a customer. Asked what it would be worth to catch this before sending, the lead agrees to a one week trial on the riskiest table. Nothing was pushed, and the next step has a date.",
        ]),
    ],
    "swaps_title": "Change what you say",
    "swaps_head": ["Instead of", "Try"],
    "swaps": [
        ("\"Let me show you everything it does.\"", "\"What happens today when this goes wrong?\""),
        ("\"That is a serious problem. We can fix it.\"", "\"What does it affect, and how often?\""),
        ("\"It has real-time sync.\"", "\"You said the figures are a day old. This would update them each hour.\""),
        ("\"Shall we say yes, then?\"", "\"Could you invite the budget owner to a 30 minute review on Tuesday?\""),
        ("\"Great meeting, let us stay in touch.\"", "\"What will each of us do before we next speak?\""),
    ],
    "limits": [
        "The best known evidence comes from Rackham and from Huthwaite, which sells SPIN training. SPIN is its trademark. We found no independent, peer reviewed repetition of the findings.",
        "The research observed what successful calls contained. One reviewer points out that this is a link between behaviour and results, not a controlled experiment.",
        "The work is decades old and from large corporate selling. Buyers now often research a product before they meet anyone.",
        "A later book, The Challenger Sale, takes a different line, as summarised: sellers should sometimes tell buyers about problems the buyers have not noticed, and not only develop the ones they state.",
        "Used mechanically, the questions feel like an interrogation. Used dishonestly, implication questions become scare tactics.",
        "It is built for large sales. For a small, quick purchase, much of it is more than you need.",
    ],
    "week": [
        "Choose one thing you want someone to agree to.",
        "Before meeting them, find the facts you could otherwise have asked for.",
        "Write two problem questions, two implication questions and one need-payoff question.",
        "Decide in advance what next step by them would count as progress, and note afterwards whether you got it.",
    ],
    "links": [
        ("Rackham explains how the research was done", "https://www.huthwaiteinternational.com/blog/neil-rackham-research-spin"),
        ("Free textbook page: using SPIN in a sales call", "https://saylordotorg.github.io/text_the-power-of-selling/s13-04-how-to-use-spin-selling-in-you.html"),
        ("Publisher's description of the book", "https://www.routledge.com/SPIN-Selling-1st-Edition/Rackham/p/book/9780566076893"),
        ("Short biography of Neil Rackham", "https://en.wikipedia.org/wiki/Neil_Rackham"),
        ("A preview summary of the book's ideas", "https://www.shortform.com/summary/spin-selling-summary-neil-rackham"),
    ],
}
