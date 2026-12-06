---
title: Why organic and AI calls are not growing with the SEO/AI spend
eyebrow: Report
meta: Prepared for Filip · Data to 5 Dec 2026 · Sources: PostHog, Search Console (performance sheet), Bing Webmaster, DataForSEO, Google Trends
footer: DonnaPro · Internal
---

## The short answer

The line Filip is looking at ("calls from SEO, AI or organic") is a small-number series: 1 to 8 calls a month. Half of its fall is the summer (July and August: one call each). The other half is a real, measurable change that started in **October 2026**: ChatGPT stopped identifying most of its clicks, and at the same time its real referrals to us fell by roughly a third. Google organic traffic to client pages is flat to slightly up year on year, and our rankings have never been better. The market is the thing that changed: the clicks that our competitors used to get from Google are disappearing into AI Overviews, and ChatGPT sends fewer, less visible clicks than it did in summer.

> [!IMPORTANT] What this means for the spend
> The €23k spent on AI and SEO since July has bought visibility (rankings, Bing impressions, ChatGPT recommendations) in a pool of clicks that is shrinking. It has not yet bought a visible rise in calls, and with the current tracking it cannot show one even if it did. Fix the measurement first, then judge the spend on a 90-day rolling basis, not month by month.

## What the numbers actually show

### Calls and sales from SEO/AI (performance sheet)

| Period | SEO/AI/organic calls per month | SEO + AI sales | AI/SEO spend |
|---|---|---|---|
| Jan–Jun 2026 | 5.5 average (4, 5, 7, 7, 4, 6) | 8 in 6 months | €5.7k |
| Jul–Aug 2026 | 1.0 (1, 1) | 1 | €8.1k |
| Sep–Nov 2026 | 4.3 (6, 3, 4) | 5 | €14.8k |

Sales from SEO and AI are flat: 1.3 a month in the first half, 1.2 a month since July. September, the month after the first big PR wave, was the best SEO/AI sales month of the year with 4. The calls series is too small to carry a trend; a swing from 5.5 to 4.3 a month is inside normal noise for counts this size.

### Client-side visitors by source (PostHog, careers visitors excluded)

| Month | Google organic | Direct | AI (tagged) | Non-paid total | Non-paid leads |
|---|---|---|---|---|---|
| Jun | 772 | 565 | 42 | 1,379 | n/a |
| Jul | 775 | 597 | 50 | 1,422 | n/a |
| Aug | 834 | 550 | 74 | 1,458 | 10 |
| Sep | 718 | 399 | 94 | 1,211 | 23 |
| Oct | 523 | 329 | 16 | 868 | 13 |
| Nov | 547 | 585 | 16 | 1,148 | 13 |

Year on year, Google organic to client pages is up: October 480 to 523, November 441 to 547. Direct moves with Meta spend (brand searches and return visits after an ad), so November's Direct rebound is mostly paid. The AI column is the one that broke.

### What happened to AI traffic in October

- ChatGPT changed how it opens links during the GPT-6 rollout (8 to 14 October). Links opened without a referrer and, for about a week, without the chatgpt.com tag. Industry trackers saw tagged ChatGPT sessions fall about 46% in those days while total traffic barely moved. The tag came back; the referrer mostly did not.
- On donnapro.com the ChatGPT referrer went from 70 to 120 visitors a week in September to zero from mid October. Tagged ChatGPT visits (all pages) went from about 240 a week in August to about 150 to 160 a week in October and November, so about a third of the real traffic is gone, not just the label.
- Bing, which feeds ChatGPT search, shows the same shape: impressions 4,999 in August, 3,835 in September, 2,645 in October, 2,617 in November.
- The pages that lost AI visitors (Aug–Sep vs Oct–Nov): homepage 111 to 42, country pages 78 to 38, comparison listicles 45 to 10, guides 36 to 6. Pricing and get-started held up better (36 to 24, 39 to 30).
- Checked live on 6 December: ChatGPT still names DonnaPro first for "best virtual executive assistant agencies for CEOs in Europe", citing our Top 5 Europe listicle. For a UK founder prompt it names Time Etc, Belay and others, not us.

### The market around us

- Google is answering "virtual assistant agency uk" with an AI Overview that recommends Time Etc, Virtalent and Pink Spaghetti. We rank 7th in the organic results underneath it.
- Our UK competitors' estimated organic traffic fell hard in 2026 while ours rose from almost nothing: Virtalent 4,790 to 2,528 a month (June to November, -47%), Time etc 746 to 444 (-40%). DonnaPro went from 18 to 92 on the same scale, ranking for 91 UK keywords instead of 31.
- Search Console confirms the visibility gain: clicks on client pages in our target market went from about 10 a month (Jan–Apr) to 106 to 121 a month (Aug–Nov). Total client-side clicks are flat (768 Aug, 693 Nov).
- UK search demand for "virtual assistant services" is about a third lower this autumn than in spring, and December is the seasonal low for the whole category. Q4 is the best quarter for closing, not for organic demand in this niche.
- The November core update (from 19 Nov) pushed our UK money keywords from page one to page two or three ("virtual assistant uk" 9 to 24, "virtual assistant agency uk" 9 to 26). That is a December problem, not the cause of October.

## Hypotheses, ranked

1. **Measurement broke and real AI traffic fell at the same time (October).** ChatGPT hides most of its clicks since GPT-6, and it also sends about a third fewer. The sheet's "AI clients" column is now undercounting by half or more. Confidence: high.
2. **The organic click pool is shrinking, so better rankings do not become more clicks.** AI Overviews and ChatGPT answer the question before the click. Competitors are losing 40 to 47% of their Google traffic; we are growing from a small base inside that shrinking pool. Confidence: high.
3. **Seasonality and small numbers.** July and August explain most of the "decline" in calls, and the category's demand is lower in autumn. Confidence: high.
4. **The spend is working on visibility with a lag.** Rankings, Bing impressions and ChatGPT recommendations all improved after July; the September AI bump and the 4 September SEO/AI sales followed the first PR wave. Calls follow visibility by 2 to 4 months. Confidence: medium.
5. **Conversion is not the problem.** Organic visitors start a form at 6 to 7.5% of visits in every month since August; the site got better, not worse. Confidence: high.
6. **The November core update will cost UK Google clicks in December unless the listicles are reworked.** Confidence: medium.

What is not supported: more competitors (the same names as a year ago, all losing traffic), a worse offer, or Sanda closing worse (SEO/AI sales per month are flat).

## What I propose

1. **Fix the measurement before the next review.** Count AI-assisted traffic as tagged AI plus untagged Direct landings on the pages only AI sends people to (country pages, comparisons, get-started). Keep Filip's call log as the source of truth for source, and add one "how did you hear about us" question to the client forms.
2. **Judge the SEO/AI spend on a 90-day rolling basis** with four numbers: SEO/AI calls, SEO/AI sales, Bing impressions, and ChatGPT share of voice on the 20 buying prompts we track. Month by month will always look random at this size.
3. **Move the next spend from generic PR to pages that get cited.** The sources Google's AI Overview and ChatGPT cite today are cost guides and independent comparison pages. Our cost guide should be one of them; independent "best agencies" pages that list us are worth more than another founder profile.
4. **Rebuild the five listicles that the core update hit** as evidence-based comparisons (first-hand trials, concessions, our own data), keeping the DonnaPro section ChatGPT reuses.
5. **Investigate the Bing drop** separately: which pages lost impressions, and whether IndexNow and the sitemap are feeding Bing everything.
6. **Decision for Filip:** whether to hold the €5k a month through Q1 on the 90-day scorecard, or cut it to the cited-page work only. The data supports holding, but not at "we will see it in next month's calls" expectations.
