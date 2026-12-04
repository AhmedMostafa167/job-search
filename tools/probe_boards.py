"""Find which company board names really exist before adding them to sweep_config.json ("company_boards").

    python3 tools/probe_boards.py greenhouse careem talabat noon
    python3 tools/probe_boards.py lever paymob foodics
Prints each name that returns jobs, with how many are in Egypt, the Gulf or remote.
Workable rate-limits repeated misses, so probe it with a handful of names at a time.
"""
import re
import sys
import time

import company_boards as cb

REGION = re.compile(r"egypt|cairo|giza|alexandria|dubai|abu dhabi|uae|united arab|saudi|riyadh|jeddah|qatar|doha|kuwait|bahrain|oman|remote|emea|anywhere", re.I)

if __name__ == "__main__":
    kind, names = sys.argv[1], sys.argv[2:]
    for n in names:
        jobs = cb.FETCHERS[kind](n, n)
        if jobs:
            near = sum(1 for j in jobs if REGION.search(j["location"] or ""))
            print(f"OK  {kind:10} {n:28} jobs={len(jobs):4d} egypt/gulf/remote={near}")
        else:
            print(f"--  {kind:10} {n}")
        if kind == "workable":
            time.sleep(2.5)
