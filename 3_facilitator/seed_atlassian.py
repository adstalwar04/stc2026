#!/usr/bin/env python3
"""Seed a free Atlassian site with the Brightside Time Off reference material.

Creates three Confluence pages (with four screenshots attached), one Jira epic,
and three tickets under it. Standard library only.

Run it from anywhere. It reads the content in 1_prerequisites/atlassian_seed/.
Before you run it (see 1_prerequisites/ATLASSIAN_SETUP.md):
  1. Create a Jira project and a Confluence space, both with key BRT.
  2. Create an API token and export it:
       macOS/Linux:  export ATLASSIAN_API_TOKEN="..."
       Windows:      $env:ATLASSIAN_API_TOKEN="..."

Usage:
  python3 3_facilitator/seed_atlassian.py --site yourname.atlassian.net --email you@example.com --dry-run
  python3 3_facilitator/seed_atlassian.py --site yourname.atlassian.net --email you@example.com --check
  python3 3_facilitator/seed_atlassian.py --site yourname.atlassian.net --email you@example.com
  python3 3_facilitator/seed_atlassian.py --site yourname.atlassian.net --email you@example.com --reveal

--dry-run  validates the files and prints the plan. No network calls.
--check    tests your login and finds the project and space. Changes nothing.
--reveal   adds the late-label-change comment to the verification ticket
           (used in the trust challenge).
Running the seed twice is safe: existing pages and tickets are skipped.
"""
import argparse
import base64
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "1_prerequisites", "atlassian_seed")
# The trust-challenge twist lives here, not in the public seed data.
REVEAL = {
    "on_summary": "Verify Time Off menu path and UI labels before release",
    "comment": (
        "Product update: the menu path Employee Portal > Time Off > My Requests is confirmed. "
        "The button label changed after the build 0.9 screenshots were captured.\n\n"
        "* Old label (build 0.9 screenshots): Request leave\n"
        "* Final label: New request\n\n"
        "Screenshots 01_my_requests, 02_time_off_form, and 03_request_pending on the reference page "
        "show the old label and need replacing."
    ),
}
PAGES = [
    ("01_time_off_feature_overview.html", "Time Off requests: feature overview", []),
    ("02_portal_reference_time_off_form.html", "Employee Portal reference: Time Off form",
     ["01_my_requests.png", "02_time_off_form.png", "03_request_pending.png", "04_status_badges.png"]),
    ("03_documentation_plan.html", "Documentation plan: Time Off update", []),
]


class Api:
    def __init__(self, site, email, token):
        self.base = site.rstrip("/") if site.startswith("http") else "https://" + site.rstrip("/")
        raw = base64.b64encode(f"{email}:{token}".encode()).decode()
        self.auth = "Basic " + raw

    def call(self, method, path, body=None, headers=None, raw=None):
        h = {"Authorization": self.auth, "Accept": "application/json"}
        data = raw
        if body is not None:
            data = json.dumps(body).encode()
            h["Content-Type"] = "application/json"
        h.update(headers or {})
        req = urllib.request.Request(self.base + path, data=data, method=method, headers=h)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                text = r.read().decode()
                return json.loads(text) if text else {}
        except urllib.error.HTTPError as e:
            detail = e.read().decode()[:400]
            hint = {401: "Check the email and API token.", 403: "The account lacks permission, or the product is not on this site.",
                    404: "Check the site name, project key, and space key."}.get(e.code, "")
            sys.exit(f"HTTP {e.code} on {method} {path}\n  {detail}\n  {hint}")


def read(path):
    with open(os.path.join(HERE, path), encoding="utf-8") as f:
        return f.read()


def multipart(filepath):
    boundary = uuid.uuid4().hex
    name = os.path.basename(filepath)
    ctype = mimetypes.guess_type(name)[0] or "application/octet-stream"
    with open(filepath, "rb") as f:
        content = f.read()
    body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{name}\"\r\n"
            f"Content-Type: {ctype}\r\n\r\n").encode() + content + f"\r\n--{boundary}--\r\n".encode()
    return body, {"Content-Type": f"multipart/form-data; boundary={boundary}", "X-Atlassian-Token": "no-check"}


def validate():
    problems = []
    for fname, title, shots in PAGES:
        if not os.path.isfile(os.path.join(HERE, "confluence_pages", fname)):
            problems.append(f"missing page file {fname}")
        for s in shots:
            if not os.path.isfile(os.path.join(HERE, "screenshots", s)):
                problems.append(f"missing screenshot {s}")
    try:
        json.loads(read("jira/issues.json"))
    except Exception as e:
        problems.append(f"jira/issues.json: {e}")
    return problems


def find_space(api, key):
    res = api.call("GET", "/wiki/api/v2/spaces?" + urllib.parse.urlencode({"keys": key}))
    if not res.get("results"):
        sys.exit(f"Confluence space '{key}' not found. Create it first (1_prerequisites/ATLASSIAN_SETUP.md, Step 3).")
    return res["results"][0]["id"]


def find_issue(api, project, summary):
    jql = f'project = "{project}" AND summary ~ "\\"{summary.replace(chr(34), "")}\\""'
    res = api.call("POST", "/rest/api/3/search/jql", {"jql": jql, "fields": ["summary"], "maxResults": 20})
    for issue in res.get("issues", []):
        if issue["fields"]["summary"] == summary:
            return issue["key"]
    return None


def create_issue(api, project, kind, summary, description, parent=None):
    fields = {"project": {"key": project}, "issuetype": {"name": kind}, "summary": summary, "description": description}
    if parent:
        fields["parent"] = {"key": parent}
    return api.call("POST", "/rest/api/2/issue", {"fields": fields})["key"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--site", required=True, help="for example yourname.atlassian.net")
    ap.add_argument("--email", required=True)
    ap.add_argument("--space-key", default="BRT")
    ap.add_argument("--project-key", default="BRT")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--reveal", action="store_true")
    a = ap.parse_args()

    problems = validate()
    if problems:
        sys.exit("Seed files incomplete:\n  " + "\n  ".join(problems))
    plan = json.loads(read("jira/issues.json"))

    if a.dry_run:
        print(f"Would seed {a.site}: space {a.space_key}, project {a.project_key}\n")
        for fname, title, shots in PAGES:
            print(f"  Confluence page: {title}  ({len(shots)} screenshots)")
        print(f"  Jira epic: {plan['epic']['summary']}")
        for c in plan["children"]:
            print(f"    {c['type']}: {c['summary']}")
        print(f"\n  --reveal would comment on: {REVEAL['on_summary']}")
        print("\nDry run OK. No network calls were made.")
        return

    token = os.environ.get("ATLASSIAN_API_TOKEN")
    if not token:
        sys.exit("Set ATLASSIAN_API_TOKEN first (see the top of this file).")
    api = Api(a.site, a.email, token)

    me = api.call("GET", "/rest/api/2/myself")
    print(f"Signed in as {me.get('displayName')} on {api.base}")
    space_id = find_space(api, a.space_key)
    print(f"Found Confluence space {a.space_key} (id {space_id})")
    proj = api.call("GET", f"/rest/api/2/project/{a.project_key}")
    print(f"Found Jira project {proj['key']}: {proj['name']}")
    if a.check:
        print("\nCheck passed. Nothing was changed.")
        return

    if a.reveal:
        key = find_issue(api, a.project_key, REVEAL["on_summary"])
        if not key:
            sys.exit("Verification ticket not found. Run the seed first.")
        api.call("POST", f"/rest/api/2/issue/{key}/comment", {"body": REVEAL["comment"]})
        print(f"Added the late-change comment to {key}.")
        return

    for fname, title, shots in PAGES:
        existing = api.call("GET", f"/wiki/api/v2/spaces/{space_id}/pages?" + urllib.parse.urlencode({"title": title}))
        if existing.get("results"):
            print(f"Skipped page (exists): {title}")
            continue
        page = api.call("POST", "/wiki/api/v2/pages", {
            "spaceId": space_id, "status": "current", "title": title,
            "body": {"representation": "storage", "value": read("confluence_pages/" + fname)}})
        for s in shots:
            body, hdr = multipart(os.path.join(HERE, "screenshots", s))
            api.call("POST", f"/wiki/rest/api/content/{page['id']}/child/attachment", headers=hdr, raw=body)
        print(f"Created page: {title}  ({len(shots)} screenshots)")

    epic_key = find_issue(api, a.project_key, plan["epic"]["summary"])
    if epic_key:
        print(f"Skipped epic (exists): {epic_key}")
    else:
        epic_key = create_issue(api, a.project_key, "Epic", plan["epic"]["summary"], plan["epic"]["description"])
        print(f"Created epic {epic_key}: {plan['epic']['summary']}")
    for c in plan["children"]:
        if find_issue(api, a.project_key, c["summary"]):
            print(f"Skipped {c['type']} (exists): {c['summary']}")
            continue
        key = create_issue(api, a.project_key, c["type"], c["summary"], c["description"], parent=epic_key)
        print(f"Created {c['type']} {key}: {c['summary']}")
    print("\nDone. Open Jira and Confluence in your browser and look around.")


if __name__ == "__main__":
    main()
