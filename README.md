# 🍫 Chocolate Business Analysis

> A self-contained business intelligence report built from retail data — covering store networks, product portfolios, and customer demographics across 6 countries.

![Report Preview](screenshot.png)

---

## How to Run

**Requirements:** Python 3.7 or higher. No third-party packages needed.

```bash
# 1. Clone the repository
git clone https://github.com/MikeWayne92/chocolate-business-analysis.git
cd chocolate-business-analysis

# 2. Run the script
python3 chocolate_business_report.py
```

The script will:
1. Write `chocolate_business_report.html` to the current directory
2. Automatically open the report in your default browser

> **Note:** If the browser doesn't open automatically, navigate to the output file manually and open it in any modern browser. An internet connection is required on first load to fetch Chart.js and Google Fonts from their CDNs.

---

## Overview

This project produces a fully interactive, single-file HTML report from five CSV datasets. It requires no web server, no database, and no third-party Python packages — just run the script and the report opens in your browser.

The report covers five analytical areas:

- **Executive Summary** — headline KPIs across stores, products, and customers
- **Store Network** — geographic distribution, channel mix (Airport · Mall · Online · Retail), and country-level breakdowns
- **Product Portfolio** — category and brand rankings, cocoa % distribution, weight tiers, and brand × category heatmap
- **Customer Base** — age groups, gender split, loyalty membership, and year-over-year acquisition trends
- **Key Insights** — 9 findings flagged as strengths, cautions, or action items

---

## Repository Structure

```
chocolate-business-analysis/
├── data/
│   ├── stores.csv
│   ├── products.csv
│   ├── customers.csv
│   └── calendar.csv
├── output/
│   └── chocolate_business_report.html   # pre-rendered sample
├── chocolate_business_report.py
├── screenshot.png
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Data

The data is sourced from the **[Chocolate Sales Dataset 2023–2024](https://www.kaggle.com/datasets/ssssws/chocolate-sales-dataset-2023-2024)** on Kaggle. The same retail fact/dimension CSVs are bundled here so the project stays self-contained.

**Note:** `sales.csv` is about **68 MB** (~1M transaction rows). Cloning or pulling may take longer than usual; if you hit GitHub size limits in another workflow, consider [Git LFS](https://git-lfs.github.com/) or downloading the heavy file from [the dataset page](https://www.kaggle.com/datasets/ssssws/chocolate-sales-dataset-2023-2024) separately.

| File | Rows | Description |
|------|------|-------------|
| `sales.csv` | ~1,000,000 | Line-level sales / transactions (largest file) |
| `stores.csv` | 100 | Store ID, name, city, country, type |
| `products.csv` | 200 | Product ID, name, brand, category, cocoa %, weight |
| `customers.csv` | 50,000 | Customer ID, age, gender, loyalty status, join date |
| `calendar.csv` | 731 | Date dimension covering 2023–2024 |

---

## Tech Stack

| Layer | Tool |
|-------|------|
| Report generation | Python 3 (standard library only) |
| Charts & visualizations | [Chart.js 4.4](https://www.chartjs.org/) via CDN |
| Typography | [Playfair Display + DM Sans](https://fonts.google.com/) via Google Fonts |
| Output format | Self-contained HTML — no build step required |

---

## Key Findings

- 📈 **Consistent growth** — customer registrations have held at ~10,000/year since 2022
- 🇩🇪 **Germany channel risk** — 67% of stores are airport-based with zero mall presence
- 🔒 **Loyalty ceiling** — membership is exactly ~50% across every demographic, suggesting the programme lacks differentiated appeal
- 🌐 **Online underleveraged** — only 25 of 100 stores are online, despite it being the lowest-cost expansion channel
- 🍫 **Milk chocolate gap** — only 26 Milk SKUs vs 53 Praline, a potential untapped category

---

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

---

*Dataset period: 2021–2026 · [@MikeWayne92](https://github.com/MikeWayne92)*
