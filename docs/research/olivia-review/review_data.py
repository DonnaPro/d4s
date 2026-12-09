# Review of Olivia's two content docs (4 Dec 2026). Suggested versions + reasons.
# Used by build_review.py. Keys: article slug -> list of (match, suggested, why).
# match = substring of the row's Section or Current text (must hit exactly one row).
# Use ">>" in text for a line break inside a table cell.

CG = 'https://donnapro.com/guides/executive-assistant-cost-guide/'
UKG = 'https://donnapro.com/guides/virtual-executive-assistant-cost-uk/'
WHATEA = 'https://donnapro.com/guides/what-does-an-executive-assistant-do/'
RECR = 'https://donnapro.com/comparison/best-ea-recruitment-agencies-uk/'

UK_FULL = ('about £92,600 a year (about £7,700 a month)')
UK_Y1 = 'about £108,000 to £114,000'

# ---------------------------------------------------------------- the one fact set
FACTS_DONNAPRO = [
    # (fact, say it like this, retire these versions, grep regex of the versions to retire)
    ('Price', 'Part-time from €2,700 / £2,350 a month (€32,400 / £28,200 a year). Full-time €6,500 / £5,660 a month (€78,000 / £67,920 a year). Articles name Part-time and Full-time only. Part-time Enhanced (€4,600) is on staging only for now; keep it out of articles.',
     '£25,200 a year (London blog), "around £2,500 a month" (UK worth-it blog). No [DONNAPRO PRICE] placeholders. The "€3,000 to €4,000" retainer is a market figure, not our price: it stays.',
     r'£25,200|around £2,500'),
    ('Start', 'Your assistant starts within 9 days of signing up.',
     '9-11 days, one to two weeks, two to four weeks (as onboarding time).',
     r'9-11 days|onboard[^.]{0,60}(one to two weeks|1-2 weeks|two to four weeks|2-4 weeks)|(one to two weeks|1-2 weeks|two to four weeks|2-4 weeks)[^.]{0,40}onboard'),
    ('Selection', 'Top 1% of applicants, through a six-stage selection. State no duration until Filip confirms one.',
     'less than 1%, under 1%, fewer than 1%, less than 3%, "30-day selection", "about six weeks".',
     r'less than 1%|fewer than 1%|under 1%|less-than-1%|<1%|less than one percent|under one percent|less than 3%|<3%|under 3%|3% of applicants|(30-day|30 days)[^.]{0,40}(select|recruit|vetting|stage)'),
    ('Training', 'Two weeks of training before any client work.', '20 days.', r'20 days'),
    ('Retention', '91% of clients stay after the 60-day trial.',
     '"91% annual retention", "91% client retention rate", and the "60 to 70% industry average" (no source anywhere).',
     r'91% (annual |client )?retention|60-70%|60 to 70%'),
    ('Time back', 'More than 60 hours a month back (about 15 hours a week). Fine in articles; never on /pricing/, never per tier, never as assistant hours.',
     'Any DonnaPro "hours" package or hour cap, e.g. "60 hrs (dedicated)" in comparison tables.',
     r'60 hrs \(dedicated\)'),
    ('Availability', 'Available throughout DonnaPro business hours, 08:00 to 16:00 CET.', '"your business hours", "in your time zone".',
     r'in your time zone|your business hours'),
    ('Clients per assistant', 'Never stated. A full-time assistant has no other client.',
     '"2-3 executives", "2-4 executives", "three clients", "multiple clients at once".',
     r'2-3 executives|2-4 executives|two to three executives|three clients|multiple clients'),
    ('Location', 'DonnaPro assistants are from the EU: say "EU assistants" or "from the EU". Never a headcount.', '"based in the EU" (not all of them live in the EU). Any number of assistants. "EU-based" is a separate call: it is in 100 files, including 74 SEO titles and descriptions.', r'based in the EU'),
    ('Process facts', '2,500+ pages of SOPs; 50+ data points for matching; IT setup on day seven to nine of onboarding.', '-', None),
    ('Clients', 'About 40% of clients have never worked with an EA before. About a quarter have their assistant sign the client\'s own NDA.', '-', None),
    ('Industries', 'Keep "110+ industries". It comes from Spark Agency, but Filip worked with those clients, so the statement is true (Zoran, 9 Dec).', '-',
     None),
    ('Filip with an EA', 'Since 2016 (never goes out of date).', '"more than seven years", "eight years".', r'(seven|eight) years'),
    ('Sales calls', 'Never a number of calls. Say "on my sales calls" or "founders often tell me": patterns only.',
     'Any call count ("more than 160", "13 calls"), "eight founders", "seven of the founders", "six founders".', None),
]

FACTS_MARKET = [
    ('UK EA salary', '£30,000 to £80,000; London £40,000 to £80,000 (Robert Walters, UK salary survey 2027). Robert Half 2027: £37,500 / £47,000 / £53,750.',
     '£28,000 to £75,000 (2026), £65,000 to £85,000+, £84,996, £87,180.', r'£28,000|£84,996|£87,180|£65,000'),
    ('UK in-house, top tier', '£80,000 salary + employer NI £11,250 (15% above £5,000, since April 2025) + 3% pension £1,321 = ' + UK_FULL + '. First year with a 15 to 20% recruiter fee and £3,000 to £5,000 equipment: ' + UK_Y1 + '.',
     '£7,266, £8,083, £8,273, £8,280, £8,449 a month; £87,192, £96,995, £99,360, £101,390 a year. £8,449 is a euro figure shown in pounds.',
     r'£8,280|£8,449|£7,266|£8,273|£8,083|£101,390|£101k|£99,360|£96,995'),
    ('UK in-house, full range', 'First-year cost about £42,000 to £114,000 (salary £30,000 to £80,000 plus NI, pension, 15 to 20% recruiter fee, equipment). Same on every page.',
     '£38,000 to £100,000, £50,000 to £100,000, £42,000 to £118,000.', r'£38,000 to £100,000|£50,000 to £100,000'),
    ('UK National Insurance', '15% above £5,000 a year, since April 2025, unchanged for 2026/27 and 2027/28.', '13.8%, "from April 2026".', r'13\.8%|April 2026'),
    ('Recruiter fee', '15 to 20% of the first year\'s salary (as on our UK recruitment agencies comparison).', '15 to 25%, up to 30%.', r'15-25%|15 to 25%'),
    ('Germany / Switzerland / France', 'Germany €8,460 a month fully loaded (€7,050 gross + about 20%). Switzerland CHF 11,389 (about €12,400). France €7,273 (cost guide table).',
     'France €9,062; Germany "€5,833" senior; Switzerland top tier CHF 122,736 a year.', r'€9,062|€5,833'),
    ('Country salary table', 'Label: "DonnaPro estimates from published salary surveys, December 2026". UK row sourced: £4,479 / £6,667 / £7,714 (€5,370 / €7,990 / €9,250).', 'Unlabelled "DonnaPro research".', None),
    ('Exchange rates', 'Only for conversions. DonnaPro prices are set per currency and never converted; salary figures stay in their source\'s currency. Where a page adds a converted figure (the euro column in the cost guides, CHF to €), use ECB, 3 Dec 2026: £1 = €1.20, $1 = £0.77, €1 = $1.08, and name it in the caption.', '1.09, 1.14, 0.756.', None),
    ('CEO hour value', '€200 / £200 an hour in every worked example.', '€250, €300, the implied €480 on the layoff blog.', None),
    ('Asana', '58% of the working day goes on "work about work" (Asana, Anatomy of Work Index, 2023).', '60% (2019, 2021 or 2023 labels).', r'60%[^.\n]{0,90}Asana|Asana[^.\n]{0,120}\b60%'),
    ('Gallup', 'Low engagement cost the global economy about $10 trillion in 2025, about 9% of GDP (Gallup, State of the Global Workplace 2026).', '$438 billion (2024).', r'438 billion'),
    ('Chief of staff', 'UK average about £111,000 (Chief of Staff Collective, 2026); £128,000 to £144,000 total employer cost.', '£108,000 (2025).', r'£108,000'),
]

# ---------------------------------------------------------------- expertise claims doc
# slug -> list of (row index, suggested, why). Index = order of Olivia's rows on that article.
CLAIMS = {
 'executive-assistant-cost-guide': [
  (0, 'Part-time or full-time is one of the first questions on almost every sales call I take. I advise most founders to start part-time, even those who could afford more, because delegating is a habit you build before you need someone full-time.',
   'Close to Olivia\'s line, without any number: we never publish how many sales calls we take. Filip to approve.'),
  (1, 'Turnover is the cost most founders miss. Founders who come to DonnaPro after hiring through online platforms often tell us their assistant left after four to six months, and that training the next one took another two to three months.',
   'Same fact, with DonnaPro named so the sentence still makes sense when an AI answer lifts it on its own. The caption (€5,833) and €13,490 issues are fixed in the 2027 doc.'),
 ],
 'virtual-executive-assistant-cost-uk': [
  (0, 'The best measure of trust is whether clients stay when they are free to leave. At DonnaPro, 91% of clients stay after the 60-day trial.',
   'Drops the "60 to 70% industry average": it has no source anywhere on the site.'),
 ],
 'virtual-executive-assistant-cost-germany': [
  (0, f'Fees are not the only cost of hiring. As our [executive assistant cost guide]({CG}) shows, finding an in-house assistant takes two to four months. A DonnaPro assistant starts within 9 days of signing up.',
   'Same as Olivia, with DonnaPro named in the fact sentence.'),
 ],
 'virtual-executive-assistant-cost-switzerland': [
  (0, 'It does not matter which canton you are in. Every DonnaPro assistant has passed the same six-stage selection and two weeks of training before working with any client.',
   'Same facts, in the wording every page uses.'),
 ],
 'how-to-hire-virtual-assistant-uk': [
  (0, 'At DonnaPro, the handover is built into onboarding: inbox and calendar access is set up on day seven to nine, before your assistant takes over any task.',
   'Olivia used the Spark story here and again on the CEO delegation playbook. Facts can repeat, stories should not: the story stays on the playbook, where it fits best, and this page gets a confirmed process fact.'),
  (1, 'We give it more time than that. Every DonnaPro client starts with a 60-day trial, and 91% stay after it.',
   'Same as Olivia, with DonnaPro named. This page\'s £87,180 / £101,390 cost basis is fixed in the 2027 doc.'),
 ],
 'how-to-hire-virtual-assistant-europe': [
  (0, 'All DonnaPro assistants are from the EU and work 08:00 to 16:00 CET, so they work during your day, not overnight.',
   'The offshore co-founder story is also on the offshore comparison, where it fits best. It stays there once; this page gets the confirmed location and hours.'),
 ],
 'how-to-choose-executive-assistant-agency': [
  (0, 'Ask the agency for a number, not just a process. At DonnaPro it is 9 days from signing up to your assistant starting work.', 'Same as Olivia, shorter, DonnaPro named.'),
  (1, 'This is the worry I hear most from founders. On my sales calls in 2026, the biggest thing that stopped them was never the price. It was the fear of having one more person to manage.',
   'Same as Olivia: a marketing line in Filip\'s voice (Zoran, 9 Dec). Also change the page\'s "less-than-1%" to "top 1% of applicants".'),
 ],
 'how-to-find-ideal-executive-assistant': [
  (0, 'This is also why DonnaPro does not hand founders a list of candidates. A 20-minute interview tells you little; our matching team uses more than 50 data points to choose.',
   'Adds the confirmed 50+ data points, so the claim carries a real number.'),
 ],
 'when-to-hire-executive-assistant': [
  (0, 'In my experience founders wait even longer: most come to DonnaPro about a year after they first needed help.', 'Same as Olivia, one sentence.'),
  (1, 'Here is a test I give founders at this stage: imagine a 90-day holiday with no phone and no laptop. What would happen to your company?',
   'Same as Olivia. The page\'s £101,390 and the unsourced "hundreds of founder engagements" are fixed in the 2027 doc.'),
 ],
 'where-to-base-executive-assistant': [
  (0, 'All DonnaPro assistants are from the EU and work 08:00 to 16:00 CET.', 'Olivia\'s line with "from the EU" instead of "based in the EU": not all our assistants live in the EU.'),
  (1, f'As our [executive assistant cost guide]({CG}) shows, a top in-house EA costs an employer €8,460 a month in Germany and CHF 11,389 (about €12,400) in Switzerland, before the cost of hiring.', 'Same as Olivia.'),
 ],
 'how-to-outsource-admin': [
  (0, 'When founders do this exercise with their DonnaPro Account Manager, most find 10 to 15 hours a week of work that does not need them, and some find 25.',
   'Agree with moving it to the Account Manager. This is a page ChatGPT already pulls for UK cost questions, so keep the claim short and the cost figures near the top.'),
  (1, 'Once you stop checking in every day, keep one live call a week. Without it, founders and assistants drift out of sync and end up only sending each other messages.', 'Same point, plainer.'),
 ],
 'executive-assistant-for-ecommerce': [
  (0, 'I saw the extreme version of this at Spark Agency, my previous company: some clients got so many leads that they asked us to pause their ads for a month because their inbox was full. The problem was not too many customers; nobody else could handle the work.', 'Same story, told once on the site.'),
  (1, f'As our [executive assistant cost guide]({CG}) shows, finding an in-house assistant takes two to four months and costs €5,000 to €15,000 before they start.', 'Same as Olivia.'),
 ],
 'executive-assistant-for-healthcare': [
  (0, 'Founders in other industries ask this first too: security, GDPR, NDAs or an IT review come up on most of my sales calls.',
   'Removes the count of eight, which comes from the 13-call sample. Also change "under 1% of applicants" to "top 1%".'),
  (1, f'In the first year, an in-house hire costs well above the salary once recruitment, employer costs and equipment are added. Our [executive assistant cost guide]({CG}) breaks it down by country.',
   '"2 to 3 times the salary" does not match our own figures: an £80,000 UK salary comes to about £108,000 to £114,000 in year one, about 1.4 times.'),
 ],
 'executive-assistant-for-law-firms': [
  (0, 'Many clients want more than DonnaPro\'s standard confidentiality terms, and that is normal: about a quarter of our clients have their assistant sign the client\'s own NDA as well.',
   'Same fact, DonnaPro named. Also change "under 1% of applicants" to "top 1%".'),
 ],
 'executive-assistant-for-private-equity': [
  (0, 'Start your internal security review early; it often takes longer than you expect. On one of my sales calls, a deal was delayed because the client\'s own IT team took longer than planned to approve it.', 'Same story, plainer.'),
  (1, f'Hiring through a recruiter is not cheap either. Our [comparison of the best EA recruitment agencies in the UK]({RECR}) shows fees of 15 to 20% of the first year\'s salary. For an £80,000 role, that is £12,000 to £16,000.',
   'Uses the one UK salary top (£80,000, Robert Walters 2027) and the one fee range (15 to 20%) used on every page.'),
 ],
 'executive-assistant-for-real-estate': [
  (0, 'Knowing you need help is not the same as knowing what to ask for. About 40% of DonnaPro clients have never worked with an executive assistant before, so if that is you, you are in good company.',
   'The PA-versus-EA confusion story is already live on "What does an executive assistant do?". A confirmed figure here instead of a second similar story. Also change "under 1%" to "top 1%".'),
 ],
 'q1-planning-executive-assistant': [
  (0, 'If you do not have an assistant yet, there is still time: a DonnaPro assistant starts within 9 days of signing up.', 'Same fact, in the site-wide wording.'),
 ],
 'q4-executive-assistant-survival-plan': [
  (0, 'One founder we work with took a ten-day holiday with his wife about five months in and did not check his phone once. It was his first real holiday in six years.',
   'Keep this story here only (Olivia also used it on "How to work with an EA"). Drop the name "Joshua": Joshua Stalets is a real DonnaPro client with a named testimonial on three of our pages, so readers would connect the two. If the story is his, ask him and name him; a named client story is stronger proof. Also fix the page\'s "two to four weeks" onboarding to 9 days.'),
 ],
 'adhd-founders-delegation': [
  (0, 'Most founders already create the raw material: emails, call transcripts and voice notes. AI can sort it; the assistant decides what matters.', 'Same as Olivia.'),
  (1, 'This patience pays off. When I hire an assistant, I plan for five years together, so a first month spent on onboarding is worth it.',
   'Same as Olivia. Checked 8 Dec: the anchor sentence ends with a colon and a list, so the claim goes after the list.'),
 ],
 'ceo-delegation-playbook': [
  (0, 'I made this mistake myself at Spark Agency. I had an assistant, but I spent more time explaining tasks than I saved. The problem was me, not her.', 'Same as Olivia: the Spark story lives here.'),
  (1, 'A typical founder has about eight direct reports. With good systems, that can come down to four one-to-one meetings a week.', 'Same as Olivia.'),
 ],
 'how-to-build-sops-to-delegate': [
  (0, 'DonnaPro follows the same rule: our assistants work from more than 2,500 pages of SOPs and guides, so how we work is written down, not kept in one person\'s head.', 'Same as Olivia.'),
  (1, 'People improve a process in ways a document cannot. One of our assistants found a better way to manage an inbox; within a week, three other assistants were using it, because they share ideas in regular team sessions.', 'Same as Olivia: this story lives here only.'),
 ],
 'inbox-calendar-travel-management-executive-assistant': [
  (0, 'At DonnaPro, delegated access to your inbox and calendar is set up during IT setup, on day seven to nine of onboarding. Your assistant never needs your password.',
   'The delegated-access CEO story was placed twice. It stays on the inbox security guide, whose section is about exactly that; this page gets the confirmed IT-setup fact.'),
  (1, 'AI tools still miss simple things. A business owner from Switzerland showed me what his AI calendar tool had done: it filled his day with meetings in different places and left no time to travel between them.',
   'Same as Olivia: the story lives here only (it was also placed on the EA, VA or chief of staff comparison).'),
 ],
 'ai-for-founders': [
  (0, 'No claim here.', 'The credit bureau story is already live on "AI vs an executive assistant". A second telling makes both pages look templated.'),
  (1, 'AI tools cost a founder $20 to $100 a month and help a lot with getting organised. Judgement, relationships and trust are different; I think people will do that work for the next 20 to 30 years.', 'Same as Olivia. A forecast in Filip\'s name: he must approve it.'),
 ],
 'ai-trained-executive-assistant': [
  (0, 'At DonnaPro, this training takes two weeks, before the assistant works with any client.', 'Same as Olivia, DonnaPro named.'),
  (1, 'We also test something tools cannot give you. Part of DonnaPro\'s six-stage selection is a three-minute thinking puzzle, done live with no laptop and no AI.',
   'Drops "about six weeks": the site says 30 days elsewhere and the real length is not settled. No duration until Filip confirms one.'),
 ],
 'executive-assistant-tech-stack': [
  (0, 'WhatsApp is different, and founders should know it: you cannot share a personal WhatsApp account with an assistant, but you can share a WhatsApp Business account.',
   'Same as Olivia. Then align the "How to work with an EA" guide, which says linking a personal account "is technically possible".'),
 ],
 'virtual-assistant-data-security-gdpr': [
  (0, 'Delegated access is still new to many leaders. On one of our sales calls, the CEO of a company of about 100 people paused the call to look for it in her own settings, because she had never heard of it.', 'Same as Olivia: the story lives here only.'),
 ],
 'c-level-executive-assistant': [
  (0, 'Give your assistant time to learn. When I hire, I plan for five years together, so a first month spent on onboarding does not worry me.', 'Same as Olivia. The page\'s "91% client retention", "€5,417" and €13,490 are fixed in the 2027 doc.'),
 ],
 'executive-assistant-to-ceo': [
  (0, 'Your mindset decides what you get. If you only give your assistant small admin jobs and never share real context, that is all they will ever do. If you hire them to take over part of your thinking, they can spot what you miss and, over time, make decisions without you.', 'Same as Olivia.'),
 ],
 'chief-of-staff-vs-executive-assistant': [
  (0, f'If you are not sure which role you need, our guide to [what an executive assistant does]({WHATEA}) shows where the EA role ends and a COO or chief of staff begins.',
   'The COO conversation is already live on "What does an executive assistant do?". An internal link sends readers and crawlers there instead of repeating the story.'),
 ],
 'can-an-executive-assistant-work-remotely': [
  (0, 'When you work remotely, regular contact replaces the shared office. I ask every founder to talk to their assistant live at least once a week; without it, you only send each other messages and stop working as a team.', 'Same as Olivia.'),
  (1, 'At DonnaPro, every assistant finishes two weeks of training before meeting a client, and yours starts within 9 days of signing up.', 'Same as Olivia.'),
 ],
 'what-you-cannot-delegate-to-a-virtual-assistant': [
  (0, 'Some founders set their limits much earlier than this list. On a sales call, a UK consultancy founder told us he would keep his inbox and calendar to himself and hand over only operations and projects. Limits like these can move as trust grows, and each task you let go of gives you more time back.', 'Same as Olivia: this story lives here only (it was also placed on the Buy Back Your Time blog).'),
 ],
 'working-with-executive-assistant': [
  (0, 'From what I see, the wait is often even longer: many founders contact us about a year after they first needed help.', 'Same as Olivia.'),
  (1, 'It can take a few months to see the full value. That is why every DonnaPro client starts with a 60-day trial; by the end of it, 91% choose to stay.', 'The ten-day holiday story stays on the Q4 guide only.'),
 ],
 'ea-vs-va-vs-chief-of-staff': [
  (0, 'Many founders on my sales calls open by asking whether they should use AI instead of an assistant. Almost all of them already use AI; what they lack is someone to run it.',
   'The Swiss AI calendar story stays on the inbox guide. This is the general pattern from Filip\'s calls, without a count.'),
 ],
 'best-ea-recruitment-agencies-uk': [
  (0, 'Ask every agency on this list how long their placements stay. Many founders I speak to have already hired an assistant who did not work out, and none of them said the fee was the problem.', 'Removes the count of seven (13-call sample).'),
 ],
 'best-virtual-assistant-companies-startup-founders': [
  (0, 'A UK agency founder told me his old VAs became one more job on his list: every task came back with so many questions that he did it himself. Our [agency vs freelance breakdown](https://donnapro.com/comparison/executive-assistant-agency-vs-freelance/) shows that managing an assistant like this takes 3.5 hours of a CEO\'s week.', 'Same as Olivia.'),
  (1, 'You can see this in how many clients stay: 91% of DonnaPro clients continue after the 60-day trial.', 'Drops the unsourced 60 to 70% industry average.'),
 ],
 'best-virtual-assistant-companies-uk': [
  (0, 'New DonnaPro assistants spend their first two weeks in training before they meet any client, working from our library of more than 2,500 pages of SOPs.',
   'Same facts. This page also needs the DonnaPro row\'s "60 hrs (dedicated)" removed and the £8,280 / £8,449 figures fixed (2027 doc).'),
 ],
 'executive-assistant-agency-vs-freelance': [
  (0, 'Many founders tell me the same story: their freelance assistant left after four to six months, and training the next one took two or three more. After a few rounds, they decide assistants do not work for them.', 'Same as Olivia.'),
  (1, 'When a DonnaPro assistant changes, the new assistant works next to the old one first, using the meeting recordings, SOPs and notes on the client\'s preferences, so the founder does not have to explain everything again.', 'Same as Olivia, DonnaPro named. Also change "less than 3% of applicants" to "top 1%".'),
 ],
 'executive-assistant-agency-vs-offshore-virtual-assistant': [
  (0, 'A real estate co-founder working in the UK and Ireland had already tried an offshore firm when we spoke in 2026. His problem was speed: he moves fast, and the assistants could not keep up.', 'Same as Olivia: this story lives here only.'),
 ],
 'managed-ea-agency-vs-ea-recruitment-agency': [
  (0, '"I do not want one more person to manage." I hear this on my sales calls far more often than any question about price. With a managed agency, someone else does the managing, so you only give direction.', 'Same as Olivia.'),
  (1, 'With DonnaPro, your assistant starts within 9 days. Our [outsourced versus in-house comparison](https://donnapro.com/comparison/outsourced-executive-assistant/) shows that hiring an assistant yourself takes six to twelve weeks, and another four to eight weeks before they can do the full job.', 'Same as Olivia.'),
 ],
 'most-reliable-virtual-executive-assistant-agencies': [
  (0, 'This is one of the most common questions on my sales calls. One founder told me continuity was "one of the main benefits of getting an in-house person". He changed his mind when we showed him what happens at DonnaPro when an assistant is sick, on holiday or leaves.',
   'Removes the count of six (13-call sample) and names DonnaPro.'),
 ],
 'outsourced-executive-assistant': [
  (0, 'An Irish NGO founder told me on a sales call that she once had to let an EA go after a long process, and that she would rather book her own travel at 11pm than go through it again. The cost is hard to measure, but founders who have lived through it do not forget it.', 'Same as Olivia.'),
 ],
 'top-5-virtual-assistant-services-europe': [
  (0, 'Ask any agency how they test judgement. At DonnaPro, every candidate solves a short puzzle live, in three minutes, with no laptop, calculator or AI. Real requests from founders rarely come with a clear answer, so we want to see how a person thinks on the spot.',
   'Same as Olivia. Also remove "EA supports 2-3 executives" from this page.'),
 ],
 'virtual-assistant-vs-executive-assistant': [
  (0, 'Part-time or full-time is one of the first questions on almost every sales call I take. I almost always say part-time: delegating is a habit, and it is easier to learn with a part-time assistant than a full-time one.', 'Removes "every founder" (13-call sample).'),
 ],
 'buy-back-your-time': [
  (0, 'If handing over feels hard, you are not alone: about 40% of DonnaPro clients have never worked with an executive assistant before. The more you hand over, the more your assistant can act like a second you.',
   'The consultancy-founder story stays on "What you can\'t delegate", where it fits best.'),
 ],
 'ceo-buyback-audit': [
  (0, 'Expect a bigger total than you think. Founders I talk to usually find 10 to 15 hours of work a week that someone else could do, and some find as many as 25.', 'Same as Olivia.'),
 ],
 'ceo-time-management-strategy': [
  (0, 'One founder on my sales calls gave me the best way to measure this. It is not the hours you save; it is "how much of a relief do you feel".', 'Same as Olivia.'),
 ],
 'ceo-transfer-playbook': [
  (0, 'This happens in real life. One founder I spoke with was about to take six months of maternity leave; her shared assistant kept the work going while her co-founder took over as CEO.', 'Same as Olivia.'),
  (1, 'To give you an idea, DonnaPro\'s own library of SOPs and guides is now more than 2,500 pages long. You do not need that on day one: one good playbook for one repeated task is enough to start.', 'Same as Olivia, DonnaPro named.'),
 ],
 'ceo-virtual-assistant-europe-agile-leadership': [
  (0, 'Not sure what your own hour is worth? Our [summary of Buy Back Your Time](https://donnapro.com/ceo-insights/buy-back-your-time/) shows a simple way to work it out: divide your yearly income by 2,000 hours, then divide that by four. The result is the most you should pay someone to take a task off you.',
   'Same as Olivia. The page\'s "€9,500" sum is fixed in the 2027 doc.'),
 ],
 'how-founders-use-an-executive-assistant': [
  (0, 'No claim here.', 'The shared-inbox-idea story stays on the SOP guide. This page is built from ten real client examples; like Part 2, it is stronger without a borrowed story.'),
 ],
 'is-a-virtual-executive-assistant-worth-it': [
  (0, 'You also do not need full-time help to start. On my sales calls I advise most founders to begin part-time; at DonnaPro that starts from £2,350 a month.',
   'The "40 hours a week" quote is already live on the cost guide. This version gives UK readers the real price, which is what this page\'s readers came for. Also fix "around £2,500 a month" on the same page.'),
 ],
 'is-your-assistant-a-strategic-partner': [
  (0, 'Try a harder test. Picture three months away from work with no phone and no laptop. Whatever breaks is the work that still depends on you, not on your assistant.', 'Same as Olivia.'),
 ],
 'outsource-executive-assistant-london': [
  (0, f'Our [UK cost guide]({UKG}) shows the real numbers. A top EA in London earns up to £80,000 a year (Robert Walters, 2027). With employer National Insurance and pension, that is about £92,600 a year, and {UK_Y1} in the first year once you add a recruiter\'s fee and equipment.',
   'Uses the one UK cost basis proposed for every page. Olivia\'s figures (£7,083, £8,280, £99,360) come from the UK cost guide\'s unsourced basis, which changes in the 2027 doc.'),
  (1, 'This is how DonnaPro works: all our assistants are from the EU, and a UK client never deals with employment paperwork, only one monthly invoice.', 'Olivia\'s line, DonnaPro named, and "from the EU" instead of "based in the EU".'),
 ],
 'white-collar-repricing': [
  (0, 'Founders already feel this. Nearly every founder on my sales calls already uses AI, yet many open by asking whether they should use AI instead of an assistant. The better question is how the two work together.', 'Same point, without counts from the 13-call sample.'),
 ],
 'first-time-executive-assistant-user': [
  (0, 'Many founders have these doubts, even if they do not say so. On a sales call, one founder told me that needing an assistant made him feel he was not good enough. Many feel the same; almost none say it.', 'Same as Olivia.'),
  (1, 'You are not alone: about 40% of DonnaPro clients have never worked with an EA before.', 'Same as Olivia. The page is noindex today; index it (it is written for buyers), otherwise the claims reach nobody.'),
 ],
 'deep-work-remote-company': [
  (0, 'Instead, clients get fixed hours: DonnaPro assistants are available from 08:00 to 16:00 CET.', 'Same as Olivia. Noindex recruitment page: fine to add, but it will not reach buyers. Remove "multiple clients at once" on this page.'),
 ],
 'master-the-art-of-working-with-an-assistant': [
  (0, 'At DonnaPro, we made this a rule for every client: if your assistant changes, the new person works alongside the old one before taking over. Everything they need is written down or recorded, so nothing depends on one person\'s memory.', 'Same as Olivia. The page stays noindex (Zoran, 9 Dec).'),
 ],
 'how-i-work-with-my-assistant-to-save-60-hours-per-month': [
  (0, 'We go further than most: DonnaPro\'s selection has six stages before any assistant meets a client, and an interview is only one of them.', 'Same as Olivia. Also change "more than seven years" to "since 2016"; index the page.'),
 ],
}

# no-claim / note-only articles in the claims doc: slug -> my note (default "Same as Olivia: no claim.")
CLAIM_NOTES = {
 'questions-before-hiring-an-executive-assistant': 'Same as Olivia: no claim. But remove the clients-per-assistant and assistant-hours lines still live here (B4, B5), and the "30 days" process length.',
 'what-does-an-executive-assistant-do': 'Same as Olivia: no claim. The 40% figure is now confirmed, so it can stay.',
 'executive-assistant-career-growth': 'Same as Olivia: no claim. Fix the leftover AI caption today ("Of course. ..."); 20 days of training becomes two weeks.',
 'why-freelance-assistants-quit': 'Same as Olivia: no claim. 20 days of training becomes two weeks.',
 'executive-assistant-multiple-ventures': 'Same as Olivia: no claim. Replace "89% as of January 2026" with "91% of clients stay after the 60-day trial" unless Filip has a current figure; remove "about a third of our portfolio" unless the CRM backs it.',
 'layoff-wave-is-here': 'Same as Olivia: no claim. The €125,000 sum is fixed in the 2027 doc.',
 'best-ai-note-takers': 'Same as Olivia: no claim.',
}

# ---------------------------------------------------------------- 2027 refresh doc
PRICE_KEEP = ('Keep the real price as published (€2,700 / £2,350 part-time, €6,500 / £5,660 full-time).',
              'Buyers and AI answers look for a real price; a placeholder removes it. These match /pricing/.')

REFRESH = {
 'executive-assistant-cost-guide': [
  ('Title, meta title and H1', 'Keep "(2027 Guide)". Label the country table "DonnaPro estimates from published salary surveys, December 2026" and source the UK row (below).', 'A labelled estimate is honest and lets the page keep 2027; cost pages are where the year earns the click.'),
  ('image caption', 'Senior EA gross monthly salaries range from €8,400 in Switzerland and €7,833 in Denmark down to €5,542 in Germany and about £4,480 in the UK, before employer contributions.', 'Uses the table\'s own figures. The "11-45%" range is dropped (no source).'),
  ('intro paragraph', 'Add employer contributions and overhead and the fully loaded monthly cost reaches €8,460 in Germany, €7,273 in France, about £7,700 in the UK and about €12,400 (CHF 11,389) in Switzerland.', 'France and the UK now match the table and the one UK basis used on every page.'),
  ('UK row', 'UK / £4,479 (€5,370) / £6,667 (€7,990) / £7,714 (€9,250)', 'Senior: Robert Half 2027, 75th percentile (£53,750 a year). Top tier: Robert Walters 2027 top (£80,000). Fully loaded: plus NI 15% above £5,000 and 3% pension. Euros at £1 = €1.20 (ECB, 3 Dec 2026).'),
  ('other rows', 'Numbers unchanged. Caption: "DonnaPro estimates from published salary surveys, December 2026", here and on the C-level and Europe hire guides.', 'Same table on three pages: one label, one date.'),
  ('9-11 days', 'Agencies like DonnaPro match you with a vetted EA who starts within 9 days of signing up.', '9 days is the cleared figure and the wording every page uses.'),
 ],
 'virtual-executive-assistant-cost-uk': [
  ('Meta title', 'Virtual Executive Assistant Cost UK: 2027 Price Guide', 'With the sourced UK basis below, the page can move to 2027 now.'),
  ('Once you add employer', f'Once you add employer National Insurance (15% on pay above £5,000 a year, since April 2025) and the minimum 3% pension, a top-tier EA on £80,000 a year (the top of the Robert Walters 2027 UK range) costs {UK_FULL}. Add a recruiter\'s fee of 15 to 20% and equipment, and the first year comes to {UK_Y1}.',
   'Neither Option A nor B: both rest on £84,996, above every published 2027 survey. The Robert Walters top is sourced and the sum is shown: £80,000 + £11,250 + £1,321 = £92,571.'),
  ('table caption', 'Figures based on the Robert Walters UK salary survey 2027 and the GOV.UK employer NI rate (15% above £5,000 a year, since April 2025).', 'Names a dated source instead of "DonnaPro salary research".'),
  ('Agency Model table', f'"Monthly cost / about £7,700" and "Year-one total / {UK_Y1}"', 'One salary basis for the whole page and the whole site.'),
  ('salary rows', '"Senior EA gross salary / £4,479 / £53,750" and "Top-tier EA gross salary / £6,667 / £80,000", sources under the table (Robert Half 2027, Robert Walters 2027).', 'Both figures now come from 2027 surveys.'),
  ('operational', 'Your DonnaPro assistant starts within 9 days of signing up.', 'Matches the 9 days in this page\'s intro and every other page.'),
 ],
 'virtual-executive-assistant-cost-germany': [
  ('What Does a Senior EA Earn', 'According to DonnaPro estimates (December 2026), a senior EA in Germany earns about €5,500 a month gross, and a top-tier EA with C-suite experience about €7,050 (€84,600 a year).', 'Matches the cost guide table (€5,542) and labels the figure honestly.'),
  ('Germany vs Other', 'Use the cost guide\'s France figure, €7,273 a month fully loaded, instead of €9,062.', 'One France figure site-wide.'),
  ('How DonnaPro Compares', 'Same text, with "conservative estimates" linked to our agency vs freelance comparison.', 'Agree with Olivia: the figures come from that page.'),
 ],
 'virtual-executive-assistant-cost-switzerland': [
  ('euro conversions', 'Convert at the ECB rate of 3 Dec 2026 (the same day as every other conversion) and name the rate and date in the table caption.', 'One rate and date for every currency on the site.'),
  ('What Does a Senior EA Earn', 'Same figures, labelled "DonnaPro estimates (December 2026)".', 'Honest label until a dated source is added.'),
 ],
 'how-to-hire-virtual-assistant-uk': [
  ('Meta title', 'How to Hire a Virtual Assistant in the UK (2027 Guide)', 'Can move now, with the UK basis settled below.'),
  ('third bullet', f'Delete "42 days". Keep £6,125 only if the CIPD source is found; otherwise: "A recruiter charges 15 to 20% of the first year\'s salary" (link to our [UK recruitment agencies comparison]({RECR})).', 'Unsourced figures go; the replacement is a figure we already source.'),
  ('first bullet', 'No change: 58% (Asana, 2023) is the one Asana figure for every page.', 'Already matches the site-wide figure.'),
  ('true cost of an in house', f'A top-tier EA earning £80,000 (the top of the Robert Walters 2027 UK range) costs {UK_FULL} in salary and statutory employer costs alone (employer NI at 15% above £5,000 since April 2025, plus the minimum 3% pension).', 'The one UK basis. £87,180 had no source.'),
  ('Cost comparison table and bottom line', '"In-house EA (full-time, top-tier) / about £92,600 / about £7,700", and: "costs about 27% less than the salary, NI and pension of an in-house employee, and 37 to 40% less in the first year once recruitment and equipment are added".', '£67,920 against £92,571 is 27% less; against £107,571 to £113,571 it is 37 to 40% less. Still a strong case, and now true.'),
  ('FAQ: How much does a virtual assistant cost', f'A full-time in-house EA costs {UK_FULL} in salary, employer NI and pension alone, and {UK_Y1} in the first year once recruitment and equipment are added.', 'Body and FAQ now say the same thing.'),
  ('IR35', 'Hold this sentence until it is checked. If unsure, cut the dates and link to GOV.UK\'s off-payroll guidance.', 'A wrong legal date is worse than no date.'),
 ],
 'how-to-hire-virtual-assistant-europe': [
  ('Cost Comparison by Country, UK row', 'United Kingdom / £6,667 (€7,990) / £7,714 (€9,250) / £92,571 (€111,000)', 'The one UK basis, converted at the one rate.'),
  ('other rows', 'Numbers unchanged; caption "DonnaPro estimates from published salary surveys, December 2026".', 'Same label as the cost guide.'),
  ('11.7% in 2019', 'Replace the secondary links with the original ECB Economic Bulletin article and the Deel report.', 'Olivia\'s suggested link goes to the ECB exchange-rate page, which is not the source of this figure.'),
 ],
 'how-to-find-ideal-executive-assistant': [
  ('Introduction', 'Asana\'s Anatomy of Work Index found that knowledge workers lose 58% of the working day to work about work (Asana, 2023).', 'The one Asana figure for every page.'),
 ],
 'questions-before-hiring-an-executive-assistant': [
  ('8. Where are they based', 'Say "DonnaPro assistants are from the EU". Never "based in the EU", never a headcount.', 'Not all our assistants live in the EU (Zoran, 9 Dec).'),
 ],
 'when-to-hire-executive-assistant': [
  ('can’t justify spending £70k on an EA', f'A top-tier EA on £80,000 (the top of the Robert Walters 2027 UK range) costs {UK_FULL} once employer NI and pension are added.', 'The one UK basis. £87,180 had no source.'),
 ],
 'how-to-outsource-admin': [
  ('FAQ: How much does it cost', 'An in-house executive assistant costs £30,000 to £80,000 a year in salary alone (Robert Walters, 2027). The first-year cost reaches about £42,000 to £114,000 once employer NI, pension, a recruiter\'s fee and equipment are added.', 'Same rebuild as Olivia, with the recruiter fee at 15 to 20% (the range used on every page) instead of 15 to 25%: high end £80,000 + £11,250 + £1,321 + £16,000 + £5,000 = £113,571.'),
  ('The Asana Anatomy', 'Change 60% to 58% and keep "(Asana, 2023)".', 'The page already cites 2023; 58% is that report\'s figure.'),
 ],
 'q4-executive-assistant-survival-plan': [
  ('FAQ: How much does an EA cost for Q4', 'This compares to about £42,000 to £114,000 in the first year for a full-time in-house hire (salary £30,000 to £80,000, Robert Walters 2027, plus employer NI, pension, a recruiter\'s fee and equipment).', 'Same range as every other page.'),
 ],
 'how-to-build-sops-to-delegate': [
  ('Asana', 'Business leaders and their teams spend 58% of the working day on work about work (Asana, Anatomy of Work Index, 2023).', 'The one Asana figure.'),
 ],
 'ai-for-founders': [
  ('Why founders need help: Asana', 'Business leaders and their teams spend 58% of their working day on work about work (Asana, Anatomy of Work Index, 2023).', 'The one Asana figure.'),
 ],
 'ai-trained-executive-assistant': [
  ('Microsoft', '75% of knowledge workers use AI at work, a figure that nearly doubled in six months (Microsoft and LinkedIn Work Trend Index, 2024). Same check for the "69% of leaders" line.', 'The figure is from the 2024 report and is about knowledge workers, not leaders. Or replace it with a 2026 figure.'),
 ],
 'c-level-executive-assistant': [
  ('H1, meta title', 'C-Level Executive Assistant: What CEOs Need to Know (2027), with the table labelled and the UK row sourced.', 'Same approach as the cost guide.'),
  ('Salary table', 'UK row as on the cost guide (£4,479 / £6,667 / £7,714); other rows labelled "DonnaPro estimates, December 2026".', 'One table, one set of figures.'),
  ('FAQ and answer box', 'A C-level executive assistant costs about €3,700 to €8,400 a month gross for a senior hire in Western Europe, and about €5,300 to €12,400 a month fully loaded for a top-tier hire, depending on country (DonnaPro estimates, December 2026).', 'Ranges now come from the page\'s own table (Ireland lowest, Switzerland highest). "€5,417" was the UK figure in pounds.'),
  ('Germany example', 'A €70,000 gross salary in Germany costs an employer about €84,000 a year once contributions (about 20%) are added, before recruitment and equipment.', 'Says what the figure includes.'),
  ('bad hire', 'Cut the "30%" figure, or link a primary source. Suggested: "A bad hire costs far more than the fee: the search, onboarding and lost time all repeat."', 'No unsourced numbers.'),
  ('Part time and alternatives', 'Managed service (DonnaPro) / €2,700/month / Top 1% of applicants, dedicated Quality Manager, starts within 9 days, 91% of clients stay after the 60-day trial, more than 60 hours a month back, 60-day zero-commitment trial', 'Same facts in the site-wide wording; real price kept.'),
 ],
 'executive-assistant-to-ceo': [
  ('H1, meta title', 'Executive Assistant to CEO: The Complete Guide (2027), with the salary rows below sourced.', 'The salary rows can be sourced now.'),
  ('Answer box, cost section and FAQ', 'Senior executive assistants in London earn up to £80,000 a year (Robert Walters, 2027). Drop the US range unless it gets a source.', 'The old £65,000 to £85,000+ sat above every survey.'),
  ('Switzerland', 'Switzerland / CHF 92,616 / CHF 117,828+', 'Same as the cost guide table (CHF 7,718 and CHF 9,819 a month x 12) and the Switzerland guide.'),
  ('Cost section and FAQ', '...the fully loaded monthly cost reaches about £7,700 in the UK. Drop the US $13,875 unless it gets a source.', 'The one UK basis.'),
 ],
 'chief-of-staff-vs-executive-assistant': [
  ('Meta title', 'Chief of Staff vs Executive Assistant: Key Differences & When to Hire (2027)', 'Can move now, with the UK basis settled.'),
  ('the gap', 'That gap, roughly £35,000 to £51,000 a year between the two roles in total employer cost', '£128,000 and £144,000 less the one EA figure of about £92,600.'),
  ('£8,449 per month', 'an in-house top-tier EA costs about £7,700 a month (about £92,600 a year), in both places', 'The one UK basis.'),
  ('What is an EA', 'No change: 58% (2023) is the one Asana figure.', 'Already matches.'),
 ],
 'can-an-executive-assistant-work-remotely': [
  ('true annual cost', 'and the first-year cost is closer to £42,000 to £114,000, before office space and management time.', 'Same range as every page, and it says what is left out.'),
  ('FAQ: Can an EA work remotely', 'covers the same scope as an in-house hire at £42,000 to £114,000 in the first year', 'Same range.'),
 ],
 'what-does-an-executive-assistant-do': [
  ('Cost of an EA and FAQ', 'Low employee engagement cost the global economy about $10 trillion in lost productivity in 2025, about 9% of global GDP (Gallup, State of the Global Workplace 2026).', 'The same newer figure as the startup comparison: one Gallup figure site-wide.'),
  ('Introduction, answer box, FAQ', 'No change: 58% (Asana, 2023) is the one Asana figure.', 'Already matches.'),
 ],
 'ea-vs-va-vs-chief-of-staff': [
  ('Opening statistics', '58% of the average professional\'s day goes on work about work rather than skilled or strategic work (Asana, Anatomy of Work Index, 2023)', 'The one Asana figure; the page already cites the 2023 report.'),
  ('Citations, item 6', 'No change: keep the 2023 citation.', 'Matches the 58% figure.'),
  ('Can I Justify This Yet?" first', 'a full-time in-house EA in the UK costs £30,000 to £80,000 per year, depending on seniority and location (Robert Walters, 2027 UK Salary Survey). Add employer National Insurance, pension, recruitment and equipment, and the first-year cost is closer to £42,000 to £114,000.', 'Same range as every page.'),
  ('Not changed', 'Remove the 55% line unless the figure is found in the HBR article.', 'Unverified figures go.'),
 ],
 'best-ai-note-takers': [
  ('Tool by Tool Breakdown, Granola', 'Same as Olivia, once the team confirms it still rates Granola best for bot-free capture.', 'The claim is "from real use": it needs the team\'s view, not a feature check.'),
 ],
 'best-virtual-assistant-companies-startup-founders': [
  ('Intro answer and FAQ', 'Knowledge workers lose 58% of their day to work about work rather than skilled work (Asana, 2023). Same change in the FAQ and pull quote.', 'The one Asana figure.'),
  ('What Does a Startup Founder', '(Asana, Anatomy of Work Index, 2023), with the figure at 58%', 'The one Asana figure.'),
  ('Premium managed EA', 'Premium managed EA services: about €2,700 to €3,600 a month (DonnaPro to Boldly at 60 hours), in the body and the FAQ.', 'Both ranges now come from the table on the same page.'),
 ],
 'best-virtual-assistant-companies-uk': [
  ('Boldly, profile', 'Delete the 3% claim.', 'Not on Boldly\'s site; we should not publish unsourced claims about competitors.'),
  ('In house cost', 'approximately £7,700 a month including employer NI and pension (about £92,600 a year), in all four places', 'The one UK basis; "£8,449" was a euro figure.'),
  ('DonnaPro figures', 'Keep £2,350, £5,660 and £67,920. "Less than 1% of applicants" becomes "top 1% of applicants".', 'Real prices stay; one selection figure.'),
 ],
 'executive-assistant-agency-vs-freelance': [
  ('Vetting and retention', '"top 1% of applicants" and "91% of clients stay after the 60-day trial"; delete the 60 to 70% industry average.', 'The site-wide wording; the industry average has no source.'),
 ],
 'executive-assistant-agency-vs-offshore-virtual-assistant': [
  ('DonnaPro figures', 'Keep €2,700 and €6,500. "<3% acceptance rate" becomes "top 1% of applicants"; delete the 60 to 70% industry average.', 'The site-wide wording.'),
 ],
 'managed-ea-agency-vs-ea-recruitment-agency': [
  ('Employer National Insurance row', 'On top at 15% above £5,000 (£11,250), plus a 3% pension (£1,321), taking the real cost to about £92,600 a year', 'The one UK basis (£80,000, Robert Walters 2027).'),
  ('What you actually pay row', f'{UK_Y1[0].upper() + UK_Y1[1:]} in year one (salary, NI, pension, a 15 to 20% recruiter fee and equipment)', 'Same year-one figure as every page.'),
  ('The recruitment route', 'once employer National Insurance (15% above £5,000, since April 2025) and pension are added, the real cost to the employer is about £92,600 a year', 'The one UK basis.'),
  ('The managed route', f'against roughly £108,000 to £114,000 in year one for a permanent hire', 'Same year-one figure.'),
  ('more expensive?', f'costs an employer about £92,600 a year once employer NI and pension are added, so roughly £108,000 to £114,000 in year one', 'The one UK basis.'),
  ('permanent EA in the UK', 'which rises to about £92,600 once employer NI (15% above £5,000) and pension are added', 'The one UK basis.'),
  ('Salary basis', 'Around £80,000 a year (£6,667 a month), the top of the Robert Walters 2027 UK range', 'Sourced; £84,996 sat above the survey.'),
 ],
 'most-reliable-virtual-executive-assistant-agencies': [
  ('10-15 years average EA experience', 'Same as Olivia, but delete the 3% acceptance rate.', 'Not on Boldly\'s site; no unsourced claims about competitors.'),
  ('DonnaPro section', 'Keep €2,700. "less than 1%" becomes "top 1% of applicants".', 'One selection figure.'),
 ],
 'outsourced-executive-assistant': [
  ('Title, meta title, H1', 'Keep the URL and title: the page ranks and is linked. Use "managed" instead of "outsourced" only in body copy that describes DonnaPro.', 'Changing a ranking URL costs more than the word.'),
  ('Salary table (UK) and FAQ', '"£4,479 (€5,370) / £6,667 (€7,990) / £7,714 (€9,250)" and "£6,667 (£80,000 a year) becomes about £7,700". Use €7,050 for Germany in both table and text.', 'The one UK basis; one Germany figure.'),
  ('Is a Virtual Executive Assistant Worth It', 'Olivia\'s 48-week sum. Keep the retainer, worded as a market figure: "a typical managed EA retainer of €3,000 to €4,000 a month".', 'The retainer is a market statement, not DonnaPro\'s price (Zoran, 9 Dec); the wording stops it reading as our price next to €2,700.'),
  ('Layer 3', 'recruitment fees typically run 15 to 20% of first-year salary; delete the 60 to 70% industry average.', 'One fee range; no unsourced average.'),
  ('DonnaPro figures', 'Keep the prices. Delete "2-3 executives" and "2-4 executives", and change "91% annual retention" to "91% of clients stay after the 60-day trial".', 'We never state clients per assistant (a full-time assistant has no other client).'),
 ],
 'top-5-virtual-assistant-services-europe': [
  ('DonnaPro section', 'Keep €2,700 and €6,500. "fewer than 1%" becomes "top 1% of applicants"; "91% client retention rate (compared to a 60-70% industry average)" becomes "91% of clients stay after the 60-day trial".', 'The site-wide wording; no unsourced average.'),
 ],
 'virtual-assistant-vs-executive-assistant': [
  ('In house cost claims', 'The fully loaded cost is about 11 to 20% above the salary in the UK, Germany and Ireland, and more in France. FAQ: "€8,460 (Germany) to €12,400 (Switzerland) a month fully loaded".', 'Uses the page\'s own table and the site-wide country figures.'),
  ('DonnaPro figures', 'Keep €2,700 and "60+ hours monthly" (time clients get back is fine to state; assistant hours are not).', 'Real price; allowed time-back figure.'),
 ],
 'outsource-executive-assistant-london': [
  ('Title, meta title, H1', 'Keep the URL and title (indexed and linked); avoid "outsource" only in new body copy about DonnaPro.', 'Changing a ranking URL costs more than the word.'),
  ('FAQ: Is outsourcing', 'A full-time in-house EA in London costs £40,000 to £80,000 a year in salary alone (Robert Walters, 2027), while DonnaPro\'s part-time service is £28,200 a year (£2,350 a month).', '£25,200 matched no DonnaPro price; the salary range is now sourced.'),
 ],
 'white-collar-repricing': [
  ('aggregate figure', 'Check against the May 2025 BLS release before publishing, or cut the sentence.', 'Agree with Olivia\'s flag.'),
 ],
 'layoff-wave-is-here': [
  ('UK unemployment', 'Delete the UK sentence.', 'At 4.6% it no longer supports a "layoff wave" point; a weak stat is worse than none.'),
  ('every second German', 'Delete unless a dated source is found.', 'No unsourced numbers.'),
  ('The Work Doesn', 'A founder doing 5 hours of admin a week, at €200 an hour, is giving up more than €50,000 a year.', 'Same €200-an-hour example as the cost guides: 5 x 52 x €200 = €52,000. The page also needs indexing (see notes).'),
 ],
}

# extra rows Olivia did not have: slug -> list of (section, current, suggested, why)
EXTRA = {
 'best-virtual-assistant-companies-uk': [
  ('Quick Comparison table, DonnaPro row', '"60 hrs (dedicated)"', '"Dedicated EA" (the next column already says "EU business hours")', 'No hours on DonnaPro anywhere: per-tier hours are not true and 60 is the ad hook, not a package.'),
 ],
 'best-virtual-assistant-companies-startup-founders': [
  ('Comparison table, DonnaPro row, and takeaway', '"60 hrs" and "At 60 hours a month, DonnaPro is the only fully managed executive assistant in this comparison priced below the other EA providers"',
   'Hours cell: "Dedicated EA, business hours". Takeaway: "DonnaPro is the only fully managed executive assistant in this comparison priced below the other EA providers: €2,700 a month versus about €3,600 for Boldly and Worxbee at 60 hours."', 'Competitors are compared at their 60-hour plans; DonnaPro is not an hour package.'),
 ],
 'top-5-virtual-assistant-services-europe': [
  ('DonnaPro pricing and DonnaPro experience', '"EA supports 2-3 executives" and "placing executive assistants across 110+ industries"', 'Delete "EA supports 2-3 executives". Keep "110+ industries".', 'Clients per assistant are never stated. 110+ industries stays (Zoran, 9 Dec).'),
 ],
 'executive-assistant-agency-vs-offshore-virtual-assistant': [
  ('DonnaPro section', 'Clients-per-assistant wording ("2-3 executives" or "multiple clients")', 'Delete.', 'Never stated site-wide.'),
 ],
 'questions-before-hiring-an-executive-assistant': [
  ('Clients per assistant and hours', 'Lines with clients per assistant and assistant hours (flagged B4, B5 in the claims doc)', 'Delete both.', 'Removed as company facts on 3 Dec; they are still live here.'),
 ],
 'virtual-executive-assistant-cost-uk': [
  ('DonnaPro section', '"knowledge base built across 110+ industries"', 'No change: keep it.', 'The figure stays (Zoran, 9 Dec).'),
 ],
}

# note-only articles in the refresh doc: slug -> my note
REFRESH_NOTES = {
 'how-to-choose-executive-assistant-agency': 'Change "less-than-1% assistant acceptance rate" to "top 1% of applicants". No 2027 change otherwise.',
 'ceo-delegation-playbook': 'No 2027 change.',
 'ceo-virtual-assistant-europe-agile-leadership': '"€9,500" becomes: "By delegating 60 hours of work, an executive whose time is worth €200 an hour frees up €12,000 of time every month, against a €2,700 monthly cost." Remove the "Harvard Business Review" attribution unless it links to HBR. "an European" becomes "a European"; delete the empty FAQ heading and the second author bio.',
 'is-a-virtual-executive-assistant-worth-it': '"around £2,500 a month" becomes "from £2,350 a month". "more than £200K+" becomes "more than £200,000". Replace "200 to 400 percent" with the sum: 60 hours at £200 is £12,000 a month against £2,350 (as on the UK cost guide). "£75,000+" becomes "about £70,000 with NI and pension, and closer to £75,000 with equipment". Delete the "30% of first-year salary" bad-hire figure.',
 'is-your-assistant-a-strategic-partner': 'Add 2013 to the McKinsey survey. Delete or source "€40,000 to €75,000". Keep €2,700.',
 'virtual-assistant-in-nordics-guide': 'Delete the "30% of first-year salary" claim. Fix the empty FAQ heading and the double author bio.',
 'executive-assistant-multiple-ventures': 'Replace "89% as of January 2026" with "91% of clients stay after the 60-day trial" unless Filip has a current figure for this measure. Remove "about a third of our portfolio" unless the CRM backs it. Then index the page: it is written for buyers.',
 'first-time-executive-assistant-user': 'Index the page: it is written for first-time EA buyers, about 40% of our clients.',
 'deep-work-remote-company': 'Check "Rated 4.8 out of 5 on Google" against the live profile. Remove "multiple clients at once". Keep noindex: it is a recruitment and culture page.',
 'executive-assistant-career-growth': 'Fix the leftover AI alt text today. 20 days of training becomes two weeks. Keep noindex (recruitment page).',
 'master-the-art-of-working-with-an-assistant': 'Remove both "world\'s first" claims unless sourced. Delete the empty FAQ heading. Index the page (buyer-facing).',
 'why-freelance-assistants-quit': '20 days of training becomes two weeks. Use current role titles (Account Manager, Quality Manager). Keep noindex (recruitment page).',
 'how-i-work-with-my-assistant-to-save-60-hours-per-month': '"more than seven years" becomes "since 2016", so it never goes out of date. Fix the H1 comma. Index the page.',
 'ceo-time-management-strategy': 'Same as Olivia: fix the Deep Work link.',
}


# ---- decisions on the rows Olivia left flagged as "No change" (added after the first build run)
_MORE = {
 'executive-assistant-for-private-equity': [
  ('The PE Time Problem', 'Same as Olivia: keep the 2023 figure, with "2023" in the sentence. Swap only if a later EY edition reports the same measure.', 'A dated figure stays true; mixing editions does not.'),
 ],
 'virtual-assistant-data-security-gdpr': [
  ('H1, meta title', 'Same as Olivia. Add a recheck of the Article 28 sections to the 2027 calendar in case the Digital Omnibus is adopted.', 'Agree; the risk is a future law change, not today\'s text.'),
 ],
 'executive-assistant-agency-vs-offshore-virtual-assistant': [
  ('Tier 1 prices', 'Fix the typo to "$300 to $800 a month", after checking Wishup\'s entry price on its own pricing page.', 'Visible typo; competitor prices must be current when we publish.'),
 ],
 'managed-ea-agency-vs-ea-recruitment-agency': [
  ('DonnaPro figures', 'Keep £2,350, £5,660 and £67,920. "Top one percent" becomes "top 1% of applicants"; "fourteen days of structured training" becomes "two weeks of structured training".', 'Real prices stay; same fact, same words on every page.'),
 ],
 'most-reliable-virtual-executive-assistant-agencies': [
  ('Prialto row', 'Same as Olivia, and recheck "Philippines, Kenya, Guatemala" on Prialto\'s site before publishing.', 'Facts about competitors must be current.'),
 ],
 'virtual-assistant-vs-executive-assistant': [
  ('Salary table', 'UK row as on the cost guide: £4,479 / £6,667 / £7,714. Switzerland: CHF 11,389 (€12,400), as on every page. Caption "DonnaPro estimates from published salary surveys, December 2026".', 'One UK basis and one exchange rate across the site.'),
 ],
 'outsource-executive-assistant-london': [
  ('costing your business closer', 'your £60,000 assistant costs your business about £70,000 a year before any health benefits (15% employer NI above £5,000 and a 3% pension).', 'Shows the sum on the same basis as every other UK page.'),
  ('Problem, salary', 'a competitive base salary in London runs from £40,000 to £80,000 a year (Robert Walters, 2027), linking the 2027 guide instead of the undated Hays page.', 'Dated source; the same range the London FAQ uses.'),
 ],
 'white-collar-repricing': [
  ('stable function', 'That is a shrinking but still large function, not a disappearing one.', 'With BLS now projecting a 2% fall, "stable" contradicts the sentence before it.'),
 ],
 'layoff-wave-is-here': [
  ('Title, meta title', 'Same as Olivia. Remove the noindex once the opening is fixed: this page answers a buyer question.', 'Buyer-facing pages should be indexed (rule 9).'),
  ('Rolls-Royce', 'Past tense, with the year of each announcement taken from the original source: "Bosch announced 13,000 cuts in [year]", "Rolls-Royce announced 2,500 in [year]".', 'Dated facts stay true when an AI answer quotes them out of context.'),
 ],
}
for _s, _rows in _MORE.items():
    REFRESH.setdefault(_s, []).extend(_rows)
