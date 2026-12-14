"""Check that historical examples expose no active API operations."""
import json
from pathlib import Path

import yaml
from openapi_spec_validator import validate_spec

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "product.json").read_text())
spec = yaml.safe_load((root / "openapi.yaml").read_text())
validate_spec(spec)
assert manifest["status"] == "retired"
assert manifest["endpoints"] == {} and spec["paths"] == {}
assert manifest["landing_page"] is None and manifest["canonical_docs"] is None
assert manifest["products"]
for product in manifest["products"]:
    assert product["status"] == "retired" and product["available"] is False
for filename in ("README.md", "llms.txt"):
    assert "discontinued" in (root / filename).read_text().lower()
print("Retirement checks passed.")
