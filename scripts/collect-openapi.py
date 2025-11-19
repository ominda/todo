"""Collect OpenAPI specs from local services and save to docs/openapi/"""
from pathlib import Path
import urllib.request
import json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "openapi"
OUT.mkdir(parents=True, exist_ok=True)

# services and their local dev endpoints (adjust as needed)
SERVICES = {
    "user-service": "http://localhost:8001/openapi.json",
    "task-service": "http://localhost:8002/openapi.json",
    "project-service": "http://localhost:8003/openapi.json",
}


def fetch(url: str):
    with urllib.request.urlopen(url, timeout=5) as r:
        return r.read()


def main():
    for name, url in SERVICES.items():
        try:
            print(f"Fetching {name} from {url}...")
            data = fetch(url)
            parsed = json.loads(data)
            out = OUT / f"{name}.json"
            with out.open("w", encoding="utf8") as f:
                json.dump(parsed, f, indent=2)
            print(f"Saved {out}")
        except Exception as e:
            print(f"Failed to fetch {name}: {e}")


if __name__ == "__main__":
    main()
