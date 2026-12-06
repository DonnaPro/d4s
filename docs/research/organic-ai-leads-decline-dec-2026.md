---
title: Organic and AI calls vs the SEO/AI spend: what is actually happening
eyebrow: Report
meta: Prepared for Filip · Data to 5 Dec 2026 · Analysis only, no recommendations in this version · Sources: PostHog, Search Console (performance sheet), Bing Webmaster Tools, DataForSEO, Google Trends, Spent tab of the outreach sheet
footer: DonnaPro · Internal
---

## Why this document exists

The performance graph line "Calls made (source SEO, AI or organic)" has gone down since July, the month we moved the AI/SEO budget to roughly €5,000 a month. The "AI Clients" column in the same sheet shows 10 visitors in November. On the face of it: more money, fewer visitors, fewer calls.

This document does three things. First it explains how Google search and ChatGPT search actually deliver a visitor to us today, and what both companies changed in 2025 and 2026, because the numbers cannot be read without that. Then it goes through our own data in detail, including why the "10" is not the real figure and what the real figure is. Then it lists every placement we paid for since July, what each one was, and what happened on the site in the weeks after. There are no recommendations in this version. The point is to agree on what happened first.

> [!IMPORTANT] The short version
> Four separate things happened at the same time, and the graph mixes them together. (1) In October ChatGPT stopped telling websites where a visitor came from, so our "AI Clients" column now sees about one tenth of the real AI traffic: the real November figure is about 86 client-side AI visitors, not 10. (2) Real ChatGPT visits did fall, by about 60% from the September peak, back to spring levels, and the fall is site-wide (careers pages too) and concentrated in the UK, the US and France. (3) Google now answers many searches itself, so a better ranking no longer brings proportionally more clicks: our UK competitors lost 40 to 50% of their Google traffic this year while our rankings went from 31 to 91 UK keywords. (4) Demand in our niche is seasonally a third lower in autumn than in spring, and the calls series is 1 to 8 a month, which is too small to show a trend month by month. The spend has visibly bought rankings, Bing impressions and ChatGPT recommendations. Whether it has bought calls cannot be read from the current graph, for the reasons above.

## Part 1. How Google search works today, and what Google changed

### The classic model, which the graph assumes

Google crawls pages, indexes them, and for each search shows a ranked list of links. If we rank higher, more people click, more people visit, some of them book a call. Rank, clicks and calls move together. Every SEO metric we track (position, Domain Authority, impressions, clicks) comes from this model. Until 2024 it was broadly true.

### AI Overviews: Google writes the answer above the links

Since 2024 in the US and since summer 2024 in the UK, Google shows an "AI Overview" at the top of many results: a paragraph it wrote itself, with a few source links folded into it. The ten blue links are still there, but underneath. The searcher gets the answer without clicking.

Independent measurements in 2025 all point the same way. Pew Research found that when an AI summary was shown, people clicked a normal result in 8% of visits, against 15% when there was no summary, and clicked a link inside the summary itself only 1% of the time. Ahrefs measured a 34.5% drop in click-through for the page ranking first when an AI Overview appeared above it. The exact percentages vary by study, but every one of them found fewer clicks for the same ranking.

For our market this is not theoretical. When we search "virtual assistant agency uk" today, Google's AI Overview recommends Time Etc, Virtalent, Pink Spaghetti, The Online PA, Ideal PA and Ashwood VA by name, and cites cost pages from Prabisha, VA Central and Teambuild Consultancy. We are the seventh organic result underneath it, with our UK comparison listicle. A year ago that seventh position would have had a predictable click share. Today most of the people who typed that search already have six agency names before they reach us.

### AI Mode: a chat instead of a results page

AI Mode is a separate tab in Google Search where the whole result is a conversation. Google launched it in the US in spring 2025, in the UK on 28 July 2025, and in more than 180 countries in English in August 2025. Other European languages followed in October 2025. AI Mode sends very few clicks anywhere, because the answer is the product. It also runs several searches in the background for every question ("query fan-out"), so the sources it reads are often not the pages that rank for the words the user typed.

Sources: [Google's UK AI Mode announcement](https://blog.google/around-the-globe/google-europe/united-kingdom/ai-mode-search-uk/), [TechCrunch on the global expansion](https://techcrunch.com/2025/08/21/googles-ai-mode-expands-globally-adds-new-agentic-features/).

### Core updates: Google re-ranks everything a few times a year

A core update is a broad change to how Google ranks, rolled out over about two weeks, with no named target. Sites move up or down across the board. The November 2026 core update started on 10 November 2026 and ran for about two weeks ([Search Engine Roundtable](https://www.seroundtable.com/google-november-2026-core-update-42504.html)). On our side, from about 19 November our UK money keywords moved from page one to page two or three: "virtual assistant uk" went from position 9 to 24, "virtual assistant agency uk" from 9 to 26. The pages that moved are our own "best agencies" comparison listicles. Several SEO analysts found the same pattern across sites: comparison lists written by one of the companies on the list lost ground in this update.

This matters for December onwards. It does not explain July to October, because it happened in the second half of November.

### What this means for how we read our numbers

Three consequences follow, and all three show up in our data later in this document.

- Better rankings bring fewer extra clicks than they used to, because the click is taken by the AI answer. Our rankings have never been better and our Google clicks on client pages are flat. Both are true at the same time.
- Our competitors are in the same pool. If the whole pool shrinks, a site that grows its share can still show flat traffic. That is us: our estimated UK organic traffic went from 18 to 92 on DataForSEO's scale while Virtalent went from 4,790 to 2,528 and Time Etc from 746 to 444.
- Domain Authority is a Moz estimate of how many sites link to us. It is an input to ranking, not an output. DA going from 9 to 20 says the link building worked as link building. It says nothing about clicks, and after this year's changes it says less about clicks than it did.

## Part 2. How ChatGPT search works, and what changed in October 2026

### Where ChatGPT gets its answers

ChatGPT answers from two places. Most of the time it answers from the model's own training, with no web access and no link at all. When the question needs current information, or the user turns search on, it runs several web searches in the background, reads the top results and writes an answer with citations. The search index behind that has been a mix of Bing's index and OpenAI's own crawler (OAI-SearchBot), with OpenAI's own index growing over 2025 and 2026 ([Yoast's explainer](https://yoast.com/chatgpt-search/), [Search Engine Land on the retrieval stack](https://searchengineland.com/chatgpt-retrieval-stack-index-cache-pages-485036)).

Two things follow. Bing impressions are a useful proxy for "how often is our site in the pool ChatGPT can pick from", which is why this document tracks them. And being cited is not the same as being clicked. ChatGPT shows a small source chip; most users read the answer and never open it.

### How a ChatGPT visitor shows up in our analytics

When a user does click a link in ChatGPT, two labels can arrive with them. The first is the "referrer": the browser tells our site which page the visitor came from, and for ChatGPT that read "chatgpt.com". The second is a tag that ChatGPT itself adds to the end of the link: `utm_source=chatgpt.com`. The ChatGPT app on phones and desktops never sent a referrer (apps generally do not), but it added the tag. The ChatGPT website sent both.

Google Analytics and the "AI Clients" column in the performance sheet count on the referrer. PostHog, which we use for the site, records both labels, so it can count a visitor who arrives with only the tag.

### What changed between 8 and 14 October 2026

During the GPT-6 rollout, ChatGPT started opening links in a way that sends no referrer at all, and for about a week it also dropped the tag. Industry trackers saw tagged ChatGPT sessions fall about 46% in those days while total site traffic barely moved. Adobe's analytics team called the missing tag a bug on 15 October; the tag came back, the referrer mostly did not ([Search Engine Roundtable, 14 Oct 2026](https://www.seroundtable.com/utm-parameters-missing-chatgpt-42299.html)).

On donnapro.com this is exactly visible, week by week:

| Week starting | Visitors with referrer "chatgpt.com" | Visitors with the ChatGPT tag (any page) |
|---|---|---|
| Aug (4 weeks) | 73 to 109 per week | 210 to 268 per week |
| 7 Sep | 112 | 224 |
| 14 Sep | 122 | 281 |
| 21 Sep | 73 | 210 |
| 28 Sep | 30 | 194 |
| 5 Oct | 19 | 157 |
| 12 Oct | 6 | 105 |
| 19 Oct onwards | 0 to 2 | 145 to 213 |

The referrer column goes to zero in the second week of October and stays there. The tag column dips in the same week and then recovers to roughly 150 to 210 a week, against 210 to 280 in August and September. So two different things are in this table: a label that disappeared (the referrer, which is what the sheet counts), and a real decline of about a third in tagged ChatGPT visits across the whole site.

Gemini, Perplexity and Claude still send a referrer. That is why the sheet still sees them and only them.

## Part 3. What each of our measuring tools can and cannot see

| Tool | What it counts | Blind spots that matter here |
|---|---|---|
| Performance sheet, "AI Clients" column | Visitors whose referrer is an AI domain, client pages only | Since mid October it cannot see ChatGPT at all. November's 10 is Gemini 7, Perplexity 2 and Claude 2, with one overlap. |
| Performance sheet, "Chat Traffic" column | Referrer-based AI visitors, whole site | Same blind spot; the 700 in November is mostly careers visitors from Gemini and tagged leftovers. |
| Search Console (SEO clicks, impressions, TAM regex) | Google web search only | Does not see AI Overview or AI Mode usage, ChatGPT, Bing or Direct. Careers and client pages are split by Filip's regex. |
| PostHog | Every pageview with both labels, bots removed | Since 29 October our tag manager loads after a 6-second delay to protect page speed. A visitor who leaves within 6 seconds without scrolling is not recorded. October and November counts are therefore a floor, not an exact number. ChatGPT app clicks that arrive with no tag land in "Direct". |
| Bing Webmaster Tools | How often our pages appear and are clicked in Bing | Only a proxy for the ChatGPT pool; Bing itself sends us almost no visitors. |
| Calls sheet (Filip, Sanda) | Source as told on the call or inferred from the booking | A person who read about us in ChatGPT and then typed donnapro.com will usually say "Google" or "I searched". This is the number the graph plots. |

Everything below uses PostHog for visitors, the performance sheet for Google clicks, calls and sales, Bing Webmaster for Bing, and DataForSEO for rankings and competitors.

## Part 4. Our numbers in detail

### 4.1 The "10 AI client visitors" taken apart

The sheet's AI column and the real count, client pages only (careers, bravo and empleo pages excluded), any visit in the month where the visitor arrived with an AI label:

| Month | Sheet "AI Clients" | ChatGPT (PostHog) | Gemini | Perplexity | Claude | Real total |
|---|---|---|---|---|---|---|
| Jan | 42 | 48 | 6 | 11 | 0 | 67 |
| Feb | 42 | 88 | 11 | 6 | 0 | 106 |
| Mar | 31 | 76 | 9 | 10 | 0 | 96 |
| Apr | 71 | 49 | 5 | 9 | 3 | 69 |
| May | 37 | 96 | 5 | 3 | 1 | 106 |
| Jun | 72 | 145 | 5 | 5 | 4 | 160 |
| Jul | 125 | 110 | 11 | 3 | 3 | 128 |
| Aug | 71 | 127 | 8 | 2 | 5 | 142 |
| Sep | 100 | 192 | 7 | 1 | 1 | 201 |
| Oct | 88 | 70 | 7 | 4 | 2 | 83 |
| Nov | 10 | 75 | 7 | 2 | 2 | 86 |

Three readings. The sheet and the real count agree reasonably well until September, which is expected when the referrer was still there. The sheet's October still looks fine (88) only because the first ten days of October were before the change. In November the sheet sees 10 and the real figure is about 86.

The real decline is in the ChatGPT column: 192 in September, 70 and 75 in October and November. That is 60% down from the peak, and roughly the level of February to May (49 to 96). June to September were the four best months the site has had from ChatGPT, and the spend period overlaps them.

### 4.2 The same fall on the careers side

ChatGPT visitors to careers pages (people looking for an EA job, not clients) follow the same shape with bigger numbers: June 1,351, July 1,096, August 989, September 885, October 603, November 676. Careers traffic from ChatGPT peaked in June and slid every month since, before and during the spend. The October step down is there too. So the drop is a ChatGPT-wide change in how much it sends us, not something specific to the client pages or to the placements.

### 4.3 The September bump, week by week

Client-page ChatGPT visitors per week were about 30 a week in August, then 58 in the week of 7 September and 69 in the week of 14 September, then back to 30, 28, and 20 to 25 through October. The two bump weeks were almost entirely the homepage: 26 and 37 homepage arrivals, against 3 to 5 in the surrounding weeks. Get-started had 13 in the second bump week, the virtual-executive-assistant page 8, pricing 6, the UK listicle 4.

A homepage landing from ChatGPT means the user asked about DonnaPro by name, or asked for a list and ChatGPT linked our homepage as the brand link. That is the pattern of a mention, not of a how-to article being cited. The timing is covered in Part 5.

### 4.4 Which pages lost AI visitors

Client-page AI visitors, August plus September against October plus November:

| Page group | Aug + Sep | Oct + Nov |
|---|---|---|
| Homepage | 111 | 42 |
| Country pages | 78 | 38 |
| Comparison listicles | 45 | 10 |
| Get started | 39 | 30 |
| Pricing | 36 | 24 |
| Guides and blog | 36 | 6 |
| Services | 25 | 19 |
| Other | 50 | 40 |

Every group is down because of the October change. Within that, the "money" pages (get-started, pricing, services) held better than the content pages (comparison, guides), and the homepage lost the most in absolute terms because the September bump sat there.

### 4.5 Which countries lost AI visitors

Same two periods, client pages, all AI assistants:

| Country | Aug + Sep | Oct + Nov |
|---|---|---|
| Spain | 37 | 20 |
| Italy | 28 | 23 |
| Portugal | 22 | 18 |
| France | 21 | 3 |
| United Kingdom | 20 | 8 |
| United States | 17 | 2 |
| Greece | 16 | 20 |
| Germany | 16 | 12 |
| India | 16 | 2 |
| Romania | 15 | 8 |
| Croatia | 10 | 4 |
| Slovenia | 8 | 8 |
| Netherlands | 7 | 3 |
| Poland | 6 | 7 |

Southern Europe held up (Italy, Portugal, Greece, Spain). The UK, the US, France and India lost almost everything. The UK and US are the markets where ChatGPT search is used most and where the GPT-6 rollout landed first, and they are also our highest-value markets. The data does not say why those countries fell more; it only says they did.

### 4.6 Google organic, client side

Client-page visitors whose first visit in the month came from Google (careers visitors excluded):

| Month | 2025 | 2026 |
|---|---|---|
| Jan | – | 707 |
| Feb | – | 531 |
| Mar | – | 601 |
| Apr | – | 500 |
| May | – | 669 |
| Jun | – | 772 |
| Jul | – | 775 |
| Aug | 341 | 834 |
| Sep | 447 | 718 |
| Oct | 480 | 523 |
| Nov | 441 | 547 |

Year on year, October and November are up 9% and 24%. Against the summer they are down about a third. Weekly numbers run 250 to 350 from late July through November with no step change on any single date, including 29 October when the tracking delay went in and 19 November when the rankings moved.

Search Console tells the same story from Google's side. Clicks on client pages: August 768, September 688, October 559, November 693. Clicks on client pages in our target market (Filip's TAM regex): January to April about 10 a month, June 36, July 66, August 106, September 121, October 112, November 115. Impressions: August 93,930, September 115,744, October 99,806, November 101,072. More of our clicks are now from the right countries, and the total is flat.

### 4.7 Bing, which feeds the ChatGPT pool

Bing impressions by month: January 2,546, February 1,753, March 1,172, April 1,173, May 1,681, June 1,770, July 3,602, August 4,999, September 3,835, October 2,645, November 2,617. Clicks: July 116, August 119, September 91, October 74, November 81.

The August peak is not client demand. 839 of those impressions were one careers page (what-is-executive-virtual-assistant) for the query "virtual assistant tasks and responsibilities", which had 575 impressions in August and disappeared in September. Take that out and the underlying series is July 3,600, August 4,160, September 3,800, October 2,650, November 2,620.

The two pages that carry Bing for the client side are both guides: "what does an executive assistant do" (1,002 in July, 1,017 in August, 559 in September, 423 in October, 500 in November) and "executive assistant to CEO" (431, 546, 891, 725, 457). The brand query "donnapro" is steady at 142 to 173 impressions a month. The homepage is steady at 130 to 190. So Bing's own decline from September is the two guides losing impressions, not the brand or the money pages.

### 4.8 Demand: Google Trends, UK

"Virtual assistant services": 17 to 24 in spring 2026, 12 to 14 in autumn, 9 in early December. "Virtual assistant": 70 to 95 from January to May, 47 to 65 in June and July, 81 to 100 in August and September, 64 to 73 in October, 54 to 64 in November, 38 in early December. "Executive assistant" spiked to 99 to 100 in August and September (a news-driven spike, not buyers) and is back at 43 to 50.

Autumn demand for our category is about a third below spring, and December is the yearly low. Q4 is a strong closing quarter for deals already in the pipeline; it is not a strong quarter for new organic searches in this niche.

### 4.9 Competitors and the UK results page

DataForSEO estimated UK organic traffic (its own scale, same method for everyone):

| Site | Nov 2025 | Jun 2026 | Nov 2026 | UK keywords ranked (Nov 25 → Nov 26) |
|---|---|---|---|---|
| virtalent.com | 5,487 | 4,790 | 2,528 | 1,060 → 541 |
| timeetc.com | 1,385 | 746 | 444 | – |
| boldly.com | 146 | 127 | 262 | – |
| donnapro.com | – | 18 (Jul) | 92 | 31 → 91 |

The two UK leaders lost half their estimated Google traffic in twelve months and half their ranked keywords. Nobody new entered the top of the results; the AI Overview and the organic list contain the same names as a year ago. The pool shrank. We went from almost nothing to 92 inside that shrinking pool, with 26 keywords in positions 4 to 10 before the November core update moved the listicles down.

Checked live in ChatGPT on 6 December (with web search on): for "best virtual executive assistant agencies for CEOs in Europe" it names DonnaPro first and cites our Top 5 Europe listicle. For a UK founder prompt it answers from memory without searching and lists Belay, Time Etc, Fancy Hands, VA Staffer, MyTasker, Outsourcery, FreeUp, Prialto, RemoteCo and Magic. We are in the European answer because a page that lists us is in the index; we are not in the UK answer because that one never touched the web.

### 4.10 Calls, sales and leads

From the performance sheet:

| Month | SEO/AI/organic calls | SEO + AI sales | AI/SEO spend |
|---|---|---|---|
| Dec 2025 | 8 | 4 | – |
| Jan | 4 | 0 | €458 |
| Feb | 5 | 0 | €138 |
| Mar | 7 | 4 | €340 |
| Apr | 7 | 1 | €984 |
| May | 4 | 2 | €3,000 |
| Jun | 6 | 1 | €767 |
| Jul | 1 | 0 | €4,250 |
| Aug | 1 | 1 | €3,840 |
| Sep | 6 | 4 | €5,013 |
| Oct | 3 | 0 | €4,831 |
| Nov | 4 | 1 | €5,000 |

Calls averaged 5.5 a month in the first half and 3.0 a month from July, and almost all of that gap is July and August with one call each. September had 6 calls and 4 SEO/AI sales, the best sales month of the year from this source. Sales from SEO/AI: 8 in the first six months, 6 in the five months since July.

Client-side leads by first-touch source in PostHog (form submitted, not just started): August organic 6, direct 3, AI 1; September organic 10, direct 5, AI 1, referral 7, paid 15; October organic 5, direct 4, referral 4, paid 10; November organic 7, direct 2, referral 4, paid 26. Organic form starts: September 54, October 30, November 35, which is 6 to 7.5% of organic visitors every month. People who arrive from Google convert at the same rate as before; there are fewer of them than in summer.

## Part 5. The spend, placement by placement, and what followed

The "PR waves" are the batches in the Spent tab of the outreach sheet. Each row below is a payment and what it bought.

| Date paid | Who | Amount | What it was |
|---|---|---|---|
| 13 Jul | Laurens | €2,000 | Press release syndicated to markets.businessinsider.com; article on Good Men Project; Filip's profile on uk.entrepreneur.com; a contributor post on S3 |
| 21 Jul | Aylish (PR) | €1,750 | PR package, first month |
| 21 Aug | Laurens | €1,925 | Grit Daily, The Next Web, nl.mashable.com |
| 21 Aug | Aylish (PR) | €1,750 | City AM piece; Stuart Miles Substack |
| 7 Sep | Laurens | €1,470 | ibtimes.co.uk, Medium, Psychology Today, Economic Insider |
| 21 Sep | Aylish (PR) | €1,750 | Finance Derivative; Filip's profile on BM Magazine |
| Sep to Oct | Olivia | about €1,100 | AI listicle placements: itsupplychain €170, gitnux €491, virtualassistantassistant €130, theenterpriseworld €125, aikenhouse €95, flyatn €35, businessage €30, ataraxismgmt, vamasters |
| Jul to Nov | Zoran | about €1,380 | SEO/AI articles: abcmoney €175, dev.to €280, zerohedge €165, theedinburghreporter €150, azbigmedia €210, travellingforbusiness €200, valiantceo €100, metapress €100 |
| H1 2026 | various | – | ranktracker, deliberatedirections (2), weetechsolution, insidermonkey €650, ibtimes €650, bmmagazine €216 and others |

Monthly totals: July €4,250, August €3,840, September €5,013, October €4,831, November €5,000; €22.9k since July against €5.7k in the first half.

"The first PR wave" in the earlier version of this document meant the 13 July Laurens batch plus the first Aylish month: the Business Insider press release, the Good Men Project article, the Entrepreneur UK profile and the S3 post, all live in the second half of July. The second wave is the 21 August batch (Grit Daily, The Next Web, Mashable NL, City AM, the Substack). The third is 7 and 21 September (IBTimes UK, Medium, Psychology Today, Economic Insider, Finance Derivative, BM Magazine), which overlapped with Olivia's first listicle placements.

What happened on the site in the weeks after each:

- **After the July wave:** Domain Authority started climbing (9 in spring, 20 now). Bing impressions went from 1,770 in June to 3,602 in July and 4,999 in August, though most of the August jump was the careers guide described in 4.7. Client-page ChatGPT visitors went from 110 in July to 127 in August. UK keywords ranked went from 31 to 37. Calls: 1 in July, 1 in August.
- **After the August wave:** UK keywords 37 to 63, TAM clicks 66 to 106. ChatGPT client visitors stayed around 30 a week through August.
- **After the September wave and the first Olivia listicles:** the two bump weeks, 7 and 14 September, with 58 and 69 ChatGPT client visitors, almost all on the homepage. September had 192 ChatGPT client visitors, 6 calls and 4 SEO/AI sales. UK keywords 63 to 96 by October.
- **October onwards:** the ChatGPT change on 8 to 14 October; referrer gone, tagged visits down a third site-wide; client ChatGPT visitors 70 and 75. Olivia's and Zoran's placements continued through October. UK keywords 91 to 96, DA 20, TAM clicks steady at 112 to 115. Calls 3 and 4. Then the core update moved the UK listicles down from 19 November.

What this does and does not show. Every visibility measure moved up after the waves: DA, ranked keywords, TAM clicks, Bing impressions, ChatGPT recommendations in Europe. The one month in which visitors, calls and sales all rose together (September) came right after the third wave and the first listicles. The next month, ChatGPT changed how it sends visitors, and the sheet's AI column stopped seeing them. The data cannot prove that the September bump was caused by the placements rather than by something else, because we have no control group; it can only say the timing fits and nothing else changed in that week. It also cannot say what October and November would have looked like without the ChatGPT change.

## Part 6. What we still cannot see

These are gaps in the data, listed so that nobody reads certainty into the numbers above.

- **ChatGPT app visitors with no tag.** Since October, a share of ChatGPT clicks arrive with neither label and are counted as Direct. We cannot size that share from our data; the industry estimate during the worst week was about half of tagged sessions. Untagged Direct landings on the pages only AI tends to send people to (country pages, comparisons, get-started) were 155 in September, 128 in October and 201 in November, but Direct also carries people who saw a Meta ad and typed the address.
- **Visits that leave within six seconds.** Since 29 October those are not recorded at all. The weekly Google series shows no step on that date, so the effect is small, but October and November counts are a floor.
- **Mentions without clicks.** We know ChatGPT names us for the Europe prompt. We do not know how many people see that answer and never click, which is how most AI answers are consumed.
- **Why the UK, US and France fell more than southern Europe.** The data shows it; it does not say whether that is ChatGPT behaviour, the rollout order, or chance in small numbers.
- **Call source.** The calls series depends on what the person says on the call. Someone who read about us in ChatGPT and then searched our name is an "organic" or "direct" call. There is no way to recover that from the sheet after the fact.
- **The core update's cost in December.** The UK listicles moved down on 19 November. December is also the seasonal low. The two effects will be mixed in the December numbers.
