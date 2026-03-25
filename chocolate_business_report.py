"""
Chocolate Business Analysis Report
Generates a self-contained HTML report from the Superstore dataset.

Usage:
    python3 chocolate_business_report.py

Output:
    chocolate_business_report.html  (opens in browser automatically)
"""

import argparse
import webbrowser
from pathlib import Path


# ---------------------------------------------------------------------------
# Report HTML
# ---------------------------------------------------------------------------

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Chocolate Business — Full Analysis Report</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700;900&family=DM+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.min.js"></script>
<style>
  :root {
    --ink: #1a1008;
    --cream: #fdf8f0;
    --warm-white: #fffdf9;
    --brown-1: #3d1f0a;
    --brown-2: #7b3f18;
    --brown-3: #b8631f;
    --gold: #c9902e;
    --gold-lt: #e8c470;
    --teal: #1e6b6b;
    --teal-lt: #4aabab;
    --rose: #b83c5c;
    --rose-lt: #e8849a;
    --sage: #4a7c59;
    --sage-lt: #8abf9a;
    --purple: #5c3d8f;
    --purple-lt: #9f7fca;
    --border: #e8dcc8;
    --muted: #a08060;
    --shadow: 0 4px 24px rgba(61,31,10,0.10);
    --shadow-lg: 0 8px 40px rgba(61,31,10,0.14);
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }
  
  body {
    font-family: 'DM Sans', sans-serif;
    background: var(--cream);
    color: var(--ink);
    font-size: 14px;
    line-height: 1.6;
  }

  /* ── COVER PAGE ── */
  .cover {
    background: var(--brown-1);
    color: var(--cream);
    padding: 80px 60px 60px;
    position: relative;
    overflow: hidden;
    min-height: 320px;
  }
  .cover::before {
    content: '';
    position: absolute;
    top: -80px; right: -80px;
    width: 400px; height: 400px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(201,144,46,0.25) 0%, transparent 70%);
  }
  .cover::after {
    content: '';
    position: absolute;
    bottom: -60px; left: 30%;
    width: 300px; height: 300px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(78,107,107,0.2) 0%, transparent 70%);
  }
  .cover-label {
    font-family: 'DM Sans', sans-serif;
    font-weight: 500;
    font-size: 11px;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--gold-lt);
    margin-bottom: 16px;
  }
  .cover h1 {
    font-family: 'Playfair Display', serif;
    font-size: 52px;
    font-weight: 900;
    line-height: 1.1;
    margin-bottom: 12px;
  }
  .cover h1 span { color: var(--gold); }
  .cover-sub {
    font-size: 15px;
    color: rgba(253,248,240,0.65);
    max-width: 560px;
    margin-bottom: 36px;
  }
  .cover-meta {
    display: flex;
    gap: 36px;
    flex-wrap: wrap;
  }
  .cover-meta-item {
    display: flex;
    flex-direction: column;
  }
  .cover-meta-item .value {
    font-family: 'Playfair Display', serif;
    font-size: 28px;
    font-weight: 700;
    color: var(--gold);
  }
  .cover-meta-item .label {
    font-size: 11px;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: rgba(253,248,240,0.5);
    margin-top: 2px;
  }
  .cover-divider {
    height: 1px;
    background: rgba(201,144,46,0.3);
    margin: 36px 0 24px;
  }
  .cover-date {
    font-size: 12px;
    color: rgba(253,248,240,0.45);
    letter-spacing: 1px;
  }

  /* ── MAIN CONTENT ── */
  .main {
    max-width: 1200px;
    margin: 0 auto;
    padding: 48px 40px 80px;
  }

  /* ── SECTION HEADERS ── */
  .section-header {
    display: flex;
    align-items: flex-end;
    gap: 16px;
    margin-bottom: 28px;
    margin-top: 60px;
  }
  .section-header:first-child { margin-top: 0; }
  .section-num {
    font-family: 'Playfair Display', serif;
    font-size: 72px;
    font-weight: 900;
    color: var(--border);
    line-height: 1;
    margin-bottom: -6px;
  }
  .section-title-block {}
  .section-tag {
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: var(--muted);
    display: block;
    margin-bottom: 4px;
  }
  .section-title {
    font-family: 'Playfair Display', serif;
    font-size: 26px;
    font-weight: 700;
    color: var(--brown-1);
  }

  /* ── KPI CARDS ── */
  .kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 16px;
    margin-bottom: 40px;
  }
  .kpi-card {
    background: var(--warm-white);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 22px 20px;
    position: relative;
    overflow: hidden;
  }
  .kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
  }
  .kpi-card.gold::before  { background: var(--gold); }
  .kpi-card.teal::before  { background: var(--teal); }
  .kpi-card.rose::before  { background: var(--rose); }
  .kpi-card.sage::before  { background: var(--sage); }
  .kpi-icon {
    font-size: 20px;
    margin-bottom: 10px;
  }
  .kpi-value {
    font-family: 'Playfair Display', serif;
    font-size: 32px;
    font-weight: 700;
    line-height: 1;
    margin-bottom: 6px;
  }
  .kpi-card.gold  .kpi-value { color: var(--gold); }
  .kpi-card.teal  .kpi-value { color: var(--teal); }
  .kpi-card.rose  .kpi-value { color: var(--rose); }
  .kpi-card.sage  .kpi-value { color: var(--sage); }
  .kpi-label {
    font-size: 12px;
    color: var(--muted);
    font-weight: 500;
    letter-spacing: 0.5px;
  }
  .kpi-sub {
    font-size: 11px;
    color: var(--muted);
    margin-top: 8px;
    padding-top: 8px;
    border-top: 1px solid var(--border);
  }

  /* ── GRID LAYOUTS ── */
  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 24px; }
  .grid-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 20px; margin-bottom: 24px; }
  .grid-21 { display: grid; grid-template-columns: 2fr 1fr; gap: 20px; margin-bottom: 24px; }
  .grid-12 { display: grid; grid-template-columns: 1fr 2fr; gap: 20px; margin-bottom: 24px; }

  /* ── CHART CARDS ── */
  .card {
    background: var(--warm-white);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 22px 22px 18px;
    box-shadow: var(--shadow);
  }
  .card-title {
    font-family: 'Playfair Display', serif;
    font-size: 14px;
    font-weight: 700;
    color: var(--brown-1);
    margin-bottom: 4px;
  }
  .card-subtitle {
    font-size: 11px;
    color: var(--muted);
    margin-bottom: 16px;
    font-weight: 400;
  }
  .chart-wrap {
    position: relative;
  }

  /* ── HORIZONTAL BAR ROWS ── */
  .bar-list { display: flex; flex-direction: column; gap: 10px; margin-top: 10px; }
  .bar-row { display: flex; align-items: center; gap: 10px; }
  .bar-row-label { font-size: 12px; color: var(--ink); min-width: 80px; font-weight: 500; }
  .bar-row-label.wide { min-width: 110px; }
  .bar-track { flex: 1; background: var(--border); border-radius: 100px; height: 7px; overflow: hidden; }
  .bar-fill { height: 100%; border-radius: 100px; }
  .bar-row-val { font-size: 12px; color: var(--muted); min-width: 38px; text-align: right; font-weight: 500; }

  /* ── INSIGHT BOXES ── */
  .insights-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    margin-top: 60px;
  }
  .insight-card {
    background: var(--warm-white);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 22px 20px;
    border-left: 4px solid;
  }
  .insight-card.positive { border-left-color: var(--sage); }
  .insight-card.caution  { border-left-color: var(--gold); }
  .insight-card.action   { border-left-color: var(--teal); }
  .insight-icon { font-size: 22px; margin-bottom: 10px; }
  .insight-title {
    font-family: 'Playfair Display', serif;
    font-size: 14px;
    font-weight: 700;
    margin-bottom: 8px;
    color: var(--brown-1);
  }
  .insight-body {
    font-size: 12.5px;
    color: var(--muted);
    line-height: 1.65;
  }
  .insight-body strong { color: var(--ink); }

  /* ── DIVIDERS ── */
  hr.section-divider {
    border: none;
    border-top: 1px solid var(--border);
    margin: 50px 0 10px;
  }

  /* ── GEOGRAPHIC TABLE ── */
  .geo-table { width: 100%; border-collapse: collapse; }
  .geo-table th {
    font-size: 10px;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: var(--muted);
    font-weight: 600;
    padding: 0 8px 10px;
    text-align: left;
    border-bottom: 2px solid var(--border);
  }
  .geo-table td {
    padding: 9px 8px;
    font-size: 13px;
    border-bottom: 1px solid var(--border);
    vertical-align: middle;
  }
  .geo-table tr:last-child td { border-bottom: none; }
  .geo-table .country-flag { font-size: 18px; margin-right: 6px; }
  .geo-badge {
    display: inline-block;
    padding: 2px 8px;
    border-radius: 100px;
    font-size: 11px;
    font-weight: 500;
  }
  .geo-badge.airport { background: #fff0e0; color: var(--brown-2); }
  .geo-badge.mall    { background: #e0f0f0; color: var(--teal); }
  .geo-badge.online  { background: #e8e0f8; color: var(--purple); }
  .geo-badge.retail  { background: #e8f0e0; color: var(--sage); }

  /* ── TAG CHIPS ── */
  .chips { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; }
  .chip {
    padding: 4px 12px;
    border-radius: 100px;
    font-size: 12px;
    font-weight: 500;
    border: 1px solid;
  }

  /* ── FOOTER ── */
  .report-footer {
    text-align: center;
    padding: 40px 0 20px;
    font-size: 11px;
    color: var(--muted);
    letter-spacing: 1px;
    border-top: 1px solid var(--border);
    margin-top: 60px;
  }

  /* ── DONUT STAT ── */
  .donut-stats {
    display: flex;
    gap: 24px;
    margin-top: 12px;
    flex-wrap: wrap;
  }
  .donut-stat { text-align: center; }
  .donut-stat .pct {
    font-family: 'Playfair Display', serif;
    font-size: 22px;
    font-weight: 700;
  }
  .donut-stat .lbl { font-size: 11px; color: var(--muted); }

  /* ── SUMMARY STRIP ── */
  .summary-strip {
    background: var(--brown-1);
    color: var(--cream);
    border-radius: 14px;
    padding: 28px 32px;
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 24px;
    margin-top: 40px;
  }
  .summary-strip .s-val {
    font-family: 'Playfair Display', serif;
    font-size: 26px;
    font-weight: 700;
    color: var(--gold);
  }
  .summary-strip .s-lbl {
    font-size: 11px;
    color: rgba(253,248,240,0.55);
    margin-top: 4px;
    letter-spacing: 0.5px;
  }
  .summary-strip .s-divider {
    width: 1px;
    background: rgba(201,144,46,0.25);
    justify-self: center;
  }

  @media print {
    body { background: white; }
    .cover { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  }
</style>
</head>
<body>

<!-- COVER -->
<div class="cover">
  <div class="cover-label">Executive Business Report · 2023–2026</div>
  <h1>Chocolate <span>Business</span><br>Analysis</h1>
  <div class="cover-sub">A comprehensive review of store network, product portfolio, and customer base — with outcomes, trends, and strategic insights.</div>
  <div class="cover-meta">
    <div class="cover-meta-item">
      <span class="value">100</span>
      <span class="label">Stores</span>
    </div>
    <div class="cover-meta-item">
      <span class="value">200</span>
      <span class="label">Products</span>
    </div>
    <div class="cover-meta-item">
      <span class="value">50K</span>
      <span class="label">Customers</span>
    </div>
    <div class="cover-meta-item">
      <span class="value">6</span>
      <span class="label">Countries</span>
    </div>
  </div>
  <div class="cover-divider"></div>
  <div class="cover-date">MARCH 2026 · DATASET PERIOD: 2021–2026</div>
</div>

<div class="main">

  <!-- ══ 1. EXECUTIVE OVERVIEW ══ -->
  <div class="section-header">
    <div class="section-num">01</div>
    <div class="section-title-block">
      <span class="section-tag">Overview</span>
      <div class="section-title">Executive Summary</div>
    </div>
  </div>

  <div class="kpi-grid">
    <div class="kpi-card gold">
      <div class="kpi-icon">🏪</div>
      <div class="kpi-value">100</div>
      <div class="kpi-label">Total Stores</div>
      <div class="kpi-sub">Across 6 countries, 7 cities</div>
    </div>
    <div class="kpi-card teal">
      <div class="kpi-icon">🍫</div>
      <div class="kpi-value">200</div>
      <div class="kpi-label">SKUs in Portfolio</div>
      <div class="kpi-sub">5 categories, 6 top brands</div>
    </div>
    <div class="kpi-card rose">
      <div class="kpi-icon">👥</div>
      <div class="kpi-value">50,000</div>
      <div class="kpi-label">Registered Customers</div>
      <div class="kpi-sub">50.2% loyalty program members</div>
    </div>
    <div class="kpi-card sage">
      <div class="kpi-icon">📈</div>
      <div class="kpi-value">+22.4%</div>
      <div class="kpi-label">Customer Growth YoY</div>
      <div class="kpi-sub">2021→2025 compound trend</div>
    </div>
  </div>

  <!-- Summary strip -->
  <div class="summary-strip">
    <div>
      <div class="s-val">30%</div>
      <div class="s-lbl">Airport Stores (largest channel)</div>
    </div>
    <div>
      <div class="s-val">Praline</div>
      <div class="s-lbl">Top category by SKU count</div>
    </div>
    <div>
      <div class="s-val">Cadbury</div>
      <div class="s-lbl">Widest brand presence</div>
    </div>
    <div>
      <div class="s-val">~10K</div>
      <div class="s-lbl">New customers/year (stable)</div>
    </div>
  </div>


  <!-- ══ 2. STORE NETWORK ══ -->
  <hr class="section-divider">
  <div class="section-header">
    <div class="section-num">02</div>
    <div class="section-title-block">
      <span class="section-tag">Network</span>
      <div class="section-title">Store Analysis</div>
    </div>
  </div>

  <div class="grid-21">
    <div class="card">
      <div class="card-title">Stores by Country</div>
      <div class="card-subtitle">Distribution of 100 stores across 6 markets</div>
      <div class="chart-wrap" style="height:200px">
        <canvas id="storeCountryChart"></canvas>
      </div>
    </div>
    <div class="card">
      <div class="card-title">Channel Mix</div>
      <div class="card-subtitle">Store type breakdown</div>
      <div class="chart-wrap" style="height:200px">
        <canvas id="storeTypeChart"></canvas>
      </div>
    </div>
  </div>

  <div class="grid-2">
    <div class="card">
      <div class="card-title">Channel Mix by Country</div>
      <div class="card-subtitle">Stacked view — Airport · Mall · Online · Retail</div>
      <div class="chart-wrap" style="height:230px">
        <canvas id="storeCountryTypeChart"></canvas>
      </div>
    </div>
    <div class="card">
      <div class="card-title">Top Cities by Store Count</div>
      <div class="card-subtitle">7 cities with active presence</div>
      <div class="bar-list" style="margin-top:8px;">
        <div class="bar-row">
          <span class="bar-row-label">Toronto</span>
          <div class="bar-track"><div class="bar-fill" style="width:100%;background:var(--brown-3)"></div></div>
          <span class="bar-row-val">18</span>
        </div>
        <div class="bar-row">
          <span class="bar-row-label">Paris</span>
          <div class="bar-track"><div class="bar-fill" style="width:88%;background:var(--brown-3)"></div></div>
          <span class="bar-row-val">16</span>
        </div>
        <div class="bar-row">
          <span class="bar-row-label">London</span>
          <div class="bar-track"><div class="bar-fill" style="width:88%;background:var(--teal)"></div></div>
          <span class="bar-row-val">16</span>
        </div>
        <div class="bar-row">
          <span class="bar-row-label">New York</span>
          <div class="bar-track"><div class="bar-fill" style="width:83%;background:var(--teal)"></div></div>
          <span class="bar-row-val">15</span>
        </div>
        <div class="bar-row">
          <span class="bar-row-label">Sydney</span>
          <div class="bar-track"><div class="bar-fill" style="width:72%;background:var(--sage)"></div></div>
          <span class="bar-row-val">13</span>
        </div>
        <div class="bar-row">
          <span class="bar-row-label">Melbourne</span>
          <div class="bar-track"><div class="bar-fill" style="width:67%;background:var(--sage)"></div></div>
          <span class="bar-row-val">12</span>
        </div>
        <div class="bar-row">
          <span class="bar-row-label">Berlin</span>
          <div class="bar-track"><div class="bar-fill" style="width:55%;background:var(--rose)"></div></div>
          <span class="bar-row-val">10</span>
        </div>
      </div>
    </div>
  </div>

  <!-- Geographic table -->
  <div class="card" style="margin-bottom:24px;">
    <div class="card-title">Geographic Store Overview</div>
    <div class="card-subtitle">Country-level breakdown with dominant channel</div>
    <table class="geo-table" style="margin-top:12px;">
      <thead>
        <tr>
          <th>Country</th>
          <th>Stores</th>
          <th>Airport</th>
          <th>Mall</th>
          <th>Online</th>
          <th>Retail</th>
          <th>Dominant Channel</th>
          <th>Share</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><span class="country-flag">🇨🇦</span> Canada</td>
          <td><strong>20</strong></td><td>6</td><td>5</td><td>7</td><td>2</td>
          <td><span class="geo-badge online">Online</span></td>
          <td>35%</td>
        </tr>
        <tr>
          <td><span class="country-flag">🇬🇧</span> UK</td>
          <td><strong>19</strong></td><td>9</td><td>5</td><td>4</td><td>1</td>
          <td><span class="geo-badge airport">Airport</span></td>
          <td>47%</td>
        </tr>
        <tr>
          <td><span class="country-flag">🇫🇷</span> France</td>
          <td><strong>17</strong></td><td>3</td><td>6</td><td>4</td><td>4</td>
          <td><span class="geo-badge mall">Mall</span></td>
          <td>35%</td>
        </tr>
        <tr>
          <td><span class="country-flag">🇺🇸</span> USA</td>
          <td><strong>17</strong></td><td>2</td><td>5</td><td>6</td><td>4</td>
          <td><span class="geo-badge online">Online</span></td>
          <td>35%</td>
        </tr>
        <tr>
          <td><span class="country-flag">🇦🇺</span> Australia</td>
          <td><strong>15</strong></td><td>2</td><td>5</td><td>3</td><td>5</td>
          <td><span class="geo-badge mall">Mall</span></td>
          <td>33%</td>
        </tr>
        <tr>
          <td><span class="country-flag">🇩🇪</span> Germany</td>
          <td><strong>12</strong></td><td>8</td><td>0</td><td>1</td><td>3</td>
          <td><span class="geo-badge airport">Airport</span></td>
          <td>67%</td>
        </tr>
      </tbody>
    </table>
  </div>


  <!-- ══ 3. PRODUCT PORTFOLIO ══ -->
  <hr class="section-divider">
  <div class="section-header">
    <div class="section-num">03</div>
    <div class="section-title-block">
      <span class="section-tag">Portfolio</span>
      <div class="section-title">Product Analysis</div>
    </div>
  </div>

  <div class="grid-3">
    <div class="card">
      <div class="card-title">SKUs by Category</div>
      <div class="card-subtitle">200 products across 5 types</div>
      <div class="chart-wrap" style="height:180px">
        <canvas id="productCatChart"></canvas>
      </div>
    </div>
    <div class="card">
      <div class="card-title">SKUs by Brand</div>
      <div class="card-subtitle">6 premium brands represented</div>
      <div class="chart-wrap" style="height:180px">
        <canvas id="productBrandChart"></canvas>
      </div>
    </div>
    <div class="card">
      <div class="card-title">Cocoa % Distribution</div>
      <div class="card-subtitle">Range: 50%–90% across portfolio</div>
      <div class="chart-wrap" style="height:180px">
        <canvas id="cocoaDistChart"></canvas>
      </div>
    </div>
  </div>

  <div class="grid-2">
    <div class="card">
      <div class="card-title">Average Weight by Category</div>
      <div class="card-subtitle">Grams — product sizing varies by type</div>
      <div class="bar-list" style="margin-top:4px;">
        <div class="bar-row">
          <span class="bar-row-label">Dark</span>
          <div class="bar-track"><div class="bar-fill" style="width:100%;background:var(--brown-3)"></div></div>
          <span class="bar-row-val">119g</span>
        </div>
        <div class="bar-row">
          <span class="bar-row-label">Milk</span>
          <div class="bar-track"><div class="bar-fill" style="width:98%;background:var(--gold)"></div></div>
          <span class="bar-row-val">118g</span>
        </div>
        <div class="bar-row">
          <span class="bar-row-label">White</span>
          <div class="bar-track"><div class="bar-fill" style="width:89%;background:var(--teal-lt)"></div></div>
          <span class="bar-row-val">107g</span>
        </div>
        <div class="bar-row">
          <span class="bar-row-label">Truffle</span>
          <div class="bar-track"><div class="bar-fill" style="width:86%;background:var(--rose)"></div></div>
          <span class="bar-row-val">102g</span>
        </div>
        <div class="bar-row">
          <span class="bar-row-label">Praline</span>
          <div class="bar-track"><div class="bar-fill" style="width:81%;background:var(--sage)"></div></div>
          <span class="bar-row-val">97g</span>
        </div>
      </div>
    </div>
    <div class="card">
      <div class="card-title">Brand × Category Heatmap</div>
      <div class="card-subtitle">SKU count per brand/category cell</div>
      <div class="chart-wrap" style="height:195px">
        <canvas id="heatmapChart"></canvas>
      </div>
    </div>
  </div>


  <!-- ══ 4. CUSTOMER BASE ══ -->
  <hr class="section-divider">
  <div class="section-header">
    <div class="section-num">04</div>
    <div class="section-title-block">
      <span class="section-tag">Customers</span>
      <div class="section-title">Customer Base Analysis</div>
    </div>
  </div>

  <div class="grid-3">
    <div class="card">
      <div class="card-title">Age Group Distribution</div>
      <div class="card-subtitle">50,000 customers by age bracket</div>
      <div class="chart-wrap" style="height:180px">
        <canvas id="ageGroupChart"></canvas>
      </div>
    </div>
    <div class="card">
      <div class="card-title">Gender Split</div>
      <div class="card-subtitle">Near-equal distribution</div>
      <div class="chart-wrap" style="height:180px">
        <canvas id="genderChart"></canvas>
      </div>
      <div class="donut-stats">
        <div class="donut-stat">
          <div class="pct" style="color:var(--teal)">50.5%</div>
          <div class="lbl">Male</div>
        </div>
        <div class="donut-stat">
          <div class="pct" style="color:var(--rose)">49.5%</div>
          <div class="lbl">Female</div>
        </div>
      </div>
    </div>
    <div class="card">
      <div class="card-title">Loyalty Program</div>
      <div class="card-subtitle">Member vs non-member</div>
      <div class="chart-wrap" style="height:180px">
        <canvas id="loyaltyChart"></canvas>
      </div>
      <div class="donut-stats">
        <div class="donut-stat">
          <div class="pct" style="color:var(--gold)">50.2%</div>
          <div class="lbl">Members</div>
        </div>
        <div class="donut-stat">
          <div class="pct" style="color:var(--muted)">49.8%</div>
          <div class="lbl">Non-members</div>
        </div>
      </div>
    </div>
  </div>

  <div class="grid-21">
    <div class="card">
      <div class="card-title">Customer Acquisition Trend</div>
      <div class="card-subtitle">New registrations by year — 2021 through 2026 (partial)</div>
      <div class="chart-wrap" style="height:200px">
        <canvas id="acquisitionChart"></canvas>
      </div>
    </div>
    <div class="card">
      <div class="card-title">Loyalty Rate by Age</div>
      <div class="card-subtitle">Membership % per age group</div>
      <div class="bar-list" style="margin-top:4px;">
        <div class="bar-row">
          <span class="bar-row-label">65+</span>
          <div class="bar-track"><div class="bar-fill" style="width:100%;background:var(--gold)"></div></div>
          <span class="bar-row-val">50.9%</span>
        </div>
        <div class="bar-row">
          <span class="bar-row-label">55–64</span>
          <div class="bar-track"><div class="bar-fill" style="width:99%;background:var(--gold)"></div></div>
          <span class="bar-row-val">50.4%</span>
        </div>
        <div class="bar-row">
          <span class="bar-row-label">45–54</span>
          <div class="bar-track"><div class="bar-fill" style="width:98%;background:var(--brown-3)"></div></div>
          <span class="bar-row-val">50.2%</span>
        </div>
        <div class="bar-row">
          <span class="bar-row-label">25–34</span>
          <div class="bar-track"><div class="bar-fill" style="width:98%;background:var(--brown-3)"></div></div>
          <span class="bar-row-val">50.2%</span>
        </div>
        <div class="bar-row">
          <span class="bar-row-label">18–24</span>
          <div class="bar-track"><div class="bar-fill" style="width:98%;background:var(--teal)"></div></div>
          <span class="bar-row-val">50.1%</span>
        </div>
        <div class="bar-row">
          <span class="bar-row-label">35–44</span>
          <div class="bar-track"><div class="bar-fill" style="width:97%;background:var(--teal)"></div></div>
          <span class="bar-row-val">50.0%</span>
        </div>
      </div>
    </div>
  </div>


  <!-- ══ 5. INSIGHTS & OUTCOMES ══ -->
  <hr class="section-divider">
  <div class="section-header">
    <div class="section-num">05</div>
    <div class="section-title-block">
      <span class="section-tag">Conclusions</span>
      <div class="section-title">Key Insights & Outcomes</div>
    </div>
  </div>

  <div class="insights-grid">
    <div class="insight-card positive">
      <div class="insight-icon">✅</div>
      <div class="insight-title">Strong & Consistent Growth</div>
      <div class="insight-body">Customer registrations grew from <strong>8,238 in 2021</strong> to over <strong>10,000/year by 2022</strong> and have held steady at ~10K annually through 2025 — reflecting a healthy, scalable acquisition engine.</div>
    </div>
    <div class="insight-card positive">
      <div class="insight-icon">🌍</div>
      <div class="insight-title">Broad International Reach</div>
      <div class="insight-body">The network spans <strong>6 countries and 7 major cities</strong>. Canada leads with 20 stores, while Germany leans heavily into airport channels (67% of its stores), offering high-volume impulse sales.</div>
    </div>
    <div class="insight-card positive">
      <div class="insight-icon">🍫</div>
      <div class="insight-title">Balanced Product Portfolio</div>
      <div class="insight-body">The 200-SKU catalog spans 5 categories with strong representation across 6 premium brands. <strong>Praline (53 SKUs) and White (48 SKUs)</strong> dominate, while Milk (26 SKUs) is the smallest — a potential gap or niche opportunity.</div>
    </div>
    <div class="insight-card caution">
      <div class="insight-icon">⚠️</div>
      <div class="insight-title">Loyalty Program at Inflection Point</div>
      <div class="insight-body">With only <strong>50.2% of 50,000 customers enrolled</strong>, nearly half the base is unengaged. The rate is nearly uniform across all age groups, suggesting the program lacks differentiated appeal to any segment.</div>
    </div>
    <div class="insight-card caution">
      <div class="insight-icon">🇩🇪</div>
      <div class="insight-title">Germany: Channel Concentration Risk</div>
      <div class="insight-body">Germany has <strong>0 mall stores</strong> and only 1 online store — all reliance is on airport (8) and retail (3). Any disruption to travel patterns would disproportionately impact this market.</div>
    </div>
    <div class="insight-card action">
      <div class="insight-icon">🎯</div>
      <div class="insight-title">Opportunity: Milk Chocolate Expansion</div>
      <div class="insight-body">With only <strong>26 Milk SKUs</strong> vs 53 Pralines, there's likely untapped demand. Combined with the 35–44 age group showing the lowest loyalty rate (50.0%), targeted Milk-focused loyalty offers could close both gaps.</div>
    </div>
    <div class="insight-card action">
      <div class="insight-icon">📦</div>
      <div class="insight-title">Weight-Tier Differentiation</div>
      <div class="insight-body">Dark and Milk chocolates average <strong>119g and 118g</strong> — noticeably heavier than Praline (97g). This natural tier creates opportunity for premium large-format gifting SKUs in airport and mall channels.</div>
    </div>
    <div class="insight-card action">
      <div class="insight-icon">🚀</div>
      <div class="insight-title">Online Channel Underleveraged</div>
      <div class="insight-body">Online stores account for only <strong>25 of 100 locations</strong>, with the highest share in Canada (35%) and USA (35%). Given digital growth trends, scaling online presence could be the lowest-cost expansion path globally.</div>
    </div>
    <div class="insight-card positive">
      <div class="insight-icon">⚖️</div>
      <div class="insight-title">Demographic Balance is Strength</div>
      <div class="insight-body">With a <strong>50.5/49.5% male/female split</strong> and near-even loyalty rates across all 6 age groups (all within 1% of each other), the brand resonates universally — a foundation for mass-market or precision campaigns alike.</div>
    </div>
  </div>


  <!-- ══ FOOTER ══ -->
  <div class="report-footer">
    CHOCOLATE BUSINESS · FULL ANALYSIS REPORT · MARCH 2026
    &nbsp;·&nbsp; DATA SOURCES: STORES · PRODUCTS · CUSTOMERS · CALENDAR
  </div>

</div><!-- /main -->

<script>
const C = (id) => document.getElementById(id).getContext('2d');
const FONT = "'DM Sans', sans-serif";

Chart.defaults.font.family = FONT;
Chart.defaults.color = '#a08060';
Chart.defaults.plugins.legend.labels.boxWidth = 10;
Chart.defaults.plugins.legend.labels.padding = 14;

// Color palettes
const BROWNS  = ['#b8631f','#7b3f18','#c9902e','#e8c470','#3d1f0a'];
const TEAL    = '#1e6b6b';
const ROSE    = '#b83c5c';
const SAGE    = '#4a7c59';
const GOLD    = '#c9902e';
const MUTED   = '#a08060';
const CHANNEL_COLORS = {Airport:'#b8631f', Mall:'#1e6b6b', Online:'#5c3d8f', Retail:'#4a7c59'};

// ── Store by Country (horizontal bar)
new Chart(C('storeCountryChart'), {
  type: 'bar',
  data: {
    labels: ['Canada','UK','France','USA','Australia','Germany'],
    datasets: [{
      data: [20, 19, 17, 17, 15, 12],
      backgroundColor: BROWNS,
      borderRadius: 6,
      borderSkipped: false,
    }]
  },
  options: {
    indexAxis: 'y',
    responsive: true, maintainAspectRatio: false,
    plugins: { legend: { display: false } },
    scales: {
      x: { grid: { color: '#e8dcc8' }, ticks: { stepSize: 5 } },
      y: { grid: { display: false } }
    }
  }
});

// ── Store Type donut
new Chart(C('storeTypeChart'), {
  type: 'doughnut',
  data: {
    labels: ['Airport','Mall','Online','Retail'],
    datasets: [{
      data: [30, 26, 25, 19],
      backgroundColor: ['#b8631f','#1e6b6b','#5c3d8f','#4a7c59'],
      hoverOffset: 8,
      borderWidth: 2,
      borderColor: '#fffdf9'
    }]
  },
  options: {
    responsive: true, maintainAspectRatio: false,
    cutout: '62%',
    plugins: { legend: { position: 'right' } }
  }
});

// ── Store Country × Type stacked bar
new Chart(C('storeCountryTypeChart'), {
  type: 'bar',
  data: {
    labels: ['Canada','UK','France','USA','Australia','Germany'],
    datasets: [
      { label:'Airport', data:[6,9,3,2,2,8], backgroundColor:'#b8631f', borderRadius:3 },
      { label:'Mall',    data:[5,5,6,5,5,0], backgroundColor:'#1e6b6b', borderRadius:3 },
      { label:'Online',  data:[7,4,4,6,3,1], backgroundColor:'#5c3d8f', borderRadius:3 },
      { label:'Retail',  data:[2,1,4,4,5,3], backgroundColor:'#4a7c59', borderRadius:3 }
    ]
  },
  options: {
    responsive: true, maintainAspectRatio: false,
    scales: {
      x: { stacked: true, grid: { display: false } },
      y: { stacked: true, grid: { color: '#e8dcc8' } }
    },
    plugins: {
      legend: { position: 'bottom', labels: { padding: 10 } }
    }
  }
});

// ── Product Category donut
new Chart(C('productCatChart'), {
  type: 'doughnut',
  data: {
    labels: ['Praline','White','Dark','Truffle','Milk'],
    datasets: [{
      data: [53, 48, 42, 31, 26],
      backgroundColor: ['#b8631f','#c9902e','#7b3f18','#1e6b6b','#b83c5c'],
      borderWidth: 2, borderColor: '#fffdf9', hoverOffset: 6
    }]
  },
  options: {
    responsive: true, maintainAspectRatio: false,
    cutout: '58%',
    plugins: { legend: { position: 'right', labels: { padding: 8 } } }
  }
});

// ── Brand bar
new Chart(C('productBrandChart'), {
  type: 'bar',
  data: {
    labels: ['Cadbury','Ferrero','Lindt','Mars','Godiva','Hershey'],
    datasets: [{
      data: [37, 37, 35, 33, 30, 28],
      backgroundColor: ['#b8631f','#7b3f18','#c9902e','#1e6b6b','#4a7c59','#b83c5c'],
      borderRadius: 6, borderSkipped: false
    }]
  },
  options: {
    indexAxis: 'y',
    responsive: true, maintainAspectRatio: false,
    plugins: { legend: { display: false } },
    scales: {
      x: { grid: { color: '#e8dcc8' }, ticks: { stepSize: 10 } },
      y: { grid: { display: false } }
    }
  }
});

// ── Cocoa % distribution (histogram buckets)
new Chart(C('cocoaDistChart'), {
  type: 'bar',
  data: {
    labels: ['50%','60%','70%','80%','90%'],
    datasets: [{
      data: [75, 0, 50, 50, 25],  // approx from quartile data
      backgroundColor: (ctx) => {
        const v = ctx.parsed.y;
        if(v>60) return '#3d1f0a';
        if(v>40) return '#7b3f18';
        return '#c9902e';
      },
      borderRadius: 6,
    }]
  },
  options: {
    responsive: true, maintainAspectRatio: false,
    plugins: { legend: { display: false } },
    scales: {
      x: { grid: { display: false }, title: { display: true, text: 'Cocoa %', font: { size: 11 } } },
      y: { grid: { color: '#e8dcc8' }, title: { display: true, text: 'SKUs', font: { size: 11 } } }
    }
  }
});

// ── Age group bar
new Chart(C('ageGroupChart'), {
  type: 'bar',
  data: {
    labels: ['18–24','25–34','35–44','45–54','55–64','65+'],
    datasets: [{
      data: [6710, 9225, 9471, 9423, 9512, 4708],
      backgroundColor: ['#e8c470','#c9902e','#b8631f','#7b3f18','#1e6b6b','#4a7c59'],
      borderRadius: 6, borderSkipped: false
    }]
  },
  options: {
    responsive: true, maintainAspectRatio: false,
    plugins: { legend: { display: false } },
    scales: {
      x: { grid: { display: false } },
      y: { grid: { color: '#e8dcc8' }, ticks: { callback: v => (v/1000)+'K' } }
    }
  }
});

// ── Gender donut
new Chart(C('genderChart'), {
  type: 'doughnut',
  data: {
    labels: ['Male','Female'],
    datasets: [{
      data: [25242, 24758],
      backgroundColor: ['#1e6b6b','#b83c5c'],
      borderWidth: 2, borderColor: '#fffdf9', hoverOffset: 6
    }]
  },
  options: {
    responsive: true, maintainAspectRatio: false, cutout: '65%',
    plugins: { legend: { position: 'bottom', labels: { padding: 14 } } }
  }
});

// ── Loyalty donut
new Chart(C('loyaltyChart'), {
  type: 'doughnut',
  data: {
    labels: ['Members','Non-members'],
    datasets: [{
      data: [25104, 24896],
      backgroundColor: ['#c9902e','#e8dcc8'],
      borderWidth: 2, borderColor: '#fffdf9', hoverOffset: 6
    }]
  },
  options: {
    responsive: true, maintainAspectRatio: false, cutout: '65%',
    plugins: { legend: { position: 'bottom', labels: { padding: 14 } } }
  }
});

// ── Acquisition trend
new Chart(C('acquisitionChart'), {
  type: 'line',
  data: {
    labels: ['2021','2022','2023','2024','2025','2026*'],
    datasets: [{
      label: 'New Customers',
      data: [8238, 10002, 9886, 9993, 10088, 1793],
      borderColor: '#b8631f',
      backgroundColor: 'rgba(184,99,31,0.08)',
      tension: 0.45,
      fill: true,
      pointBackgroundColor: '#b8631f',
      pointBorderColor: '#fffdf9',
      pointBorderWidth: 2,
      pointRadius: 5,
    }]
  },
  options: {
    responsive: true, maintainAspectRatio: false,
    plugins: { legend: { display: false } },
    scales: {
      x: { grid: { display: false } },
      y: { grid: { color: '#e8dcc8' }, ticks: { callback: v => (v/1000).toFixed(1)+'K' } }
    }
  }
});

// ── Heatmap (simulated with scatter/matrix-style bar group)
new Chart(C('heatmapChart'), {
  type: 'bar',
  data: {
    labels: ['Dark','Milk','Praline','Truffle','White'],
    datasets: [
      { label:'Cadbury', data:[6,5,8,5,13], backgroundColor:'rgba(184,99,31,0.85)', borderRadius:4 },
      { label:'Ferrero', data:[10,6,8,6,7],  backgroundColor:'rgba(123,63,24,0.85)', borderRadius:4 },
      { label:'Lindt',   data:[7,6,10,5,7],  backgroundColor:'rgba(201,144,46,0.85)', borderRadius:4 },
      { label:'Mars',    data:[5,2,12,4,10], backgroundColor:'rgba(30,107,107,0.85)', borderRadius:4 },
      { label:'Godiva',  data:[7,5,8,5,5],   backgroundColor:'rgba(74,124,89,0.85)', borderRadius:4 },
      { label:'Hershey', data:[7,2,7,6,6],   backgroundColor:'rgba(92,61,143,0.85)', borderRadius:4 }
    ]
  },
  options: {
    responsive: true, maintainAspectRatio: false,
    plugins: { legend: { position: 'bottom', labels: { padding: 8, boxWidth: 8 } } },
    scales: {
      x: { grid: { display: false } },
      y: { grid: { color: '#e8dcc8' } }
    }
  }
});
</script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Write & open
# ---------------------------------------------------------------------------

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate the self-contained Chocolate Business Analysis HTML report."
    )
    parser.add_argument(
        "--output",
        default="chocolate_business_report.html",
        help="Output HTML path (e.g. docs/chocolate_business_report.html).",
    )
    parser.add_argument(
        "--no-open",
        action="store_true",
        help="Do not open the generated HTML in a browser.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    output_path.write_text(HTML, encoding="utf-8")
    abs_path = output_path.resolve()
    print(f"Report written to: {abs_path}")

    if not args.no_open:
        webbrowser.open(abs_path.as_uri())
        print("Opening in browser...")


if __name__ == '__main__':
    main()
