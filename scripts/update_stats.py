"""Refresh the contribution tiles in the profile README.

Uses the same number GitHub shows on the profile graph (contributionCalendar).
Month  = since the 1st of the current month (UTC).
Total  = since the account was created, summed in 1-year windows because
         GitHub caps a single contribution query at one year.
Writes assets/stats.json, rebuilds assets/k-page.svg and bumps the ?v= cache key in README.md.
"""
import hashlib, json, os, re, subprocess, sys, urllib.request
from datetime import datetime, timedelta, timezone

LOGIN = "pritam-crimson"
TOKEN = os.environ["STATS_TOKEN"]


def gql(query, variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": query, "variables": variables}).encode(),
        {"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"},
    )
    return json.load(urllib.request.urlopen(req))["data"]["user"]


def commits(start, end):
    q = ('query($l:String!,$f:DateTime!,$t:DateTime!){user(login:$l){'
         'contributionsCollection(from:$f,to:$t){contributionCalendar{totalContributions}}}}')
    u = gql(q, {"l": LOGIN, "f": start.isoformat(), "t": end.isoformat()})
    return u["contributionsCollection"]["contributionCalendar"]["totalContributions"]


now = datetime.now(timezone.utc)
month = commits(now.replace(day=1, hour=0, minute=0, second=0, microsecond=0), now)

created = gql("query($l:String!){user(login:$l){createdAt}}", {"l": LOGIN})["createdAt"]
start = datetime.fromisoformat(created.replace("Z", "+00:00"))
total = 0
while start < now:
    end = min(start + timedelta(days=364), now)
    total += commits(start, end)
    start = end

json.dump({"month": month, "total": total}, open("assets/stats.json", "w"))
subprocess.run([sys.executable, "scripts/build_assets.py"], check=True)

digest = hashlib.md5(open("assets/k-page.svg", "rb").read()).hexdigest()[:8]
readme = open("README.md").read()
readme = re.sub(r'assets/k-page\.svg(\?v=[\w-]+)?', f"assets/k-page.svg?v={month}-{total}-{digest}", readme)
open("README.md", "w").write(readme)
print("month:", month, "total:", total)
