"""Build the council page: python3 build.py <data.json> <out.html>"""
import json
import sys
from pathlib import Path

data_path, out_path = Path(sys.argv[1]), Path(sys.argv[2])
template = (Path(__file__).parent / "template.html").read_text(encoding="utf-8")
data = json.loads(data_path.read_text(encoding="utf-8"))  # fails loudly on invalid JSON
blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
out_path.write_text(template.replace("__COUNCIL_DATA__", blob), encoding="utf-8")
print(out_path)
