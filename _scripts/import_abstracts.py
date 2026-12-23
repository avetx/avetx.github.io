"""Populate publications.yml from arXiv's Atom API, or a downloaded Atom file."""
import json
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "_data/publications.yml"
original = path.read_text()
blocks = re.split(r"(?=^- id: )", original, flags=re.M)
field = re.compile(r"^  arxiv: ['\"]?(\d{4}\.\d{4,5})['\"]?$", re.M)
ids = field.findall(original)
if len(sys.argv) > 1:
    root = ET.parse(sys.argv[1]).getroot()
else:
    query = urllib.parse.urlencode({"id_list": ",".join(ids), "max_results": len(ids)})
    with urllib.request.urlopen("https://export.arxiv.org/api/query?" + query, timeout=60) as response:
        root = ET.parse(response).getroot()
ns = "{http://www.w3.org/2005/Atom}"
abstracts = {}
for entry in root.findall(ns + "entry"):
    identifier = re.sub(r"v\d+$", "", entry.findtext(ns + "id", "").rsplit("/", 1)[-1])
    summary = entry.findtext(ns + "summary", "").strip()
    if summary:
        abstracts[identifier] = summary
missing = set(ids) - abstracts.keys()
if missing:
    sys.exit("Incomplete arXiv response. Missing " + ", ".join(sorted(missing)))
for index, block in enumerate(blocks):
    match = field.search(block)
    if match:
        cleaned = re.sub(r"^  abstract: [^\n]*\n(?:    [^\n]*\n)*", "", block, flags=re.M)
        value = json.dumps(abstracts[match[1]], ensure_ascii=False)
        blocks[index] = field.sub(lambda m: m[0] + "\n  abstract: " + value, cleaned)
if path.read_text() != original:
    sys.exit("Bibliography changed during retrieval. Run again.")
temporary = path.with_suffix(".yml.tmp")
temporary.write_text("".join(blocks))
temporary.replace(path)
print(f"Stored {len(ids)} arXiv abstracts in {path.name}.")
