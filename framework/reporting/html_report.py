from __future__ import annotations

import html
import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


def _status_class(status: str) -> str:
    return {
        "passed": "passed",
        "failed": "failed",
        "skipped": "skipped",
        "flaky": "flaky",
    }.get(status.lower(), "unknown")


def generate_report(results_path: str | Path, output_path: str | Path) -> Path:
    results_path = Path(results_path)
    output_path = Path(output_path)
    data = json.loads(results_path.read_text(encoding="utf-8"))
    tests = data.get("tests", [])
    counts = Counter(test.get("status", "unknown") for test in tests)
    total = max(len(tests), 1)
    pass_rate = round((counts["passed"] / total) * 100, 1)
    rows = "\n".join(
        f"""
        <tr>
          <td>{html.escape(test.get("name", ""))}</td>
          <td>{html.escape(test.get("browser", ""))}</td>
          <td><span class="pill {_status_class(test.get("status", ""))}">{html.escape(test.get("status", ""))}</span></td>
          <td>{html.escape(str(test.get("duration", "")))}</td>
          <td>{html.escape(test.get("category", ""))}</td>
        </tr>
        """
        for test in tests
    )

    report = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Automation Report</title>
  <style>
    body {{ margin: 0; font-family: Arial, sans-serif; background: #f6f8fc; color: #172033; }}
    main {{ max-width: 1080px; margin: 0 auto; padding: 32px; }}
    header, section {{ background: #fff; border: 1px solid #dce3ee; border-radius: 8px; padding: 22px; margin-bottom: 18px; }}
    h1, h2 {{ margin: 0 0 10px; }}
    .grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }}
    .metric {{ border: 1px solid #dce3ee; border-radius: 8px; padding: 16px; }}
    .metric strong {{ display: block; font-size: 2rem; }}
    table {{ width: 100%; border-collapse: collapse; }}
    th, td {{ text-align: left; padding: 12px; border-bottom: 1px solid #e7edf5; }}
    th {{ color: #55657d; font-size: 0.82rem; text-transform: uppercase; }}
    .pill {{ display: inline-block; min-width: 72px; padding: 5px 8px; border-radius: 999px; text-align: center; font-weight: 700; }}
    .passed {{ background: #e6f6ee; color: #14754f; }}
    .failed {{ background: #fde8e5; color: #b83225; }}
    .skipped {{ background: #eef2f7; color: #536174; }}
    .flaky {{ background: #fff3d8; color: #98620f; }}
  </style>
</head>
<body>
  <main>
    <header>
      <p>Generated {datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}</p>
      <h1>Automation Report</h1>
      <p>Pass rate: <strong>{pass_rate}%</strong></p>
    </header>
    <section class="grid" aria-label="Summary">
      <div class="metric"><span>Total</span><strong>{len(tests)}</strong></div>
      <div class="metric"><span>Passed</span><strong>{counts["passed"]}</strong></div>
      <div class="metric"><span>Failed</span><strong>{counts["failed"]}</strong></div>
      <div class="metric"><span>Skipped</span><strong>{counts["skipped"]}</strong></div>
    </section>
    <section>
      <h2>Test Results</h2>
      <table>
        <thead>
          <tr><th>Name</th><th>Browser</th><th>Status</th><th>Duration</th><th>Category</th></tr>
        </thead>
        <tbody>{rows}</tbody>
      </table>
    </section>
  </main>
</body>
</html>"""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report, encoding="utf-8")
    return output_path


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: python -m framework.reporting.html_report <results.json> <report.html>")
        return 2
    generate_report(sys.argv[1], sys.argv[2])
    print(f"Report written to {sys.argv[2]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

