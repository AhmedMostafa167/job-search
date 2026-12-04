# Job alerts by email (for the boards that block automated reads)

Wuzzuf, Bayt, GulfTalent and LinkedIn block or rate-limit automated reading, and they carry most Egyptian and Gulf jobs.
They all send **saved-search alerts by email**, and Claude reads that inbox during every sweep. Set these up once
(10 minutes, from the phone or laptop), on the Gmail account Claude can read (newahmed1672022@gmail.com, or forward
ahmed.dorra.ml@gmail.com there, see below).

## 1. Wuzzuf (Egypt's main board)
Wuzzuf → search → after each search tap **"Create job alert"** (or Profile → Job Alerts). Make one alert per search, frequency **Daily**:
- `AI Engineer` · Egypt
- `Machine Learning` · Egypt
- `Data Scientist` · Egypt
- `LLM` · Egypt
- `Python` · Egypt · Experience: Entry level + Junior
- `NLP` · Egypt

## 2. LinkedIn job alerts (no rate limits by email)
LinkedIn → Jobs → search → turn on **"Set alert"** (toggle above the results), frequency **Daily**, email on:
- `AI Engineer` · Egypt · Date posted: any
- `Machine Learning Engineer` · Egypt
- `Data Scientist` · Egypt (Experience level: Internship, Entry level, Associate)
- `AI Engineer` · United Arab Emirates
- `AI Engineer` · Saudi Arabia
- `LLM` · Remote (Worldwide)
- `Junior AI Engineer` · European Union

## 3. Bayt (Gulf + Egypt)
Bayt → search → **"Create job alert"**, Daily: `AI Engineer` (UAE), `AI Engineer` (Saudi Arabia), `Machine Learning` (Egypt), `Data Scientist` (Qatar/Kuwait).
Also set **Profile → Job preferences** to AI Engineer / ML Engineer so Bayt's "recommended" emails stop suggesting teaching jobs.

## 4. GulfTalent and NaukriGulf
GulfTalent → My Account → **Job Alerts**: `AI`, `Machine Learning`, `Data Science` (UAE, Saudi Arabia, Qatar).
NaukriGulf → **Create Job Alert**: same keywords.

## 5. Company talent communities (they email new openings)
Already active: Capgemini. Add: Vodafone/VOIS (opportunities.vodafone.com → "Join Talent Community"), PwC Middle East (Workday → "Job Alerts"),
Valeo (Workday → "Create Job Alert", Cairo), Henkel (careers → "Join our talent community").

## 6. Use one inbox
If alerts go to **ahmed.dorra.ml@gmail.com**: in that Gmail, Settings → Forwarding → forward to newahmed1672022@gmail.com
(or create a filter for the senders below and forward only those). Then Claude sees everything in one place.

## How Claude reads them
During each sweep Claude runs this Gmail search and adds the useful posts to the tracker:

```
newer_than:4d (from:wuzzuf.net OR from:bayt.com OR from:gulftalent.com OR from:naukrigulf.com
 OR from:jobalerts-noreply@linkedin.com OR from:jobs-noreply@linkedin.com OR from:linkedin.com
 OR from:jobs2web.com OR from:myworkday.com OR from:himalayas.app)
```

Optional Gmail filter so they don't clutter the inbox: Settings → Filters → "Create filter" with the senders above →
*Skip the inbox* + *Apply label: job-alerts*. Claude can still read the label.
