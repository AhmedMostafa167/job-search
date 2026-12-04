"""Company career boards for the daily sweep.

Reads the public job feeds of target employers directly, so the sweep no longer depends on job boards
(Wuzzuf, Bayt and LinkedIn block or rate-limit automated reads). Every fetcher returns sweep job dicts
via `job()`. The target list lives in sweep_config.json under "company_boards"; tools/probe_boards.py
checks which board names really exist before they are added.

Supported systems (all public, read-only endpoints that the employers publish for job widgets):
  greenhouse   boards-api.greenhouse.io/v1/boards/<board>/jobs
  lever        api.lever.co/v0/postings/<company>?mode=json
  ashby        api.ashbyhq.com/posting-api/job-board/<org>
  workable     apply.workable.com/api/v3/accounts/<account>/jobs   (POST)
  smartrecruiters  api.smartrecruiters.com/v1/companies/<id>/postings
  workday      <host>/wday/cxs/<tenant>/<site>/jobs                  (POST, searchText)
  oracle       <host>/hcmRestApi/resources/latest/recruitingCEJobRequisitions (site number)
  jobs2web     SAP SuccessFactors career sites (Capgemini, Vodafone): server-rendered search page
"""
import datetime as dt
import html
import json
import re
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

UA = {"User-Agent": "Mozilla/5.0 (compatible; personal-job-sweep/1.0)", "Accept": "application/json, text/html"}


def http(url, data=None, as_json=True, timeout=25, retries=2):
    body = json.dumps(data).encode() if data is not None else None
    headers = dict(UA, **({"Content-Type": "application/json"} if body else {}))
    for i in range(retries + 1):
        try:
            req = urllib.request.Request(url, data=body, headers=headers, method="POST" if body else "GET")
            with urllib.request.urlopen(req, timeout=timeout) as r:
                txt = r.read().decode("utf-8", "replace")
            return json.loads(txt) if as_json else txt
        except urllib.error.HTTPError as e:
            if e.code in (404, 410, 400, 401, 403):
                return None
        except Exception:  # noqa: BLE001
            pass
        time.sleep(1.5 * (i + 1))
    return None


def job(src, title, company, location, url, date="", extra=""):
    return {"src": src, "title": (title or "").strip(), "company": (company or "").strip(),
            "location": (location or "").strip(), "url": (url or "").strip(), "date": (date or "")[:10], "extra": extra or ""}


def _iso(ts):
    if isinstance(ts, (int, float)):
        return dt.datetime.fromtimestamp(ts / (1000 if ts > 1e11 else 1), dt.timezone.utc).strftime("%Y-%m-%d")
    return str(ts or "")[:10]


def greenhouse(board, name):
    d = http(f"https://boards-api.greenhouse.io/v1/boards/{board}/jobs") or {}
    return [job("greenhouse", r.get("title"), name, (r.get("location") or {}).get("name"), r.get("absolute_url"), r.get("updated_at"))
            for r in d.get("jobs", [])]


def lever(company, name):
    d = http(f"https://api.lever.co/v0/postings/{company}?mode=json") or []
    return [job("lever", r.get("text"), name, (r.get("categories") or {}).get("location") or r.get("workplaceType"),
                r.get("hostedUrl"), _iso(r.get("createdAt"))) for r in (d if isinstance(d, list) else [])]


def ashby(org, name):
    d = http(f"https://api.ashbyhq.com/posting-api/job-board/{org}") or {}
    return [job("ashby", r.get("title"), name, r.get("location") or ("Remote" if r.get("isRemote") else ""),
                r.get("jobUrl"), r.get("publishedAt")) for r in d.get("jobs", [])]


def workable(account, name):
    d = http(f"https://apply.workable.com/api/v3/accounts/{account}/jobs", {"query": "", "location": [], "department": [], "worktype": [], "remote": []}) or {}
    out = []
    for r in d.get("results", []):
        locs = ", ".join(filter(None, [(l or {}).get("city") or (l or {}).get("country") for l in r.get("locations", [])]))
        out.append(job("workable", r.get("title"), name, locs + (" (remote)" if r.get("remote") else ""),
                       f"https://apply.workable.com/{account}/j/{r.get('shortcode')}/", r.get("published")))
    return out


def smartrecruiters(company, name):
    d = http(f"https://api.smartrecruiters.com/v1/companies/{company}/postings?limit=100") or {}
    return [job("smartrecruiters", r.get("name"), name, ", ".join(filter(None, [(r.get("location") or {}).get("city"), (r.get("location") or {}).get("country")])),
                f"https://jobs.smartrecruiters.com/{company}/{r.get('id')}", r.get("releasedDate")) for r in d.get("content", [])]


def workday(host, tenant, site, name, searches=("AI", "machine learning", "data scientist")):
    out, seen = [], set()
    for q in searches:
        for off in range(0, 100, 20):
            d = http(f"https://{host}/wday/cxs/{tenant}/{site}/jobs", {"appliedFacets": {}, "limit": 20, "offset": off, "searchText": q}) or {}
            for r in d.get("jobPostings", []):
                path = r.get("externalPath") or ""
                if path in seen:
                    continue
                seen.add(path)
                out.append(job("workday", r.get("title"), name, r.get("locationsText"), f"https://{host}/en-US/{site}{path}", "",
                               r.get("postedOn") or ""))
            if len(d.get("jobPostings", [])) < 20:
                break
    return out


def oracle(host, site, name):
    url = (f"https://{host}/hcmRestApi/resources/latest/recruitingCEJobRequisitions?onlyData=true&expand=requisitionList"
           f"&finder=findReqs;siteNumber={site},limit=100,sortBy=POSTING_DATES_DESC")
    d = http(url) or {}
    out = []
    for it in d.get("items", []):
        for r in it.get("requisitionList", []):
            out.append(job("oracle", r.get("Title"), name, r.get("PrimaryLocation"),
                           f"https://{host}/hcmUI/CandidateExperience/en/sites/{site}/job/{r.get('Id')}", r.get("PostedDate")))
    return out


def jobs2web(base, name, location="Egypt", pages=3):
    out = []
    for p in range(pages):
        q = urllib.parse.urlencode({"q": "", "locationsearch": location, "sortColumn": "referencedate", "sortDirection": "desc", "startrow": p * 25})
        txt = http(f"{base}/search/?{q}", as_json=False) or ""
        rows = re.findall(r'<a[^>]+class="jobTitle-link"[^>]+href="([^"]+)"[^>]*>([^<]+)</a>.*?class="jobLocation"[^>]*>\s*([^<]+?)\s*<.*?class="jobDate"[^>]*>\s*([^<]+?)\s*<',
                          txt, re.S)
        if not rows:
            break
        for href, title, loc, date in rows:
            iso = ""
            for fmt in ("%b %d, %Y", "%d %b %Y", "%d.%m.%Y", "%m/%d/%Y"):
                try:
                    iso = dt.datetime.strptime(date.strip(), fmt).strftime("%Y-%m-%d")
                    break
                except ValueError:
                    pass
            out.append(job("jobs2web", html.unescape(title), name, html.unescape(loc), urllib.parse.urljoin(base, href), iso, date))
        if len(rows) < 25:
            break
    return out


FETCHERS = {"greenhouse": greenhouse, "lever": lever, "ashby": ashby, "workable": workable,
            "smartrecruiters": smartrecruiters, "workday": workday, "oracle": oracle, "jobs2web": jobs2web}


def _one(entry):
    kind = entry["type"]
    args = {k: v for k, v in entry.items() if k != "type"}
    try:
        return FETCHERS[kind](**args)
    except Exception:  # noqa: BLE001
        return []


def company_boards(cfg):
    """All jobs from the configured company boards (cfg["company_boards"])."""
    entries = cfg.get("company_boards", [])
    out = []
    with ThreadPoolExecutor(6) as ex:
        for res in ex.map(_one, entries):
            out += res
    return out


if __name__ == "__main__":
    import sys
    from pathlib import Path
    cfg = json.loads((Path(__file__).resolve().parent / "sweep_config.json").read_text())
    jobs = company_boards(cfg)
    by = {}
    for j in jobs:
        by[j["company"]] = by.get(j["company"], 0) + 1
    print(len(jobs), "jobs from", len(by), "companies")
    if "-v" in sys.argv:
        for k, v in sorted(by.items()):
            print(f"  {v:4d}  {k}")
