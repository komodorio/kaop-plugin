import json
import math
import os
import sys
from html import escape
from pathlib import Path


def label(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Missing label")
    return escape(value)


def money(value):
    if value is None:
        return "—"
    if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
        raise ValueError("Invalid spend")
    return f"${value:,.2f}"


def meter(progress, prefix=""):
    if not progress or prefix + "done" not in progress:
        return "Unavailable"
    done, total = progress[prefix + "done"], progress[prefix + "total"]
    if any(type(v) is not int or v < 0 for v in (done, total)) or done > total:
        raise ValueError("Invalid progress")
    if not total:
        return "No total yet"
    return f'<strong>{done} / {total}</strong><progress value="{done}" max="{total}"></progress>'


def render(data):
    if data["status"]["action"] != "status":
        raise ValueError("Expected status response")
    status = data["status"]["result"]
    exp = status["experiment"]
    progress = status.get("measurement_progress")
    spend = status.get("spend") or {}
    warning = (
        " · Partial cost"
        if spend.get("unpriced_runs") or spend.get("unpriced_models")
        else ""
    )
    action = (status.get("next_action") or {}).get("text") or "No next action reported"
    history = "History unavailable"
    if "cycles" in data:
        if data["cycles"]["action"] != "cycles":
            raise ValueError("Expected cycles response")
        rows = {}
        kept = 0
        for item in data["cycles"]["result"]["items"]:
            cycle = item["round"]
            n = cycle["number"]
            if (
                type(n) is not int
                or n < 0
                or n in rows
                or cycle["program_id"] != exp["id"]
            ):
                raise ValueError("Invalid or unrelated cycle")
            state = cycle["status"]
            kept += state == "kept"
            color = {"kept": "mint", "failed": "amber", "measuring": "blue"}.get(
                state, ""
            )
            detail = (
                item.get("waiting_reason") or item.get("phase") or "No details reported"
            )
            rows[n] = (
                f'<details><summary>Cycle {n}<b class="{color}">{label(state).replace("_", " ")}</b></summary>{label(detail)}</details>'
            )
        history = f"{kept} kept · {len(rows)} recorded" + "".join(
            rows[n] for n in sorted(rows, reverse=True)
        )
    badge = "DEMO · " if data.get("demo") else ""
    return f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'">
<title>{badge}KAOP · RSI progress</title>
<style>
*{{box-sizing:border-box}}body{{background:#0c1321;color:#f3f6ff;font:16px/1.5 system-ui;margin:6vh auto;padding:0 5%;max-width:1060px;overflow-wrap:anywhere}}
header,small{{letter-spacing:.13em;text-transform:uppercase;font-weight:650;font-size:12px}}
.mint,header{{color:#62eac3}}.amber{{color:#ffb47d}}.blue{{color:#86bbff}}
h1{{font-size:clamp(30px,5vw,56px);letter-spacing:-.04em;margin:20px 0 0}}
p,small,details{{color:#aabbd1}}section{{display:grid;grid-template-columns:repeat(auto-fit,minmax(205px,1fr));gap:12px;margin:32px 0 12px}}
article,aside{{border:1px solid #304059;background:#151f32;padding:21px;border-radius:16px}}
aside{{background:#102b32;border-color:#225255}}strong,small,progress{{display:block}}strong{{font-size:26px;margin:10px 0}}
progress{{width:100%;accent-color:#50d7b3;height:12px}}summary{{cursor:pointer;color:white;padding:15px 0}}b{{float:right;color:#b5c4db}}
details{{border-top:1px solid #304059;margin-top:12px}}h2{{margin-bottom:4px}}
</style>
<header>{badge}KAOP &nbsp; / &nbsp; RSI snapshot · {label(exp["status"])}</header>
<h1>{label(exp["title"])}</h1>
<p>{label(exp["id"])} · Experiment updated {label(exp["updated_at"])}</p>
<section><article><small>Measurement</small>{meter(progress)}</article>
<article><small>Passes</small>{meter(progress, "passes_")}</article>
<article><small>Spend{warning}</small><strong>{money(spend.get("spent_usd"))}</strong>Budget {money(spend.get("budget_usd"))}</article></section>
<aside><small class="mint">Next action</small>{label(action)}</aside>
<h2>Cycle history</h2>{history}</html>"""


if __name__ == "__main__":
    try:
        source, target = sys.argv[1:]
        page = render(json.loads(Path(source).read_text(encoding="utf-8")))
        with open(
            target, "x", encoding="utf-8", opener=lambda p, f: os.open(p, f, 0o600)
        ) as output:
            output.write(page)
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
        OverflowError,
    ) as error:
        sys.exit(
            f"Check snapshot and use a new output path (report.py INPUT.json OUTPUT.html): {error}"
        )
