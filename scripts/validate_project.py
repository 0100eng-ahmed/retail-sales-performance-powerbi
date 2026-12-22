"""Static PBIP project validation (does not replace Power BI Desktop runtime validation)."""
from pathlib import Path
import json, re, sys

ROOT = Path(__file__).resolve().parents[1] / "powerbi" / "RetailSalesPerformance"
MODEL = ROOT / "RetailSalesPerformance.SemanticModel" / "definition"
REPORT = ROOT / "RetailSalesPerformance.Report" / "definition"

def unquote(value):
    value = value.strip()
    return value[1:-1] if value.startswith("'") and value.endswith("'") else value

tables = {}
for file in (MODEL / "tables").glob("*.tmdl"):
    text = file.read_text(encoding="utf-8")
    header = re.search(r"(?m)^table\\s+(.+)$", text)
    if not header:
        continue
    table = unquote(header.group(1))
    cols, measures = set(), set()
    for line in text.splitlines():
        cm = re.match(r"\\s*column\\s+(.+?)\\s*$", line)
        mm = re.match(r"\\s*measure\\s+(.+?)\\s*=", line)
        if cm: cols.add(unquote(cm.group(1)))
        if mm: measures.add(unquote(mm.group(1)))
    tables[table] = {"columns": cols, "measures": measures}

errors = []
json_files = list(ROOT.rglob("*.json"))
for file in json_files:
    try: json.loads(file.read_text(encoding="utf-8"))
    except Exception as exc: errors.append(f"Invalid JSON: {file}: {exc}")

visual_files = list((REPORT / "pages").glob("*/visuals/*/visual.json"))
for file in visual_files:
    obj = json.loads(file.read_text(encoding="utf-8"))
    state = obj.get("visual", {}).get("query", {}).get("queryState", {})
    for role in state.values():
        for projection in role.get("projections", []):
            field = projection.get("field", {})
            for kind in ("Measure", "Column"):
                node = field.get(kind)
                if not node: continue
                entity = node.get("Expression", {}).get("SourceRef", {}).get("Entity")
                prop = node.get("Property")
                if entity not in tables:
                    errors.append(f"{file}: unknown table {entity}")
                elif kind == "Measure" and prop not in tables[entity]["measures"]:
                    errors.append(f"{file}: unknown measure {entity}.{prop}")
                elif kind == "Column" and prop not in tables[entity]["columns"]:
                    errors.append(f"{file}: unknown column {entity}.{prop}")

required = {"FactSales","DimDate","DimCustomer","DimProduct","DimGeography","DimShipMode","_Measures"}
if set(tables) != required:
    errors.append(f"Table set mismatch: {sorted(tables)}")
rels = (MODEL / "relationships.tmdl").read_text(encoding="utf-8")
if rels.count("relationship ") != 5:
    errors.append("Expected five relationships.")
if "SourceFilePath" not in (MODEL / "expressions.tmdl").read_text(encoding="utf-8"):
    errors.append("SourceFilePath parameter missing.")

print(f"JSON files validated: {len(json_files)}")
print(f"Model tables found: {len(tables)}")
print(f"Report visuals validated: {len(visual_files)}")
if errors:
    print("ERRORS:\\n" + "\\n".join(errors))
    sys.exit(1)
print("PASS: static structure and report field references are consistent.")
