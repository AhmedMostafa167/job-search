"""Check whether the tracker's `Ready to send` postings are still open, then re-rank the open ones.

Usage (the tracker rows come from an ArtifactData export: one JSON file per row, as `list ... out_dir` writes them):
    python3 tools/ready_check.py check <export_dir> <out.json>     # open / closed / unknown per Ready row
    python3 tools/ready_check.py rank  <export_dir> <check.json> <plan.json>
`plan.json` lists the tracker writes: closed rows -> Withdrawn (priority removed), open/unknown rows -> new priority 1..N.

How each posting is checked (public endpoints only; nothing is bypassed):
  LinkedIn      guest job page: "No longer accepting applications" = closed; a login wall / rate limit = unknown
  Workday       /wday/cxs/<tenant>/<site>/job/<path> -> canApply (404 = closed)
  Greenhouse    boards-api.greenhouse.io/v1/boards/<board>/jobs/<id> (404 = closed)
  Lever         api.lever.co/v0/postings/<company>/<id> (404 = closed)
  Ashby         api.ashbyhq.com/posting-api/job-board/<org> (job id missing = closed)
  Oracle HCM    recruitingCEJobRequisitionDetails ById (no item = closed)
  Other pages   HTTP 404/410 or "position has been filled" / "no longer available" text = closed
  Wuzzuf, Bayt, email-only rows and rows without a link = unknown (left as they are)
"""
import datetime as dt
import glob
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"}
CLOSED_TEXT = re.compile(r"no longer accepting applications|this job (posting )?is no longer available|position has been filled|"
                         r"job (has )?expired|no longer open|this job is closed|vacancy has been filled|job not found|"
                         r"هذه الوظيفة مغلقة", re.I)


def fetch(url, data=None, timeout=25):
    body = json.dumps(data).encode() if data is not None else None
    hdr = dict(UA, **({"Content-Type": "application/json", "Accept": "application/json"} if body else {}))
    try:
        req = urllib.request.Request(url, data=body, headers=hdr, method="POST" if body else "GET")
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:  # noqa: BLE001
        return 0, str(e)


def check(url):
    if not url or not url.startswith("http"):
        return "unknown", "no link (email or form)"
    u = url.split("?")[0]
    if "wuzzuf.net" in u or "bayt.com" in u or "gulftalent" in u:
        return "unknown", "site blocks automated reads"
    m = re.search(r"linkedin\.com/.*?(\d{9,11})", u)
    if m:
        code, t = fetch(f"https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/{m.group(1)}")
        time.sleep(3)
        if code == 404:
            return "closed", "LinkedIn: job removed"
        if "No longer accepting applications" in t:
            return "closed", "LinkedIn: no longer accepting applications"
        if "show-more-less-html" in t or "description__text" in t:
            return "open", "LinkedIn: accepting applications"
        return "unknown", f"LinkedIn: no answer (HTTP {code}, probably rate-limited)"
    m = re.match(r"https://([^/]+\.myworkdayjobs\.com)/(?:[a-z]{2}-[A-Z]{2}/)?([^/]+)/(job/.+)", u)
    if m:
        host, site, path = m.groups()
        code, t = fetch(f"https://{host}/wday/cxs/{host.split('.')[0]}/{site}/{path}")
        if code in (404, 410):
            return "closed", "Workday: posting removed"
        try:
            info = json.loads(t).get("jobPostingInfo", {})
            return ("open", "Workday: canApply") if info.get("canApply") else ("closed", "Workday: canApply false")
        except Exception:  # noqa: BLE001
            return "unknown", f"Workday: HTTP {code}"
    m = re.search(r"greenhouse\.io/(?:embed/job_app\?for=)?([\w-]+)/jobs/(\d+)", u)
    if m:
        code, _ = fetch(f"https://boards-api.greenhouse.io/v1/boards/{m.group(1)}/jobs/{m.group(2)}")
        return ("closed", "Greenhouse: removed") if code == 404 else ("open", "Greenhouse: live") if code == 200 else ("unknown", f"Greenhouse HTTP {code}")
    m = re.search(r"jobs\.lever\.co/([\w.-]+)/([0-9a-f-]{36})", u)
    if m:
        code, _ = fetch(f"https://api.lever.co/v0/postings/{m.group(1)}/{m.group(2)}")
        return ("closed", "Lever: removed") if code == 404 else ("open", "Lever: live") if code == 200 else ("unknown", f"Lever HTTP {code}")
    m = re.search(r"jobs\.ashbyhq\.com/([\w.-]+)/([0-9a-f-]{36})", u)
    if m:
        code, t = fetch(f"https://api.ashbyhq.com/posting-api/job-board/{m.group(1)}")
        if code != 200:
            return "unknown", f"Ashby HTTP {code}"
        return ("open", "Ashby: live") if m.group(2) in t else ("closed", "Ashby: not on the board")
    m = re.search(r"https://([^/]+oraclecloud\.com)/hcmUI/CandidateExperience/\w+/sites/(\w+)/job/(\w+)", u)
    if m:
        host, site, jid = m.groups()
        code, t = fetch(f"https://{host}/hcmRestApi/resources/latest/recruitingCEJobRequisitionDetails?expand=all&onlyData=true"
                        f"&finder=ById;Id=%22{jid}%22,siteNumber={site}")
        try:
            return ("open", "Oracle: live") if json.loads(t).get("items") else ("closed", "Oracle: requisition gone")
        except Exception:  # noqa: BLE001
            return "unknown", f"Oracle HTTP {code}"
    code, t = fetch(url)
    if code in (404, 410):
        return "closed", f"page HTTP {code}"
    visible = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", t[:400000])
    if code == 200 and CLOSED_TEXT.search(visible):
        return "closed", "page says the job is closed"
    if code == 200:
        return "open", "page loads (no closed notice)"
    return "unknown", f"page HTTP {code}"


def load(export_dir):
    rows = {}
    for f in glob.glob(os.path.join(export_dir, "*.json")):
        d = json.load(open(f))
        rows[os.path.basename(f)[:-5]] = d
    return rows


def cmd_check(export_dir, out):
    rows = {k: v for k, v in load(export_dir).items() if v.get("status") == "Ready to send"}
    res = {}
    for i, (k, v) in enumerate(sorted(rows.items())):
        state, why = check(v.get("postingUrl") or "")
        res[k] = {"state": state, "why": why}
        print(f"{i + 1:3d}/{len(rows)} {state:7} {k[:60]:60} {why}", flush=True)
    json.dump(res, open(out, "w"), indent=1)
    c = {}
    for r in res.values():
        c[r["state"]] = c.get(r["state"], 0) + 1
    print(c)


EGYPT = re.compile(r"egypt|cairo|giza|alexandria|new cairo|6th of october|sheikh zayed", re.I)
GULF = re.compile(r"dubai|abu dhabi|uae|united arab|saudi|riyadh|jeddah|madinah|dammam|dhahran|qatar|doha|kuwait|bahrain|manama|oman|muscat", re.I)
REMOTE = re.compile(r"remote|worldwide|anywhere", re.I)
JUNIOR = re.compile(r"junior|jr\b|graduate|fresh|entry|associate|trainee|intern", re.I)


def score(v):
    loc, verdict, role = v.get("location") or "", (v.get("notes") or "").strip(), v.get("role") or ""
    s = 4 if EGYPT.search(loc) else 3 if GULF.search(loc) or REMOTE.search(loc) else 0
    if re.match(r"(?i)apply\b(?!\s*\((abroad|backup|stretch))", verdict):
        s += 3
    elif re.match(r"(?i)apply\s*\((abroad|stretch)", verdict):
        s += 1
    intern = re.search(r"(?i)intern|trainee", role)
    s += -2 if intern else 2 if JUNIOR.search(role) else 0
    s -= 2 if re.search(r"(?i)stretch|3\+ years|long shot", verdict) else 0
    s -= 1 if re.search(r"(?i)abroad|work permit|right to work|visa", verdict) else 0
    created = (v.get("createdAt") or "")[:10]
    try:
        age = (dt.date.today() - dt.date.fromisoformat(created)).days
        s += 2 if age <= 7 else 1 if age <= 21 else 0
    except ValueError:
        pass
    return s


def cmd_rank(export_dir, check_json, plan_json):
    rows = load(export_dir)
    chk = json.load(open(check_json))
    ready = {k: v for k, v in rows.items() if v.get("status") == "Ready to send"}
    today = dt.date.today().isoformat()
    plan = []
    keep = []
    for k, v in ready.items():
        st = chk.get(k, {}).get("state", "unknown")
        if st == "closed":
            plan.append({"doc_id": k, "data": {"status": "Withdrawn", "priority": {"__delete__": True},
                                               "notes": f"Closed — auto-check {today}: {chk[k]['why']}. " + (v.get("notes") or "")[:400],
                                               "updatedAt": today + "T00:00:00Z"}})
        else:
            keep.append((score(v), v.get("createdAt") or "", k))
    keep.sort(key=lambda t: (-t[0], t[1] and -int(t[1][:10].replace("-", "")) or 0))
    for i, (_, _, k) in enumerate(keep, 1):
        if ready[k].get("priority") != i:
            plan.append({"doc_id": k, "data": {"priority": i}})
    json.dump(plan, open(plan_json, "w"), indent=1)
    print(f"closed -> Withdrawn: {sum(1 for p in plan if 'status' in p['data'])}; re-ranked open/unknown rows: {len(keep)}")


if __name__ == "__main__":
    if sys.argv[1] == "check":
        cmd_check(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "rank":
        cmd_rank(sys.argv[2], sys.argv[3], sys.argv[4])
