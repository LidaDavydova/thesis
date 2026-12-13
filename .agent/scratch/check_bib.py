#!/usr/bin/env python3
"""Check every entry in references.bib against CrossRef; report mismatches."""
import json, re, sys, time, unicodedata, urllib.parse, urllib.request

ROOT = "/home/hedg/Documents/thesis_template"
BIB = ROOT + "/references.bib"

def norm(s):
    s = re.sub(r"\\[a-zA-Z]+|[{}&\\]", " ", s)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()

def strip_braces(s):
    s = s.strip().strip(",").strip()
    if s.startswith("{") and s.endswith("}"):
        s = s[1:-1]
    return re.sub(r"\{([A-Za-z][A-Za-z-]*)\}", r"\1", s)

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "thesis-bib-check/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode()

def get_json(url):
    return json.loads(get(url))

entries, cur = [], None
for line in open(BIB):
    m = re.match(r"@(\w+)\{([^,]+),", line)
    if m:
        cur = {"kind": m.group(1), "key": m.group(2), "fields": {}}
        entries.append(cur)
        line = line[m.end():]
    if cur is None:
        continue
    m = re.match(r"\s*([-\w]+)\s*=\s*(.+?)\s*[},]?\s*$", line)
    if m:
        cur["fields"][m.group(1).lower()] = strip_braces(m.group(2))

keys = {l.strip() for l in open(ROOT + "/.agent/scratch/ch2keys.txt") if l.strip()}
for e in entries:
    f, key = e["fields"], e["key"]
    doi, title, year = f.get("doi", ""), f.get("title", ""), f.get("year", "")
    tag = f"{key} ({year})" + ("" if key in keys else " [not in ch2]")
    if not doi and f.get("eprint"):
        try:
            x = get(f"http://export.arxiv.org/api/query?id_list={f['eprint']}")
            t = re.search(r"<entry>.*?<title>\s*(.*?)\s*</title>", x, re.S)
            print(f"{tag}: eprint {f['eprint']} -> arXiv: {(t.group(1)[:60]) if t else 'NOT FOUND'}")
        except Exception as ex:
            print(f"{tag}: eprint {f['eprint']} -> arXiv check failed: {ex}")
        continue
    if not doi:
        try:
            q = urllib.parse.quote(title)
            d = get_json(f"https://api.crossref.org/works?query.bibliographic={q}&rows=3")
            cands = [(norm((it.get("title") or [""])[0]), it.get("DOI", ""),
                      (it.get("author") or [{}])[0].get("family", "?")) for it in d["message"]["items"]]
            btitle = norm(title)
            hit = next((c for c in cands if c[0][:40] == btitle[:40] or btitle[:40] in c[0]), None)
            if hit:
                print(f"{tag}: NO DOI in bib -> CrossRef has it: {hit[1]} ({hit[2]})")
            else:
                print(f"{tag}: NO DOI, no exact CrossRef hit; closest: {cands[0][1] if cands else 'none'}")
        except Exception as ex:
            print(f"{tag}: NO DOI, search failed: {ex}")
        continue
    try:
        data = get_json(f"https://api.crossref.org/works/{doi}")["message"]
    except Exception as ex:
        print(f"{tag}: DOI {doi} -> ERROR {ex}")
        time.sleep(1)
        continue
    ctitle = norm((data.get("title") or [""])[0])
    btitle = norm(title)
    cyear = ""
    for fld in ("published-print", "published", "issued"):
        if fld in data and data[fld].get("date-parts"):
            cyear = str(data[fld]["date-parts"][0][0])
            break
    cauth = (data.get("author") or [{}])[0].get("family", "?")
    issues = []
    if not (ctitle[:40] in btitle or btitle[:40] in ctitle):
        issues.append(f"TITLE mismatch: bib='{title[:60]}' crossref='{(data.get('title') or [''])[0][:60]}'")
    if year and cyear and year != cyear:
        issues.append(f"YEAR: bib={year} crossref={cyear}")
    print(f"{tag}: {'; '.join(issues) if issues else 'OK'}  [crossref: {(data.get('title') or [''])[0][:55]!r}, {cyear}, {cauth}]")
    time.sleep(0.4)
