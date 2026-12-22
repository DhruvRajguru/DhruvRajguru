"""Profile a CSV file and export a JSON data-quality report."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import pandas as pd


def _json_safe(value: Any) -> Any:
    """Convert Pandas/NumPy scalar values to JSON-safe Python values."""
    if pd.isna(value):
        return None
    if hasattr(value, "item"):
        return value.item()
    return value


def profile_dataframe(frame: pd.DataFrame) -> dict[str, Any]:
    """Return structural, missingness, uniqueness, and numeric summaries."""
    columns: dict[str, Any] = {}

    for name in frame.columns:
        series = frame[name]
        examples = [_json_safe(value) for value in series.dropna().drop_duplicates().head(5).tolist()]
        item: dict[str, Any] = {
            "dtype": str(series.dtype),
            "missing_count": int(series.isna().sum()),
            "missing_percent": round(float(series.isna().mean() * 100), 2) if len(series) else 0.0,
            "unique_count": int(series.nunique(dropna=True)),
            "examples": examples,
        }

        if pd.api.types.is_numeric_dtype(series):
            numeric = series.dropna()
            item["numeric_summary"] = {
                "min": _json_safe(numeric.min()) if not numeric.empty else None,
                "max": _json_safe(numeric.max()) if not numeric.empty else None,
                "mean": _json_safe(numeric.mean()) if not numeric.empty else None,
                "median": _json_safe(numeric.median()) if not numeric.empty else None,
            }

        columns[str(name)] = item

    return {
        "dataset": {
            "row_count": int(len(frame)),
            "column_count": int(len(frame.columns)),
            "duplicate_row_count": int(frame.duplicated().sum()),
            "fully_empty_row_count": int(frame.isna().all(axis=1).sum()) if len(frame.columns) else int(len(frame)),
        },
        "columns": columns,
    }


def profile_csv(input_path: str | Path) -> dict[str, Any]:
    """Load a CSV and profile it."""
    path = Path(input_path)
    if not path.is_file():
        raise FileNotFoundError(f"Input CSV not found: {path}")
    frame = pd.read_csv(path)
    return profile_dataframe(frame)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a JSON data-quality profile for a CSV file.")
    parser.add_argument("input", help="Path to the input CSV file")
    parser.add_argument("--output", default="profile.json", help="Path for the JSON report (default: profile.json)")
    args = parser.parse_args()

    try:
        report = profile_csv(args.input)
    except (OSError, pd.errors.ParserError, UnicodeDecodeError) as exc:
        parser.error(str(exc))

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    print(f"Profile saved to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
