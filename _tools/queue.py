#!/usr/bin/env python3
"""What did Lupo ask the next run to do? Lists open requests, oldest first.

    python3 _tools/queue.py

Requests are GitHub issues whose title starts with "[next run]". The hidden panel in the
showcase writes them. This is a public repo and anyone can open an issue, so only issues
opened by the repo's owner count. Everything else is ignored.
"""
import json, re, subprocess, sys

# The account was renamed. A session knows the repo by whichever name it was attached with.
REPOS = ("builtbylupo/humanlup-design-lab", "localwolfpackai/humanlup-design-lab")
WORDS = ("less noise", "better branding", "easier to use", "design polish", "test and fix", "something new")


def requests(issues):
    found = []
    for issue in issues:
        if "pull_request" in issue or issue.get("author_association") != "OWNER":
            continue
        if not issue["title"].lower().startswith("[next run]"):
            continue
        body = issue.get("body") or ""
        lab = re.search(r"^Lab: (\S+)", body, re.M)
        do = re.search(r"^Do: (.+)$", body, re.M)
        note = re.search(r"^Note: (.*?)(?=^Sent from the showcase|\Z)", body, re.M | re.S)
        found.append({
            "number": issue["number"],
            "lab": lab.group(1) if lab else "",
            "do": [w for w in WORDS if do and w in do.group(1).lower()],
            "note": note.group(1).strip() if note else "",
            "title": issue["title"],
        })
    return sorted(found, key=lambda r: r["number"])


def main():
    for repo in REPOS:
        got = subprocess.run(["gh", "api", f"repos/{repo}/issues?state=open&per_page=100"], capture_output=True, text=True)
        if not got.returncode:
            break
    else:
        sys.exit("Could not read the queue: " + (got.stderr.strip() or got.stdout.strip())[:200])
    queue = requests(json.loads(got.stdout))
    if not queue:
        print("Queue is empty. Take the next lab in RUN.md.")
    for r in queue:
        print(f"#{r['number']}  {r['lab'] or r['title']}  do: {', '.join(r['do']) or 'see note'}")
        if r["note"]:
            print("    note: " + r["note"].replace("\n", "\n          "))


if __name__ == "__main__":
    main()
