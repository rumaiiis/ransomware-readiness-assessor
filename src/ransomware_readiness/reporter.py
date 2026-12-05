"""HTML report generator with inline SVG charts."""

from __future__ import annotations

import html
import math
from datetime import datetime, timezone

from ransomware_readiness.frameworks import (
    map_cis_coverage,
    map_nist_coverage,
)
from ransomware_readiness.scoring import AssessmentScore, SCORE_LABELS


def _esc(text: str) -> str:
    return html.escape(str(text))


def _gauge_svg(percentage: float, size: int = 200) -> str:
    cx, cy = size // 2, size // 2
    r = size // 2 - 20
    circumference = 2 * math.pi * r
    offset = circumference * (1 - percentage / 100)

    if percentage >= 86:
        color = "#22c55e"
    elif percentage >= 71:
        color = "#3b82f6"
    elif percentage >= 51:
        color = "#f59e0b"
    elif percentage >= 26:
        color = "#f97316"
    else:
        color = "#ef4444"

    return f'''<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}">
  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#e5e7eb" stroke-width="12"/>
  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="12"
    stroke-dasharray="{circumference}" stroke-dashoffset="{offset}"
    stroke-linecap="round" transform="rotate(-90 {cx} {cy})"/>
  <text x="{cx}" y="{cy - 10}" text-anchor="middle" font-size="32" font-weight="bold" fill="{color}">{percentage:.0f}%</text>
  <text x="{cx}" y="{cy + 18}" text-anchor="middle" font-size="14" fill="#6b7280">Overall Score</text>
</svg>'''


def _radar_svg(category_scores, size: int = 300) -> str:
    cx, cy = size // 2, size // 2
    r = size // 2 - 40
    n = len(category_scores)
    if n == 0:
        return ""

    angle_step = 2 * math.pi / n
    lines = [f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}">']

    for ring in [0.25, 0.5, 0.75, 1.0]:
        points = []
        for i in range(n):
            angle = -math.pi / 2 + i * angle_step
            x = cx + r * ring * math.cos(angle)
            y = cy + r * ring * math.sin(angle)
            points.append(f"{x:.1f},{y:.1f}")
        lines.append(f'  <polygon points="{" ".join(points)}" fill="none" stroke="#e5e7eb" stroke-width="1"/>')

    for i in range(n):
        angle = -math.pi / 2 + i * angle_step
        x2 = cx + r * math.cos(angle)
        y2 = cy + r * math.sin(angle)
        lines.append(f'  <line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#e5e7eb" stroke-width="1"/>')

    data_points = []
    for i, cs in enumerate(category_scores):
        pct = cs.percentage / 100
        angle = -math.pi / 2 + i * angle_step
        x = cx + r * pct * math.cos(angle)
        y = cy + r * pct * math.sin(angle)
        data_points.append(f"{x:.1f},{y:.1f}")

    lines.append(f'  <polygon points="{" ".join(data_points)}" fill="rgba(59,130,246,0.2)" stroke="#3b82f6" stroke-width="2"/>')

    for i, cs in enumerate(category_scores):
        pct = cs.percentage / 100
        angle = -math.pi / 2 + i * angle_step
        x = cx + r * pct * math.cos(angle)
        y = cy + r * pct * math.sin(angle)
        lines.append(f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#3b82f6"/>')

        label_r = r + 20
        lx = cx + label_r * math.cos(angle)
        ly = cy + label_r * math.sin(angle)
        anchor = "middle"
        if math.cos(angle) > 0.3:
            anchor = "start"
        elif math.cos(angle) < -0.3:
            anchor = "end"
        short_name = cs.name.split("&")[0].strip() if "&" in cs.name else cs.name.split(" ")[0]
        lines.append(f'  <text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" font-size="11" fill="#374151">{_esc(short_name)}</text>')

    lines.append("</svg>")
    return "\n".join(lines)


def _bar_chart_svg(category_scores, width: int = 500, bar_height: int = 28) -> str:
    padding = 120
    chart_width = width - padding - 20
    total_height = len(category_scores) * (bar_height + 8) + 20

    lines = [f'<svg width="{width}" height="{total_height}" viewBox="0 0 {width} {total_height}">']
    for i, cs in enumerate(category_scores):
        y = i * (bar_height + 8) + 10
        pct = cs.percentage / 100
        bar_w = chart_width * pct

        if cs.percentage >= 86:
            color = "#22c55e"
        elif cs.percentage >= 71:
            color = "#3b82f6"
        elif cs.percentage >= 51:
            color = "#f59e0b"
        else:
            color = "#ef4444"

        short_name = cs.name[:16]
        lines.append(f'  <text x="{padding - 8}" y="{y + bar_height // 2 + 4}" text-anchor="end" font-size="12" fill="#374151">{_esc(short_name)}</text>')
        lines.append(f'  <rect x="{padding}" y="{y}" width="{chart_width}" height="{bar_height}" fill="#f3f4f6" rx="4"/>')
        lines.append(f'  <rect x="{padding}" y="{y}" width="{bar_w:.1f}" height="{bar_height}" fill="{color}" rx="4"/>')
        lines.append(f'  <text x="{padding + bar_w + 6:.1f}" y="{y + bar_height // 2 + 4}" font-size="12" font-weight="bold" fill="{color}">{cs.percentage:.0f}%</text>')

    lines.append("</svg>")
    return "\n".join(lines)


def _nist_heatmap_svg(nist_coverage, width: int = 500) -> str:
    functions = ["Identify", "Protect", "Detect", "Respond", "Recover"]
    cell_w = (width - 40) // len(functions)
    height = 80

    lines = [f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}">']
    for i, func in enumerate(functions):
        x = 20 + i * cell_w
        cov = nist_coverage.get(func)
        pct = cov.score_percentage if cov else 0

        if pct >= 80:
            color = "#22c55e"
        elif pct >= 60:
            color = "#3b82f6"
        elif pct >= 40:
            color = "#f59e0b"
        else:
            color = "#ef4444"

        lines.append(f'  <rect x="{x}" y="5" width="{cell_w - 4}" height="45" fill="{color}" rx="6" opacity="0.85"/>')
        lines.append(f'  <text x="{x + cell_w // 2 - 2}" y="32" text-anchor="middle" font-size="13" font-weight="bold" fill="white">{pct:.0f}%</text>')
        lines.append(f'  <text x="{x + cell_w // 2 - 2}" y="68" text-anchor="middle" font-size="11" fill="#374151">{func}</text>')

    lines.append("</svg>")
    return "\n".join(lines)


def generate_report(score: AssessmentScore, output_path: str) -> str:
    nist_cov = map_nist_coverage(score.category_scores)
    cis_cov = map_cis_coverage(score.category_scores)
    org = score.organization or "Organization"
    date = score.assessment_date or datetime.now(timezone.utc).strftime("%B %Y")

    gauge = _gauge_svg(score.overall_percentage)
    radar = _radar_svg(score.category_scores)
    bars = _bar_chart_svg(score.category_scores)
    nist_heatmap = _nist_heatmap_svg(nist_cov)

    checks_html = []
    for cs in score.category_scores:
        rows = []
        for check in cs.checks:
            if check.score == 3:
                badge_color = "#22c55e"
                badge_text = "Validated"
            elif check.score == 2:
                badge_color = "#3b82f6"
                badge_text = "Implemented"
            elif check.score == 1:
                badge_color = "#f59e0b"
                badge_text = "Partial"
            else:
                badge_color = "#ef4444"
                badge_text = "Missing"

            rows.append(f'''
        <tr>
          <td style="padding:8px 12px;border-bottom:1px solid #e5e7eb;font-weight:500;">{_esc(check.id)}</td>
          <td style="padding:8px 12px;border-bottom:1px solid #e5e7eb;">{_esc(check.title)}</td>
          <td style="padding:8px 12px;border-bottom:1px solid #e5e7eb;text-align:center;">
            <span style="background:{badge_color};color:white;padding:2px 10px;border-radius:12px;font-size:12px;">{badge_text}</span>
          </td>
          <td style="padding:8px 12px;border-bottom:1px solid #e5e7eb;font-size:13px;color:#6b7280;">{_esc(check.remediation) if check.score < 3 else "No action needed."}</td>
        </tr>''')

        checks_html.append(f'''
    <div style="margin-bottom:32px;">
      <h3 style="color:#1e40af;border-bottom:2px solid #dbeafe;padding-bottom:8px;">
        {_esc(cs.name)} -- {cs.percentage:.0f}% ({cs.maturity})
      </h3>
      <table style="width:100%;border-collapse:collapse;margin-top:12px;">
        <tr style="background:#f8fafc;">
          <th style="padding:8px 12px;text-align:left;font-size:13px;color:#6b7280;border-bottom:2px solid #e5e7eb;">ID</th>
          <th style="padding:8px 12px;text-align:left;font-size:13px;color:#6b7280;border-bottom:2px solid #e5e7eb;">Check</th>
          <th style="padding:8px 12px;text-align:center;font-size:13px;color:#6b7280;border-bottom:2px solid #e5e7eb;">Status</th>
          <th style="padding:8px 12px;text-align:left;font-size:13px;color:#6b7280;border-bottom:2px solid #e5e7eb;">Recommendation</th>
        </tr>
        {"".join(rows)}
      </table>
    </div>''')

    cis_rows = []
    for ctrl_num, cov in sorted(cis_cov.items()):
        pct = cov.score_percentage
        if pct >= 80:
            color = "#22c55e"
        elif pct >= 60:
            color = "#3b82f6"
        elif pct >= 40:
            color = "#f59e0b"
        else:
            color = "#ef4444"
        cis_rows.append(f'''
        <tr>
          <td style="padding:6px 12px;border-bottom:1px solid #e5e7eb;">CIS {ctrl_num}</td>
          <td style="padding:6px 12px;border-bottom:1px solid #e5e7eb;">{_esc(cov.control_name)}</td>
          <td style="padding:6px 12px;border-bottom:1px solid #e5e7eb;text-align:center;">{cov.implemented_checks}/{cov.total_checks}</td>
          <td style="padding:6px 12px;border-bottom:1px solid #e5e7eb;">
            <div style="background:#f3f4f6;border-radius:4px;height:16px;width:120px;display:inline-block;vertical-align:middle;">
              <div style="background:{color};border-radius:4px;height:16px;width:{pct * 1.2:.0f}px;"></div>
            </div>
            <span style="margin-left:8px;font-size:12px;color:{color};font-weight:bold;">{pct:.0f}%</span>
          </td>
        </tr>''')

    gaps = score.critical_gaps
    gap_rows = []
    for g in gaps[:10]:
        gap_rows.append(f'''
        <tr>
          <td style="padding:6px 12px;border-bottom:1px solid #fecaca;color:#dc2626;font-weight:500;">{_esc(g.id)}</td>
          <td style="padding:6px 12px;border-bottom:1px solid #fecaca;">{_esc(g.title)}</td>
          <td style="padding:6px 12px;border-bottom:1px solid #fecaca;font-size:13px;">{_esc(g.remediation)}</td>
        </tr>''')

    report_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Ransomware Readiness Assessment - {_esc(org)}</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 0; padding: 0; color: #1f2937; background: #f9fafb; }}
  .cover {{ background: linear-gradient(135deg, #1e3a5f 0%, #0f172a 100%); color: white; padding: 60px 40px; text-align: center; }}
  .cover h1 {{ font-size: 28px; margin-bottom: 8px; }}
  .cover p {{ font-size: 16px; opacity: 0.85; }}
  .container {{ max-width: 900px; margin: 0 auto; padding: 32px 24px; }}
  h2 {{ color: #1e3a5f; border-bottom: 3px solid #1e3a5f; padding-bottom: 8px; margin-top: 40px; }}
  .summary-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 24px; margin: 24px 0; }}
  .metric-card {{ background: white; border: 1px solid #e5e7eb; border-radius: 12px; padding: 20px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }}
  .metric-card .value {{ font-size: 36px; font-weight: bold; }}
  .metric-card .label {{ font-size: 14px; color: #6b7280; margin-top: 4px; }}
  table {{ font-size: 14px; }}
  @media print {{
    .cover {{ page-break-after: always; }}
    h2 {{ page-break-before: always; }}
    tr {{ page-break-inside: avoid; }}
  }}
</style>
</head>
<body>

<div class="cover">
  <p style="font-size:14px;text-transform:uppercase;letter-spacing:2px;opacity:0.7;">Ransomware Readiness Assessment</p>
  <h1>{_esc(org)}</h1>
  <p>{_esc(date)}</p>
  <p style="margin-top:24px;font-size:13px;opacity:0.6;">CONFIDENTIAL - For authorized recipients only</p>
</div>

<div class="container">

<h2>Executive Summary</h2>
<div class="summary-grid">
  <div class="metric-card">
    {gauge}
  </div>
  <div class="metric-card">
    <div class="value" style="color:#1e3a5f;">{score.maturity_level}</div>
    <div class="label">Maturity Level</div>
    <p style="font-size:13px;color:#6b7280;margin-top:12px;">{_esc(score.maturity_description)}</p>
  </div>
</div>

<div class="summary-grid">
  <div class="metric-card">
    <div class="value" style="color:#3b82f6;">{score.total_checks}</div>
    <div class="label">Total Checks Assessed</div>
  </div>
  <div class="metric-card">
    <div class="value" style="color:#22c55e;">{score.implemented_checks}</div>
    <div class="label">Checks Implemented</div>
  </div>
</div>

<div class="summary-grid">
  <div class="metric-card">
    <div class="value" style="color:#f59e0b;">{score.checks_by_score(1)}</div>
    <div class="label">Partially Implemented</div>
  </div>
  <div class="metric-card">
    <div class="value" style="color:#ef4444;">{score.checks_by_score(0)}</div>
    <div class="label">Not Implemented</div>
  </div>
</div>

<h2>Category Breakdown</h2>
<div style="display:flex;justify-content:space-around;flex-wrap:wrap;gap:24px;margin:24px 0;">
  <div>{radar}</div>
  <div>{bars}</div>
</div>

<h2>NIST CSF Coverage</h2>
<div style="background:white;border:1px solid #e5e7eb;border-radius:12px;padding:20px;margin:16px 0;">
  {nist_heatmap}
</div>

<h2>CIS Controls Coverage</h2>
<div style="background:white;border:1px solid #e5e7eb;border-radius:12px;padding:16px;margin:16px 0;">
  <table style="width:100%;border-collapse:collapse;">
    <tr style="background:#f8fafc;">
      <th style="padding:8px 12px;text-align:left;font-size:13px;color:#6b7280;border-bottom:2px solid #e5e7eb;">Control</th>
      <th style="padding:8px 12px;text-align:left;font-size:13px;color:#6b7280;border-bottom:2px solid #e5e7eb;">Name</th>
      <th style="padding:8px 12px;text-align:center;font-size:13px;color:#6b7280;border-bottom:2px solid #e5e7eb;">Coverage</th>
      <th style="padding:8px 12px;text-align:left;font-size:13px;color:#6b7280;border-bottom:2px solid #e5e7eb;">Score</th>
    </tr>
    {"".join(cis_rows)}
  </table>
</div>

{"<h2>Critical Gaps -- Remediation Roadmap</h2>" if gaps else ""}
{"<div style='background:#fef2f2;border:1px solid #fecaca;border-radius:12px;padding:16px;margin:16px 0;'>" if gaps else ""}
{"<p style='color:#dc2626;font-weight:600;margin-bottom:12px;'>High-risk checks with zero implementation -- address these first:</p>" if gaps else ""}
{"<table style='width:100%;border-collapse:collapse;'>" if gaps else ""}
{"".join(gap_rows)}
{"</table></div>" if gaps else ""}

<h2>Detailed Assessment</h2>
{"".join(checks_html)}

<div style="margin-top:48px;padding:24px;background:#f8fafc;border-radius:12px;text-align:center;color:#6b7280;font-size:13px;">
  <p>Generated by Ransomware Readiness Assessor v1.0</p>
  <p>{_esc(date)}</p>
</div>

</div>
</body>
</html>'''

    with open(output_path, "w") as f:
        f.write(report_html)

    return output_path
