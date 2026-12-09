# Where did our clients really come from? Questionnaire vs Filip's sheet vs tracking

9 Dec 2026. Built for Filip's question: "our clients use Claude, not ChatGPT".

## Sources compared

1. **Questionnaire**: "How did you first hear about our service?" in each client's `DonnaPro I <client> I Questionnaire` Google Doc. 36 docs were created or edited in the last 12 months. Answers are ticked checkboxes, readable only through the Markdown export.
2. **Filip's sheet**: column E "Source" in *Filip Pesek I Sales Challenge & Stats*, tab FP I Win.
3. **CRM lead sheet**: the channel the website form recorded when the lead submitted it (Donna Leads sheet, via the CRM; utm and referrer captured at the time).
4. **PostHog**: the first tracked pageview of the person behind the client's email (referrer, utm, landing page). PostHog only links visits to an email from about Aug 2026 onwards, so it covers 9 clients.

## Results by client

| Client | Questionnaire says | Filip's sheet | CRM (form-time tracking) | PostHog first touch | Verdict |
|---|---|---|---|---|---|
| Pedro Gómez (Orbem; form by Patrick Sloan) | Google ads + Google search | not in sheet | No data | Google Ads click on the brand search "donnapro", 14 Oct | Google Ads, brand search, so he **already knew our name** |
| Rajat Khare | Google ads **+ Claude** | not in sheet (Sanda's call) | Organic | Google organic to /countries/switzerland, no ad click, 3 Nov | Google organic. Claude possibly the earlier research step |
| Nik Sharma | **Claude** | Chat / Organic | AI search (chatgpt) | **chatgpt.com** (utm_source=chatgpt.com), booked 18 min later, 18 Aug | **ChatGPT**, contradicts his own answer |
| Ilkka Rantanen | Google search | Chat / Organic | Organic (google) | google.co.uk to homepage, 21 Sep | Google |
| Maria Rabinovich | Google search | Chat / Organic | Organic (google) | Google to comparison listicle "most reliable virtual EA agencies", 27 Sep | Google organic (listicle) |
| Adam McCarthy | Other: "Google Search" | Chat / Organic | Organic (google) | Google to comparison listicle "best VA companies UK", 11 Sep | Google organic (listicle) |
| Tobias Schweiger (lost) | unanswered | Chat / Organic | — | Google to comparison "EA agency vs freelance", 8 Sep | Google organic |
| Edward Coombes (lost) | unanswered | Chat / Organic | — | Google to homepage, 29 Sep | Google |
| Luis Huanca | Facebook/Instagram ads | Meta | Meta | Facebook ad to /free-breakdown, 4 Oct | Meta, all agree |
| Mack McCauley | AI research | AI Search | AI search (chatgpt) | before tracking | ChatGPT (utm) |
| Aynur Ergun / Elenor Gharib | AI research | Chat / Organic | AI search (chatgpt) | — | ChatGPT (utm) |
| Kimberly Zenz | AI research | Chat / Organic | Google Ads "Brand - DonnaPro" | — | AI first, then brand-searched and clicked our brand ad |
| Martin Bosshardt | AI research | AI Search | Organic | — | AI (self-report) |
| Joshua Stalets | AI research | AI Search | Direct visit | — | AI; tracking saw "Direct" |
| Ish Dhand | AI research | AI Search | Direct visit | — | AI; tracking saw "Direct" |
| Chris Wilson | AI research | **Google Organic** | Direct visit | — | AI; Filip's label differs |
| Sebastiaan Visser | AI research | AI Search | No data | — | AI |
| Jesse Hawthorne | AI research | Chat / Organic | Organic | — | AI |
| Michelle Virtanen | AI research | Chat / Organic | Organic | — | AI |
| Emilie Armand | AI research | n/a | Google organic search | — | AI or Google, unclear |
| Reha Sonmez | Facebook/Instagram ads **+** AI research | AI Search | Meta | — | Meta ad + AI, both |
| Zaki Hussein | Facebook/Instagram ads | **Chat / Organic** | Organic | — | Client says Meta; Filip's label differs |
| Max Vincenz | Facebook/Instagram ads | **Chat / Organic** | Direct visit | — | Client says Meta; Filip's label differs |
| Walid Kholmi | Facebook/Instagram ads | Meta VSL | Meta ad (Ad #4) | — | Meta |
| Daniel Laxton | Facebook/Instagram ads | Meta | Meta | — | Meta |
| Paul Kennedy | Facebook/Instagram ads | Meta | Meta | — | Meta |
| Dr. Stefan Schmid | Facebook/Instagram ads | Meta | Meta | — | Meta |
| Darren Dickinson | Facebook/Instagram ads | Meta | Meta | — | Meta |
| Milan van Essen | Facebook/Instagram ads | Meta | Meta | — | Meta |
| Iseult Ward | Friend's recommendation | Referral | — | — | Referral |
| Simon De Swarte | Friend's recommendation | Referral | Direct visit | — | Referral |
| Natalia Liashch | question not in her copy | Referral | — | — | Referral (Filip) |
| Sam Glendenning | unanswered (notes say heavy Claude user) | not in sheet | — | — | unknown |
| Michal Jelinek (lost) | unanswered | Meta | — | — | Meta (Filip) |
| Abhishek Srivastava (lost) | unanswered | Meta | — | — | Meta (Filip) |
| Shani Lehrer (lost) | doc emptied | AI Search | — | — | — |

## What this shows

1. **Self-reported answers: 29 clients answered.** 14 named AI (2 of them alongside another channel), 10 Meta ads, 4 Google, 2 a friend. AI is the most named first-touch channel.
2. **Claude vs ChatGPT cannot be settled from the questionnaires.** Most answers are on the old template, which has one combined option, "AI Research (ChatGPT / Copilot / Claude / etc)". Only the newest copies (about 10, since Sep 2026) list each AI tool separately. Two of those ticked Claude and none ticked ChatGPT. But tracking contradicts both Claude answers: Nik Sharma came from chatgpt.com, and Rajat Khare came from Google organic. Every AI visit tracking can name (Nik, Mack, Aynur) was ChatGPT. **No client came from a tracked Claude referral.**
3. **The new "Which AI tool do you rely on most at work?" question (Q0e) is in the template but none of the 36 filled questionnaires has it yet.** It answers Filip's question directly from the next client on, so keep it.
4. **"Chat / Organic" in Filip's sheet mixes two channels.** For the 6 such leads that tracking can check (Aug–Nov 2026), 5 came from **Google organic** and 1 from ChatGPT. Three of the Google ones landed on our **comparison listicles**. Counting "Chat / Organic" as AI overstates AI and hides that Google organic, the listicles especially, brought the recent organic wins.
5. **Filip's label differs from the client's own answer in 3 cases.** Zaki and Max say Meta ads, Filip has Chat / Organic. Chris says AI, Filip has Google Organic.
6. **"Direct" in the tracking is often AI.** Joshua, Ish and Chris said AI, and the form recorded them as Direct visits. This fits the known ChatGPT referrer loss.
7. **AI often comes before a brand search.** Kimberly said AI and arrived through our Google brand ad. Pedro's company arrived on the brand search "donnapro". Brand-search clicks are partly AI demand showing up later.

## Recommendations

- Keep Q0e (AI tool used most) and give the first-heard question separate ChatGPT / Claude / Gemini / Perplexity boxes in every new copy. Several copies still use the old 5-option list.
- Split Filip's "Chat / Organic" into **ChatGPT/AI** and **Google organic**, using the CRM channel plus PostHog where available.
- Ask "which AI tool?" on the booking form or in the call, because the questionnaire comes after the sale and is often left blank (5 of 36 unanswered).
