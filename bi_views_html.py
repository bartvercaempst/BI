"""
HTML, CSS and JS view components for:
- 📄 BI Generator & PDF Export (IDENTICAL Word/PDF document layout, complete scrolling, full PDF generation)
- 🔍 PPGI Vergelijker & Audit Voorstellen (with diff comparisons and interactive 'Pas toe' actions)
- Master data inspection modal for cascading levels 1-4
"""

import json
import os
import base64

# Load base64 assets if available
ws_dir = os.path.dirname(os.path.abspath(__file__))
b64_path = os.path.join(ws_dir, 'extracted_b64.json')
DB_LOGO_B64 = ""
VERZAMELPUNT_B64 = ""
if os.path.exists(b64_path):
    try:
        with open(b64_path, 'r', encoding='utf-8') as f:
            b64_data = json.load(f)
            DB_LOGO_B64 = b64_data.get('db_logo', '')
            VERZAMELPUNT_B64 = b64_data.get('verzamelpunt', '')
    except Exception as e:
        pass

def get_bi_styles():
    return '''
    /* ======================================================== */
    /* TOP NAVIGATION TABS                                      */
    /* ======================================================== */
    .header-main-tabs {
      display: flex;
      align-items: center;
      gap: 6px;
      margin-left: 12px;
      margin-right: 12px;
      flex-shrink: 0;
    }
    .nav-tab-btn {
      background: #162032;
      color: #ffffff;
      border: 1.5px solid #475569;
      padding: 0 14px;
      height: 36px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 800;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 7px;
      transition: all 0.2s ease;
      white-space: nowrap;
    }
    .nav-tab-btn:hover {
      background: #25334d;
      color: #ffffff;
      border-color: #94a3b8;
    }
    .nav-tab-btn.active {
      background: #2563eb;
      color: #ffffff;
      border-color: #93c5fd;
      box-shadow: 0 0 14px rgba(37, 99, 235, 0.6);
    }
    .nav-tab-btn .tab-badge {
      background: #ef4444;
      color: white;
      font-size: 10px;
      font-weight: 800;
      padding: 2px 6px;
      border-radius: 10px;
      line-height: 1;
    }
    .nav-tab-btn.active .tab-badge {
      background: #ffffff;
      color: #2563eb;
    }

    /* Mobile Drawer Tab buttons */
    .drawer-view-selector {
      display: flex;
      flex-direction: column;
      gap: 8px;
      margin-bottom: 14px;
    }
    .drawer-tab-btn {
      background: #162032;
      color: #ffffff;
      border: 1.5px solid #475569;
      padding: 12px 14px;
      border-radius: 8px;
      font-size: 14px;
      font-weight: 800;
      text-align: left;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      transition: all 0.15s ease;
    }
    .drawer-tab-btn:hover {
      background: #25334d;
      color: #ffffff;
      border-color: #94a3b8;
    }
    .drawer-tab-btn.active {
      background: #2563eb;
      color: #ffffff;
      border-color: #93c5fd;
      box-shadow: 0 0 10px rgba(37, 99, 235, 0.45);
    }

    /* ======================================================== */
    /* VIEW CONTAINERS & SCROLL ARCHITECTURE                    */
    /* ======================================================== */
    .main-container {
      flex: 1 1 auto !important;
      display: flex !important;
      flex-direction: column !important;
      position: relative !important;
      overflow: hidden !important;
      min-height: 0 !important;
      height: calc(100vh - 60px) !important;
      width: 100% !important;
    }

    #mapView {
      width: 100%;
      height: 100%;
      display: flex;
      flex-direction: row;
      position: relative;
      overflow: hidden;
      flex: 1 1 auto;
      min-height: 0;
    }

    #biGeneratorView {
      width: 100%;
      height: 100%;
      flex: 1 1 auto;
      min-height: 0;
      max-height: 100%;
      display: none;
      flex-direction: column;
      overflow-y: scroll !important;
      -webkit-overflow-scrolling: touch;
      background: #0b1120;
      color: #0f172a;
      padding: 20px 24px 80px 24px;
      box-sizing: border-box;
    }

    #ppgiReviewView {
      width: 100%;
      height: 100%;
      flex: 1 1 auto;
      min-height: 0;
      max-height: 100%;
      display: none;
      flex-direction: column;
      overflow-y: scroll !important;
      -webkit-overflow-scrolling: touch;
      background: #0b1120;
      color: #f1f5f9;
      padding: 20px 24px 80px 24px;
      box-sizing: border-box;
    }

    /* ======================================================== */
    /* BI GENERATOR TOOLBAR & BREADCRUMBS                       */
    /* ======================================================== */
    .bi-top-toolbar {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      background: #0d1424;
      border: 2px solid #334155;
      padding: 12px 18px;
      border-radius: 10px;
      margin-bottom: 16px;
      box-shadow: 0 6px 18px rgba(0, 0, 0, 0.45);
      flex-shrink: 0;
    }
    .bi-selector-group {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
      flex: 1;
    }
    .bi-selector-label {
      font-size: 13px;
      font-weight: 900;
      color: #ffffff;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }
    .bi-select-dropdown {
      background: #131c2e;
      border: 2px solid #475569;
      color: #ffffff;
      padding: 8px 14px;
      border-radius: 6px;
      font-size: 13px;
      font-weight: 800;
      outline: none;
      cursor: pointer;
      min-width: 280px;
      max-width: 100%;
      transition: border-color 0.2s, box-shadow 0.2s;
    }
    .bi-select-dropdown:focus {
      border-color: #38bdf8;
      box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.35);
    }
    .bi-toolbar-actions {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }
    .btn-bi-primary {
      background: #2563eb;
      color: #ffffff;
      border: 1.5px solid #60a5fa;
      padding: 8px 14px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 800;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      box-shadow: 0 2px 8px rgba(37, 99, 235, 0.4);
      transition: all 0.2s;
    }
    .btn-bi-primary:hover {
      background: #1d4ed8;
      border-color: #93c5fd;
      transform: translateY(-1px);
    }
    .btn-bi-success {
      background: #059669;
      color: #ffffff;
      border: 1.5px solid #34d399;
      padding: 8px 14px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 800;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      box-shadow: 0 2px 8px rgba(5, 150, 105, 0.4);
      transition: all 0.2s;
    }
    .btn-bi-success:hover {
      background: #047857;
      border-color: #6ee7b7;
      transform: translateY(-1px);
    }
    .btn-bi-secondary {
      background: #1e293b;
      color: #ffffff;
      border: 1.5px solid #475569;
      padding: 8px 12px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 800;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 5px;
      transition: all 0.2s;
    }
    .btn-bi-secondary:hover {
      background: #334155;
      color: #ffffff;
      border-color: #94a3b8;
    }

    /* 5-Level Cascading Hierarchy Breadcrumbs */
    .bi-breadcrumbs-wrap {
      background: #0d1424;
      border: 2px solid #334155;
      padding: 10px 16px;
      border-radius: 10px;
      margin-bottom: 20px;
      flex-shrink: 0;
    }
    .bi-breadcrumbs-title {
      font-size: 11px;
      font-weight: 800;
      color: #ffffff;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      margin-bottom: 8px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }
    .bi-breadcrumbs-list {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }
    .bi-crumb-card {
      background: #131d31;
      border: 1.5px solid #475569;
      padding: 6px 10px;
      border-radius: 6px;
      cursor: pointer;
      transition: all 0.2s;
      display: flex;
      flex-direction: column;
      gap: 2px;
    }
    .bi-crumb-card:hover {
      border-color: #38bdf8;
      background: #1e2c45;
      transform: translateY(-1px);
    }
    .bi-crumb-level {
      font-size: 9px;
      font-weight: 800;
      color: #38bdf8;
      text-transform: uppercase;
    }
    .bi-crumb-name {
      font-size: 12px;
      font-weight: 800;
      color: #ffffff;
      display: flex;
      align-items: center;
      gap: 4px;
    }
    .bi-crumb-arrow {
      color: #94a3b8;
      font-weight: 900;
      font-size: 14px;
    }

    /* ======================================================== */
    /* IDENTICAL WORD / PDF DOCUMENT STYLING (HIGH CONTRAST)    */
    /* ======================================================== */
    .bi-doc-card {
      background: #ffffff;
      color: #000000;
      font-family: Arial, Helvetica, sans-serif !important;
      width: 100%;
      max-width: 860px;
      margin: 0 auto 50px auto;
      padding: 60px 70px;
      box-shadow: 0 16px 48px rgba(0, 0, 0, 0.55);
      border: 1.5px solid #cbd5e1;
      border-radius: 4px;
      box-sizing: border-box;
      line-height: 1.45;
      font-size: 10pt;
    }

    /* Cover Page */
    .bi-cover-page {
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      min-height: 700px;
      padding-bottom: 40px;
    }
    .bi-cover-top {
      display: flex;
      justify-content: flex-end;
      align-items: center;
    }
    .bi-cover-center {
      text-align: center;
      margin: 100px 0 80px 0;
    }
    .bi-cover-center h1 {
      font-family: Arial, sans-serif !important;
      font-size: 34pt !important;
      font-weight: bold !important;
      color: #000000 !important;
      margin: 0 0 16px 0 !important;
      letter-spacing: -0.5px;
    }
    .bi-cover-center h2 {
      font-family: Arial, sans-serif !important;
      font-size: 26pt !important;
      font-weight: bold !important;
      color: #000000 !important;
      margin: 0 0 16px 0 !important;
    }
    .bi-cover-center h3 {
      font-family: Arial, sans-serif !important;
      font-size: 16pt !important;
      font-weight: bold !important;
      color: #000000 !important;
      margin: 0 !important;
    }
    .bi-cover-bottom {
      border-top: 1.5px solid #1e293b;
      padding-top: 14px;
      display: flex;
      justify-content: space-between;
      font-size: 9pt;
      font-weight: 600;
      color: #1e293b;
    }

    /* Page Breaks */
    .bi-page-break {
      page-break-after: always;
      break-after: page;
      height: 1px;
      margin: 40px 0;
      border-bottom: 1px dashed #94a3b8;
    }

    /* Running Header in Document */
    .bi-running-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 2px solid #164e87;
      padding-bottom: 6px;
      margin-bottom: 24px;
      font-size: 8.5pt;
      font-weight: 600;
      color: #1e293b;
      font-family: Arial, sans-serif;
    }
    .bi-running-header-left {
      display: flex;
      align-items: center;
      gap: 6px;
      font-weight: bold;
      color: #000000;
    }

    /* Word Headings (High-Contrast Corporate Blue & Navy) */
    .bi-h1 {
      font-family: Arial, sans-serif !important;
      color: #164e87 !important;
      font-size: 15pt !important;
      font-weight: bold !important;
      margin-top: 28px !important;
      margin-bottom: 12px !important;
      border-bottom: 2.5px solid #164e87 !important;
      padding-bottom: 5px !important;
    }
    .bi-h2 {
      font-family: Arial, sans-serif !important;
      color: #164e87 !important;
      font-size: 12.5pt !important;
      font-weight: bold !important;
      margin-top: 20px !important;
      margin-bottom: 8px !important;
    }
    .bi-h3 {
      font-family: Arial, sans-serif !important;
      color: #0f2942 !important;
      font-size: 10.5pt !important;
      font-weight: bold !important;
      margin-top: 15px !important;
      margin-bottom: 6px !important;
    }

    .bi-p {
      font-family: Arial, sans-serif;
      font-size: 10pt;
      color: #000000;
      margin: 0 0 8px 0;
      line-height: 1.5;
    }
    .bi-p-small {
      font-size: 9pt;
      font-weight: 500;
      color: #1e293b;
      margin: 0 0 6px 0;
    }

    /* Word Tables (Crisp, High-Contrast Borders & Headers) */
    .bi-word-table {
      width: 100%;
      border-collapse: collapse;
      margin: 12px 0 18px 0;
      font-family: Arial, sans-serif;
      font-size: 9.5pt;
      color: #000000;
    }
    .bi-word-table th {
      background-color: #cbd5e1 !important;
      color: #0f172a !important;
      font-weight: 800 !important;
      border: 1.5px solid #334155 !important;
      border-bottom: 2.5px solid #0f172a !important;
      padding: 7px 10px !important;
      text-align: left;
    }
    .bi-word-table td {
      border: 1px solid #475569 !important;
      padding: 7px 10px !important;
      vertical-align: middle;
      color: #000000;
    }
    .bi-word-table .bg-grey {
      background-color: #cbd5e1 !important;
      font-weight: 800 !important;
      color: #0f172a !important;
      border: 1.5px solid #334155 !important;
    }
    .bi-word-table .header-group {
      background-color: #e2e8f0 !important;
      font-weight: 800 !important;
      color: #0f172a !important;
      padding: 7px 10px;
      border: 1.5px solid #334155 !important;
    }

    /* Left Color Bar in Contact Tables (High Saturation & Contrast) */
    .bi-bar-red {
      background-color: #b91c1c !important;
      width: 10px !important;
      min-width: 10px !important;
      max-width: 10px !important;
      padding: 0 !important;
    }
    .bi-bar-blue {
      background-color: #0284c7 !important;
      width: 10px !important;
      min-width: 10px !important;
      max-width: 10px !important;
      padding: 0 !important;
    }
    .bi-bar-emergency {
      background-color: #dc2626 !important;
      width: 10px !important;
      min-width: 10px !important;
      max-width: 10px !important;
      padding: 0 !important;
    }
    .bi-bar-grey {
      background-color: #475569 !important;
      width: 10px !important;
      min-width: 10px !important;
      max-width: 10px !important;
      padding: 0 !important;
    }

    /* Spooroverzicht Tabel (Strak binnen A4-marges; tekst in Bestemming & Opmerkingen wrapt netjes) */
    .bi-spoor-table {
      table-layout: fixed;
      width: 100%;
      max-width: 100%;
    }
    .bi-spoor-table th {
      padding: 6px 6px !important;
      font-size: 8.5pt !important;
      white-space: nowrap !important;
      vertical-align: middle !important;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .bi-spoor-table td {
      padding: 5px 6px !important;
      font-size: 8.5pt !important;
      white-space: normal !important;
      overflow-wrap: break-word;
      word-break: normal;
      line-height: 1.35;
      vertical-align: middle !important;
    }
    .bi-spoor-table th:first-child,
    .bi-spoor-table td:first-child {
      overflow: visible !important;
      text-overflow: clip !important;
      font-weight: 700;
    }
    .bi-spoor-table td:last-child {
      white-space: normal !important;
      overflow: visible !important;
      text-overflow: clip !important;
    }

    /* Spooroverzicht Badges (Word & PDF High Contrast) */
    .spoor-badge-elec-yes {
      background-color: #dcfce7 !important;
      color: #14532d !important;
      border: 1px solid #86efac !important;
      padding: 2px 6px;
      border-radius: 4px;
      font-weight: 800;
      font-size: 8.5pt;
      display: inline-block;
      white-space: nowrap;
      line-height: 1.2;
    }
    .spoor-badge-elec-no {
      background-color: #f1f5f9 !important;
      color: #334155 !important;
      border: 1px solid #cbd5e1 !important;
      padding: 2px 6px;
      border-radius: 4px;
      font-weight: 700;
      font-size: 8.5pt;
      display: inline-block;
      white-space: nowrap;
      line-height: 1.2;
    }
    .spoor-badge-elec-part {
      background-color: #fef3c7 !important;
      color: #78350f !important;
      border: 1px solid #fcd34d !important;
      padding: 2px 6px;
      border-radius: 4px;
      font-weight: 800;
      font-size: 8.5pt;
      display: inline-block;
      white-space: nowrap;
      line-height: 1.2;
    }
    .spoor-badge-helling-ok {
      background-color: #f0f9ff !important;
      color: #0369a1 !important;
      border: 1px solid #bae6fd !important;
      padding: 2px 6px;
      border-radius: 4px;
      font-weight: 700;
      font-size: 8.5pt;
      display: inline-block;
      white-space: nowrap;
      line-height: 1.2;
    }
    .spoor-badge-helling-warn {
      background-color: #fee2e2 !important;
      color: #991b1b !important;
      border: 1.5px solid #dc2626 !important;
      padding: 2px 6px;
      border-radius: 4px;
      font-weight: 900;
      font-size: 8.5pt;
      display: inline-block;
      white-space: nowrap;
      line-height: 1.2;
    }
    .spoor-badge-deadend-yes {
      background-color: #fef2f2 !important;
      color: #991b1b !important;
      border: 1px solid #fecaca !important;
      padding: 2px 6px;
      border-radius: 4px;
      font-weight: 800;
      font-size: 8.5pt;
      display: inline-block;
      white-space: nowrap;
      line-height: 1.2;
    }
    .spoor-badge-deadend-no {
      background-color: #f0fdf4 !important;
      color: #166534 !important;
      border: 1px solid #bbf7d0 !important;
      padding: 2px 6px;
      border-radius: 4px;
      font-weight: 700;
      font-size: 8.5pt;
      display: inline-block;
      white-space: nowrap;
      line-height: 1.2;
    }


    /* Stappen Tabel (Bedieningsstappen 7.4.2 & 7.4.4) */
    .bi-step-table {
      width: 100%;
      border-collapse: collapse;
      margin: 12px 0 18px 0;
      font-family: Arial, sans-serif;
      font-size: 9.5pt;
      color: #000000;
    }
    .bi-step-table th {
      background-color: #cbd5e1 !important;
      color: #0f172a !important;
      font-weight: 800 !important;
      border: 1.5px solid #334155 !important;
      border-bottom: 2.5px solid #0f172a !important;
      padding: 7px 10px;
      text-align: left;
    }
    .bi-step-table td {
      border: 1px solid #475569 !important;
      padding: 8px 10px;
      color: #000000;
      vertical-align: top;
    }
    .bi-step-num-cell {
      width: 70px;
      min-width: 70px;
      background-color: #e2e8f0 !important;
      font-weight: 900 !important;
      color: #0f172a !important;
      text-align: center;
      vertical-align: top;
      border-right: 2.5px solid #334155 !important;
    }

    /* Inhoudstafel List (Sharp Dots & Crisp Contrast) */
    .bi-toc-list {
      display: flex;
      flex-direction: column;
      gap: 6px;
      margin: 14px 0 24px 0;
      font-size: 9.5pt;
    }
    .bi-toc-item {
      display: flex;
      justify-content: space-between;
      color: #0f172a;
      text-decoration: none;
      transition: color 0.15s;
    }
    .bi-toc-item:hover {
      color: #164e87;
      text-decoration: underline;
    }
    .bi-toc-item.level-1 {
      font-weight: 800;
      color: #0f172a;
      border-bottom: 1.5px dotted #94a3b8;
      padding: 4px 0;
      margin-top: 4px;
    }
    .bi-toc-item.level-2 {
      padding-left: 20px;
      font-weight: 600;
      color: #1e293b;
    }
    .bi-toc-item.level-3 {
      padding-left: 38px;
      color: #334155;
      font-weight: 500;
    }

    /* Callout Note box (High Contrast Security/Attention Bar) */
    .bi-word-callout {
      border: 1px solid #94a3b8;
      border-left: 5px solid #164e87;
      background-color: #f8fafc;
      padding: 12px 16px;
      margin: 14px 0;
      font-size: 9.5pt;
      line-height: 1.55;
      color: #0f172a;
      border-radius: 0 4px 4px 0;
    }

    /* ======================================================== */
    /* PPGI REVIEWER VIEW STYLES                                */
    /* ======================================================== */
    .ppgi-audit-banner {
      background: #0d1424;
      border: 2px solid #334155;
      border-radius: 12px;
      padding: 20px 24px;
      margin-bottom: 20px;
      display: flex;
      flex-direction: column;
      gap: 16px;
      flex-shrink: 0;
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.35);
    }
    .ppgi-banner-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }
    .ppgi-banner-title h2 {
      font-size: 20px;
      font-weight: 900;
      color: #ffffff;
      margin-bottom: 4px;
    }
    .ppgi-banner-title p {
      font-size: 13px;
      color: #cbd5e1;
      font-weight: 600;
    }
    .ppgi-metrics-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
      gap: 12px;
    }
    .ppgi-metric-card {
      background: #131d31;
      border: 1.5px solid #334155;
      padding: 12px 16px;
      border-radius: 8px;
      text-align: center;
    }
    .ppgi-metric-val {
      font-size: 24px;
      font-weight: 900;
      color: #ffffff;
    }
    .ppgi-metric-label {
      font-size: 11px;
      font-weight: 800;
      color: #94a3b8;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }

    .ppgi-proposals-list {
      display: flex;
      flex-direction: column;
      gap: 18px;
    }
    .ppgi-proposal-card {
      background: #131d31;
      border: 1px solid #334155;
      border-radius: 12px;
      overflow: hidden;
      box-shadow: 0 4px 14px rgba(0, 0, 0, 0.2);
      transition: all 0.2s;
    }
    .ppgi-proposal-card.urgency-danger { border-left: 5px solid #ef4444; }
    .ppgi-proposal-card.urgency-warning { border-left: 5px solid #f59e0b; }
    .ppgi-proposal-card.urgency-info { border-left: 5px solid #38bdf8; }

    .ppgi-card-header {
      background: #1e293b;
      padding: 14px 18px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
      border-bottom: 1px solid #334155;
    }
    .ppgi-card-title-group {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }
    .ppgi-prop-id {
      background: #0f172a;
      border: 1px solid #475569;
      color: #38bdf8;
      font-family: monospace !important;
      font-size: 12px;
      font-weight: 800;
      padding: 3px 8px;
      border-radius: 4px;
    }
    .ppgi-prop-title {
      font-size: 15px;
      font-weight: 800;
      color: #f8fafc;
    }
    .badge-urgency {
      font-size: 11px;
      font-weight: 800;
      padding: 4px 10px;
      border-radius: 20px;
      letter-spacing: 0.5px;
    }
    .badge-urgency-danger { background: rgba(239, 68, 68, 0.2); color: #f87171; border: 1px solid #ef4444; }
    .badge-urgency-warning { background: rgba(245, 158, 11, 0.2); color: #fbbf24; border: 1px solid #f59e0b; }
    .badge-urgency-info { background: rgba(56, 189, 248, 0.2); color: #38bdf8; border: 1px solid #38bdf8; }

    .ppgi-card-body {
      padding: 16px 20px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }
    .ppgi-ref-badge-row {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
      font-size: 12px;
      color: #94a3b8;
    }
    .ppgi-ref-tag {
      background: #1e293b;
      padding: 3px 8px;
      border-radius: 4px;
      border: 1px solid #334155;
      font-weight: 700;
      color: #e2e8f0;
    }

    .ppgi-diff-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 14px;
    }
    @media (max-width: 768px) {
      .ppgi-diff-grid { grid-template-columns: 1fr; }
    }
    .ppgi-diff-box {
      border-radius: 8px;
      padding: 12px 14px;
      font-size: 13px;
      line-height: 1.5;
    }
    .ppgi-diff-current {
      background: rgba(239, 68, 68, 0.08);
      border: 1px solid rgba(239, 68, 68, 0.3);
      color: #fca5a5;
    }
    .ppgi-diff-proposed {
      background: rgba(16, 185, 129, 0.08);
      border: 1px solid rgba(16, 185, 129, 0.3);
      color: #86efac;
    }
    .ppgi-diff-label {
      font-size: 11px;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      margin-bottom: 6px;
      display: flex;
      align-items: center;
      gap: 5px;
    }
    .ppgi-diff-current .ppgi-diff-label { color: #f87171; }
    .ppgi-diff-proposed .ppgi-diff-label { color: #34d399; }

    .ppgi-rationale-box {
      background: #1e293b;
      border-left: 3px solid #38bdf8;
      padding: 10px 14px;
      border-radius: 0 6px 6px 0;
      font-size: 12px;
      color: #cbd5e1;
      line-height: 1.5;
    }

    .ppgi-card-footer {
      background: #182234;
      border-top: 1px solid #243247;
      padding: 12px 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
    }
    .btn-ppgi-apply {
      background: #2563eb;
      color: #ffffff;
      border: 1px solid #3b82f6;
      padding: 8px 16px;
      border-radius: 6px;
      font-size: 13px;
      font-weight: 800;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.2s;
    }
    .btn-ppgi-apply:hover { background: #1d4ed8; }
    .btn-ppgi-applied {
      background: rgba(16, 185, 129, 0.15);
      color: #34d399;
      border: 1px solid #10b981;
      padding: 8px 14px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 800;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      cursor: default;
    }


    /* ======================================================== */
    /* PPGI UPLOAD & AI VERGELIJKER WORKFLOW (GEIJKTE FLOW)     */
    /* ======================================================== */
    .ppgi-workflow-steps {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 10px;
      margin-top: 14px;
    }
    @media (max-width: 700px) {
      .ppgi-workflow-steps { grid-template-columns: 1fr; }
    }
    .ppgi-step-pill {
      background: #0f172a;
      border: 1px solid #334155;
      border-radius: 8px;
      padding: 10px 12px;
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 12px;
      color: #94a3b8;
    }
    .ppgi-step-pill.active {
      border-color: #38bdf8;
      background: rgba(56, 189, 248, 0.08);
      color: #f8fafc;
    }
    .ppgi-step-pill.done {
      border-color: #10b981;
      background: rgba(16, 185, 129, 0.08);
      color: #d1fae5;
    }
    .ppgi-step-num {
      width: 24px;
      height: 24px;
      border-radius: 50%;
      background: #1e293b;
      border: 1.5px solid #475569;
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 900;
      font-size: 11px;
      flex-shrink: 0;
    }
    .ppgi-step-pill.active .ppgi-step-num {
      background: #0284c7;
      border-color: #38bdf8;
      color: #ffffff;
    }
    .ppgi-step-pill.done .ppgi-step-num {
      background: #059669;
      border-color: #34d399;
      color: #ffffff;
    }

    .ppgi-upload-panel {
      background: #131c2e;
      border: 1.5px solid #243247;
      border-radius: 12px;
      padding: 20px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }
    .ppgi-scope-row {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 14px;
    }
    @media (max-width: 700px) {
      .ppgi-scope-row { grid-template-columns: 1fr; }
    }
    .ppgi-field-group {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }
    .ppgi-field-group label {
      font-size: 11.5px;
      font-weight: 800;
      color: #94a3b8;
      text-transform: uppercase;
      letter-spacing: 0.4px;
    }
    .ppgi-select {
      background: #0b1120;
      border: 1.5px solid #334155;
      color: #f1f5f9;
      padding: 9px 12px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 700;
      outline: none;
    }
    .ppgi-select:focus { border-color: #38bdf8; }

    .ppgi-dropzone {
      border: 2px dashed #334155;
      background: #0b1120;
      border-radius: 10px;
      padding: 22px 18px;
      text-align: center;
      cursor: pointer;
      transition: all 0.2s;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 6px;
    }
    .ppgi-dropzone:hover, .ppgi-dropzone.dragover {
      border-color: #38bdf8;
      background: rgba(56, 189, 248, 0.06);
    }
    .ppgi-dropzone.has-file {
      border-style: solid;
      border-color: #10b981;
      background: rgba(16, 185, 129, 0.06);
    }
    .ppgi-file-status {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 12px;
      background: #0f172a;
      border: 1px solid #243247;
      border-radius: 8px;
      padding: 12px 16px;
    }
    .ppgi-analysis-meta {
      background: #0f172a;
      border: 1px solid #334155;
      border-left: 4px solid #38bdf8;
      border-radius: 8px;
      padding: 12px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 10px;
      font-size: 12.5px;
      color: #cbd5e1;
    }
    .ppgi-target-chips {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      align-items: center;
      margin-top: 8px;
    }
    .ppgi-target-chip {
      background: rgba(56, 189, 248, 0.12);
      border: 1px solid rgba(56, 189, 248, 0.35);
      color: #7dd3fc;
      padding: 2px 8px;
      border-radius: 12px;
      font-size: 11px;
      font-weight: 700;
    }
    .btn-ppgi-dismiss {
      background: transparent;
      color: #94a3b8;
      border: 1px solid #334155;
      padding: 7px 12px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }
    .btn-ppgi-dismiss:hover { color: #f8fafc; border-color: #64748b; }

    /* ======================================================== */
    /* BI EDITOR & CONCEPT BALK (GEIJKTE BEWERK/PUBLICEER FLOW) */
    /* ======================================================== */
    .bi-draft-banner {
      max-width: 820px;
      width: 100%;
      margin: 0 auto 14px auto;
      background: rgba(245, 158, 11, 0.12);
      border: 1.5px solid #f59e0b;
      border-radius: 10px;
      padding: 12px 16px;
      display: none;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 12px;
      color: #fef3c7;
      font-size: 13px;
    }
    .bi-draft-banner.active { display: flex; }
    .bi-draft-badge {
      background: #f59e0b;
      color: #0f172a;
      font-size: 11px;
      font-weight: 900;
      padding: 1px 7px;
      border-radius: 10px;
      margin-left: 4px;
    }

    .bi-editor-panel {
      max-width: 820px;
      width: 100%;
      margin: 0 auto 18px auto;
      background: #131c2e;
      border: 1.5px solid #38bdf8;
      border-radius: 12px;
      overflow: hidden;
      display: none;
      box-shadow: 0 12px 32px rgba(0,0,0,0.45);
    }
    .bi-editor-panel.active { display: block; }
    .bi-editor-header {
      background: #0f172a;
      border-bottom: 1px solid #243247;
      padding: 14px 18px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 10px;
    }
    .bi-editor-header h3 {
      font-size: 15px;
      font-weight: 900;
      color: #f8fafc;
      margin: 0;
    }
    .bi-editor-tabs {
      display: flex;
      gap: 6px;
      padding: 10px 18px;
      background: #182234;
      border-bottom: 1px solid #243247;
      flex-wrap: wrap;
    }
    .bi-editor-tab {
      background: #0f172a;
      color: #94a3b8;
      border: 1px solid #334155;
      padding: 6px 12px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 800;
      cursor: pointer;
    }
    .bi-editor-tab.active {
      background: #0284c7;
      color: #ffffff;
      border-color: #38bdf8;
    }
    .bi-editor-body {
      padding: 18px;
      display: flex;
      flex-direction: column;
      gap: 14px;
      max-height: 55vh;
      overflow-y: auto;
    }
    .bi-editor-field {
      display: flex;
      flex-direction: column;
      gap: 5px;
    }
    .bi-editor-field label {
      font-size: 11.5px;
      font-weight: 800;
      color: #94a3b8;
      text-transform: uppercase;
    }
    .bi-editor-field input, .bi-editor-field textarea {
      background: #090d16;
      border: 1px solid #334155;
      color: #f1f5f9;
      padding: 8px 11px;
      border-radius: 6px;
      font-size: 13px;
      outline: none;
    }
    .bi-editor-field input:focus, .bi-editor-field textarea:focus {
      border-color: #38bdf8;
    }
    .bi-editor-item-card {
      background: #0f172a;
      border: 1px solid #243247;
      border-radius: 8px;
      padding: 10px 12px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .bi-editor-item-row {
      display: flex;
      gap: 8px;
      align-items: center;
    }
    .bi-editor-footer {
      background: #0f172a;
      border-top: 1px solid #243247;
      padding: 12px 18px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 10px;
    }

    /* Directe tekstbewerking in A4-document wanneer Bewerken actief is */
    .bi-doc-editing .bi-editable-block {
      outline: 1.5px dashed #38bdf8;
      outline-offset: 3px;
      border-radius: 4px;
      background: rgba(56, 189, 248, 0.06);
      cursor: text;
      transition: background 0.15s, outline-color 0.15s;
    }
    .bi-doc-editing .bi-editable-block:focus {
      outline: 2px solid #0284c7;
      background: rgba(56, 189, 248, 0.13);
    }

    .publish-diff-list {
      background: #0b1120;
      border: 1px solid #334155;
      border-radius: 8px;
      padding: 10px 12px;
      max-height: 150px;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 6px;
      margin-bottom: 12px;
    }
    .publish-diff-item {
      font-size: 12px;
      color: #86efac;
      display: flex;
      align-items: flex-start;
      gap: 6px;
      line-height: 1.4;
    }


    /* ======================================================== */
    /* V2 LIGHT ENTERPRISE UI THEME + SUBTLE DB CARGO TOUCH     */
    /* ======================================================== */
    :root {
      --db-red: #d9232e;
      --db-red-soft: rgba(217, 35, 46, 0.09);
      --ui-bg: linear-gradient(155deg, #f6f8fb 0%, #edf1f7 55%, #f4f6fa 100%);
      --ui-surface: rgba(255, 255, 255, 0.94);
      --ui-surface-solid: #ffffff;
      --ui-surface-muted: #f8fafc;
      --ui-border: rgba(15, 23, 42, 0.08);
      --ui-border-strong: rgba(15, 23, 42, 0.14);
      --ui-text: #0f172a;
      --ui-text-muted: #64748b;
      --ui-primary-grad: linear-gradient(135deg, #1e293b 0%, #334155 100%);
      --ui-shadow-sm: 0 4px 14px rgba(15, 23, 42, 0.05);
      --ui-shadow-md: 0 12px 34px rgba(15, 23, 42, 0.08);
    }

    .ui-ico {
      width: 17px;
      height: 17px;
      stroke: currentColor;
      fill: none;
      stroke-width: 1.75;
      stroke-linecap: round;
      stroke-linejoin: round;
      flex-shrink: 0;
    }
    .sdot {
      display: inline-block;
      width: 7px;
      height: 7px;
      border-radius: 50%;
      margin-right: 5px;
      vertical-align: middle;
    }
    .sdot-green { background: #10b981; }
    .sdot-red { background: #e11d48; }
    .sdot-amber { background: #f59e0b; }

    body {
      background: var(--ui-bg) !important;
      color: var(--ui-text) !important;
      font-size: 13px;
      font-weight: 400;
      -webkit-font-smoothing: antialiased;
      display: flex !important;
      flex-direction: row !important;
      height: 100vh !important;
      overflow: hidden !important;
    }

    /* Vertical Navigation Rail (Desktop > 900px) */
    header.app-rail {
      width: 68px !important;
      min-width: 68px !important;
      height: 100vh !important;
      padding: 14px 0 16px 0 !important;
      background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%) !important;
      border-right: 1px solid var(--ui-border) !important;
      border-bottom: none !important;
      border-top: 3px solid var(--db-red) !important;
      display: flex !important;
      flex-direction: column !important;
      align-items: center !important;
      justify-content: flex-start !important;
      gap: 6px !important;
      z-index: 1000;
      flex-shrink: 0;
    }
    header.app-rail .brand {
      display: flex !important;
      flex-direction: column !important;
      align-items: center !important;
      gap: 6px !important;
      margin: 0 !important;
    }
    header.app-rail .brand-titles { display: none !important; }
    header.app-rail .app-logo {
      width: 36px !important;
      height: 36px !important;
      padding: 0 !important;
      border-radius: 10px !important;
      background: linear-gradient(135deg, #d9232e 0%, #b81d26 100%) !important;
      color: #ffffff !important;
      font-size: 13px !important;
      font-weight: 700 !important;
      display: flex !important;
      align-items: center !important;
      justify-content: center !important;
      letter-spacing: 0.03em;
      box-shadow: 0 4px 12px rgba(217, 35, 46, 0.24) !important;
    }
    .rail-region-pill {
      font-size: 9.5px;
      font-weight: 700;
      color: #475569;
      background: #f1f5f9;
      border: 1px solid var(--ui-border);
      padding: 2px 7px;
      border-radius: 6px;
      letter-spacing: 0.05em;
    }
    header.app-rail .header-main-tabs {
      margin: 22px 0 0 0 !important;
      display: flex !important;
      flex-direction: column !important;
      align-items: center !important;
      gap: 8px !important;
      width: 100% !important;
    }
    header.app-rail .nav-tab-btn {
      width: 52px !important;
      height: auto !important;
      padding: 8px 2px !important;
      border-radius: 10px !important;
      background: transparent !important;
      border: 1px solid transparent !important;
      color: #64748b !important;
      display: flex !important;
      flex-direction: column !important;
      align-items: center !important;
      justify-content: center !important;
      gap: 4px !important;
      font-size: 10.5px !important;
      font-weight: 500 !important;
      position: relative !important;
      box-shadow: none !important;
      transition: all 0.16s ease !important;
    }
    header.app-rail .nav-tab-btn:hover {
      background: #f1f5f9 !important;
      color: #0f172a !important;
    }
    header.app-rail .nav-tab-btn.active {
      background: linear-gradient(135deg, #f1f5f9 0%, #fff1f2 100%) !important;
      color: #0f172a !important;
      font-weight: 600 !important;
      border-color: rgba(217, 35, 46, 0.22) !important;
      box-shadow: 0 2px 8px rgba(15, 23, 42, 0.05) !important;
    }
    header.app-rail .nav-tab-btn.active .ui-ico {
      stroke: var(--db-red) !important;
    }
    header.app-rail .tab-badge {
      position: absolute !important;
      top: 3px !important;
      right: 4px !important;
      min-width: 16px !important;
      height: 16px !important;
      padding: 0 4px !important;
      border-radius: 10px !important;
      background: var(--db-red) !important;
      color: #ffffff !important;
      font-size: 9.5px !important;
      font-weight: 600 !important;
      display: inline-flex !important;
      align-items: center !important;
      justify-content: center !important;
      margin: 0 !important;
    }
    .rail-footer-actions {
      margin-top: auto;
      display: flex;
      flex-direction: column;
      gap: 8px;
      align-items: center;
    }
    .rail-util-btn {
      width: 40px;
      height: 40px;
      border-radius: 10px;
      background: transparent;
      border: 1px solid transparent;
      color: #64748b;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.15s;
    }
    .rail-util-btn:hover {
      background: #f1f5f9;
      color: #0f172a;
      border-color: var(--ui-border);
    }

    /* Main Container fills remaining width */
    .main-container {
      flex: 1 !important;
      height: 100vh !important;
      min-width: 0 !important;
      position: relative !important;
      background: var(--ui-bg) !important;
    }

    /* ======================================================== */
    /* SCREEN 1: KAART (LIGHT FLOATING OVERLAYS)                */
    /* ======================================================== */
    .map-float-zones {
      position: absolute !important;
      top: 16px !important;
      left: 356px !important;
      z-index: 820 !important;
      background: rgba(255, 255, 255, 0.92) !important;
      backdrop-filter: blur(14px);
      border: 1px solid var(--ui-border) !important;
      border-radius: 12px !important;
      padding: 4px !important;
      display: flex !important;
      gap: 3px !important;
      box-shadow: var(--ui-shadow-sm) !important;
    }
    .map-float-layers {
      position: absolute !important;
      bottom: 18px !important;
      right: 18px !important;
      z-index: 820 !important;
      display: flex !important;
      gap: 6px !important;
      align-items: center !important;
    }
    .hub-btn, .btn-header-action, .layer-opt {
      background: transparent !important;
      color: #475569 !important;
      border: 1px solid transparent !important;
      font-size: 12px !important;
      font-weight: 500 !important;
      padding: 5px 11px !important;
      border-radius: 8px !important;
      height: 30px !important;
    }
    .hub-btn:hover, .btn-header-action:hover, .layer-opt:hover {
      background: #f1f5f9 !important;
      color: #0f172a !important;
    }
    .hub-btn.active, .layer-opt.active {
      background: #1e293b !important;
      color: #ffffff !important;
      font-weight: 600 !important;
    }
    .hub-btn-gps {
      background: #eff6ff !important;
      color: #1d4ed8 !important;
      border-color: rgba(37, 99, 235, 0.16) !important;
      font-weight: 600 !important;
    }
    .map-float-layers .layer-selector,
    .map-float-layers .btn-header-action {
      background: rgba(255, 255, 255, 0.92) !important;
      backdrop-filter: blur(12px);
      border: 1px solid var(--ui-border) !important;
      box-shadow: var(--ui-shadow-sm) !important;
      border-radius: 10px !important;
      padding: 3px !important;
    }
    .map-float-layers .btn-header-action {
      padding: 0 12px !important;
      height: 34px !important;
    }
    .map-float-layers .btn-header-action.active {
      background: #1e293b !important;
      color: #ffffff !important;
      border-color: transparent !important;
    }

    /* Sidebar on Map (Floating Light Glass Card) */
    .sidebar {
      position: absolute !important;
      top: 16px !important;
      left: 16px !important;
      bottom: 16px !important;
      width: 324px !important;
      height: auto !important;
      z-index: 820 !important;
      background: rgba(255, 255, 255, 0.94) !important;
      backdrop-filter: blur(18px);
      border: 1px solid var(--ui-border) !important;
      border-radius: 16px !important;
      box-shadow: var(--ui-shadow-md) !important;
      overflow: hidden !important;
    }
    .sidebar.collapsed {
      transform: translateX(-350px) !important;
    }
    .sidebar-header {
      background: transparent !important;
      border-bottom: 1px solid var(--ui-border) !important;
      padding: 12px !important;
    }
    .search-input {
      background: #f4f6fa !important;
      border: 1px solid var(--ui-border) !important;
      color: #0f172a !important;
      font-size: 12.5px !important;
      border-radius: 10px !important;
    }
    .search-input::placeholder { color: #94a3b8 !important; }
    .search-icon { color: #64748b !important; }
    .filter-chip {
      background: #f4f6fa !important;
      border: 1px solid transparent !important;
      color: #475569 !important;
      font-size: 11.5px !important;
      font-weight: 500 !important;
      border-radius: 8px !important;
      padding: 4px 9px !important;
    }
    .filter-chip.active {
      background: #1e293b !important;
      color: #ffffff !important;
      font-weight: 600 !important;
    }
    .sidebar-stats {
      background: #f8fafc !important;
      border-bottom: 1px solid var(--ui-border) !important;
      color: #64748b !important;
      font-size: 11px !important;
      font-weight: 500 !important;
    }
    .locations-list {
      padding: 8px !important;
      background: transparent !important;
    }
    .loc-card {
      background: transparent !important;
      border: 1px solid transparent !important;
      border-radius: 10px !important;
      padding: 9px 11px !important;
      margin-bottom: 3px !important;
      box-shadow: none !important;
    }
    .loc-card:hover {
      background: #f4f6fa !important;
      border-color: var(--ui-border) !important;
    }
    .loc-card.selected {
      background: linear-gradient(135deg, #f8fafc 0%, #fff1f2 100%) !important;
      border-color: rgba(217, 35, 46, 0.24) !important;
    }
    .loc-card-title {
      font-size: 13px !important;
      font-weight: 600 !important;
      color: #0f172a !important;
    }
    .loc-card-details, .loc-card-meta {
      font-size: 11.5px !important;
      color: #64748b !important;
    }
    .loc-card-aliases-tag {
      background: #f1f5f9 !important;
      color: #475569 !important;
      border-color: var(--ui-border) !important;
    }
    .loc-card-distance {
      background: #eff6ff !important;
      color: #1d4ed8 !important;
      border-color: rgba(37, 99, 235, 0.18) !important;
    }
    .badge-bi-yes {
      background: #ecfdf5 !important;
      color: #047857 !important;
      border: 1px solid #a7f3d0 !important;
      font-weight: 600 !important;
    }
    .badge-bi-no {
      background: #fff1f2 !important;
      color: #be123c !important;
      border: 1px solid #fecdd3 !important;
      font-weight: 600 !important;
    }
    .badge-bundel {
      background: #fffbeb !important;
      color: #b45309 !important;
      border: 1px solid #fde68a !important;
      font-weight: 600 !important;
    }
    .sidebar-toggle {
      background: #ffffff !important;
      border: 1px solid var(--ui-border-strong) !important;
      color: #334155 !important;
      box-shadow: var(--ui-shadow-sm) !important;
      left: 348px !important;
      top: 16px !important;
    }
    .btn-map-gps {
      background: #ffffff !important;
      border: 1px solid var(--ui-border-strong) !important;
      color: #1e293b !important;
      box-shadow: var(--ui-shadow-sm) !important;
      bottom: 62px !important;
      right: 18px !important;
    }
    .map-legend {
      background: rgba(255, 255, 255, 0.92) !important;
      border: 1px solid var(--ui-border) !important;
      color: #334155 !important;
      box-shadow: var(--ui-shadow-sm) !important;
      left: 356px !important;
      bottom: 18px !important;
    }

    /* Map Detail Overlay (Light Glass Sheet + DB Red Top Accent) */
    .detail-overlay, .gps-nearby-card {
      background: rgba(255, 255, 255, 0.96) !important;
      backdrop-filter: blur(20px);
      border: 1px solid var(--ui-border) !important;
      border-top: 3px solid var(--db-red) !important;
      color: #0f172a !important;
      box-shadow: var(--ui-shadow-md) !important;
      border-radius: 16px !important;
    }
    .detail-close {
      background: #f1f5f9 !important;
      color: #475569 !important;
      border: none !important;
    }
    .detail-title {
      color: #0f172a !important;
      font-size: 16.5px !important;
      font-weight: 600 !important;
      letter-spacing: -0.02em;
    }
    .detail-subtitle { color: #64748b !important; font-weight: 400 !important; }
    .detail-item {
      background: #f8fafc !important;
      border: 1px solid var(--ui-border) !important;
      border-radius: 10px !important;
    }
    .detail-item-label { color: #64748b !important; font-size: 10.5px !important; font-weight: 600 !important; }
    .detail-item-val { color: #0f172a !important; font-weight: 500 !important; }
    .detail-track-table th {
      background: #f1f5f9 !important;
      color: #475569 !important;
      border-color: #e2e8f0 !important;
    }
    .detail-track-table td {
      color: #0f172a !important;
      border-color: #e2e8f0 !important;
      background: #ffffff !important;
    }
    .detail-track-table tr:nth-child(even) td { background: #f8fafc !important; }
    #btnOpenBiFromDetail {
      background: var(--ui-primary-grad) !important;
      border: none !important;
      color: #ffffff !important;
      font-weight: 500 !important;
      border-radius: 10px !important;
      height: 40px !important;
      box-shadow: 0 4px 12px rgba(15, 23, 42, 0.16) !important;
    }
    .btn-action-secondary {
      background: #f8fafc !important;
      border: 1px solid var(--ui-border-strong) !important;
      color: #334155 !important;
      border-radius: 10px !important;
    }
    .admin-edit-accordion {
      background: #f8fafc !important;
      border: 1px solid var(--ui-border) !important;
    }
    .admin-edit-summary { color: #475569 !important; font-weight: 500 !important; }
    .alias-section, .edit-coord-box {
      background: #ffffff !important;
      border: 1px solid var(--ui-border) !important;
    }
    .alias-input, .merge-select, .coord-input {
      background: #f8fafc !important;
      border: 1px solid var(--ui-border-strong) !important;
      color: #0f172a !important;
    }
    .gps-nearby-item {
      background: #f8fafc !important;
      border: 1px solid var(--ui-border) !important;
      color: #0f172a !important;
    }
    .gps-nearby-name { color: #0f172a !important; }
    .gps-nearby-sub, .gps-nearby-type { color: #64748b !important; }

    /* ======================================================== */
    /* SCREEN 2: BI DOCUMENTEN (SPLIT OUTLINE + CLEAN CANVAS)   */
    /* ======================================================== */
    #biGeneratorView {
      background: var(--ui-bg) !important;
      padding: 0 !important;
      display: none;
      flex-direction: row !important;
      align-items: flex-start !important;
      overflow-y: auto !important;
      height: 100vh !important;
      width: 100% !important;
    }
    .bi-outline-sidebar {
      width: 248px;
      min-width: 248px;
      position: sticky;
      top: 0;
      height: 100vh;
      background: rgba(255, 255, 255, 0.86);
      backdrop-filter: blur(12px);
      border-right: 1px solid var(--ui-border);
      padding: 18px 14px;
      display: flex;
      flex-direction: column;
      gap: 18px;
      overflow-y: auto;
      flex-shrink: 0;
    }
    .bi-outline-label {
      font-size: 10.5px;
      font-weight: 600;
      color: #64748b;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 6px;
    }
    .bi-outline-toc {
      display: flex;
      flex-direction: column;
      gap: 2px;
    }
    .bi-outline-link {
      padding: 7px 10px;
      border-radius: 8px;
      font-size: 12.5px;
      font-weight: 500;
      color: #475569;
      text-decoration: none;
      cursor: pointer;
      border: none;
      background: transparent;
      text-align: left;
      transition: all 0.14s;
    }
    .bi-outline-link:hover {
      background: #f1f5f9;
      color: #0f172a;
    }
    .bi-outline-link.active {
      background: #ffffff;
      color: #0f172a;
      font-weight: 600;
      box-shadow: 0 2px 8px rgba(15, 23, 42, 0.06);
      border-left: 2.5px solid var(--db-red);
    }
    .bi-main-workspace {
      flex: 1;
      min-width: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      padding-bottom: 48px;
    }
    .bi-top-toolbar {
      position: sticky !important;
      top: 0 !important;
      z-index: 40 !important;
      width: 100% !important;
      max-width: none !important;
      margin: 0 0 18px 0 !important;
      padding: 12px 28px !important;
      border-radius: 0 !important;
      background: rgba(255, 255, 255, 0.88) !important;
      backdrop-filter: blur(14px);
      border: none !important;
      border-bottom: 1px solid var(--ui-border) !important;
      box-shadow: none !important;
      display: flex !important;
      align-items: center !important;
      justify-content: space-between !important;
      gap: 14px !important;
    }
    .bi-select-dropdown {
      width: 100% !important;
      min-width: 0 !important;
      background: #ffffff !important;
      border: 1px solid var(--ui-border-strong) !important;
      color: #0f172a !important;
      font-size: 12.5px !important;
      font-weight: 600 !important;
      padding: 8px 10px !important;
      border-radius: 9px !important;
    }
    .bi-breadcrumbs-wrap {
      background: transparent !important;
      border: none !important;
      box-shadow: none !important;
      padding: 0 !important;
      margin: 0 !important;
      max-width: none !important;
      width: auto !important;
    }
    .bi-breadcrumbs-title { display: none !important; }
    .bi-breadcrumbs-list {
      display: flex !important;
      align-items: center !important;
      gap: 6px !important;
      flex-wrap: wrap !important;
    }
    .bi-crumb-card {
      background: #f8fafc !important;
      border: 1px solid var(--ui-border) !important;
      border-radius: 7px !important;
      padding: 4px 9px !important;
      display: inline-flex !important;
      align-items: center !important;
      gap: 5px !important;
    }
    .bi-crumb-card:hover {
      background: #f1f5f9 !important;
      border-color: var(--ui-border-strong) !important;
    }
    .bi-crumb-level { display: none !important; }
    .bi-crumb-name {
      font-size: 12px !important;
      font-weight: 500 !important;
      color: #334155 !important;
    }
    .bi-crumb-arrow {
      color: #cbd5e1 !important;
      font-size: 11px !important;
    }

    /* Clean Buttons (Light Mode + Slate Primary) */
    .btn-bi-primary, .btn-ppgi-apply, .btn-modal-primary {
      background: var(--ui-primary-grad) !important;
      color: #ffffff !important;
      border: none !important;
      font-size: 12.5px !important;
      font-weight: 500 !important;
      padding: 8px 14px !important;
      border-radius: 8px !important;
      box-shadow: 0 3px 10px rgba(15, 23, 42, 0.14) !important;
    }
    .btn-bi-primary:hover, .btn-ppgi-apply:hover, .btn-modal-primary:hover {
      filter: brightness(1.1);
    }
    .btn-bi-secondary, .btn-bi-success, .btn-modal-action, .btn-ppgi-dismiss {
      background: #ffffff !important;
      color: #1e293b !important;
      border: 1px solid var(--ui-border-strong) !important;
      font-size: 12.5px !important;
      font-weight: 500 !important;
      padding: 7px 13px !important;
      border-radius: 8px !important;
      box-shadow: none !important;
    }
    .btn-bi-secondary:hover, .btn-bi-success:hover, .btn-modal-action:hover, .btn-ppgi-dismiss:hover {
      background: #f8fafc !important;
      border-color: rgba(15, 23, 42, 0.24) !important;
    }

    .bi-draft-banner {
      background: #fffbeb !important;
      border: 1px solid #fde68a !important;
      color: #92400e !important;
      box-shadow: var(--ui-shadow-sm) !important;
      border-radius: 10px !important;
    }
    .bi-editor-panel {
      background: #ffffff !important;
      border: 1px solid var(--ui-border-strong) !important;
      border-top: 3px solid var(--db-red) !important;
      box-shadow: var(--ui-shadow-md) !important;
    }
    .bi-editor-header, .bi-editor-tabs, .bi-editor-footer {
      background: #f8fafc !important;
      border-color: var(--ui-border) !important;
    }
    .bi-editor-header h3 { color: #0f172a !important; font-weight: 600 !important; }
    .bi-editor-tab {
      background: #ffffff !important;
      color: #475569 !important;
      border: 1px solid var(--ui-border) !important;
      font-weight: 500 !important;
      display: inline-flex !important;
      align-items: center !important;
      gap: 6px !important;
    }
    .bi-editor-tab.active {
      background: #1e293b !important;
      color: #ffffff !important;
      border-color: transparent !important;
    }
    .bi-tab-change-badge {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-width: 18px;
      height: 18px;
      padding: 0 5px;
      border-radius: 999px;
      font-size: 10.5px;
      font-weight: 700;
      background: #d9232e;
      color: #ffffff;
      line-height: 1;
    }
    .bi-editor-tab.active .bi-tab-change-badge {
      background: #f59e0b;
      color: #0f172a;
    }
    /* Concept-only highlights in BI document preview (verdwijnt automatisch na publiceren) */
    .bi-draft-hl {
      background: #fef9c3 !important;
      border-left: 3px solid #d97706 !important;
      padding: 4px 8px !important;
      border-radius: 4px !important;
      box-decoration-break: clone;
    }
    .bi-draft-hl-inline {
      background: #fef08a !important;
      padding: 1px 5px !important;
      border-radius: 3px !important;
      border-bottom: 2px solid #d97706 !important;
    }
    tr.bi-draft-hl-row td {
      background: #fef9c3 !important;
    }
    tr.bi-draft-hl-row td:first-child {
      border-left: 3px solid #d97706 !important;
    }
    .bi-draft-hl-tag {
      display: inline-block;
      margin-left: 6px;
      padding: 1px 6px;
      border-radius: 999px;
      font-size: 9px;
      font-weight: 700;
      letter-spacing: 0.04em;
      text-transform: uppercase;
      background: #f59e0b;
      color: #ffffff;
      vertical-align: middle;
    }
    .bi-editor-field label { color: #475569 !important; }
    .bi-editor-field input, .bi-editor-field textarea,
    .modal-input-group input, .modal-input-group textarea, .ppgi-select {
      background: #ffffff !important;
      border: 1px solid var(--ui-border-strong) !important;
      color: #0f172a !important;
      border-radius: 8px !important;
    }
    .bi-editor-item-card {
      background: #f8fafc !important;
      border: 1px solid var(--ui-border) !important;
    }
    .bi-editor-field.is-changed input,
    .bi-editor-field.is-changed textarea {
      background: #fef9c3 !important;
      border: 1.5px solid #d97706 !important;
      box-shadow: 0 0 0 3px rgba(245, 158, 11, 0.14) !important;
    }
    .bi-editor-item-card.is-changed {
      background: #fef9c3 !important;
      border: 1.5px solid #d97706 !important;
      border-left: 4px solid #d97706 !important;
    }
    .bi-editor-item-card.is-changed input,
    .bi-editor-item-card.is-changed textarea {
      background: #fffef5 !important;
      border-color: #f59e0b !important;
    }
    .bi-doc-card {
      border: 1px solid var(--ui-border) !important;
      border-radius: 12px !important;
      box-shadow: var(--ui-shadow-md) !important;
    }

    /* ======================================================== */
    /* SCREEN 3: PPGI MASTER-DETAIL WORKSPACE                   */
    /* ======================================================== */
    #ppgiReviewView {
      background: var(--ui-bg) !important;
      padding: 0 !important;
      display: none;
      flex-direction: column !important;
      height: 100vh !important;
      width: 100% !important;
      overflow: hidden !important;
    }
    .ppgi-topbar {
      min-height: 62px;
      padding: 10px 24px;
      background: rgba(255, 255, 255, 0.9);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--ui-border);
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 12px;
      flex-shrink: 0;
    }
    .ppgi-tb-left {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }
    .ppgi-tb-left h2 {
      font-size: 16.5px;
      font-weight: 600;
      color: #0f172a;
      letter-spacing: -0.02em;
      margin-right: 4px;
    }
    .ppgi-tb-right {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }
    /* 3-Step PPGI Workflow Bar: Uploaden > Vergelijken > Overzicht */
    .ppgi-stepper-bar {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 10px 24px;
      background: #f8fafc;
      border-bottom: 1px solid var(--ui-border);
      flex-shrink: 0;
      overflow-x: auto;
    }
    .ppgi-step-item {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 7px 14px;
      border-radius: 10px;
      border: 1px solid transparent;
      background: transparent;
      cursor: pointer;
      transition: all 0.15s ease;
      text-align: left;
      flex-shrink: 0;
    }
    .ppgi-step-item:hover {
      background: rgba(255, 255, 255, 0.8);
      border-color: var(--ui-border);
    }
    .ppgi-step-num {
      width: 24px;
      height: 24px;
      border-radius: 50%;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      font-size: 12px;
      font-weight: 700;
      background: #e2e8f0;
      color: #64748b;
      flex-shrink: 0;
      transition: all 0.15s ease;
    }
    .ppgi-step-text {
      display: flex;
      flex-direction: column;
      gap: 1px;
    }
    .ppgi-step-title {
      font-size: 12.5px;
      font-weight: 600;
      color: #64748b;
      line-height: 1.2;
    }
    .ppgi-step-sub {
      font-size: 11px;
      color: #94a3b8;
      line-height: 1.2;
      max-width: 220px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .ppgi-step-item.active {
      background: #ffffff;
      border-color: rgba(217, 35, 46, 0.28);
      box-shadow: 0 2px 8px rgba(15, 23, 42, 0.05);
    }
    .ppgi-step-item.active .ppgi-step-num {
      background: var(--db-red);
      color: #ffffff;
    }
    .ppgi-step-item.active .ppgi-step-title {
      color: #0f172a;
    }
    .ppgi-step-item.active .ppgi-step-sub {
      color: #475569;
    }
    .ppgi-step-item.done .ppgi-step-num {
      background: #059669;
      color: #ffffff;
    }
    .ppgi-step-item.done .ppgi-step-title {
      color: #047857;
    }
    .ppgi-step-item.done .ppgi-step-sub {
      color: #64748b;
    }
    .ppgi-step-arrow {
      color: #cbd5e1;
      font-size: 16px;
      font-weight: 600;
      user-select: none;
      flex-shrink: 0;
    }
    .ppgi-dropzone.compact {
      padding: 11px 16px !important;
      display: flex !important;
      flex-direction: row !important;
      align-items: center !important;
      justify-content: space-between !important;
      gap: 12px !important;
      text-align: left !important;
    }
    .ppgi-api-test-status {
      margin-top: 10px;
      padding: 10px 12px;
      border-radius: 8px;
      font-size: 12.5px;
      line-height: 1.45;
      display: none;
    }
    .ppgi-api-test-status.ok {
      display: block;
      background: #ecfdf5;
      border: 1px solid #a7f3d0;
      color: #065f46;
    }
    .ppgi-api-test-status.err {
      display: block;
      background: #fff1f2;
      border: 1px solid #fecdd3;
      color: #9f1239;
    }
    .ppgi-api-test-status.loading {
      display: block;
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      color: #475569;
    }
    /* Blurred Progress Overlay tijdens PPGI-vergelijking */
    .ppgi-progress-overlay {
      position: fixed;
      inset: 0;
      z-index: 9500;
      display: none;
      align-items: center;
      justify-content: center;
      background: rgba(248, 250, 252, 0.72);
      backdrop-filter: blur(8px);
      -webkit-backdrop-filter: blur(8px);
      padding: 20px;
    }
    .ppgi-progress-overlay.active {
      display: flex;
    }
    .ppgi-progress-card {
      width: 440px;
      max-width: 94vw;
      background: #ffffff;
      border: 1px solid rgba(15, 23, 42, 0.1);
      border-top: 3px solid var(--db-red);
      border-radius: 16px;
      padding: 28px 26px 24px 26px;
      box-shadow: 0 22px 55px rgba(15, 23, 42, 0.14);
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      gap: 14px;
    }
    .ppgi-spinner-ring {
      width: 46px;
      height: 46px;
      border-radius: 50%;
      border: 3.5px solid #f1f5f9;
      border-top-color: var(--db-red);
      animation: ppgiSpin 0.85s linear infinite;
    }
    @keyframes ppgiSpin {
      to { transform: rotate(360deg); }
    }
    .ppgi-progress-track {
      width: 100%;
      height: 7px;
      background: #f1f5f9;
      border-radius: 999px;
      overflow: hidden;
    }
    .ppgi-progress-fill {
      height: 100%;
      width: 10%;
      background: linear-gradient(90deg, var(--db-red), #ef4444);
      border-radius: 999px;
      transition: width 0.35s ease;
    }
    .ppgi-split-body {
      flex: 1;
      display: flex;
      min-height: 0;
      overflow: hidden;
    }
    .ppgi-wizard-pane {
      display: none;
      flex: 1;
      min-height: 0;
      overflow-y: auto;
    }
    .ppgi-wizard-pane.active {
      display: flex;
    }
    .ppgi-wizard-centered {
      flex-direction: column;
      align-items: center;
      padding: 32px 24px;
      gap: 18px;
    }
    .ppgi-wizard-card {
      width: 100%;
      max-width: 760px;
      background: #ffffff;
      border: 1px solid var(--ui-border);
      border-radius: 16px;
      padding: 26px 28px;
      box-shadow: var(--ui-shadow-sm);
      display: flex;
      flex-direction: column;
      gap: 18px;
    }
    .ppgi-wizard-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding-top: 16px;
      border-top: 1px solid var(--ui-border);
      flex-wrap: wrap;
    }
    .ppgi-master-col {
      width: 370px;
      min-width: 320px;
      background: rgba(255, 255, 255, 0.72);
      border-right: 1px solid var(--ui-border);
      display: flex;
      flex-direction: column;
      overflow-y: auto;
      padding: 14px;
      gap: 8px;
    }
    .ppgi-master-meta {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 11.5px;
      color: #64748b;
      padding: 2px 4px 8px 4px;
      border-bottom: 1px solid var(--ui-border);
      margin-bottom: 4px;
    }
    .ppgi-proposals-list {
      display: flex !important;
      flex-direction: column !important;
      gap: 6px !important;
      max-width: none !important;
      margin: 0 !important;
    }
    .ppgi-proposal-card {
      background: transparent !important;
      border: 1px solid transparent !important;
      border-radius: 11px !important;
      padding: 11px 13px !important;
      cursor: pointer;
      box-shadow: none !important;
      transition: all 0.14s ease !important;
    }
    .ppgi-proposal-card:hover {
      background: rgba(255, 255, 255, 0.85) !important;
      border-color: var(--ui-border) !important;
    }
    .ppgi-proposal-card.selected {
      background: #ffffff !important;
      border-color: rgba(15, 23, 42, 0.12) !important;
      border-left: 3px solid var(--db-red) !important;
      box-shadow: var(--ui-shadow-sm) !important;
    }
    .ppgi-detail-col {
      flex: 1;
      overflow-y: auto;
      padding: 24px 32px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }
    .ppgi-detail-card {
      background: #ffffff;
      border: 1px solid var(--ui-border);
      border-radius: 16px;
      padding: 24px 26px;
      box-shadow: var(--ui-shadow-sm);
      display: flex;
      flex-direction: column;
      gap: 16px;
      max-width: 860px;
    }
    .ppgi-dropzone {
      background: #ffffff !important;
      border: 1.5px dashed rgba(15, 23, 42, 0.18) !important;
      border-radius: 14px !important;
      padding: 18px !important;
      color: #475569 !important;
      max-width: 860px;
    }
    .ppgi-dropzone:hover, .ppgi-dropzone.dragover {
      border-color: var(--db-red) !important;
      background: #fffafa !important;
    }
    .ppgi-dropzone.has-file {
      border-style: solid !important;
      border-color: #10b981 !important;
      background: #f0fdf4 !important;
    }
    .ppgi-diff-current {
      background: #fff5f5 !important;
      border: 1px solid #fecdd3 !important;
      color: #881337 !important;
    }
    .ppgi-diff-proposed {
      background: #f0fdf4 !important;
      border: 1px solid #bbf7d0 !important;
      color: #065f46 !important;
    }
    .ppgi-diff-current .ppgi-diff-label { color: #be123c !important; }
    .ppgi-diff-proposed .ppgi-diff-label { color: #047857 !important; }
    .ppgi-rationale-box {
      background: #f8fafc !important;
      border-left: 3px solid #334155 !important;
      color: #475569 !important;
    }
    .badge-urgency-danger { background: #ffe4e6 !important; color: #be123c !important; border: 1px solid #fecdd3 !important; }
    .badge-urgency-warning { background: #fef3c7 !important; color: #b45309 !important; border: 1px solid #fde68a !important; }
    .badge-urgency-info { background: #eff6ff !important; color: #1d4ed8 !important; border: 1px solid #bfdbfe !important; }
    .ppgi-target-chip {
      background: #f1f5f9 !important;
      border: 1px solid var(--ui-border) !important;
      color: #1e293b !important;
    }

    /* Modals (Light Clean Style) */
    .modal-backdrop { background: rgba(15, 23, 42, 0.35) !important; backdrop-filter: blur(4px); }
    .modal-box {
      background: #ffffff !important;
      border: 1px solid var(--ui-border-strong) !important;
      border-top: 3px solid var(--db-red) !important;
      color: #0f172a !important;
      box-shadow: 0 20px 50px rgba(15, 23, 42, 0.16) !important;
      border-radius: 14px !important;
    }
    .modal-box h2 { color: #0f172a !important; border-bottom: 1px solid var(--ui-border) !important; font-weight: 600 !important; }
    .modal-body, .modal-body p { color: #334155 !important; }
    .modal-actions { background: #f8fafc !important; border-top: 1px solid var(--ui-border) !important; }
    .publish-diff-list { background: #f8fafc !important; border: 1px solid var(--ui-border) !important; }
    .publish-diff-item { color: #047857 !important; }


    /* Visual polish fixes (light legend text, soft meta pills, no zoom overlap) */
    .map-legend, .map-legend span, .legend-row, .legend-header-title {
      color: #334155 !important;
    }
    .loc-card-meta span {
      background: #f1f5f9 !important;
      color: #475569 !important;
      border: 1px solid rgba(15, 23, 42, 0.06) !important;
      font-weight: 500 !important;
    }
    .map-float-layers {
      right: 62px !important;
      bottom: 20px !important;
    }
    .btn-map-gps {
      right: 12px !important;
      bottom: 92px !important;
    }
    .sidebar-toggle {
      display: none !important;
    }


    /* ======================================================== */
    /* BI LIFECYCLE (OPMAAK -> WACHT OP QSHE -> ACTIEF)         */
    /* ======================================================== */
    .bi-pending-toggle-btn {
      width: 100%;
      margin-top: 8px;
      padding: 8px 10px;
      border-radius: 9px;
      background: #f8fafc;
      border: 1px solid var(--ui-border-strong);
      color: #334155;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      transition: all 0.15s;
    }
    .bi-pending-toggle-btn:hover {
      background: #f1f5f9;
      color: #0f172a;
    }
    .bi-pending-toggle-btn.open {
      background: #fff1f2;
      border-color: rgba(217, 35, 46, 0.25);
      color: #0f172a;
    }
    .bi-pending-count {
      font-size: 10.5px;
      font-weight: 600;
      background: #e2e8f0;
      color: #334155;
      padding: 1px 7px;
      border-radius: 10px;
    }
    .bi-pending-drawer {
      display: none;
      flex-direction: column;
      gap: 8px;
      margin-top: 8px;
      padding: 8px;
      background: #f8fafc;
      border: 1px solid var(--ui-border);
      border-radius: 10px;
      max-height: 280px;
      overflow-y: auto;
    }
    .bi-pending-drawer.open { display: flex; }
    .bi-pending-tabs {
      display: flex;
      gap: 4px;
    }
    .bi-pending-tab {
      flex: 1;
      padding: 4px 6px;
      border-radius: 7px;
      border: 1px solid transparent;
      background: transparent;
      color: #64748b;
      font-size: 11px;
      font-weight: 600;
      cursor: pointer;
    }
    .bi-pending-tab.active {
      background: #ffffff;
      color: #0f172a;
      border-color: var(--ui-border);
      box-shadow: 0 1px 4px rgba(15, 23, 42, 0.05);
    }
    .bi-pending-item {
      padding: 6px 8px;
      border-radius: 7px;
      background: #ffffff;
      border: 1px solid var(--ui-border);
      cursor: pointer;
      display: flex;
      flex-direction: column;
      gap: 2px;
      text-align: left;
      transition: all 0.12s;
    }
    .bi-pending-item:hover {
      border-color: rgba(15, 23, 42, 0.22);
      background: #f8fafc;
    }
    .bi-pending-item.selected {
      border-left: 3px solid var(--db-red);
      background: #fffafa;
    }

    .bi-lifecycle-bar {
      max-width: 820px;
      width: 100%;
      margin: 0 auto 14px auto;
      background: #ffffff;
      border: 1px solid var(--ui-border-strong);
      border-radius: 12px;
      padding: 14px 18px;
      box-shadow: var(--ui-shadow-sm);
      display: none;
      flex-direction: column;
      gap: 12px;
    }
    .bi-lifecycle-bar.active { display: flex; }
    .bi-lifecycle-steps {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 8px;
    }
    .bi-lc-step {
      padding: 7px 10px;
      border-radius: 8px;
      background: #f8fafc;
      border: 1px solid var(--ui-border);
      font-size: 11.5px;
      color: #64748b;
      display: flex;
      align-items: center;
      gap: 7px;
      font-weight: 500;
    }
    .bi-lc-step.current {
      background: #fffbeb;
      border-color: #fde68a;
      color: #92400e;
      font-weight: 600;
    }
    .bi-lc-step.done {
      background: #ecfdf5;
      border-color: #a7f3d0;
      color: #065f46;
      font-weight: 600;
    }
    .bi-lc-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 10px;
      padding-top: 8px;
      border-top: 1px solid var(--ui-border);
      font-size: 12px;
      color: #475569;
    }

    /* Responsive fallback (Mobile <= 900px) */
    @media (max-width: 900px) {
      body { flex-direction: column !important; }
      header.app-rail {
        width: 100% !important;
        height: 54px !important;
        min-width: 0 !important;
        flex-direction: row !important;
        justify-content: space-between !important;
        padding: 0 12px !important;
        border-right: none !important;
        border-bottom: 1px solid var(--ui-border) !important;
      }
      header.app-rail .brand { flex-direction: row !important; }
      header.app-rail .brand-titles { display: block !important; }
      header.app-rail .brand-titles h1 { color: #0f172a !important; font-size: 14px !important; }
      header.app-rail .header-main-tabs, header.app-rail .rail-footer-actions { display: none !important; }
      .bi-outline-sidebar { display: none !important; }
      .ppgi-split-body { flex-direction: column !important; overflow-y: auto !important; }
      .ppgi-master-col { width: 100% !important; min-width: 0 !important; max-height: 260px; }
      .map-float-zones { left: 10px !important; right: 10px !important; overflow-x: auto; }
      .sidebar { top: 64px !important; left: 10px !important; width: calc(100% - 20px) !important; }
    }

    /* ======================================================== */
    /* PRINT / PDF GENERATION STYLES (FULL MULTI-PAGE FIX)      */
    /* ======================================================== */
    /* ======================================================== */
    /* V3: GEMINI FRONTEND DESIGN — DB CARGO RAIL COMMAND UI    */
    /* ======================================================== */
    :root {
      --v3-rail: #131720;
      --v3-rail-hover: rgba(255, 255, 255, 0.08);
      --v3-rail-text: #9ca3af;
      --v3-canvas: #e8ecf1;
      --v3-canvas-soft: #f3f5f8;
      --v3-surface: #ffffff;
      --v3-surface-2: #eef1f5;
      --v3-ink: #111827;
      --v3-muted: #4b5563;
      --v3-subtle: #6b7280;
      --v3-hairline: rgba(17, 24, 39, 0.09);
      --v3-hairline-strong: rgba(17, 24, 39, 0.16);
      --v3-accent: #d9232e;
      --v3-accent-hover: #b91c1c;
      --v3-accent-soft: rgba(217, 35, 46, 0.10);
      --v3-shadow-sm: 0 2px 6px rgba(17, 24, 39, 0.06);
      --v3-shadow-md: 0 10px 30px rgba(17, 24, 39, 0.10), 0 2px 6px rgba(17, 24, 39, 0.04);
      --v3-shadow-sheet: 0 18px 50px rgba(15, 23, 42, 0.12), 0 2px 8px rgba(15, 23, 42, 0.05);
      --v3-ease: cubic-bezier(0.22, 1, 0.36, 1);
      --text-heading: 20px;
      --text-body: 13.5px;
      --text-sm: 12px;
    }

    body {
      background: var(--v3-canvas) !important;
      color: var(--v3-ink) !important;
      font-variant-numeric: tabular-nums;
      -webkit-font-smoothing: antialiased;
    }

    /* Left Rail: Deep Rail-Steel Charcoal (#131720) with DB Signal Red Active Indicator */
    header.app-rail {
      background: var(--v3-rail) !important;
      border-right: 1px solid rgba(255, 255, 255, 0.08) !important;
      box-shadow: 4px 0 20px rgba(15, 23, 42, 0.18) !important;
    }
    header.app-rail .brand-titles h1 {
      color: #ffffff !important;
    }
    header.app-rail .app-logo {
      background: var(--v3-accent) !important;
      color: #ffffff !important;
      box-shadow: 0 4px 14px rgba(217, 35, 46, 0.42) !important;
      border-radius: 10px !important;
    }
    header.app-rail .rail-region-pill, .region-pill {
      background: rgba(255, 255, 255, 0.10) !important;
      color: #e5e7eb !important;
      border: 1px solid rgba(255, 255, 255, 0.14) !important;
    }
    header.app-rail .nav-tab-btn {
      font-size: 11.5px !important;
      color: #9ca3af !important;
      border-radius: 11px !important;
      transition: background-color 160ms var(--v3-ease), color 160ms var(--v3-ease) !important;
    }
    header.app-rail .nav-tab-btn .ui-ico,
    header.app-rail .nav-tab-btn svg {
      stroke: currentColor !important;
    }
    header.app-rail .nav-tab-btn:hover {
      background: var(--v3-rail-hover) !important;
      color: #ffffff !important;
    }
    header.app-rail .nav-tab-btn.active {
      background: var(--v3-accent) !important;
      color: #ffffff !important;
      font-weight: 600 !important;
      box-shadow: 0 4px 14px rgba(217, 35, 46, 0.38) !important;
    }
    header.app-rail .nav-tab-btn.active .ui-ico {
      color: #ffffff !important;
      stroke: #ffffff !important;
    }
    header.app-rail .rail-icon-btn {
      color: #9ca3af !important;
      background: transparent !important;
      border-color: transparent !important;
    }
    header.app-rail .rail-icon-btn:hover {
      background: var(--v3-rail-hover) !important;
      color: #ffffff !important;
    }

    /* Map Sidebar: High-Craft Architectural Sheet */
    .sidebar {
      background: rgba(255, 255, 255, 0.97) !important;
      border: 1px solid var(--v3-hairline) !important;
      border-top: 3px solid var(--v3-accent) !important;
      box-shadow: var(--v3-shadow-md) !important;
      border-radius: 14px !important;
      width: 340px !important;
    }
    .search-input {
      background: var(--v3-canvas-soft) !important;
      border: 1px solid var(--v3-hairline) !important;
      color: var(--v3-ink) !important;
      font-size: var(--text-body) !important;
      border-radius: 10px !important;
      height: 38px !important;
      transition: background-color 160ms var(--v3-ease), border-color 160ms var(--v3-ease) !important;
    }
    .search-input:focus {
      background: var(--v3-surface) !important;
      border-color: var(--v3-accent) !important;
      outline: none !important;
    }
    .filter-chips {
      background: var(--v3-surface-2) !important;
      padding: 3px !important;
      border-radius: 10px !important;
      gap: 2px !important;
      border: 1px solid var(--v3-hairline) !important;
    }
    .filter-chip {
      background: transparent !important;
      border: none !important;
      color: var(--v3-muted) !important;
      font-size: var(--text-sm) !important;
      font-weight: 500 !important;
      border-radius: 7px !important;
      padding: 5px 8px !important;
      transition: background-color 150ms var(--v3-ease), color 150ms var(--v3-ease) !important;
    }
    .filter-chip:hover { color: var(--v3-ink) !important; }
    .filter-chip.active {
      background: var(--v3-rail) !important;
      color: #ffffff !important;
      font-weight: 600 !important;
      box-shadow: 0 2px 6px rgba(17, 24, 39, 0.18) !important;
    }
    .sidebar-stats {
      background: var(--v3-canvas-soft) !important;
      color: var(--v3-muted) !important;
      font-size: var(--text-sm) !important;
      font-weight: 600 !important;
      font-variant-numeric: tabular-nums;
    }
    .loc-card {
      border-radius: 8px !important;
      border: none !important;
      border-bottom: 1px solid var(--v3-hairline) !important;
      border-left: 3px solid transparent !important;
      padding: 11px 12px !important;
      margin-bottom: 0 !important;
      transition: background-color 150ms var(--v3-ease), border-color 150ms var(--v3-ease) !important;
    }
    .loc-card:last-child { border-bottom: none !important; }
    .loc-card:hover {
      background: var(--v3-canvas-soft) !important;
    }
    .loc-card.selected {
      background: #fff1f2 !important;
      border-left: 3px solid var(--v3-accent) !important;
    }
    .loc-card-title {
      font-size: var(--text-body) !important;
      font-weight: 600 !important;
      color: var(--v3-ink) !important;
      letter-spacing: -0.01em;
    }
    .loc-card-details {
      font-size: var(--text-sm) !important;
      color: var(--v3-muted) !important;
    }
    .loc-card-distance {
      background: transparent !important;
      border: none !important;
      color: var(--v3-ink) !important;
      font-size: var(--text-sm) !important;
      font-weight: 600 !important;
      font-variant-numeric: tabular-nums;
      padding: 0 !important;
    }

    /* Map Floating Hub Bar: Crisp High-Contrast Light Pill with DB Signal Red Active */
    .map-float-hubs, .hub-buttons, .hub-nav {
      background: rgba(255, 255, 255, 0.96) !important;
      backdrop-filter: blur(14px) !important;
      border: 1px solid var(--v3-hairline) !important;
      box-shadow: var(--v3-shadow-md) !important;
      border-radius: 12px !important;
      padding: 4px !important;
    }
    .hub-btn {
      font-size: var(--text-sm) !important;
      color: #1f2937 !important;
      font-weight: 500 !important;
      border-radius: 8px !important;
      transition: background-color 150ms var(--v3-ease), color 150ms var(--v3-ease) !important;
    }
    .hub-btn:hover {
      background: var(--v3-surface-2) !important;
      color: var(--v3-ink) !important;
    }
    .hub-btn.active {
      background: var(--v3-accent) !important;
      color: #ffffff !important;
      font-weight: 600 !important;
    }
    .hub-btn-gps {
      background: #fff1f2 !important;
      color: var(--v3-accent) !important;
      border-color: rgba(217, 35, 46, 0.22) !important;
      font-weight: 600 !important;
    }
    .layer-opt {
      font-size: var(--text-sm) !important;
      color: var(--v3-muted) !important;
      border-radius: 8px !important;
    }
    .layer-opt.active {
      background: var(--v3-rail) !important;
      color: #ffffff !important;
    }

    /* Screen 2: BI Architectural Drafting Desk + Elevated White A4 Sheet */
    #biGeneratorView {
      background: var(--v3-canvas) !important;
    }
    .bi-outline-sidebar {
      background: var(--v3-canvas-soft) !important;
      border-right: 1px solid var(--v3-hairline) !important;
      width: 262px !important;
      min-width: 262px !important;
    }
    .bi-outline-label {
      font-size: var(--text-sm) !important;
      font-weight: 600 !important;
      color: var(--v3-subtle) !important;
      text-transform: none !important;
      letter-spacing: 0 !important;
      margin-bottom: 6px !important;
    }
    .bi-outline-link {
      font-size: var(--text-body) !important;
      color: var(--v3-muted) !important;
      border-radius: 8px !important;
      padding: 8px 11px !important;
      transition: background-color 150ms var(--v3-ease), color 150ms var(--v3-ease) !important;
    }
    .bi-outline-link:hover {
      background: #e5e9f0 !important;
      color: var(--v3-ink) !important;
    }
    .bi-outline-link.active {
      background: var(--v3-surface) !important;
      color: var(--v3-ink) !important;
      font-weight: 600 !important;
      box-shadow: var(--v3-shadow-sm) !important;
      border-left: 3px solid var(--v3-accent) !important;
    }
    .bi-top-toolbar {
      background: var(--v3-surface) !important;
      border-bottom: 1px solid var(--v3-hairline) !important;
      padding: 12px 28px !important;
      flex-wrap: nowrap !important;
      box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04) !important;
    }
    .bi-breadcrumbs-wrap {
      flex: 1 1 auto !important;
      min-width: 0 !important;
      overflow: hidden !important;
    }
    .bi-breadcrumbs-list {
      flex-wrap: nowrap !important;
      overflow-x: auto !important;
      white-space: nowrap !important;
      scrollbar-width: none !important;
    }
    .bi-toolbar-actions {
      flex-shrink: 0 !important;
      display: flex !important;
      align-items: center !important;
      gap: 8px !important;
    }
    .bi-crumb-card {
      background: transparent !important;
      border: none !important;
      border-radius: 6px !important;
      padding: 4px 7px !important;
      transition: background-color 150ms var(--v3-ease), color 150ms var(--v3-ease) !important;
    }
    .bi-crumb-card:hover { background: var(--v3-surface-2) !important; }
    .bi-crumb-name {
      font-size: var(--text-sm) !important;
      font-weight: 500 !important;
      color: var(--v3-muted) !important;
    }
    .bi-crumb-card.is-current {
      background: var(--v3-accent-soft) !important;
      border-bottom: none !important;
      border-radius: 7px !important;
      padding: 4px 10px !important;
    }
    .bi-crumb-card.is-current .bi-crumb-name {
      color: var(--v3-accent) !important;
      font-weight: 700 !important;
    }
    .bi-doc-card {
      background: #ffffff !important;
      border: 1px solid rgba(15, 23, 42, 0.08) !important;
      border-radius: 6px !important;
      box-shadow: var(--v3-shadow-sheet) !important;
    }

    /* Buttons: DB Signal Red Primary Action + Crisp Hairline Secondary */
    .btn-bi-primary, .btn-ppgi-apply, .btn-modal-primary, #btnOpenBiFromDetail {
      background: var(--v3-accent) !important;
      color: #ffffff !important;
      border: 1px solid var(--v3-accent) !important;
      font-size: var(--text-body) !important;
      font-weight: 600 !important;
      padding: 8px 16px !important;
      border-radius: 8px !important;
      box-shadow: 0 3px 10px rgba(217, 35, 46, 0.22) !important;
      transition: background-color 160ms var(--v3-ease), transform 160ms var(--v3-ease) !important;
    }
    .btn-bi-primary:hover, .btn-ppgi-apply:hover, .btn-modal-primary:hover, #btnOpenBiFromDetail:hover {
      background: var(--v3-accent-hover) !important;
      filter: none !important;
    }
    .btn-bi-secondary, .btn-bi-success, .btn-modal-action, .btn-ppgi-dismiss {
      background: var(--v3-surface) !important;
      color: var(--v3-ink) !important;
      border: 1px solid var(--v3-hairline-strong) !important;
      font-size: var(--text-body) !important;
      font-weight: 500 !important;
      padding: 7px 14px !important;
      border-radius: 8px !important;
      box-shadow: none !important;
      transition: background-color 160ms var(--v3-ease), border-color 160ms var(--v3-ease) !important;
    }
    .btn-bi-secondary:hover, .btn-bi-success:hover, .btn-modal-action:hover, .btn-ppgi-dismiss:hover {
      background: var(--v3-canvas-soft) !important;
      border-color: rgba(17, 24, 39, 0.30) !important;
    }

    /* BI-Editor: Crisp Elevated Panel with Architectural Underline Tabs */
    .bi-editor-panel {
      border: 1px solid var(--v3-hairline) !important;
      border-top: 3px solid var(--v3-rail) !important;
      border-radius: 12px !important;
      box-shadow: var(--v3-shadow-md) !important;
    }
    .bi-editor-header {
      background: var(--v3-rail) !important;
      color: #ffffff !important;
    }
    .bi-editor-header h3 { color: #ffffff !important; }
    .bi-editor-header span { color: #9ca3af !important; }
    .bi-editor-tabs {
      background: var(--v3-surface) !important;
      border-bottom: 1px solid var(--v3-hairline) !important;
      padding: 0 20px !important;
      gap: 6px !important;
    }
    .bi-editor-tab {
      background: transparent !important;
      border: none !important;
      border-bottom: 2.5px solid transparent !important;
      border-radius: 0 !important;
      padding: 12px 13px !important;
      font-size: var(--text-body) !important;
      color: var(--v3-muted) !important;
      font-weight: 500 !important;
      transition: color 150ms var(--v3-ease), border-color 150ms var(--v3-ease) !important;
    }
    .bi-editor-tab:hover { color: var(--v3-ink) !important; }
    .bi-editor-tab.active {
      background: transparent !important;
      color: var(--v3-ink) !important;
      font-weight: 700 !important;
      border-bottom: 2.5px solid var(--v3-accent) !important;
    }
    .bi-editor-tab.active .bi-tab-change-badge {
      background: var(--v3-accent) !important;
      color: #ffffff !important;
    }
    .bi-editor-field label {
      font-size: var(--text-sm) !important;
      font-weight: 600 !important;
      color: var(--v3-muted) !important;
      text-transform: none !important;
      letter-spacing: 0 !important;
    }

    /* Pending BI Drawer Segmented Tabs */
    .bi-pending-tabs {
      background: var(--v3-surface-2) !important;
      padding: 3px !important;
      border-radius: 8px !important;
    }
    .bi-pending-tab {
      font-size: var(--text-sm) !important;
      border-radius: 6px !important;
      border: none !important;
      transition: background-color 150ms var(--v3-ease), color 150ms var(--v3-ease) !important;
    }

    /* Screen 3: PPGI 3-Step Wizard — Bold Rail Command Header + Tactile Cards */
    #ppgiReviewView {
      background: var(--v3-canvas) !important;
    }
    .ppgi-stepper-bar {
      background: var(--v3-surface) !important;
      border-bottom: 1px solid var(--v3-hairline) !important;
      box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04) !important;
    }
    .ppgi-step-item.active {
      background: #fff1f2 !important;
      border-color: rgba(217, 35, 46, 0.30) !important;
    }
    .ppgi-step-title { font-size: var(--text-body) !important; }
    .ppgi-step-sub { font-size: var(--text-sm) !important; }
    .ppgi-wizard-card {
      border: 1px solid var(--v3-hairline) !important;
      border-top: 4px solid var(--v3-rail) !important;
      box-shadow: var(--v3-shadow-md) !important;
      border-radius: 16px !important;
      padding: 30px 32px !important;
    }
    .ppgi-wizard-card h3 {
      font-size: var(--text-heading) !important;
      letter-spacing: -0.02em;
    }
    .ppgi-dropzone {
      background: var(--v3-canvas-soft) !important;
      border: 2px dashed rgba(17, 24, 39, 0.22) !important;
      border-radius: 14px !important;
      transition: background-color 160ms var(--v3-ease), border-color 160ms var(--v3-ease) !important;
    }
    .ppgi-dropzone:hover {
      background: #fff5f5 !important;
      border-color: var(--v3-accent) !important;
    }
    .ppgi-detail-card {
      border: 1px solid var(--v3-hairline) !important;
      box-shadow: var(--v3-shadow-md) !important;
      border-radius: 14px !important;
    }
    .ppgi-master-col {
      background: var(--v3-surface) !important;
      border-right: 1px solid var(--v3-hairline) !important;
    }
    .ppgi-proposal-card {
      border: none !important;
      border-bottom: 1px solid var(--v3-hairline) !important;
      border-left: 3px solid transparent !important;
      border-radius: 8px !important;
      transition: background-color 150ms var(--v3-ease), border-color 150ms var(--v3-ease) !important;
    }
    .ppgi-proposal-card.selected {
      background: #fff1f2 !important;
      border-left: 3px solid var(--v3-accent) !important;
      box-shadow: none !important;
    }

    /* Mobile bottom bar: Deep Rail-Steel Charcoal matching desktop rail */
    .mobile-bottom-bar {
      background: rgba(19, 23, 32, 0.96) !important;
      border-top: 1px solid rgba(255, 255, 255, 0.1) !important;
      box-shadow: 0 -6px 24px rgba(15, 23, 42, 0.24) !important;
    }
    .mob-nav-btn {
      color: #9ca3af !important;
      background: transparent !important;
      border-radius: 10px !important;
      font-weight: 500 !important;
    }
    .mob-nav-btn.active {
      background: var(--v3-accent) !important;
      color: #ffffff !important;
      font-weight: 600 !important;
      box-shadow: 0 3px 10px rgba(217, 35, 46, 0.35) !important;
    }

    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
        scroll-behavior: auto !important;
      }
    }

    @media print {
      @page {
        size: A4 portrait;
        margin: 15mm 15mm 15mm 15mm;
      }
      *, *::before, *::after {
        box-shadow: none !important;
        text-shadow: none !important;
      }
      html, body {
        height: auto !important;
        min-height: 100% !important;
        max-height: none !important;
        overflow: visible !important;
        position: static !important;
        background: #ffffff !important;
        color: #000000 !important;
        display: block !important;
        width: 100% !important;
        margin: 0 !important;
        padding: 0 !important;
        font-family: Arial, Helvetica, sans-serif !important;
      }
      header, header.app-rail, .app-rail, .brand, .hamburger-btn, .rail-footer-actions,
      .header-main-tabs, .mobile-hub-bar, .mobile-menu-drawer,
      .mobile-drawer-backdrop, .mobile-nav-pill, .modal-backdrop,
      #mapView, #ppgiReviewView, .bi-top-toolbar, .bi-breadcrumbs-wrap,
      .action-banner, .toast-notification, .sidebar-toggle, .map-legend,
      .detail-overlay, .btn-coord-tool, .bi-app-only, .bi-draft-banner, .bi-editor-panel, .bi-lifecycle-bar, .bi-outline-sidebar {
        display: none !important;
      }
      .main-container {
        display: block !important;
        position: static !important;
        height: auto !important;
        min-height: 0 !important;
        max-height: none !important;
        overflow: visible !important;
        width: 100% !important;
        margin: 0 !important;
        padding: 0 !important;
      }
      #biGeneratorView {
        display: block !important;
        position: static !important;
        height: auto !important;
        min-height: 0 !important;
        max-height: none !important;
        overflow: visible !important;
        width: 100% !important;
        margin: 0 !important;
        padding: 0 !important;
        background: #ffffff !important;
      }
      .bi-doc-card {
        display: block !important;
        position: static !important;
        width: 100% !important;
        max-width: 100% !important;
        height: auto !important;
        overflow: visible !important;
        border: none !important;
        box-shadow: none !important;
        margin: 0 !important;
        padding: 0 !important;
        background: #ffffff !important;
      }
      .bi-cover-page {
        display: flex !important;
        flex-direction: column !important;
        justify-content: space-between !important;
        height: 264mm !important;
        min-height: 264mm !important;
        padding: 0 !important;
        margin: 0 !important;
        box-sizing: border-box !important;
      }
      .bi-cover-top {
        border-top: 2.5px solid #dc2626 !important;
        padding-top: 14px !important;
        display: flex !important;
        justify-content: flex-end !important;
        align-items: center !important;
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
      }
      .bi-cover-center {
        margin: auto 0 !important;
      }
      .bi-cover-bottom {
        margin-top: auto !important;
        padding-top: 12px !important;
      }
      .bi-page-break {
        page-break-after: always !important;
        break-after: page !important;
        height: 0 !important;
        margin: 0 !important;
        border: none !important;
      }
      .bi-word-table, .bi-step-table, tr, td, th {
        page-break-inside: avoid !important;
        break-inside: avoid !important;
      }
      .bi-h1, .bi-h2, .bi-h3 {
        page-break-after: avoid !important;
        break-after: avoid !important;
      }
      .bi-draft-hl, .bi-draft-hl-inline, tr.bi-draft-hl-row td {
        background: transparent !important;
        border-left: none !important;
        border-bottom: none !important;
        padding: inherit !important;
      }
      .bi-draft-hl-tag {
        display: none !important;
      }
      /* DRAFT PDF Mode (diagonaal watermerk op elke pagina + concept-kopbalk + behoud concept-markeringen) */
      body.print-draft-mode .bi-draft-print-banner {
        display: block !important;
        background: #fef2f2 !important;
        border: 2px solid #dc2626 !important;
        color: #991b1b !important;
        padding: 8px 12px !important;
        margin: 0 0 14px 0 !important;
        font-size: 9.5pt !important;
        font-weight: 700 !important;
        text-align: center !important;
        letter-spacing: 0.03em !important;
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
      }
      body.print-draft-mode .bi-draft-watermark {
        display: flex !important;
        position: fixed !important;
        inset: 0 !important;
        align-items: center !important;
        justify-content: center !important;
        pointer-events: none !important;
        z-index: 9999 !important;
        overflow: hidden !important;
      }
      body.print-draft-mode .bi-draft-watermark span {
        font-size: 86pt !important;
        font-weight: 900 !important;
        color: rgba(220, 38, 38, 0.13) !important;
        letter-spacing: 0.14em !important;
        transform: rotate(-34deg) !important;
        text-transform: uppercase !important;
        white-space: nowrap !important;
        border: 8px solid rgba(220, 38, 38, 0.13) !important;
        padding: 10px 36px !important;
        border-radius: 14px !important;
      }
      body.print-draft-mode .bi-draft-hl,
      body.print-draft-mode .bi-draft-hl-inline,
      body.print-draft-mode tr.bi-draft-hl-row td {
        background: #fef9c3 !important;
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
      }
      body.print-draft-mode .bi-draft-hl-tag {
        display: inline-block !important;
      }
    }
    .bi-draft-print-banner, .bi-draft-watermark {
      display: none;
    }
'''

def get_bi_html_markup(locations):
    return f'''
    <!-- VIEW 2: BI DOCUMENTEN (SPLIT MET HOOFDSTUKKEN-OUTLINE) -->
    <div id="biGeneratorView">

      <!-- Left Sticky Outline Sidebar -->
      <aside class="bi-outline-sidebar bi-app-only">
        <div>
          <div class="bi-outline-label">Actieve BI's</div>
          <select id="biTerminalSelect" class="bi-select-dropdown" onchange="onBiTerminalSelected(this.value)">
            <!-- Populated via JS -->
          </select>

          <!-- Aparte knop onder Actieve BI's voor locaties zonder actieve BI (Opmaak & Wacht op QSHE) -->
          <button class="bi-pending-toggle-btn" id="btnTogglePendingBis" onclick="togglePendingBiDrawer()">
            <span>Nog geen actieve BI</span>
            <span class="bi-pending-count" id="biPendingTotalCount">0</span>
          </button>

          <div class="bi-pending-drawer" id="biPendingDrawer">
            <div class="bi-pending-tabs">
              <button class="bi-pending-tab active" id="btnPendingTabDraft" onclick="setPendingBiTab('draft')">Opmaak (<span id="pendingDraftCnt">0</span>)</button>
              <button class="bi-pending-tab" id="btnPendingTabQshe" onclick="setPendingBiTab('qshe')">QSHE (<span id="pendingQsheCnt">0</span>)</button>
            </div>
            <div id="biPendingList" style="display:flex; flex-direction:column; gap:5px;"></div>
          </div>
        </div>

        <div>
          <div class="bi-outline-label">Hoofdstukken</div>
          <div class="bi-outline-toc" id="biOutlineToc">
            <button class="bi-outline-link active" onclick="scrollToBiSection('sec1', this)">1. Identificatie</button>
            <button class="bi-outline-link" onclick="scrollToBiSection('sec2', this)">2. Contacten</button>
            <button class="bi-outline-link" onclick="scrollToBiSection('sec3', this)">3. Calamiteiten</button>
            <button class="bi-outline-link" onclick="scrollToBiSection('sec4', this)">4. Installaties &amp; Sporen</button>
            <button class="bi-outline-link" onclick="scrollToBiSection('sec5', this)">5. Risico's</button>
            <button class="bi-outline-link" onclick="scrollToBiSection('sec6', this)">6. Bijzonderheden</button>
            <button class="bi-outline-link" onclick="scrollToBiSection('sec7', this)">7. Procedures</button>
            <button class="bi-outline-link" onclick="scrollToBiSection('sec8', this)">8. Versiebeheer</button>
          </div>
        </div>

        <div style="margin-top:auto; background:#f8fafc; border:1px solid rgba(15,23,42,0.07); border-radius:10px; padding:12px; font-size:11.5px; color:#64748b; display:flex; flex-direction:column; gap:5px;" id="biSidebarMeta">
          <div><strong style="color:#0f172a;">Regio:</strong> West- &amp; Oost-Vlaanderen</div>
          <div><strong style="color:#0f172a;">Brongegevens:</strong> Klik op broodkruimels</div>
        </div>
      </aside>

      <!-- Main Document Workspace -->
      <div class="bi-main-workspace">

        <!-- Slim Sticky Document Topbar -->
        <div class="bi-top-toolbar bi-app-only">
          <div class="bi-breadcrumbs-wrap">
            <div class="bi-breadcrumbs-title"><span>Hiërarchie</span></div>
            <div class="bi-breadcrumbs-list" id="biBreadcrumbsContainer">
              <!-- Rendered via JS -->
            </div>
          </div>

          <div class="bi-toolbar-actions">
            <button class="btn-bi-secondary" id="btnToggleBiEditor" onclick="toggleBiEditor()" title="Pas tekst, risico's, stappenplannen of contacten aan">
              <span>Bewerken</span> <span class="bi-draft-badge" id="biDraftCountBadge" style="display:none;">0</span>
            </button>
            <button class="btn-bi-primary" id="btnPublishBi" onclick="openNewVersionModal()" title="Publiceer concept als nieuwe versie met changelog">
              <span>Publiceren</span>
            </button>
            <button class="btn-bi-secondary" onclick="printBiDocument(true)" title="Exporteer als DRAFT PDF met watermerk en concept-markeringen" style="border-color:#d97706; color:#b45309; background:#fffbeb;">
              <span>PDF (DRAFT)</span>
            </button>
            <button class="btn-bi-success" onclick="printBiDocument(false)" title="Exporteer definitieve PDF">
              <span>PDF</span>
            </button>
          </div>
        </div>

        <!-- Goedkeuringsstatus Balk (enkel voor BI's in Opmaak of Wacht op QSHE) -->
        <div class="bi-lifecycle-bar bi-app-only" id="biLifecycleBar">
          <div class="bi-lifecycle-steps">
            <div class="bi-lc-step" id="lcStep1">1. Opmaak &amp; Auteur</div>
            <div class="bi-lc-step" id="lcStep2">2. Wacht op QSHE</div>
            <div class="bi-lc-step" id="lcStep3">3. Actieve BI</div>
          </div>
          <div class="bi-lc-footer">
            <span id="biLifecycleStatusText">Deze locatie heeft nog geen actieve BI.</span>
            <div id="biLifecycleActions" style="display:flex; gap:8px; flex-wrap:wrap;"></div>
          </div>
        </div>

        <!-- Concept-wijzigingen Balk -->
        <div class="bi-draft-banner bi-app-only" id="biDraftBanner">
          <div>
            <strong>Concept bewaard (nog niet gepubliceerd):</strong> <span id="biDraftBannerText">Wijzigingen zijn bewaard als concept.</span>
          </div>
          <div style="display:flex; gap:8px; flex-wrap:wrap;">
            <button class="btn-bi-secondary" style="padding:5px 10px; font-size:12px;" onclick="switchMainTab('ppgi')">Naar PPGI →</button>
            <button class="btn-ppgi-dismiss" style="padding:5px 10px; font-size:12px;" onclick="discardBiDraft()">Wis concept</button>
          </div>
        </div>

        <!-- Geijkte BI-Editor -->
        <div class="bi-editor-panel bi-app-only" id="biEditorPanel">
          <div class="bi-editor-header">
            <div>
              <h3 id="biEditorTitle">BI Bewerken</h3>
              <span style="font-size:12px; color:#64748b;">Wijzigingen worden automatisch als concept bewaard en opgelijst bij publiceren.</span>
            </div>
            <button class="btn-bi-primary" style="padding:6px 14px; font-size:12.5px;" onclick="saveAndCloseBiEditor()">Opslaan</button>
          </div>
          <div class="bi-editor-tabs" id="biEditorTabs">
            <button class="bi-editor-tab active" data-tab="algemeen" onclick="switchBiEditorTab('algemeen')">Algemeen</button>
            <button class="bi-editor-tab" data-tab="teksten" onclick="switchBiEditorTab('teksten')">Tekstsecties</button>
            <button class="bi-editor-tab" data-tab="risicos" onclick="switchBiEditorTab('risicos')">Risico's</button>
            <button class="bi-editor-tab" data-tab="procedures" onclick="switchBiEditorTab('procedures')">Procedures</button>
            <button class="bi-editor-tab" data-tab="contacten" onclick="switchBiEditorTab('contacten')">Contacten</button>
          </div>
          <div class="bi-editor-body" id="biEditorBody"></div>
          <div class="bi-editor-footer">
            <span style="font-size:12px; color:#64748b;" id="biEditorDiffSummary">Geen openstaande wijzigingen</span>
            <button class="btn-bi-primary" onclick="saveAndCloseBiEditor()">Opslaan</button>
          </div>
        </div>

        <!-- Rendered BI Document Preview (A4) -->
        <div class="bi-doc-card" id="biDocumentCard"></div>
      </div>
    </div>

    <!-- VIEW 3: PPGI 3-STAPPEN WIZARD (1. UPLOADEN > 2. VERGELIJKEN > 3. OVERZICHT) -->
    <div id="ppgiReviewView">

      <!-- 3-Stappenplan Balk bovenaan met Vorige / Volgende navigatie -->
      <div class="ppgi-stepper-bar bi-app-only" id="ppgiStepperBar" style="justify-content:space-between; background:#ffffff; padding:12px 24px;">
        <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
          <h2 style="font-size:16px; font-weight:600; color:#0f172a; margin-right:8px; letter-spacing:-0.02em;">PPGI</h2>
          <button class="ppgi-step-item active" id="ppgiStep1Pill" type="button" onclick="onPpgiStepClick(1)">
            <span class="ppgi-step-num" id="ppgiStep1Num">1</span>
            <span class="ppgi-step-text">
              <span class="ppgi-step-title">Uploaden</span>
              <span class="ppgi-step-sub" id="ppgiStep1Sub">Kies of sleep PPGI (PDF/TXT)</span>
            </span>
          </button>
          <span class="ppgi-step-arrow">&rsaquo;</span>
          <button class="ppgi-step-item" id="ppgiStep2Pill" type="button" onclick="onPpgiStepClick(2)">
            <span class="ppgi-step-num" id="ppgiStep2Num">2</span>
            <span class="ppgi-step-text">
              <span class="ppgi-step-title">Vergelijken</span>
              <span class="ppgi-step-sub" id="ppgiStep2Sub">Controleer alle BI's in de zone</span>
            </span>
          </button>
          <span class="ppgi-step-arrow">&rsaquo;</span>
          <button class="ppgi-step-item" id="ppgiStep3Pill" type="button" onclick="onPpgiStepClick(3)">
            <span class="ppgi-step-num" id="ppgiStep3Num">3</span>
            <span class="ppgi-step-text">
              <span class="ppgi-step-title">Overzicht</span>
              <span class="ppgi-step-sub" id="ppgiStep3Sub">Beoordeel verschillen &amp; publiceer</span>
            </span>
          </button>
        </div>

        <div style="display:flex; align-items:center; gap:8px; flex-shrink:0;">
          <button class="btn-bi-secondary" id="btnPpgiPrevStep" type="button" onclick="ppgiWizardPrev()" style="display:none;">&larr; Vorige</button>
          <button class="btn-bi-secondary" id="btnPpgiNextStep" type="button" onclick="ppgiWizardNext()" style="display:none;">Volgende &rarr;</button>
        </div>
      </div>

      <!-- STAP 1: UPLOADEN (rustige gecentreerde kaart) -->
      <div class="ppgi-wizard-pane ppgi-wizard-centered active bi-app-only" id="ppgiWizardStep1">
        <div class="ppgi-wizard-card">
          <div>
            <h3 style="font-size:17px; font-weight:600; color:#0f172a; margin:0;">Stap 1 · Upload een Infrabel PPGI</h3>
            <p style="font-size:13px; color:#64748b; margin-top:4px;">Selecteer of sleep een nieuwe PPGI (PDF of TXT). De regio en zone worden automatisch herkend.</p>
          </div>

          <div class="ppgi-dropzone" id="ppgiDropzone" onclick="document.getElementById('ppgiFileInput').click()" style="max-width:none; padding:28px 20px !important; text-align:center;">
            <input type="file" id="ppgiFileInput" accept=".pdf,.txt,.md" style="display:none;" onchange="handlePpgiFileSelect(event)" />
            <div style="font-size:14px; font-weight:600; color:#0f172a;" id="ppgiDropzoneTitle">Sleep een PPGI (PDF of TXT) hierheen of klik om een bestand te kiezen</div>
            <div style="font-size:12px; color:#64748b; margin-top:4px;" id="ppgiDropzoneSub">Ondersteunt PPGI_1_FR_A (Zeebrugge), PPGI_1_FR_B (Brugge), PP-341 (Oostende), PPGI_1_FR_D (Kortrijk)</div>
          </div>

          <!-- Historiek van reeds gecontroleerde PPGI-versies -->
          <div id="ppgiUploadHistoryBar" style="display:none; background:#f8fafc; border:1px solid rgba(15,23,42,0.08); border-radius:10px; padding:12px 14px; font-size:12px; color:#475569;"></div>

          <div class="ppgi-wizard-footer">
            <button class="btn-bi-secondary" id="btnPpgiJumpToExistingOverview" type="button" onclick="goToPpgiWizardStep(3)" style="display:none;">
              Naar bestaand overzicht &rarr;
            </button>
            <div style="margin-left:auto; display:flex; gap:8px;">
              <button class="btn-bi-secondary" type="button" onclick="document.getElementById('ppgiFileInput').click()">Kies bestand</button>
              <button class="btn-bi-primary" id="btnPpgiStep1Next" type="button" onclick="goToPpgiWizardStep(2)" disabled style="opacity:0.5; cursor:not-allowed;">Volgende: Vergelijken &rarr;</button>
            </div>
          </div>
        </div>
      </div>

      <!-- STAP 2: VERGELIJKEN (controle document + zone + start vergelijking) -->
      <div class="ppgi-wizard-pane ppgi-wizard-centered bi-app-only" id="ppgiWizardStep2">
        <div class="ppgi-wizard-card">
          <div>
            <h3 style="font-size:17px; font-weight:600; color:#0f172a; margin:0;">Stap 2 · Controleer gegevens &amp; start vergelijking</h3>
            <p style="font-size:13px; color:#64748b; margin-top:4px;">Controleer de gedetecteerde zone en het aantal BI's voordat de vergelijking start.</p>
          </div>

          <div id="ppgiStep2DocSummary" style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:12px; padding:16px 18px; display:grid; grid-template-columns:repeat(auto-fit, minmax(180px, 1fr)); gap:14px; font-size:13px; color:#0f172a;"></div>

          <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px;">
            <div>
              <label style="font-size:11.5px; font-weight:600; color:#475569; display:block; margin-bottom:5px;">Regio</label>
              <select id="ppgiRegionSelect" class="ppgi-select" style="width:100%; height:38px; padding:0 10px; font-size:13px;" onchange="onPpgiRegionChanged()">
                <option value="west_vlaanderen" selected>West-Vlaanderen (Actief)</option>
                <option value="oost_vlaanderen">Oost-Vlaanderen (Actief)</option>
                <option value="antwerpen" disabled>Antwerpen (Gepland)</option>
                <option value="henegouwen" disabled>Henegouwen (Gepland)</option>
                <option value="luik_limburg" disabled>Luik &amp; Limburg (Gepland)</option>
              </select>
            </div>
            <div>
              <label style="font-size:11.5px; font-weight:600; color:#475569; display:block; margin-bottom:5px;">Zone</label>
              <select id="ppgiZoneSelect" class="ppgi-select" style="width:100%; height:38px; padding:0 10px; font-size:13px;" onchange="updatePpgiZonePreview()">
                <option value="auto" selected>Zone: Automatisch</option>
                <option value="gent_zeehaven">Gent-Zeehaven (FGSP/A-B-C)</option>
                <option value="oost_vlaanderen_overig">Oost-Vlaanderen Overig (FGSP/D-E-F)</option>
                <option value="zeebrugge">Zeebrugge (FR/A)</option>
                <option value="brugge">Brugge (FR/B)</option>
                <option value="oostende">Oostende (PP-341)</option>
                <option value="kortrijk">Kortrijk (FR/D)</option>
              </select>
            </div>
          </div>

          <div style="font-size:12.5px; color:#334155; background:#f0fdf4; border:1px solid #bbf7d0; border-radius:10px; padding:10px 14px;" id="ppgiZoneBisInfo"></div>

          <div class="ppgi-wizard-footer">
            <button class="btn-bi-secondary" type="button" onclick="goToPpgiWizardStep(1)">&larr; Vorige: Andere PPGI</button>
            <button class="btn-bi-primary" id="btnRunPpgiAnalysis" type="button" onclick="runPpgiAiComparison()" disabled style="opacity:0.5; cursor:not-allowed;">
              Start vergelijking &rarr;
            </button>
          </div>
        </div>
      </div>

      <!-- STAP 3: OVERZICHT (enkel lijst + detailkaart, geen uploadbox meer) -->
      <div class="ppgi-wizard-pane ppgi-split-body bi-app-only" id="ppgiWizardStep3">
        <!-- Left Master List -->
        <div class="ppgi-master-col">
          <div class="ppgi-master-meta" style="flex-direction:column; align-items:stretch; gap:8px;">
            <div style="display:flex; gap:6px;">
              <button class="filter-chip active" id="ppgiTabOpen" style="flex:1; text-align:center;" onclick="setPpgiListMode('open')">Open (<span id="ppgiOpenCount">0</span>)</button>
              <button class="filter-chip" id="ppgiTabArchive" style="flex:1; text-align:center;" onclick="setPpgiListMode('archive')">Archief (<span id="ppgiArchiveCount">0</span>)</button>
            </div>
            <div style="display:flex; justify-content:space-between; font-size:11px; color:#64748b;">
              <span><strong id="ppgiMetricTotal" style="color:#0f172a;">0</strong> totaal · <strong id="ppgiMetricHigh" style="color:#be123c;">0</strong> hoog</span>
              <span><strong id="ppgiMetricApplied" style="color:#047857;">0</strong> gepubliceerd</span>
              <span id="ppgiMetricMedium" style="display:none;">0</span>
            </div>
          </div>
          <div class="ppgi-proposals-list" id="ppgiProposalsContainer"></div>
        </div>

        <!-- Right Detail Pane -->
        <div class="ppgi-detail-col">
          <div style="display:flex; align-items:center; justify-content:space-between; gap:12px; max-width:860px; flex-wrap:wrap;">
            <div style="font-size:12px; color:#64748b;" id="ppgiAnalysisMetaText">
              Overzicht van gevonden verschillen.
            </div>
            <button class="btn-bi-secondary" type="button" style="font-size:12px; padding:5px 11px;" onclick="goToPpgiWizardStep(1)">&larr; Nieuwe PPGI uploaden</button>
          </div>

          <!-- Stap 3 Actiebalk: Overzicht impact + 1-klik Alles doorvoeren -->
          <div id="ppgiOverviewActionBar" style="display:none; max-width:860px; background:#ffffff; border:1px solid rgba(15,23,42,0.1); border-left:4px solid var(--db-red); border-radius:12px; padding:12px 16px; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap; box-shadow:0 2px 10px rgba(15,23,42,0.04);">
            <div style="display:flex; flex-direction:column; gap:2px;">
              <div style="font-size:13.5px; font-weight:600; color:#0f172a;" id="ppgiOverviewSummaryTitle">Gevonden wijzigingen</div>
              <div style="font-size:12px; color:#64748b;" id="ppgiOverviewSummarySub"></div>
            </div>
            <button class="btn-bi-primary" id="btnAdoptAllPpgi" type="button" onclick="adoptAllPpgiProposalsToConcept()">
              Alles doorvoeren naar concept &rarr;
            </button>
          </div>

          <div id="ppgiSelectedDetailPane"></div>
        </div>
      </div>
    </div>

    <!-- MODAL: BI PUBLICEREN -->
    <div class="modal-backdrop" id="newVersionModal">
      <div class="modal-box" style="width: 600px; max-width: 95vw;">
        <h2>
          <span>Publiceren</span>
          <button class="modal-close" onclick="closeNewVersionModal()">&times;</button>
        </h2>
        <div class="modal-body">
          <p id="newVersionModalIntro">Publiceer een nieuwe versie. Het versienummer wordt automatisch verhoogd en alle wijzigingen worden opgelijst in Hoofdstuk 1.4 &amp; 8.</p>
          
          <div id="publishAutoDiffWrap" style="margin-top:12px; display:none;">
            <label style="font-size:11px; font-weight:600; color:#475569; text-transform:uppercase; display:block; margin-bottom:6px;">Opgelijste wijzigingen:</label>
            <div class="publish-diff-list" id="publishAutoDiffList"></div>
          </div>

          <div style="display:grid; grid-template-columns: 1fr 1fr; gap:12px; margin-top: 12px;">
            <div class="modal-input-group" style="margin:0;">
              <label>Versie</label>
              <input type="text" id="newVersionNumberInput" placeholder="bijv. 2.3" spellcheck="false" />
            </div>
            <div class="modal-input-group" style="margin:0;">
              <label>Datum</label>
              <input type="date" id="newVersionDateInput" />
            </div>
          </div>

          <div class="modal-input-group" style="margin-top: 12px;">
            <label>Auteur</label>
            <input type="text" id="newVersionAuthorInput" value="Bart VERCAEMPST Teamleader DBC.BE" spellcheck="false" />
          </div>

          <div class="modal-input-group">
            <label>Wijzigingen (Changelog)</label>
            <textarea id="newVersionChangelogInput" rows="4" style="padding:10px 12px; font-size:13px; resize:vertical;" placeholder="Omschrijving van wijzigingen..."></textarea>
          </div>
        </div>
        <div class="modal-actions">
          <button class="btn-modal-action btn-modal-primary" onclick="submitNewBiVersion()">Publiceren</button>
          <button class="btn-modal-action" onclick="closeNewVersionModal()">Annuleren</button>
        </div>
      </div>
    </div>

    <!-- MODAL: GOEDKEURING AUTEUR / QSHE GROEN LICHT -->
    <div class="modal-backdrop" id="biApprovalModal">
      <div class="modal-box" style="width: 500px; max-width: 95vw;">
        <h2>
          <span id="biApprovalModalTitle">Goedkeuring</span>
          <button class="modal-close" onclick="closeBiApprovalModal()">&times;</button>
        </h2>
        <div class="modal-body">
          <p id="biApprovalModalIntro" style="font-size:13px; color:#475569; line-height:1.5;"></p>
          <div class="modal-input-group" style="margin-top:12px;">
            <label id="biApprovalPersonLabel">Naam</label>
            <input type="text" id="biApprovalPersonInput" placeholder="Volledige naam..." spellcheck="false" />
          </div>
          <div class="modal-input-group">
            <label>Opmerking (optioneel)</label>
            <textarea id="biApprovalNoteInput" rows="2" style="padding:8px 10px; font-size:13px;" placeholder="Eventuele toelichting voor het logboek..."></textarea>
          </div>
        </div>
        <div class="modal-actions">
          <button class="btn-modal-action btn-modal-primary" id="biApprovalConfirmBtn" onclick="confirmBiApprovalAction()">Bevestigen</button>
          <button class="btn-modal-action" onclick="closeBiApprovalModal()">Annuleren</button>
        </div>
      </div>
    </div>

    <!-- MODAL: AI INSTELLINGEN -->
    <div class="modal-backdrop" id="aiSettingsModal">
      <div class="modal-box" style="width: 540px; max-width: 95vw;">
        <h2>
          <span>AI-instellingen</span>
          <button class="modal-close" onclick="closeAiSettingsModal()">&times;</button>
        </h2>
        <div class="modal-body">
          <p style="font-size:13px; color:#475569; line-height:1.5;">
            Optionele <strong>Google Gemini API-sleutel</strong> voor live AI-vergelijking van geüploade PPGI-documenten. Zonder sleutel werkt de ingebouwde lokale PPGI-analyser.
          </p>
          <div class="modal-input-group" style="margin-top: 14px;">
            <label>Gemini API Key</label>
            <input type="password" id="geminiApiKeyInput" placeholder="AIzaSy..." autocomplete="off" spellcheck="false" />
          </div>
          <div class="modal-input-group">
            <label>Model (automatische fallback indien niet actief op sleutel)</label>
            <select id="geminiModelSelect" class="ppgi-select">
              <option value="gemini-4-hydrogen">Gemini 4 Hydrogen (Aanbevolen)</option>
              <option value="gemini-3.8-flash">Gemini 3.8 Flash</option>
              <option value="gemini-2.5-flash">Gemini 2.5 Flash</option>
              <option value="gemini-4-neon">Gemini 4 Neon</option>
              <option value="gemini-4-carbon">Gemini 4 Carbon</option>
              <option value="gemini-2.5-pro">Gemini 2.5 Pro</option>
            </select>
          </div>
          <div id="aiApiTestStatus" class="ppgi-api-test-status"></div>
        </div>
        <div class="modal-actions">
          <button class="btn-modal-action" id="btnTestGeminiApi" onclick="testGeminiApiConnection()">Test verbinding</button>
          <button class="btn-modal-action btn-modal-primary" onclick="saveAiSettings()">Opslaan</button>
          <button class="btn-modal-action" onclick="clearAiSettings()" style="color:#be123c;">Wis sleutel</button>
          <button class="btn-modal-action" onclick="closeAiSettingsModal()">Sluiten</button>
        </div>
      </div>
    </div>

    <!-- OVERLAY: VOORTGANG TIJDENS PPGI-VERGELIJKING (FLOU ACHTERGROND) -->
    <div class="ppgi-progress-overlay" id="ppgiProgressOverlay">
      <div class="ppgi-progress-card">
        <div class="ppgi-spinner-ring"></div>
        <div>
          <div style="font-size:15.5px; font-weight:600; color:#0f172a; letter-spacing:-0.015em;" id="ppgiProgressTitle">PPGI vergelijken...</div>
          <div style="font-size:12.5px; color:#475569; margin-top:4px; line-height:1.45;" id="ppgiProgressSub">Even geduld, de zone-BI's worden gecontroleerd.</div>
        </div>
        <div class="ppgi-progress-track">
          <div class="ppgi-progress-fill" id="ppgiProgressFill"></div>
        </div>
        <div style="width:100%; display:flex; justify-content:space-between; font-size:11.5px; color:#64748b;">
          <span id="ppgiProgressStage">Voorbereiden</span>
          <strong id="ppgiProgressPct" style="color:#0f172a;">10%</strong>
        </div>
      </div>
    </div>

    <!-- MODAL: DUBBELE PPGI-UPLOAD BEVESTIGING -->
    <div class="modal-backdrop" id="ppgiDuplicateModal">
      <div class="modal-box" style="width: 540px; max-width: 95vw;">
        <h2>
          <span>PPGI-versie reeds gecontroleerd</span>
          <button class="modal-close" onclick="closePpgiDuplicateModal()">&times;</button>
        </h2>
        <div class="modal-body">
          <p style="font-size:13px; color:#334155; line-height:1.55;">
            Deze PPGI-versie werd eerder al geüpload en vergeleken. Een dubbele AI-controle van hetzelfde document verbruikt onnodig tokens.
          </p>
          <div id="ppgiDuplicateInfoBox" style="margin-top:12px; padding:12px 14px; background:#fffbeb; border:1px solid #fcd34d; border-radius:10px; font-size:12.5px; color:#78350f; line-height:1.6;"></div>
          <p style="font-size:12.5px; color:#475569; margin-top:12px;">
            Wil je de vorige resultaten kosteloos herladen (0 tokens), of ben je zeker dat je dit document opnieuw wilt vergelijken?
          </p>
        </div>
        <div class="modal-actions">
          <button class="btn-modal-action btn-modal-primary" id="btnReloadPrevPpgi" onclick="reloadPreviousPpgiResult()">Vorige resultaten herladen (0 tokens)</button>
          <button class="btn-modal-action" onclick="proceedDuplicatePpgiAction()" style="color:#be123c;">Toch opnieuw vergelijken</button>
          <button class="btn-modal-action" onclick="closePpgiDuplicateModal()">Annuleren</button>
        </div>
      </div>
    </div>

    <!-- MODAL: BRONGEGEVENS -->
    <div class="modal-backdrop" id="masterDataModal">
      <div class="modal-box" style="width: 660px; max-width: 95vw;">
        <h2>
          <span id="masterDataModalTitle">Brongegevens</span>
          <button class="modal-close" onclick="closeMasterDataModal()">&times;</button>
        </h2>
        <div class="modal-body" id="masterDataModalBody" style="max-height: 65vh; overflow-y: auto;"></div>
        <div class="modal-actions">
          <button class="btn-modal-action" onclick="closeMasterDataModal()">Sluiten</button>
        </div>
      </div>
    </div>
    '''

def get_bi_javascript():
    # Assets for logo and icons
    logo_data_uri = f"data:image/png;base64,{DB_LOGO_B64}" if DB_LOGO_B64 else ""
    verzamelpunt_data_uri = f"data:image/gif;base64,{VERZAMELPUNT_B64}" if VERZAMELPUNT_B64 else ""

    return f'''
    // ========================================================
    // BI GENERATOR & PPGI REVIEW JAVASCRIPT ENGINE
    // ========================================================

    const STORAGE_CUSTOM_BI_VERSIONS_KEY = 'db_cargo_bi_versions_v1';
    const STORAGE_APPLIED_PROPOSALS_KEY = 'db_cargo_applied_proposals_v1';
    const ASSET_DB_LOGO = "{logo_data_uri}";
    const ASSET_VERZAMELPUNT = "{verzamelpunt_data_uri}";

    let currentMainTab = 'map'; // 'map', 'bi', 'ppgi'
    let currentSelectedBiTerminalId = 'cro_brit';
    let customVersionsStore = {{}};
    let appliedProposalsStore = {{}};

    // Initialize custom stores from localStorage
    try {{
      const vRaw = localStorage.getItem(STORAGE_CUSTOM_BI_VERSIONS_KEY);
      if (vRaw) customVersionsStore = JSON.parse(vRaw);
    }} catch(e) {{}}

    try {{
      const pRaw = localStorage.getItem(STORAGE_APPLIED_PROPOSALS_KEY);
      if (pRaw) appliedProposalsStore = JSON.parse(pRaw);
    }} catch(e) {{}}

    // Tab Switcher
    function switchMainTab(tab) {{
      currentMainTab = tab;

      // Update Nav Buttons
      const tabBtnMap = document.getElementById('tabBtnMap');
      const tabBtnBi = document.getElementById('tabBtnBi');
      const tabBtnPpgi = document.getElementById('tabBtnPpgi');
      if (tabBtnMap) tabBtnMap.classList.toggle('active', tab === 'map');
      if (tabBtnBi) tabBtnBi.classList.toggle('active', tab === 'bi');
      if (tabBtnPpgi) tabBtnPpgi.classList.toggle('active', tab === 'ppgi');

      // Update Drawer Tab Buttons
      const mobTabMap = document.getElementById('mobTabMap');
      const mobTabBi = document.getElementById('mobTabBi');
      const mobTabPpgi = document.getElementById('mobTabPpgi');
      if (mobTabMap) mobTabMap.classList.toggle('active', tab === 'map');
      if (mobTabBi) mobTabBi.classList.toggle('active', tab === 'bi');
      if (mobTabPpgi) mobTabPpgi.classList.toggle('active', tab === 'ppgi');

      // Update Bottom Mobile Pill
      const btnMobMap = document.getElementById('btnMobMap');
      const btnMobBi = document.getElementById('btnMobBi');
      const btnMobPpgi = document.getElementById('btnMobPpgi');
      if (btnMobMap) btnMobMap.classList.toggle('active', tab === 'map');
      if (btnMobBi) btnMobBi.classList.toggle('active', tab === 'bi');
      if (btnMobPpgi) btnMobPpgi.classList.toggle('active', tab === 'ppgi');

      // Toggle Views
      const mapView = document.getElementById('mapView');
      const biView = document.getElementById('biGeneratorView');
      const ppgiView = document.getElementById('ppgiReviewView');

      if (mapView) mapView.style.display = (tab === 'map') ? 'flex' : 'none';
      if (biView) biView.style.display = (tab === 'bi') ? 'flex' : 'none';
      if (ppgiView) ppgiView.style.display = (tab === 'ppgi') ? 'flex' : 'none';

      // Header controls visibility: Hub buttons and Map actions only on map
      const headerCenter = document.querySelector('.header-center');
      if (headerCenter && window.innerWidth > 900) {{
        headerCenter.style.display = (tab === 'map') ? 'flex' : 'none';
      }}

      if (tab === 'map') {{
        setTimeout(() => {{ if (typeof map !== 'undefined' && map.invalidateSize) map.invalidateSize(); }}, 150);
      }} else if (tab === 'bi') {{
        populateBiSelectDropdown();
        const sel = document.getElementById('biTerminalSelect');
        if (sel && currentSelectedBiTerminalId) {{
          sel.value = currentSelectedBiTerminalId;
        }}
        renderBiDocument(currentSelectedBiTerminalId);
      }} else if (tab === 'ppgi') {{
        const openCnt = getCurrentPpgiProposalsList().filter(p => !dismissedProposalsStore[p.id] && !appliedProposalsStore[p.id]).length;
        if (openCnt > 0 || activePpgiAnalysisMeta) {{
          currentPpgiWizardStep = 3;
        }} else if (uploadedPpgiState.text) {{
          currentPpgiWizardStep = 2;
        }} else {{
          currentPpgiWizardStep = 1;
        }}
        renderPpgiProposals();
      }}
    }}

    // Populate Terminal Dropdown (Hiërarchisch per Zone → Subzone / Moederbundel)
    function populateBiSelectDropdown(forceRefresh) {{
      const select = document.getElementById('biTerminalSelect');
      if (!select) return;
      if (select.children.length > 0 && !forceRefresh) return;

      select.innerHTML = '';

      // Vaste volgorde van zones binnen regio (uitbreidbaar voor heel België)
      const zoneOrder = ['gent_zeehaven', 'oost_vlaanderen_overig', 'zeebrugge', 'brugge', 'oostende', 'kortrijk'];
      const groupsMap = new Map();

      // Hoofd-dropdown toont Actieve BI's (niet-actieve staan in de aparte knop eronder)
      const terminals = (allItems || []).filter(loc => !loc.is_bundel && (getBiLifecycleStatus(loc.id) === 'active' || loc.id === currentSelectedBiTerminalId));

      terminals.forEach(loc => {{
        const bi = (typeof rawResolvedBIs !== 'undefined' && rawResolvedBIs[loc.id]) ? rawResolvedBIs[loc.id] : null;
        const zoneCode = (bi && bi.hierarchie_levels && bi.hierarchie_levels.level_3_zone && bi.hierarchie_levels.level_3_zone.code) || loc.cluster || 'overig';
        const zoneNaam = (bi && bi.hierarchie_levels && bi.hierarchie_levels.level_3_zone && bi.hierarchie_levels.level_3_zone.naam) || loc.zone_name || 'Overig';
        const subNaam = (bi && bi.hierarchie_levels && bi.hierarchie_levels.level_4_moederbundel && bi.hierarchie_levels.level_4_moederbundel.naam) || loc.moederbundel || 'Algemeen';

        // Korte, heldere groepskop: "Zeebrugge › Bundel Ramskapelle"
        const shortZone = zoneNaam.replace(/^Zone\s+/i, '').trim();
        const groupKey = `${{zoneCode}}::${{subNaam}}`;
        const groupLabel = `${{shortZone}} › ${{subNaam}}`;

        if (!groupsMap.has(groupKey)) {{
          groupsMap.set(groupKey, {{
            zoneCode: zoneCode,
            label: groupLabel,
            items: []
          }});
        }}
        groupsMap.get(groupKey).items.push({{ loc, bi }});
      }});

      // Sorteer groepen op Zone-volgorde en daarna alfabetisch op Subzone/Bundel
      const sortedGroups = Array.from(groupsMap.values()).sort((a, b) => {{
        const ia = zoneOrder.indexOf(a.zoneCode);
        const ib = zoneOrder.indexOf(b.zoneCode);
        const ra = ia === -1 ? 99 : ia;
        const rb = ib === -1 ? 99 : ib;
        if (ra !== rb) return ra - rb;
        return a.label.localeCompare(b.label, 'nl');
      }});

      sortedGroups.forEach(grp => {{
        const optgroup = document.createElement('optgroup');
        optgroup.label = grp.label;

        grp.items.sort((a, b) => a.loc.name.localeCompare(b.loc.name, 'nl')).forEach(({{ loc, bi }}) => {{
          const opt = document.createElement('option');
          opt.value = loc.id;
          const customVer = (typeof customVersionsStore !== 'undefined' && customVersionsStore[loc.id]) ? customVersionsStore[loc.id].huidige_versie : null;
          const hasDraft = (typeof biDraftsStore !== 'undefined' && biDraftsStore[loc.id]);
          const ver = customVer || (loc.has_bi && bi && bi.metadata && bi.metadata.huidige_versie) || null;
          const suffix = hasDraft ? ' · Concept' : (ver ? ` · v${{ver}}` : '');
          opt.textContent = `${{loc.name}}${{suffix}}`;
          optgroup.appendChild(opt);
        }});

        select.appendChild(optgroup);
      }});

      if (currentSelectedBiTerminalId) {{
        select.value = currentSelectedBiTerminalId;
      }}
    }}

    function onBiTerminalSelected(termId) {{
      currentSelectedBiTerminalId = termId;
      renderBiDocument(termId);
    }}

    var BUNDEL_TO_TERMINAL_MAP = window.BUNDEL_TO_TERMINAL_MAP || {{
      'bundel_0': 'cro_brit',
      'bundel_1': 'wal_can',
      'bundel_2': 'cdmz',
      'bundel_3': 'psa_zb',
      'bundel_4': 'nid_ico',
      'bundel_5': 'csp_term',
      'bundel_6': 'oostende_vorming',
      'bundel_7': 'lci_brugge',
      'bundel_8': 'kortrijk_vorming',
      'bundel_kortrijk_vorming': 'kortrijk_vorming',
      'bundel_kortrijk': 'kortrijk_vorming'
    }};

    // Resolve BI Document (combines pre-resolved data, custom versions, and applied proposals)
    function getResolvedBiForTerminal(termId) {{
      let resolvedId = termId;
      if (typeof BUNDEL_TO_TERMINAL_MAP !== 'undefined' && BUNDEL_TO_TERMINAL_MAP[termId]) {{
        resolvedId = BUNDEL_TO_TERMINAL_MAP[termId];
      }}
      let baseBi = rawResolvedBIs[resolvedId];
      if (!baseBi) {{
        // Safe zonal resolution: Never bleed Zeebrugge into Kortrijk, Brugge, or Oostende!
        if (typeof termId === 'string' && (termId.includes('kortrijk') || termId.includes('lauwe') || termId.includes('poperinge'))) {{
          baseBi = rawResolvedBIs['kortrijk_vorming'];
        }} else if (typeof termId === 'string' && (termId.includes('oostende') || termId.includes('plassendale'))) {{
          baseBi = rawResolvedBIs['oostende_vorming'];
        }} else if (typeof termId === 'string' && (termId.includes('brugge') || termId.includes('alstom') || termId.includes('otwd') || termId.includes('lci_brugge'))) {{
          baseBi = rawResolvedBIs['lci_brugge'] || rawResolvedBIs['alstom'];
        }} else {{
          baseBi = rawResolvedBIs[termId] || rawResolvedBIs['kortrijk_vorming'] || rawResolvedBIs['cro_brit'];
        }}
      }}
      let bi = JSON.parse(JSON.stringify(baseBi));

      // Helper to apply structured content overrides onto a BI object
      function applyBiContentOverrides(targetBi, ov) {{
        if (!ov) return;
        if (ov.bron_referentie !== undefined) targetBi.metadata.bron_referentie = ov.bron_referentie;
        if (ov.bedieningstijden !== undefined) {{
          if (!targetBi.plaatselijke_regelgeving) targetBi.plaatselijke_regelgeving = {{}};
          targetBi.plaatselijke_regelgeving.bedieningstijden = ov.bedieningstijden;
        }}
        if (ov.beveiliging_infrabel !== undefined) {{
          if (targetBi.infrastructuur) targetBi.infrastructuur.beveiliging_infrabel = ov.beveiliging_infrabel;
          if (targetBi.installaties && targetBi.installaties.terminal) targetBi.installaties.terminal.beveiliging_infrabel = ov.beveiliging_infrabel;
        }}
        if (ov.richting_lading !== undefined) {{
          if (targetBi.infrastructuur) targetBi.infrastructuur.richting_lading = ov.richting_lading;
          if (targetBi.installaties && targetBi.installaties.terminal) targetBi.installaties.terminal.richting_lading = ov.richting_lading;
        }}
        if (ov.toegangsspoor !== undefined) {{
          if (targetBi.infrastructuur) targetBi.infrastructuur.toegangsspoor = ov.toegangsspoor;
          if (targetBi.installaties && targetBi.installaties.terminal) targetBi.installaties.terminal.toegangsspoor = ov.toegangsspoor;
        }}
        if (Array.isArray(ov.specifieke_risicos)) {{
          const baseRules = (targetBi.veiligheid_en_risicos || []).filter(r => r.type === 'Bedrijfsvoorschrift');
          targetBi.veiligheid_en_risicos = baseRules.concat(JSON.parse(JSON.stringify(ov.specifieke_risicos)));
        }}
        if (ov.procedures) {{
          targetBi.procedures = JSON.parse(JSON.stringify(ov.procedures));
        }}
        if (Array.isArray(ov.contacten_extra)) {{
          targetBi.contactpersonen.realtime = JSON.parse(JSON.stringify(ov.contacten_extra));
        }}
        if (ov.teksten && typeof ov.teksten === 'object') {{
          targetBi.teksten = Object.assign({{}}, targetBi.teksten || {{}}, ov.teksten);
        }}
      }}

      // Apply published version & overrides from LocalStorage / Supabase if exists
      const lookupId = bi.terminal_id || resolvedId;
      const custom = customVersionsStore[lookupId] || customVersionsStore[termId];
      if (custom) {{
        bi.metadata.huidige_versie = custom.huidige_versie;
        bi.metadata.versie_datum = custom.versie_datum;
        bi.metadata.auteurs = custom.auteurs || bi.metadata.auteurs;
        bi.versiebeheer = custom.versiebeheer || bi.versiebeheer;
        if (custom.overrides) applyBiContentOverrides(bi, custom.overrides);
      }}

      // Apply active unpublished draft overrides for live preview
      const draft = (typeof biDraftsStore !== 'undefined') ? biDraftsStore[lookupId] : null;
      if (draft && draft.overrides) {{
        applyBiContentOverrides(bi, draft.overrides);
      }}

      // Apply any proposals
      rawPpgiProposals.forEach(prop => {{
        if (appliedProposalsStore[prop.id]) {{
          if (prop.id === 'PROP-2026-001' && termId === 'cro_brit') {{
            bi.procedures.procedure_2_rangering_spoor_872 = [
              {{"stap": 1, "titel": "Toelating & Poort", "beschrijving": "Voor rangeringen van SA C-RO tot op spoor 872 laat de bediende de poort openen door CRO Security."}},
              {{"stap": 2, "titel": "Slot aanvragen Blok 7", "beschrijving": "Meld je via de slottelefoon aan bij Blok 7 en vraag slot 321FR om rangeringen uit te voeren tussen de terminal en spoor 872. OPGELET: Tijdens rangeringen zijn ritten naar Ramskapelle verboden!"}},
              {{"stap": 3, "titel": "OW 17 & Stuitklamp", "beschrijving": "Activeer OW 17 en leg stuitklamp 321 open met sleutel 321."}},
              {{"stap": 4, "titel": "Rangering uitvoeren", "beschrijving": "Voer de rangering uit. Beëindig de rangering ALTIJD op de spooraansluiting C-RO, nooit op spoor 872."}},
              {{"stap": 5, "titel": "Vergrendeling herstellen", "beschrijving": "Sluit de stuitklamp, vergrendel sleutel 321 in het Siemensslot (naar rechts draaien) en geef slot 321FR terug aan Blok 7."}}
            ];
          }}
          if (prop.id === 'PROP-2026-002' && termId === 'cro_brit') {{
            if (!bi.veiligheid_en_risicos.some(r => r.omschrijving.includes('Ramskapelle niet toegelaten'))) {{
              bi.veiligheid_en_risicos.push({{
                "type": "PPGI Veiligheidsclausule",
                "omschrijving": "Tijdens het uitvoeren van rangeringen van/naar C-RO tot op spoor 872 zijn ritten van en naar Bundel Ramskapelle NIET toegelaten. Rangering altijd beëindigen op de spooraansluiting C-RO, nooit op spoor 872.",
                "bron": "PP-321-Brugge v37.0"
              }});
            }}
          }}
          if (prop.id === 'PROP-2026-004' && bi.hierarchie_levels.level_3_zone.code === 'zeebrugge') {{
            if (!bi.contactpersonen.realtime.some(c => c.dienst.includes('Mailbox Blok 7'))) {{
              bi.contactpersonen.realtime.push({{
                "dienst": "Mailbox Blok 7 Infrabel",
                "rol": "Schriftelijke overdrachten (Bijlage 1.11)",
                "telefoon": "rdc.nw.blok7@infrabel.be",
                "niveau": "Niveau 3: Seinhuis Blok 7"
              }});
            }}
          }}
        }}
      }});

      return bi;
    }}

    // Render BI Document (IDENTIEK AAN WORD / PDF MET VOLLEDIGE INHOUD)
    function renderBiDocument(termId) {{
      const bi = getResolvedBiForTerminal(termId);
      if (!bi) return;
      const terminalId = bi.terminal_id || termId;
      currentSelectedBiTerminalId = terminalId;

      const sel = document.getElementById('biTerminalSelect');
      if (sel && sel.value !== terminalId) {{
        sel.value = terminalId;
      }}
      const infra = bi.infrastructuur || (bi.installaties && bi.installaties.terminal) || {{}};
      const secTexts = getBiSectionTexts(bi);
      const draftDetails = (typeof computeBiDraftChangeDetails === 'function')
        ? computeBiDraftChangeDetails(terminalId)
        : {{ hasConcept: false, fields: {{}}, texts: {{}}, risicoSet: new Set(), contactSet: new Set(), procStepSet: new Set() }};
      const hlTag = `<span class="bi-draft-hl-tag">Concept</span>`;
      const isContactChanged = (c) => draftDetails.hasConcept && draftDetails.contactSet.has(`${{(c.dienst||'').trim()}}||${{(c.rol||'').trim()}}||${{(c.telefoon||'').trim()}}`);
      const isStepChanged = (pk, s) => draftDetails.hasConcept && draftDetails.procStepSet.has(`${{pk}}||${{s.stap}}||${{(s.titel||'').trim()}}||${{(s.beschrijving||'').trim()}}`);
      const isRiskChanged = (r) => draftDetails.hasConcept && draftDetails.risicoSet.has((r.omschrijving || '').trim());
      const editAttr = (k) => {{
        const hlCls = (draftDetails.hasConcept && draftDetails.texts[k]) ? ' bi-draft-hl' : '';
        return biEditorOpen
          ? `class="bi-p bi-editable-block${{hlCls}}" contenteditable="true" data-edit-text="${{k}}" title="Klik om deze tekst rechtstreeks aan te passen" oninput="onInlineDocTextEdit('${{k}}', this.innerText)"`
          : `class="bi-p bi-editable-block${{hlCls}}" data-edit-text="${{k}}"${{hlCls ? ' title="Gewijzigd in concept (nog niet gepubliceerd)"' : ''}}`;
      }};

      const container = document.getElementById('biDocumentCard');
      if (container) container.classList.toggle('bi-doc-editing', !!biEditorOpen);
      const breadcrumbs = document.getElementById('biBreadcrumbsContainer');

      if (typeof updateBiDraftUI === 'function') updateBiDraftUI(terminalId);
      if (typeof updateBiLifecycleBar === 'function') updateBiLifecycleBar(terminalId);
      if (typeof renderPendingBiDrawer === 'function') renderPendingBiDrawer();
      const sbMeta = document.getElementById('biSidebarMeta');
      if (sbMeta) {{
        sbMeta.innerHTML = `
          <div><strong style="color:#0f172a;">Regio:</strong> ${{bi.hierarchie_levels.level_2_regio.naam}}</div>
          <div><strong style="color:#0f172a;">Zone:</strong> ${{bi.hierarchie_levels.level_3_zone.naam}}</div>
          <div><strong style="color:#0f172a;">Bundel:</strong> ${{bi.hierarchie_levels.level_4_moederbundel.naam}}</div>
          <div><strong style="color:#0f172a;">Versie:</strong> v${{bi.metadata.huidige_versie}}</div>
        `;
      }}

      // 1. Render Breadcrumbs
      const h = bi.hierarchie_levels;
      breadcrumbs.innerHTML = `
        <div class="bi-crumb-card" onclick="openMasterDataModal('operator')">
          <span class="bi-crumb-level">Niveau 1: Operator</span>
          <span class="bi-crumb-name">${{h.level_1_operator.naam}}</span>
        </div>
        <span class="bi-crumb-arrow">/</span>
        <div class="bi-crumb-card" onclick="openMasterDataModal('regio')">
          <span class="bi-crumb-level">Niveau 2: Regio</span>
          <span class="bi-crumb-name">${{h.level_2_regio.naam}}</span>
        </div>
        <span class="bi-crumb-arrow">/</span>
        <div class="bi-crumb-card" onclick="openMasterDataModal('zone')">
          <span class="bi-crumb-level">Niveau 3: Zone</span>
          <span class="bi-crumb-name">${{h.level_3_zone.naam}}</span>
        </div>
        <span class="bi-crumb-arrow">/</span>
        <div class="bi-crumb-card" onclick="openMasterDataModal('moederbundel')">
          <span class="bi-crumb-level">Niveau 4: Moederbundel</span>
          <span class="bi-crumb-name">${{h.level_4_moederbundel.naam}}</span>
        </div>
        <span class="bi-crumb-arrow">/</span>
        <div class="bi-crumb-card is-current">
          <span class="bi-crumb-level">Niveau 5: Terminal</span>
          <span class="bi-crumb-name">${{h.level_5_terminal.naam}}</span>
        </div>
      `;

      // 2. Build Running Header HTML (1x DB-logo incl. DB CARGO BELGIUM, geen dubbele tekst)
      const runningHeaderHtml = `
        <div class="bi-running-header">
          <div class="bi-running-header-left">
            ${{ASSET_DB_LOGO ? `<img src="${{ASSET_DB_LOGO}}" style="height:20px; vertical-align:middle;" alt="DB Cargo Belgium">` : `<span style="background:#dc2626; color:#fff; padding:2px 5px; font-weight:900; border-radius:2px;">DB</span><span>DB Cargo Belgium</span>`}}
          </div>
          <div>Bedieningsinstructie ${{bi.metadata.terminal_naam}} (Versie ${{bi.metadata.huidige_versie}})</div>
        </div>
      `;

      // 3. Assemble Exact Word Tables
      // Table 1: Identificatie
      const table1Html = `
        <table class="bi-word-table">
          <tbody>
            <tr>
              <td class="bg-grey" style="width: 28%;">Documentcode</td>
              <td>${{bi.metadata.documentcode}}</td>
            </tr>
            <tr>
              <td class="bg-grey">Auteur(s)</td>
              <td>${{bi.metadata.auteurs}}</td>
            </tr>
            <tr>
              <td class="bg-grey">Bron</td>
              <td>${{draftDetails.hasConcept && draftDetails.fields.bron_referentie ? `<span class="bi-draft-hl-inline">${{bi.metadata.bron_referentie}}</span>${{hlTag}}` : bi.metadata.bron_referentie}}</td>
            </tr>
            <tr>
              <td class="bg-grey">Handtekening</td>
              <td>Digitaal gevalideerd conform autorisatieprocedure</td>
            </tr>
          </tbody>
        </table>
      `;

      // Table 2: Autorisatie
      const table2Html = `
        <table class="bi-word-table">
          <tbody>
            <tr>
              <td colspan="2" class="bg-grey" style="text-align:center;">AUTORISATIE</td>
            </tr>
            <tr>
              <td style="width: 28%;">Functionaris</td>
              <td><strong>${{bi.metadata.autorisatie_functionaris}}</strong></td>
            </tr>
            <tr>
              <td>Ingangsdatum</td>
              <td>${{bi.metadata.autorisatie_ingangsdatum}}</td>
            </tr>
            <tr>
              <td>Goedkeuring QSHE</td>
              <td>${{(biLifecycleStore[terminalId] && biLifecycleStore[terminalId].qshe_approved_by) ? `Groen licht door ${{biLifecycleStore[terminalId].qshe_approved_by}} (${{biLifecycleStore[terminalId].qshe_approved_at}})` : (getBiLifecycleStatus(terminalId) === 'pending_qshe' ? 'In afwachting van QSHE groen licht' : (getBiLifecycleStatus(terminalId) === 'draft' ? 'Nog niet goedgekeurd (Opmaak)' : bi.metadata.goedkeuring_systeem))}}</td>
            </tr>
          </tbody>
        </table>
      `;

      // Table 3: Versiehistoriek
      const table3Html = `
        <table class="bi-word-table">
          <thead>
            <tr>
              <th style="width: 100px;">Datum</th>
              <th style="width: 68px;">Versie</th>
              <th style="width: 175px;">Auteur</th>
              <th>Wijziging & Autorisatie</th>
            </tr>
          </thead>
          <tbody>
            ${{(bi.versiebeheer || []).slice().reverse().map(v => `
              <tr>
                <td>${{v.datum}}</td>
                <td><strong>${{v.versie}}</strong></td>
                <td>${{v.auteur || '-'}}</td>
                <td>${{v.wijziging}}</td>
              </tr>
            `).join('')}}
          </tbody>
        </table>
      `;

      // Table 4: Contactpersonen Real-time (Hierarchically filtered and dynamically rendered)
      const opContacts = (bi.contactpersonen.realtime || []).filter(c => c.niveau && c.niveau.includes('Operator'));
      const zoneContacts = (bi.contactpersonen.realtime || []).filter(c => c.niveau && (c.niveau.includes('Seinhuis') || c.niveau.includes('Dispatch') || c.niveau.includes('Haven')));
      const termContacts = (bi.contactpersonen.realtime || []).filter(c => c.niveau && c.niveau.includes('Terminal'));

      const table4Html = `
        <table class="bi-word-table">
          <tbody>
            <tr>
              <td colspan="3" class="header-group">DB Cargo Belgium (Operator)</td>
            </tr>
            ${{opContacts.map(c => `
              <tr class="${{isContactChanged(c) ? 'bi-draft-hl-row' : ''}}">
                <td class="bi-bar-red"></td>
                <td style="width: 45%;">${{c.dienst}} ${{c.rol ? `(${{c.rol}})` : ''}}${{isContactChanged(c) ? hlTag : ''}}</td>
                <td><strong>${{c.telefoon}}</strong></td>
              </tr>
            `).join('')}}

            <tr>
              <td colspan="3" class="header-group">Infrabel Seinhuis & Lokale Opvolging (${{bi.hierarchie_levels.level_3_zone.seinhuis || bi.hierarchie_levels.level_3_zone.naam}})</td>
            </tr>
            ${{zoneContacts.map(c => `
              <tr class="${{isContactChanged(c) ? 'bi-draft-hl-row' : ''}}">
                <td class="bi-bar-blue"></td>
                <td style="width: 45%;">${{c.dienst}} ${{c.rol ? `(${{c.rol}})` : ''}}${{isContactChanged(c) ? hlTag : ''}}</td>
                <td>${{c.telefoon && c.telefoon.includes('@') ? c.telefoon : `<strong>${{c.telefoon}}</strong>`}}</td>
              </tr>
            `).join('')}}

            <tr>
              <td colspan="3" class="header-group">${{bi.metadata.terminal_naam}} (Terminal / Klant)</td>
            </tr>
            ${{termContacts.length > 0 ? termContacts.map(c => `
              <tr class="${{isContactChanged(c) ? 'bi-draft-hl-row' : ''}}">
                <td class="bi-bar-grey"></td>
                <td style="width: 45%;">${{c.dienst}} ${{c.rol ? `(${{c.rol}})` : ''}}${{isContactChanged(c) ? hlTag : ''}}</td>
                <td><strong>${{c.telefoon}}</strong></td>
              </tr>
            `).join('') : `
              <tr>
                <td class="bi-bar-grey"></td>
                <td style="width: 45%;">Operationeel Toezicht / Klant</td>
                <td>Ter plaatse / via Dispatcher</td>
              </tr>
            `}}
          </tbody>
        </table>
      `;

      // Table 5: Noodgeval/Calamiteit (with Infrabel blue and Hulpdiensten red)
      const table5Html = `
        <table class="bi-word-table">
          <tbody>
            <tr>
              <td colspan="3" class="header-group">Infrabel Nooddiensten</td>
            </tr>
            <tr>
              <td class="bi-bar-blue"></td>
              <td style="width: 45%;">Rode Telefoon (Infrabel Noodcentrale)</td>
              <td><strong style="color:#c00000;">+32 2 525 91 40</strong></td>
            </tr>
            <tr>
              <td class="bi-bar-blue"></td>
              <td>Oranje Telefoon (RID Incidenten & Meldingen)</td>
              <td>+32 2 528 81 50</td>
            </tr>
            <tr>
              <td class="bi-bar-blue"></td>
              <td>Permanentie I-TO (Area North-West)</td>
              <td>+32 5 030 22 23</td>
            </tr>

            <tr>
              <td colspan="3" class="header-group">Hulpdiensten</td>
            </tr>
            <tr>
              <td class="bi-bar-emergency"></td>
              <td>Brandweer (Medische Hulp & Brand)</td>
              <td><strong style="color:#c00000;">112</strong></td>
            </tr>
            <tr>
              <td class="bi-bar-emergency"></td>
              <td>Politie / Spoorwegpolitie</td>
              <td><strong>101 of 112</strong></td>
            </tr>
          </tbody>
        </table>
      `;

      // Table 10: Bedieningstijden
      const bedTijdenVal = bi.plaatselijke_regelgeving.bedieningstijden || '24/7, niet gespecificeerd, op verzoek van de klant';
      const bedTijdenHtml = (draftDetails.hasConcept && draftDetails.fields.bedieningstijden)
        ? `<span class="bi-draft-hl-inline">${{bedTijdenVal}}</span>${{hlTag}}`
        : bedTijdenVal;
      const table10Html = `
        <table class="bi-word-table">
          <tbody>
            <tr>
              <td class="bg-grey" style="width: 30%;">Plaatsen van wagens</td>
              <td>${{bedTijdenHtml}}</td>
            </tr>
            <tr>
              <td class="bg-grey">Uithalen van wagens</td>
              <td>${{bedTijdenHtml}}</td>
            </tr>
          </tbody>
        </table>
      `;

      // Table 12 & Table 13: Stappenplannen
      let stepTable12Html = '';
      if (bi.procedures && bi.procedures.procedure_1_toegang) {{
        stepTable12Html = `
          <table class="bi-step-table">
            <thead>
              <tr>
                <th style="width: 65px; text-align:center;">STAP</th>
                <th>Operationele Handeling & Veiligheidsvoorschrift</th>
              </tr>
            </thead>
            <tbody>
              ${{bi.procedures.procedure_1_toegang.map(s => `
                <tr class="${{isStepChanged('procedure_1_toegang', s) ? 'bi-draft-hl-row' : ''}}">
                  <td class="bi-step-num-cell">${{s.stap}}</td>
                  <td>
                    <strong>${{s.titel}}</strong>: ${{s.beschrijving}}${{isStepChanged('procedure_1_toegang', s) ? hlTag : ''}}
                  </td>
                </tr>
              `).join('')}}
            </tbody>
          </table>
        `;
      }}

      let stepTable13Html = '';
      if (bi.procedures && bi.procedures.procedure_3_verlaten) {{
        stepTable13Html = `
          <table class="bi-step-table">
            <thead>
              <tr>
                <th style="width: 65px; text-align:center;">STAP</th>
                <th>Operationele Handeling & Veiligheidsvoorschrift</th>
              </tr>
            </thead>
            <tbody>
              ${{bi.procedures.procedure_3_verlaten.map(s => `
                <tr class="${{isStepChanged('procedure_3_verlaten', s) ? 'bi-draft-hl-row' : ''}}">
                  <td class="bi-step-num-cell">${{s.stap}}</td>
                  <td>
                    <strong>${{s.titel}}</strong>: ${{s.beschrijving}}${{isStepChanged('procedure_3_verlaten', s) ? hlTag : ''}}
                  </td>
                </tr>
              `).join('')}}
            </tbody>
          </table>
        `;
      }}

      // Table for Procedure 2 (Rangeringen spoor 872)
      let stepTableProc2Html = '';
      if (bi.procedures && bi.procedures.procedure_2_rangering_spoor_872) {{
        stepTableProc2Html = `
          <table class="bi-step-table">
            <thead>
              <tr>
                <th style="width: 65px; text-align:center;">STAP</th>
                <th>Procedure voor Rangeringen van/naar de Terminal tot op Spoor 872</th>
              </tr>
            </thead>
            <tbody>
              ${{bi.procedures.procedure_2_rangering_spoor_872.map(s => `
                <tr class="${{isStepChanged('procedure_2_rangering_spoor_872', s) ? 'bi-draft-hl-row' : ''}}">
                  <td class="bi-step-num-cell">${{s.stap}}</td>
                  <td>
                    <strong>${{s.titel}}</strong>: ${{s.beschrijving}}${{isStepChanged('procedure_2_rangering_spoor_872', s) ? hlTag : ''}}
                  </td>
                </tr>
              `).join('')}}
            </tbody>
          </table>
        `;
      }}

      // Inhoudstafel HTML
      
      // Helpers voor beknopte 1-regel weergave in Spooroverzicht tabellen
      const formatShortHelling = (h) => {{
        if (!h) return '0-1 mm/m';
        let s = String(h).trim();
        if (/sterke\s*daling/i.test(s)) return 'Sterke daling';
        s = s.replace(/\s*\(vlak\)/gi, '')
             .replace(/\s*\(r\.\s*Kortrijk\)/gi, '')
             .replace(/\s*\(naar het midden[^)]*\)/gi, '')
             .replace(/\s*\(afhankelijk[^)]*\)/gi, '')
             .replace(/\s*naar\s+Gent/gi, '')
             .trim();
        return s || '0-1 mm/m';
      }};
      const formatShortElec = (b) => {{
        if (!b) return 'Nee';
        let s = String(b).trim();
        s = s.replace(/\s*\(diesel\)/gi, '')
             .replace(/\s*\(3kV\)/gi, '')
             .replace(/^(\d+m)\s*binnenland$/i, 'Deels ($1)');
        return s || 'Nee';
      }};
      const rawMbNaam = (bi.installaties && bi.installaties.moederbundel && bi.installaties.moederbundel.naam) || '';
      const mbTitleNaam = /^(bundel|lijn)/i.test(rawMbNaam) ? rawMbNaam : `Bundel ${{rawMbNaam}}`;
      const mbCleanNaam = rawMbNaam.replace(/^Bundels?\s+/i, '').trim() || rawMbNaam;

      // Spooroverzicht Moederbundel Table (4.2)
      const mbTracks = (bi.installaties && bi.installaties.moederbundel && bi.installaties.moederbundel.spooroverzicht) || [];
      let mbSpoorTableHtml = '';
      if (mbTracks.length > 0) {{
        mbSpoorTableHtml = `
          <div style="margin: 14px 0 18px 0;">
            <p class="bi-p" style="margin-bottom: 6px;"><strong>Tabel 4.2: Spooroverzicht Moederbundel ${{mbCleanNaam}}</strong></p>
            <table class="bi-word-table bi-spoor-table">
              <thead>
                <tr>
                  <th style="width: 14%;">Spoor</th>
                  <th style="width: 11%; text-align:center;">Bovenl.</th>
                  <th style="width: 10%; text-align:right;">LTL</th>
                  <th style="width: 10%; text-align:right;">LOL</th>
                  <th style="width: 13%; text-align:center;">Helling</th>
                  <th style="width: 8%; text-align:center;">Dood</th>
                  <th style="width: 34%;">Functie & Bestemming</th>
                </tr>
              </thead>
              <tbody>
                ${{mbTracks.map(t => {{
                  const elecText = formatShortElec(t.bovenleiding);
                  const hellingRaw = t.helling || '0-1 mm/m';
                  const hellingText = formatShortHelling(hellingRaw);
                  const isWarnHelling = hellingRaw.includes('Sterke') || hellingRaw.includes('schaats') || hellingRaw.includes('5,1') || hellingRaw.includes('1,7');
                  return `
                  <tr>
                    <td><strong>${{(t.spoor || '').replace(/\\s*\\([Bb]undel[^)]*\\)/g, '').trim()}}</strong></td>
                    <td style="text-align:center;">
                      <span class="${{elecText.includes('Ja') ? 'spoor-badge-elec-yes' : (elecText.includes('Deels') ? 'spoor-badge-elec-part' : 'spoor-badge-elec-no')}}">
                        ${{elecText}}
                      </span>
                    </td>
                    <td style="text-align:right; font-family:Consolas,monospace;">${{t.ltl || '-'}}</td>
                    <td style="text-align:right; font-family:Consolas,monospace; font-weight:bold; color:#0f172a;">${{t.lol || '-'}}</td>
                    <td style="text-align:center;">
                      <span class="${{isWarnHelling ? 'spoor-badge-helling-warn' : 'spoor-badge-helling-ok'}}">
                        ${{hellingText}}
                      </span>
                    </td>
                    <td style="text-align:center;">
                      <span class="${{t.doodspoor === 'Ja' ? 'spoor-badge-deadend-yes' : 'spoor-badge-deadend-no'}}">
                        ${{t.doodspoor || 'Nee'}}
                      </span>
                    </td>
                    <td title="${{(t.functie || '').replace(/"/g, '&quot;')}}">${{t.functie || '-'}}</td>
                  </tr>
                `;
                }}).join('')}}
              </tbody>
            </table>
          </div>
        `;
      }}

      // Spooroverzicht Terminal Table (4.3.1)
      const termTracks = (infra && infra.spooroverzicht) || [];
      let termSpoorTableHtml = '';
      if (termTracks.length > 0) {{
        termSpoorTableHtml = `
          <div style="margin: 14px 0 18px 0;">
            <p class="bi-p" style="margin-bottom: 6px;"><strong>Tabel 4.3.1: Spooroverzicht & Lengtes Aansluiting ${{bi.metadata.terminal_naam}}</strong></p>
            <table class="bi-word-table bi-spoor-table">
              <thead>
                <tr>
                  <th style="width: 17%;">Spoor</th>
                  <th style="width: 23%;">Bestemming</th>
                  <th style="width: 9%; text-align:center;">Bovenl.</th>
                  <th style="width: 11%; text-align:right;">LOL / LTL</th>
                  <th style="width: 12%; text-align:center;">Helling</th>
                  <th style="width: 7%; text-align:center;">Dood</th>
                  <th style="width: 21%;">Opmerkingen</th>
                </tr>
              </thead>
              <tbody>
                ${{(() => {{
                  let curB = '';
                  return termTracks.map(t => {{
                    let headerRow = '';
                    if (t.bundel && t.bundel !== curB) {{
                      curB = t.bundel;
                      headerRow = `<tr style="background:#e0f2fe; color:#0369a1; font-weight:800; font-size:12px;"><td colspan="7" style="padding:6px 10px; border:1px solid #94a3b8;">📁 ${{t.bundel}}</td></tr>`;
                    }}
                    const elecText = formatShortElec(t.bovenleiding);
                    const hellingRaw = t.helling || infra.hellingsgraad || '0-1 mm/m';
                    const hellingText = formatShortHelling(hellingRaw);
                    const isWarnHelling = hellingRaw.includes('Sterke') || hellingRaw.includes('daling') || hellingRaw.includes('5,1') || hellingRaw.includes('1,7');
                    return headerRow + `
                      <tr>
                        <td><strong>${{(t.spoor || '').replace(/\\s*\\([Bb]undel[^)]*\\)/g, '').trim()}}</strong></td>
                        <td title="${{(t.bestemming || '').replace(/"/g, '&quot;')}}">${{t.bestemming || '-'}}</td>
                        <td style="text-align:center;">
                          <span class="${{elecText.includes('Ja') ? 'spoor-badge-elec-yes' : (elecText.includes('Deels') ? 'spoor-badge-elec-part' : 'spoor-badge-elec-no')}}">
                            ${{elecText}}
                          </span>
                        </td>
                        <td style="text-align:right; font-family:Consolas,monospace; font-weight:bold;">${{t.lol || t.ltl || '-'}}</td>
                        <td style="text-align:center;">
                          <span class="${{isWarnHelling ? 'spoor-badge-helling-warn' : 'spoor-badge-helling-ok'}}">
                            ${{hellingText}}
                          </span>
                        </td>
                        <td style="text-align:center;">
                          <span class="${{t.doodspoor === 'Ja' ? 'spoor-badge-deadend-yes' : 'spoor-badge-deadend-no'}}">
                            ${{t.doodspoor || 'Ja'}}
                          </span>
                        </td>
                        <td title="${{(t.opmerkingen || '').replace(/"/g, '&quot;')}}">${{t.opmerkingen || '-'}}</td>
                      </tr>
                    `;
                  }}).join('');
                }})()}}
              </tbody>
            </table>
          </div>
        `;
      }}

      const hellingWarningHtml = (infra && infra.helling_waarschuwing) ? `
        <div class="bi-word-callout bi-callout-warning" style="border-left: 5px solid #dc2626; background: #fef2f2; color: #991b1b; padding: 12px 16px; margin: 14px 0; border-radius: 4px; font-size: 10pt; line-height: 1.5;">
          ${{infra.helling_waarschuwing}}
        </div>
      ` : '';

      const tocHtml = `
        <div class="bi-toc-list">
          <a class="bi-toc-item level-1" href="#sec1"><span>1  Doel en Identificatie document</span><span>4</span></a>
          <a class="bi-toc-item level-2" href="#sec1_1"><span>1.1  Doel</span><span>4</span></a>
          <a class="bi-toc-item level-2" href="#sec1_2"><span>1.2  Identificatie</span><span>4</span></a>
          <a class="bi-toc-item level-2" href="#sec1_3"><span>1.3  Gebruikersgroep</span><span>4</span></a>
          <a class="bi-toc-item level-2" href="#sec1_4"><span>1.4  Autorisatie van dit document</span><span>4</span></a>
          <a class="bi-toc-item level-1" href="#sec2"><span>2  Contactpersonen</span><span>5</span></a>
          <a class="bi-toc-item level-2" href="#sec2_1"><span>2.1  Real Time Beheer: Contactpersonen</span><span>5</span></a>
          <a class="bi-toc-item level-2" href="#sec2_2"><span>2.2  Noodgeval/Calamiteit: Contactpersonen</span><span>5</span></a>
          <a class="bi-toc-item level-1" href="#sec3"><span>3  Wat doen bij calamiteiten</span><span>6</span></a>
          <a class="bi-toc-item level-2" href="#sec3_1"><span>3.1  Ontsnappingsroutes</span><span>6</span></a>
          <a class="bi-toc-item level-2" href="#sec3_2"><span>3.2  Verzamelpunten</span><span>6</span></a>
          <a class="bi-toc-item level-1" href="#sec4"><span>4  Overzicht van de installaties</span><span>7</span></a>
          <a class="bi-toc-item level-2" href="#sec4_1"><span>4.1  Situering van de aansluiting "${{bi.metadata.terminal_naam}}"</span><span>7</span></a>
          <a class="bi-toc-item level-3" href="#sec4_1_1"><span>4.1.1  Overzicht</span><span>7</span></a>
          <a class="bi-toc-item level-3" href="#sec4_1_2"><span>4.1.2  Parkeergelegenheid & toegang</span><span>7</span></a>
          <a class="bi-toc-item level-2" href="#sec4_2"><span>4.2  ${{mbTitleNaam}}</span><span>8</span></a>
          <a class="bi-toc-item level-2" href="#sec4_3"><span>4.3  Aansluiting ${{bi.metadata.terminal_naam}}</span><span>12</span></a>
          <a class="bi-toc-item level-3" href="#sec4_3_1"><span>4.3.1  Sporen, Lengtes en Hellingsgraad op de aansluiting</span><span>12</span></a>
          <a class="bi-toc-item level-3" href="#sec4_3_2"><span>4.3.2  Richting van de auto’s op de trein</span><span>12</span></a>
          <a class="bi-toc-item level-3" href="#sec4_3_3"><span>4.3.3  Beveiliging van de aansluiting</span><span>12</span></a>
          <a class="bi-toc-item level-3" href="#sec4_3_4"><span>4.3.4  SSP</span><span>12</span></a>
          <a class="bi-toc-item level-1" href="#sec5"><span>5  Risico’s op deze site</span><span>13</span></a>
          <a class="bi-toc-item level-2" href="#sec5_1"><span>5.1  Bovenleidingsgrenzen</span><span>13</span></a>
          <a class="bi-toc-item level-2" href="#sec5_2"><span>5.2  Overwegen op het traject</span><span>13</span></a>
          <a class="bi-toc-item level-2" href="#sec5_3"><span>5.3  Stuitklamp ter beveiliging</span><span>13</span></a>
          <a class="bi-toc-item level-2" href="#sec5_4"><span>5.4  Aanwezigheid andere Spoorwegondernemingen (SO)</span><span>13</span></a>
          <a class="bi-toc-item level-1" href="#sec6"><span>6  Bijzonderheden</span><span>13</span></a>
          <a class="bi-toc-item level-1" href="#sec7"><span>7  Bedieningsinstructie</span><span>14</span></a>
          <a class="bi-toc-item level-2" href="#sec7_1"><span>7.1  Voorwaarden om deze bediening uit te voeren</span><span>14</span></a>
          <a class="bi-toc-item level-2" href="#sec7_2"><span>7.2  Bedieningstijden</span><span>14</span></a>
          <a class="bi-toc-item level-2" href="#sec7_3"><span>7.3  Plaatselijke regelgeving</span><span>15</span></a>
          <a class="bi-toc-item level-3" href="#sec7_3_1"><span>7.3.1  Toegelaten rangeringen</span><span>15</span></a>
          <a class="bi-toc-item level-3" href="#sec7_3_2"><span>7.3.2  Snelheden</span><span>15</span></a>
          <a class="bi-toc-item level-3" href="#sec7_3_3"><span>7.3.3  Immobilisatie</span><span>15</span></a>
          <a class="bi-toc-item level-3" href="#sec7_3_4"><span>7.3.4  Remproeven en technische controles</span><span>15</span></a>
          <a class="bi-toc-item level-2" href="#sec7_4"><span>7.4  Bedienen van ${{bi.metadata.terminal_naam}}</span><span>16</span></a>
          <a class="bi-toc-item level-3" href="#sec7_4_1"><span>7.4.1  Een rit aanvragen van bundel naar aansluiting</span><span>16</span></a>
          <a class="bi-toc-item level-3" href="#sec7_4_2"><span>7.4.2  Rit naar de aansluiting (Stappenplan)</span><span>16</span></a>
          <a class="bi-toc-item level-3" href="#sec7_4_3"><span>7.4.3  Plaatsen wagens op aansluiting</span><span>18</span></a>
          <a class="bi-toc-item level-3" href="#sec7_4_4"><span>7.4.4  Uithalen wagens of verlaten aansluiting (Stappenplan)</span><span>18</span></a>
          <a class="bi-toc-item level-1" href="#sec8"><span>8  Versiebeheer & Wijzigingenlogboek (Changelog)</span><span>19</span></a>
        </div>
      `;

      // Full Master Assembly of the Document Card
      container.innerHTML = `
        <!-- COVER PAGE -->
        <div class="bi-cover-page">
          <div class="bi-cover-top">
            ${{ASSET_DB_LOGO ? `<img src="${{ASSET_DB_LOGO}}" style="height:52px;" alt="DB Cargo">` : `<div style="background:#dc2626; color:#ffffff; font-weight:900; font-size:24px; padding:6px 14px;">DB</div>`}}
          </div>
          <div class="bi-cover-center">
            <h1>Bedieningsinstructie</h1>
            <h2>${{bi.metadata.terminal_naam}}</h2>
            <h3>${{bi.metadata.moederbundel_naam}}</h3>
          </div>
          <div class="bi-cover-bottom">
            <span>DB Cargo Belgium • Buitendienst Documentatie</span>
            <span>Versie ${{bi.metadata.huidige_versie}} (${{bi.metadata.versie_datum}})</span>
          </div>
        </div>

        <div class="bi-page-break"></div>

        ${{runningHeaderHtml}}

        <!-- INHOUDSTAFEL -->
        <h2 style="color: #4472c4; font-size: 16pt; font-weight: bold; border-bottom: 2px solid #4472c4; padding-bottom: 4px; margin-top: 10px; margin-bottom: 14px;">Inhoudstafel</h2>
        ${{tocHtml}}

        <div class="bi-page-break"></div>

        ${{runningHeaderHtml}}

        <!-- HOOFDSTUK 1 -->
        <div id="sec1">
          <h2 class="bi-h1">1  Doel en Identificatie document</h2>
          
          <div id="sec1_1">
            <h3 class="bi-h2">1.1  Doel</h3>
            <p ${{editAttr('doel')}}>${{secTexts.doel}}</p>
          </div>

          <div id="sec1_2">
            <h3 class="bi-h2">1.2  Identificatie</h3>
            ${{table1Html}}
          </div>

          <div id="sec1_3">
            <h3 class="bi-h2">1.3  Gebruikersgroep</h3>
            <p class="bi-p">${{bi.metadata.gebruikersgroep}}</p>
          </div>

          <div id="sec1_4">
            <h3 class="bi-h2">1.4  Autorisatie van dit document</h3>
            ${{table2Html}}
            <p class="bi-p" style="margin-top:14px;"><strong>Versiehistoriek & Wijzigingen:</strong></p>
            ${{table3Html}}
          </div>
        </div>

        <div class="bi-page-break"></div>

        ${{runningHeaderHtml}}

        <!-- HOOFDSTUK 2 -->
        <div id="sec2">
          <h2 class="bi-h1">2  Contactpersonen</h2>
          
          <div id="sec2_1">
            <h3 class="bi-h2">2.1  Real Time Beheer: Contactpersonen</h3>
            <p class="bi-p">Onderstaande tabel toont de bevoegde operationele contactpersonen over de diverse niveaus:</p>
            ${{table4Html}}
          </div>

          <div id="sec2_2">
            <h3 class="bi-h2">2.2  Noodgeval/Calamiteit: Contactpersonen</h3>
            <p class="bi-p">In geval van een calamiteit, incident of gevaarlijke situatie dienen onderstaande diensten onmiddellijk gecontacteerd te worden:</p>
            ${{table5Html}}
          </div>
        </div>

        <div class="bi-page-break"></div>

        ${{runningHeaderHtml}}

        <!-- HOOFDSTUK 3 -->
        <div id="sec3">
          <h2 class="bi-h1">3  Wat doen bij calamiteiten</h2>
          
          <div id="sec3_1">
            <h3 class="bi-h2">3.1  Ontsnappingsroutes</h3>
            <p ${{editAttr('ontsnappingsroutes')}}>${{secTexts.ontsnappingsroutes}}</p>
          </div>

          <div id="sec3_2">
            <h3 class="bi-h2">3.2  Verzamelpunten</h3>
            <p class="bi-p">In geval van calamiteiten worden de aanwezige medewerkers verzameld op verzamelpunten aangeduid met onderstaand pictogram.</p>
            
            <div style="margin: 14px 0; text-align: center;">
              ${{ASSET_VERZAMELPUNT ? `<img src="${{ASSET_VERZAMELPUNT}}" style="height:85px;" alt="Verzamelpunt Pictogram">` : `<div style="display:inline-block; background:#059669; color:#fff; font-weight:bold; padding:12px 18px; border-radius:6px;">VERZAMELPUNT</div>`}}
            </div>

            <p class="bi-p">Wanneer er zich een incident voordoet, zal de aanwezige 24/7-security ambtshalve een “sweep” doen op de kaai om de aanwezige externen te verzamelen en te begeleiden naar de verzamelpunten.</p>
            <p class="bi-p">Elke persoon die op de terminal binnenkomt, ook via de spoorpoort, wordt geregistreerd. De medewerkers van de beveiliging weten dan ook altijd wie op de terminal aanwezig is.</p>
          </div>
        </div>

        <div class="bi-page-break"></div>

        ${{runningHeaderHtml}}

        <!-- HOOFDSTUK 4 -->
        <div id="sec4">
          <h2 class="bi-h1">4  Overzicht van de installaties</h2>

          <div id="sec4_1">
            <h3 class="bi-h2">4.1  Situering van de aansluiting "${{bi.metadata.terminal_naam}}"</h3>
            <div id="sec4_1_1">
              <h4 class="bi-h3">4.1.1  Overzicht</h4>
              <p class="bi-p">Het toepassingsgebied van deze instructie omvat de spoorlijnen rond ${{bi.hierarchie_levels.level_3_zone.naam}}, ${{mbTitleNaam}} en de private aansluiting ${{bi.metadata.terminal_naam}}.</p>
              <table class="bi-word-table">
                <tbody>
                  <tr>
                    <td class="bg-grey" style="width: 25%;">Bereikbaarheid Trein</td>
                    <td>${{bi.installaties.situering.bereikbaarheid.trein}}</td>
                  </tr>
                  <tr>
                    <td class="bg-grey">Bereikbaarheid Auto</td>
                    <td>${{bi.installaties.situering.bereikbaarheid.auto}} (${{bi.installaties.situering.adres}})</td>
                  </tr>
                </tbody>
              </table>
            </div>

            <div id="sec4_1_2">
              <h4 class="bi-h3">4.1.2  Parkeergelegenheid & toegang</h4>
              <p class="bi-p">Aan ${{mbTitleNaam}} is er voldoende gelegenheid tot parkeren:</p>
              <ul style="padding-left: 22px; font-size: 10pt; line-height: 1.5; margin-bottom: 12px;">
                ${{(bi.installaties.moederbundel.parkeergelegenheid || ['Parkeergelegenheid langs de bundel / spoorzone', 'Toegankelijk via openbare weg']).map(p => `<li>${{p}}</li>`).join('')}}
              </ul>
            </div>
          </div>

          <div id="sec4_2">
            <h3 class="bi-h2">4.2  ${{mbTitleNaam}} (incl. Spooroverzicht & Lengtes)</h3>
            <p class="bi-p"><strong>Beschrijving van de installaties:</strong></p>
            <ul style="padding-left: 22px; font-size: 10pt; line-height: 1.5; margin-bottom: 10px;">
              <li>${{bi.installaties.moederbundel.beseind ? 'Is een beseinde bundel uitgerust met seinen' : 'Niet-beseinde bundel / exploitatie goederensporen'}} (${{bi.installaties.moederbundel.seinen_info || 'seininrichting Infrabel'}});</li>
              <li>Bevat sporen met bovenleiding (${{bi.installaties.moederbundel.bovenleiding_info || 'Geëlektrificeerd'}});</li>
              <li>Is voorzien van tankinstallatie: ${{bi.installaties.moederbundel.tankinstallatie || 'Geen eigen installatie'}};</li>
              <li>Camerabewaking & toezicht: ${{bi.installaties.moederbundel.cameras || 'Toezicht Infrabel'}}.</li>
            </ul>

            ${{mbSpoorTableHtml}}

            ${{terminalId === 'cro_brit' ? `
              <p class="bi-p"><strong>Schuifrangering kant Brugge:</strong></p>
              <p class="bi-p">Op lijn 202B is de mogelijkheid voorzien tot een schuifrangering tussen de sporen 857 en 858. Deze schuifrangering maakt het mogelijk om bij een rangering met terugrit naar de bundel met een stel langer dan 150m (locomotief inbegrepen) het sein KC-R.7 open te zetten, zodat de reisweg tussen de bundel en sein IC-R.7 kan worden vrijgemaakt.</p>
            ` : `
              <p class="bi-p"><strong>Schuif- en rangeerbewegingen:</strong></p>
              <p class="bi-p">${{bi.installaties.moederbundel.schuifrangering || `Rangeringen conform instructies van ${{bi.hierarchie_levels.level_3_zone.seinhuis}}.`}}</p>
            `}}
          </div>

          <div id="sec4_3">
            <h3 class="bi-h2">4.3  Aansluiting ${{bi.metadata.terminal_naam}}</h3>
            
            <div id="sec4_3_1">
              <h4 class="bi-h3">4.3.1  Sporen, Lengtes en Hellingsgraad op de aansluiting</h4>
              <p class="bi-p${{draftDetails.hasConcept && draftDetails.fields.toegangsspoor ? ' bi-draft-hl' : ''}}"><strong>Toegangsspoor:</strong> ${{infra.toegangsspoor || `Toegang vanaf ${{bi.installaties.moederbundel.naam}}`}}${{draftDetails.hasConcept && draftDetails.fields.toegangsspoor ? hlTag : ''}}</p>
              <p class="bi-p"><strong>Bedieningssporen:</strong> ${{infra.terminal_sporen || 'Bedienings- en laadsporen ter plaatse'}}</p>
              <p class="bi-p"><strong>Nominale hellingsgraad van de aansluiting:</strong> <strong>${{infra.hellingsgraad || '0-1 mm/m (vlak)'}}</strong></p>
              
              ${{hellingWarningHtml}}

              ${{termSpoorTableHtml}}

              <div style="background: #f1f5f9; border: 1px solid #cbd5e1; border-radius: 6px; padding: 10px 14px; margin: 12px 0; font-size: 9pt; color: #334155;">
                <strong>🌬️ Veiligheidsvoorschrift Hellingsgraad & Stormweer (Infrabel / DB Cargo):</strong> Conform Infrabel reglementering (PPGI & AR/RG) geldt bij aangekondigde storm of ontruiming steeds een minimale hellingswaarde van <strong>6 ‰</strong> voor de berekening van de immobilisatie van wagens, ongeacht de nominale hellingsgraad van het spoor.
              </div>
            </div>

            ${{terminalId === 'cro_brit' && !(draftDetails.hasConcept && draftDetails.fields.richting_lading) ? `
              <div id="sec4_3_2">
                <h4 class="bi-h3">4.3.2  Richting van de auto’s op de trein</h4>
                <div class="bi-word-callout">
                  <strong>RICHTING LADING:</strong> De neuzen van de auto’s op de trein dienen steeds gericht te zijn naar de <strong>ZEE (kust)</strong>. De koffers dienen steeds kant <strong>BRUGGE</strong> gericht te zijn bij binnenrijden/plaatsing.
                </div>
              </div>
            ` : (infra.richting_lading && infra.richting_lading !== 'NVT' && !infra.richting_lading.includes('dispatcher') ? `
              <div id="sec4_3_2">
                <h4 class="bi-h3">4.3.2  Richting van de lading</h4>
                <div class="bi-word-callout${{draftDetails.hasConcept && draftDetails.fields.richting_lading ? ' bi-draft-hl' : ''}}">
                  <strong>RICHTING LADING:</strong> ${{infra.richting_lading}}${{draftDetails.hasConcept && draftDetails.fields.richting_lading ? hlTag : ''}}
                </div>
              </div>
            ` : '')}}

            <div id="sec4_3_3">
              <h4 class="bi-h3">4.3.3  Beveiliging van de aansluiting</h4>
              ${{terminalId === 'cro_brit' && !(draftDetails.hasConcept && draftDetails.fields.beveiliging_infrabel) ? `
                <p class="bi-p">De aansluiting is beveiligd met een geslotteerde stuitklamp (stuitklamp 321) en een automatische spoorpoort. De sleutel (321) bevindt zich in de Siemensslotkast die is opgesteld nabij overweg 17 (afgesloten met Wilka G* sleutel).</p>
              ` : `
                <p class="bi-p${{draftDetails.hasConcept && draftDetails.fields.beveiliging_infrabel ? ' bi-draft-hl' : ''}}">De aansluiting is beveiligd met: <strong>${{infra.beveiliging_infrabel || 'Handbediende wissels en/of stootjukken'}}</strong>.${{draftDetails.hasConcept && draftDetails.fields.beveiliging_infrabel ? hlTag : ''}}</p>
              `}}
            </div>

            <div id="sec4_3_4">
              <h4 class="bi-h3">4.3.4  SSP Referentie</h4>
              <p class="bi-p">De SSP is raadpleegbaar in <strong>${{bi.installaties.moederbundel.ssp_referentie || bi.metadata.bron_referentie}}</strong>.</p>
            </div>
          </div>
        </div>

        <div class="bi-page-break"></div>

        ${{runningHeaderHtml}}

        <!-- HOOFDSTUK 5 -->
        <div id="sec5">
          <h2 class="bi-h1">5  Risico’s op deze site</h2>
          ${{terminalId === 'cro_brit' ? `
            <div id="sec5_1">
              <h3 class="bi-h2">5.1  Spoor 844 lijn 202B is maar gedeeltelijk uitgerust met een bovenleiding</h3>
              <p class="bi-p">Het spoor 844 lijn 202B is maar over een lengte van 55m voorbij het terugritsein KD-R.7 uitgerust met een bovenleiding. Na aankomst van een trein in de bundel Ramskapelle wordt de elektrische locomotief via deze reisweg verspoord. Let strikt op het einde-bovenleidingsbord!</p>
            </div>

            <div id="sec5_2">
              <h3 class="bi-h2">5.2  Overwegen op het traject bundel Ramskapelle – CRO Brittaniadok</h3>
              <p class="bi-p">Er bevinden zich meerdere overwegen op het traject (o.a. OW15 en OW17). Het wegverkeer houdt niet altijd rekening met de lichtsignalisatie. De overweg 17, pal aan de poort van SEA-RO Brittaniadok, wordt intens gebruikt door vrachtwagens, fietsers en voetgangers; wees hier extra alert voor!</p>
            </div>

            <div id="sec5_3">
              <h3 class="bi-h2">5.3  Stuitklamp ter beveiliging van de aansluiting</h3>
              <p class="bi-p">De aansluiting wordt beveiligd door stuitklamp 321. Vergewis u er zich steeds van dat deze open ligt vóór elke overschrijding, onder elke omstandigheid.</p>
            </div>

            <div id="sec5_4">
              <h3 class="bi-h2">5.4  Aanwezigheid andere Spoorwegondernemingen (SO)</h3>
              <p class="bi-p">Op de site kunnen andere spoorwegondernemingen actief zijn. Deze kunnen onterecht een rangeerbeweging uitvoeren. Maximale waakzaamheid en radiocontact houden is verplicht.</p>
            </div>
            ${{(bi.veiligheid_en_risicos || []).filter(r => r.type === 'PPGI Veiligheidsclausule' || isRiskChanged(r)).map((r, idx) => `
              <div id="sec5_extra_${{idx+1}}" class="${{isRiskChanged(r) ? 'bi-draft-hl' : ''}}" style="margin-top:8px;">
                <h3 class="bi-h2">5.${{5 + idx}}  ${{r.type}}: ${{r.omschrijving.split(':')[0]}}${{isRiskChanged(r) ? hlTag : ''}}</h3>
                <p class="bi-p">${{r.omschrijving.includes(':') ? r.omschrijving.split(':').slice(1).join(':').trim() : r.omschrijving}}</p>
                <p class="bi-p-small"><em>Bron: ${{r.bron || 'PPGI'}}</em></p>
              </div>
            `).join('')}}
          ` : `
            ${{(bi.veiligheid_en_risicos || []).filter(r => r.type !== 'Bedrijfsvoorschrift').map((r, idx) => `
              <div id="sec5_${{idx+1}}" class="${{isRiskChanged(r) ? 'bi-draft-hl' : ''}}" style="${{isRiskChanged(r) ? 'margin-bottom:8px;' : ''}}">
                <h3 class="bi-h2">5.${{idx+1}}  ${{r.type}}: ${{r.omschrijving.split(':')[0]}}${{isRiskChanged(r) ? hlTag : ''}}</h3>
                <p class="bi-p">${{r.omschrijving.includes(':') ? r.omschrijving.split(':').slice(1).join(':').trim() : r.omschrijving}}</p>
                <p class="bi-p-small"><em>Geverifieerde bron: ${{r.bron}}</em></p>
              </div>
            `).join('') || `
              <div id="sec5_1">
                <h3 class="bi-h2">5.1  Specifieke risico's</h3>
                <p class="bi-p">Waakzaamheid geboden voor wisselbediening, spoorbezetting en stootjukken conform de plaatselijke instructies.</p>
              </div>
            `}}
          `}}
        </div>

        <div id="sec6" style="margin-top:20px;">
          <h2 class="bi-h1">6  Bijzonderheden</h2>
          <p ${{editAttr('bijzonderheden')}}>${{secTexts.bijzonderheden}}</p>
        </div>

        <div class="bi-page-break"></div>

        ${{runningHeaderHtml}}

        <!-- HOOFDSTUK 7 -->
        <div id="sec7">
          <h2 class="bi-h1">7  Bedieningsinstructie</h2>

          <div id="sec7_1">
            <h3 class="bi-h2">7.1  Voorwaarden om deze bediening uit te voeren</h3>
            
            <p class="bi-p"><strong>Treinbestuurder:</strong></p>
            <ul style="padding-left: 22px; font-size: 9.5pt; line-height: 1.45; margin-bottom: 8px;">
              <li>Geldig Aanvullend Bevoegdheidsbewijs (AB) DB Cargo Belgium;</li>
              <li>Kennis van deze bediening en deze bedieningsinstructie;</li>
              <li>PBM’s: Veiligheidshelm, handschoenen, gele fluo veiligheidskledij, gehoorbescherming en veiligheidsschoenen S3;</li>
              <li>De nodige lijnkennis vermeld op het aanvullend bevoegdheidsbewijs;</li>
              <li>Certificaat “${{bi.hierarchie_levels.level_3_zone.naam}} – ${{bi.metadata.terminal_naam}}” in RailCube.</li>
            </ul>

            <p class="bi-p"><strong>Schouwer / Rangeerder:</strong></p>
            <ul style="padding-left: 22px; font-size: 9.5pt; line-height: 1.45; margin-bottom: 8px;">
              <li>Geldig attest DB Cargo Belgium;</li>
              <li>Kennis van deze bediening en bedieningsinstructie;</li>
              <li>PBM’s: Veiligheidshelm, handschoenen, gele fluo veiligheidskledij, gehoorbescherming & veiligheidsschoenen S3;</li>
              <li>Certificaat “${{bi.hierarchie_levels.level_3_zone.naam}} – ${{bi.metadata.terminal_naam}}” in RailCube.</li>
            </ul>

            <p class="bi-p"><strong>Hulponderneming:</strong></p>
            <ul style="padding-left: 22px; font-size: 9.5pt; line-height: 1.45; margin-bottom: 8px;">
              <li>Geldig attest en toelating DB Cargo Belgium;</li>
              <li>Kennis van deze bediening / instructie;</li>
              <li>Voorgeschreven PBM’s en RailCube kwalificatie.</li>
            </ul>
          </div>

          <div id="sec7_2">
            <h3 class="bi-h2">7.2  Bedieningstijden</h3>
            ${{table10Html}}
          </div>

          <div id="sec7_3">
            <h3 class="bi-h2">7.3  Plaatselijke regelgeving</h3>
            
            <div id="sec7_3_1">
              <h4 class="bi-h3">7.3.1  Toegelaten rangeringen</h4>
              <p ${{editAttr('rangeringen')}}>${{secTexts.rangeringen}}</p>
            </div>

            <div id="sec7_3_2">
              <h4 class="bi-h3">7.3.2  Snelheden</h4>
              <p ${{editAttr('snelheden')}}>${{secTexts.snelheden}}</p>
            </div>

            <div id="sec7_3_3">
              <h4 class="bi-h3">7.3.3  Immobilisatie</h4>
              <p ${{editAttr('immobilisatie')}}>${{secTexts.immobilisatie}}</p>
              <div class="bi-word-callout">
                <strong>🌪️ STORMWEER REGLEMENTERING:</strong> Indien er stormweer actief is of aangekondigd wordt, dient men rekening te houden met een minimum hellingswaarde van <strong>6 ‰</strong> voor het berekenen van de immobilisatiekracht. Bijkomend moet er nagekeken worden of alle voertuigen onderling met elkaar gekoppeld zijn. Het gebruik van stopblokken is <strong>STRIKT VERBODEN</strong>.
              </div>
            </div>

            <div id="sec7_3_4">
              <h4 class="bi-h3">7.3.4  Remproeven en technische controles</h4>
              <p ${{editAttr('remproeven')}}>${{secTexts.remproeven}}</p>
            </div>
          </div>

          <div id="sec7_4">
            <h3 class="bi-h2">7.4  Bedienen van ${{bi.metadata.terminal_naam}}</h3>

            <div id="sec7_4_1">
              <h4 class="bi-h3">7.4.1  Een rit aanvragen van ${{bi.metadata.moederbundel_naam}} naar ${{bi.metadata.terminal_naam}}</h4>
              ${{terminalId === 'cro_brit' ? `
                <p class="bi-p">De rit naar CRO Brittaniadok dient aangevraagd te worden bij Infrabel Blok 7. Om een beweging vanuit bundel Ramskapelle naar CRO te kunnen toelaten:</p>
                <ul style="padding-left: 22px; font-size: 9.5pt; line-height: 1.45; margin-bottom: 6px;">
                  <li>Dienen ze te beschikken over het slot 321FR;</li>
                  <li>Mogen er geen rangeringen meer plaatsvinden op het spoor 872;</li>
                  <li>Tijdens rangeringen zijn ritten naar Ramskapelle strikt verboden!</li>
                </ul>
                <p class="bi-p">Dit om te vermijden dat er treinen kop-aan-kop komen te staan t.h.v. de seinen MD-R.7 en ND-R.7.</p>
              ` : `
                <p class="bi-p">De bedieningsrit naar ${{bi.metadata.terminal_naam}} dient te worden aangevraagd bij <strong>${{bi.hierarchie_levels.level_3_zone.seinhuis}}</strong>. Vergewis je van de toelating, de actuele spoorbezetting en de reisweg alvorens de beweging aan te vatten.</p>
              `}}
            </div>

            <div id="sec7_4_2">
              <h4 class="bi-h3">7.4.2  Rit naar ${{bi.metadata.terminal_naam}} (Aanvoer / Toegang)</h4>
              ${{stepTable12Html}}
            </div>

            <div id="sec7_4_3">
              <h4 class="bi-h3">7.4.3  Plaatsen wagens op ${{bi.metadata.terminal_naam}}</h4>
              ${{terminalId === 'cro_brit' ? `
                <p class="bi-p">Het plaatsen van wagens gebeurt als opduwen van bundel Ramskapelle naar de bediening CRO. Controleer stand autolichten (kant kust).</p>
              ` : `
                <p class="bi-p">Het plaatsen van de wagens gebeurt als bedieningsbeweging vanuit ${{bi.metadata.moederbundel_naam}} naar de bedieningssporen van ${{bi.metadata.terminal_naam}}. Controleer steeds de immobilisatie (schroefremmen/spieën) en het vrijsignalisatiepunt.</p>
              `}}
            </div>

            ${{stepTableProc2Html ? `
              <div id="sec7_4_2b" style="margin-top:14px;">
                <h4 class="bi-h3">7.4.3b  Rangeringen van/naar de Terminal tot op spoor 872</h4>
                ${{stepTableProc2Html}}
              </div>
            ` : ''}}

            <div id="sec7_4_4" style="margin-top:14px;">
              <h4 class="bi-h3">7.4.4  Uithalen wagens of verlaten van ${{bi.metadata.terminal_naam}} (Afvoer)</h4>
              ${{terminalId === 'cro_brit' ? `
                <p class="bi-p">Let bij het uithalen van een trein op volgende zaken: aangebrachte ketting aan het stootjuk; vaste handremmen losmaken.</p>
              ` : `
                <p class="bi-p">Controleer vóór vertrek of alle immobilisatiemiddelen verwijderd zijn, de koppeling en remleiding in orde zijn en vraag de vertrektoelating aan bij <strong>${{bi.hierarchie_levels.level_3_zone.seinhuis}}</strong>.</p>
              `}}
              ${{stepTable13Html}}
            </div>
          </div>
        </div>

        <div class="bi-page-break"></div>

        ${{runningHeaderHtml}}

        <!-- HOOFDSTUK 8 -->
        <div id="sec8">
          <h2 class="bi-h1">8  Versiebeheer & Wijzigingenlogboek (Changelog)</h2>
          <p class="bi-p">Onderstaand overzicht bevat de volledige traceerbare versiehistoriek van deze instructie. Bij elke nieuwe generatie of update worden de wijzigingen automatisch geregistreerd:</p>
          ${{table3Html}}
        </div>
      `;
    }}

    // ========================================================
    // STATE VOOR BI-DRAFTS, PUBLICEREN, SUPABASE & PPGI-UPLOAD
    // ========================================================
    const STORAGE_BI_LIFECYCLE_KEY = 'db_cargo_bi_lifecycle_v1';
    let biLifecycleStore = {{}}; // {{ termId: {{ status: 'draft'|'pending_qshe'|'active', author_approved_by, author_approved_at, qshe_approved_by, qshe_approved_at }} }}
    let pendingBiTab = 'draft'; // 'draft' | 'qshe'
    let pendingApprovalMode = null; // 'author' | 'qshe'

    try {{
      const lcRaw = localStorage.getItem(STORAGE_BI_LIFECYCLE_KEY);
      if (lcRaw) biLifecycleStore = JSON.parse(lcRaw);
    }} catch(e) {{}}

    function saveBiLifecycleStore() {{
      try {{ localStorage.setItem(STORAGE_BI_LIFECYCLE_KEY, JSON.stringify(biLifecycleStore)); }} catch(e) {{}}
    }}

    function getBiLifecycleStatus(termId) {{
      if (biLifecycleStore[termId] && biLifecycleStore[termId].status) {{
        return biLifecycleStore[termId].status;
      }}
      const loc = (typeof allItems !== 'undefined') ? allItems.find(x => x.id === termId) : null;
      return (loc && loc.has_bi) ? 'active' : 'draft';
    }}

    function togglePendingBiDrawer(forceOpen) {{
      const drawer = document.getElementById('biPendingDrawer');
      const btn = document.getElementById('btnTogglePendingBis');
      if (!drawer) return;
      const next = (typeof forceOpen === 'boolean') ? forceOpen : !drawer.classList.contains('open');
      drawer.classList.toggle('open', next);
      if (btn) btn.classList.toggle('open', next);
      if (next) renderPendingBiDrawer();
    }}

    function setPendingBiTab(tab) {{
      pendingBiTab = tab;
      document.getElementById('btnPendingTabDraft')?.classList.toggle('active', tab === 'draft');
      document.getElementById('btnPendingTabQshe')?.classList.toggle('active', tab === 'qshe');
      renderPendingBiDrawer();
    }}

    function renderPendingBiDrawer() {{
      const terminals = (typeof allItems !== 'undefined') ? allItems.filter(x => !x.is_bundel) : [];
      const draftItems = terminals.filter(t => getBiLifecycleStatus(t.id) === 'draft');
      const qsheItems = terminals.filter(t => getBiLifecycleStatus(t.id) === 'pending_qshe');

      const totalEl = document.getElementById('biPendingTotalCount');
      const dCnt = document.getElementById('pendingDraftCnt');
      const qCnt = document.getElementById('pendingQsheCnt');
      if (totalEl) totalEl.textContent = draftItems.length + qsheItems.length;
      if (dCnt) dCnt.textContent = draftItems.length;
      if (qCnt) qCnt.textContent = qsheItems.length;

      const listEl = document.getElementById('biPendingList');
      if (!listEl) return;

      const items = (pendingBiTab === 'qshe') ? qsheItems : draftItems;
      if (items.length === 0) {{
        listEl.innerHTML = `<div style="font-size:11.5px; color:#64748b; padding:8px; text-align:center;">${{pendingBiTab === 'qshe' ? "Geen BI's in afwachting van QSHE." : 'Alle locaties zijn ingediend of actief.'}}</div>`;
        return;
      }}

      listEl.innerHTML = items.sort((a, b) => a.name.localeCompare(b.name, 'nl')).map(loc => {{
        const isSel = loc.id === currentSelectedBiTerminalId;
        const lc = biLifecycleStore[loc.id] || {{}};
        const sub = pendingBiTab === 'qshe'
          ? `Auteur OK (${{lc.author_approved_by || 'Auteur'}})`
          : `${{loc.zone_name || loc.zone || ''}}`;
        return `
          <button class="bi-pending-item ${{isSel ? 'selected' : ''}}" onclick="selectPendingBi('${{loc.id}}')">
            <span style="font-size:12px; font-weight:600; color:#0f172a;">${{loc.name}}</span>
            <span style="font-size:10.5px; color:${{pendingBiTab === 'qshe' ? '#b45309' : '#64748b'}};">${{sub}}</span>
          </button>
        `;
      }}).join('');
    }}

    function selectPendingBi(termId) {{
      currentSelectedBiTerminalId = termId;
      renderBiDocument(termId);
      renderPendingBiDrawer();
    }}

    function updateBiLifecycleBar(termId) {{
      const bar = document.getElementById('biLifecycleBar');
      if (!bar) return;
      const status = getBiLifecycleStatus(termId);
      const lc = biLifecycleStore[termId] || {{}};

      if (status === 'active') {{
        bar.classList.remove('active');
        return;
      }}

      bar.classList.add('active');
      const s1 = document.getElementById('lcStep1');
      const s2 = document.getElementById('lcStep2');
      const s3 = document.getElementById('lcStep3');
      const txt = document.getElementById('biLifecycleStatusText');
      const acts = document.getElementById('biLifecycleActions');

      if (status === 'draft') {{
        s1.className = 'bi-lc-step current';
        s2.className = 'bi-lc-step';
        s3.className = 'bi-lc-step';
        txt.innerHTML = '<strong>Opmaak:</strong> Nog geen actieve BI. Herlees en laat goedkeuren door een auteur om door te sturen naar QSHE.';
        acts.innerHTML = `<button class="btn-bi-primary" onclick="openBiApprovalModal('author')">Goedkeuren door Auteur →</button>`;
      }} else if (status === 'pending_qshe') {{
        s1.className = 'bi-lc-step done';
        s2.className = 'bi-lc-step current';
        s3.className = 'bi-lc-step';
        txt.innerHTML = `<strong>Wacht op QSHE:</strong> Auteur goedgekeurd door <strong>${{lc.author_approved_by || 'Auteur'}}</strong> (${{lc.author_approved_at || ''}}). Wordt actief na groen licht QSHE.`;
        acts.innerHTML = `
          <button class="btn-bi-secondary" onclick="revertBiToDraft('${{termId}}')">Terug naar opmaak</button>
          <button class="btn-bi-primary" style="background:linear-gradient(135deg,#059669,#047857) !important;" onclick="openBiApprovalModal('qshe')">QSHE Groen Licht (Activeer)</button>
        `;
      }}
    }}

    function openBiApprovalModal(mode) {{
      pendingApprovalMode = mode;
      const bi = getResolvedBiForTerminal(currentSelectedBiTerminalId);
      const title = document.getElementById('biApprovalModalTitle');
      const intro = document.getElementById('biApprovalModalIntro');
      const lbl = document.getElementById('biApprovalPersonLabel');
      const inp = document.getElementById('biApprovalPersonInput');
      const note = document.getElementById('biApprovalNoteInput');
      const btn = document.getElementById('biApprovalConfirmBtn');

      if (note) note.value = '';
      if (mode === 'author') {{
        title.textContent = 'Goedkeuring door Auteur';
        intro.innerHTML = `Bevestig dat <strong>${{bi.metadata.terminal_naam}}</strong> is herlezen en goedgekeurd. De BI gaat hierna naar het tussenstadium <strong>Wacht op QSHE</strong>.`;
        lbl.textContent = 'Naam Auteur';
        inp.value = 'Bart VERCAEMPST Teamleader DBC.BE';
        btn.textContent = 'Goedkeuren & naar QSHE';
      }} else {{
        title.textContent = 'QSHE Groen Licht — BI Activeren';
        intro.innerHTML = `Bevestig het groen licht van <strong>QSHE</strong> voor <strong>${{bi.metadata.terminal_naam}}</strong>. De BI wordt hierdoor officieel <strong>Actief</strong> en verplaatst naar Actieve BI's.`;
        lbl.textContent = 'Naam QSHE-verantwoordelijke';
        inp.value = 'QSHE Afdeling DB Cargo Belgium';
        btn.textContent = 'Groen licht & Activeren';
      }}
      document.getElementById('biApprovalModal')?.classList.add('active');
    }}

    function closeBiApprovalModal() {{
      document.getElementById('biApprovalModal')?.classList.remove('active');
    }}

    function revertBiToDraft(termId) {{
      biLifecycleStore[termId] = Object.assign({{}}, biLifecycleStore[termId] || {{}}, {{ status: 'draft' }});
      saveBiLifecycleStore();
      renderPendingBiDrawer();
      updateBiLifecycleBar(termId);
      showToast('BI teruggezet naar Opmaak.', 'info');
    }}

    async function confirmBiApprovalAction() {{
      const termId = currentSelectedBiTerminalId;
      const person = (document.getElementById('biApprovalPersonInput')?.value || '').trim();
      const note = (document.getElementById('biApprovalNoteInput')?.value || '').trim();
      if (!person) {{
        alert('Vul een naam in.');
        return;
      }}
      const now = new Date();
      const formattedDate = `${{String(now.getDate()).padStart(2,'0')}}-${{String(now.getMonth()+1).padStart(2,'0')}}-${{now.getFullYear()}}`;
      const bi = getResolvedBiForTerminal(termId);
      const prevLc = biLifecycleStore[termId] || {{}};

      if (pendingApprovalMode === 'author') {{
        biLifecycleStore[termId] = Object.assign({{}}, prevLc, {{
          status: 'pending_qshe',
          author_approved_by: person,
          author_approved_at: formattedDate
        }});
        saveBiLifecycleStore();

        // Per versie slechts 1 regel in versiehistoriek: werk bestaande versieregel bij (geen dubbele rijen)
        let versions = bi.versiebeheer ? JSON.parse(JSON.stringify(bi.versiebeheer)) : [];
        const curVer = bi.metadata.huidige_versie || '1.0';
        const existingIdx = versions.findIndex(v => String(v.versie) === String(curVer));
        if (existingIdx >= 0) {{
          versions[existingIdx].auteur = person;
          versions[existingIdx].datum = formattedDate;
          if (note) versions[existingIdx].wijziging = note;
        }} else {{
          versions.push({{
            versie: curVer,
            datum: formattedDate,
            auteur: person,
            wijziging: note || 'Eerste uitgave conform uniforme structuur.'
          }});
        }}
        const existingParts = String(bi.metadata.auteurs || '').split(/[;,]/).map(s => s.trim()).filter(Boolean);
        if (!existingParts.some(p => p.toLowerCase().includes(person.toLowerCase()))) existingParts.push(person);
        const record = Object.assign({{}}, customVersionsStore[termId] || {{}}, {{
          huidige_versie: bi.metadata.huidige_versie || '1.0',
          versie_datum: formattedDate,
          auteurs: existingParts.join('; '),
          lifecycle: biLifecycleStore[termId],
          versiebeheer: versions
        }});
        customVersionsStore[termId] = record;
        try {{ localStorage.setItem(STORAGE_CUSTOM_BI_VERSIONS_KEY, JSON.stringify(customVersionsStore)); }} catch(e) {{}}
        pushPublishedBiToSupabase(termId, bi, record);

        closeBiApprovalModal();
        pendingBiTab = 'qshe';
        setPendingBiTab('qshe');
        renderBiDocument(termId);
        showToast(`✓ Goedgekeurd door auteur (${{person}}). Wacht nu op QSHE groen licht.`, 'success');
      }} else if (pendingApprovalMode === 'qshe') {{
        biLifecycleStore[termId] = Object.assign({{}}, prevLc, {{
          status: 'active',
          qshe_approved_by: person,
          qshe_approved_at: formattedDate
        }});
        saveBiLifecycleStore();

        // Zet locatie op has_bi = true op de kaart + herteken markers/lijst
        const loc = (typeof allItems !== 'undefined') ? allItems.find(x => x.id === termId) : null;
        if (loc) {{
          loc.has_bi = true;
          loc.bi_version = 'v1.0';
          if (typeof buildMapMarkers === 'function') buildMapMarkers();
          if (typeof handleFilter === 'function') handleFilter();
        }}

        // QSHE-goedkeuring staat onder 1.4 Autorisatie, NIET als extra regel in versiehistoriek (1 uitleg per versie)
        const versions = bi.versiebeheer ? JSON.parse(JSON.stringify(bi.versiebeheer)) : [];
        const record = Object.assign({{}}, customVersionsStore[termId] || {{}}, {{
          huidige_versie: bi.metadata.huidige_versie || '1.0',
          versie_datum: formattedDate,
          auteurs: bi.metadata.auteurs,
          qshe_approved_by: person,
          qshe_approved_at: formattedDate,
          lifecycle: biLifecycleStore[termId],
          versiebeheer: versions
        }});
        customVersionsStore[termId] = record;
        try {{ localStorage.setItem(STORAGE_CUSTOM_BI_VERSIONS_KEY, JSON.stringify(customVersionsStore)); }} catch(e) {{}}
        closeBiApprovalModal();
        populateBiSelectDropdown(true);
        renderPendingBiDrawer();
        renderBiDocument(termId);
        showToast(`✓ QSHE groen licht geregistreerd! ${{bi.metadata.terminal_naam}} is nu een Actieve BI.`, 'success');
        pushPublishedBiToSupabase(termId, bi, record);
      }}
    }}

    const STORAGE_BI_DRAFTS_KEY = 'db_cargo_bi_drafts_v1';
    const STORAGE_AI_SETTINGS_KEY = 'db_cargo_ai_settings_v1';
    const STORAGE_DISMISSED_PROPS_KEY = 'db_cargo_dismissed_props_v1';

    let biDraftsStore = {{}};
    let dismissedProposalsStore = {{}};
    let biEditorOpen = false;
    let biEditorActiveTab = 'algemeen';

    let uploadedPpgiState = {{
      fileName: '',
      pageCount: 0,
      text: '',
      detectedZone: '',
      detectedVersion: '',
      selectedZone: 'auto'
    }};
    const STORAGE_PPGI_PROPOSALS_KEY = 'db_cargo_ppgi_proposals_v2';
    const STORAGE_PPGI_ARCHIVE_KEY = 'db_cargo_ppgi_archive_v2';
    const STORAGE_PPGI_HISTORY_KEY = 'db_cargo_ppgi_upload_history_v1';
    let activePpgiProposals = [];
    let archivedPpgiProposals = [];
    let ppgiUploadHistory = [];
    let pendingDuplicatePpgiContext = null;
    let ppgiListMode = 'open'; // 'open' | 'archive'
    try {{
      const savedP = localStorage.getItem(STORAGE_PPGI_PROPOSALS_KEY);
      if (savedP) activePpgiProposals = JSON.parse(savedP);
      const savedA = localStorage.getItem(STORAGE_PPGI_ARCHIVE_KEY);
      if (savedA) archivedPpgiProposals = JSON.parse(savedA);
      const savedH = localStorage.getItem(STORAGE_PPGI_HISTORY_KEY);
      if (savedH) ppgiUploadHistory = JSON.parse(savedH);
    }} catch(e) {{}}
    let activePpgiAnalysisMeta = null;

    try {{
      const dRaw = localStorage.getItem(STORAGE_BI_DRAFTS_KEY);
      if (dRaw) biDraftsStore = JSON.parse(dRaw);
    }} catch(e) {{}}
    try {{
      const disRaw = localStorage.getItem(STORAGE_DISMISSED_PROPS_KEY);
      if (disRaw) dismissedProposalsStore = JSON.parse(disRaw);
    }} catch(e) {{}}

    function saveBiDraftsStore() {{
      try {{ localStorage.setItem(STORAGE_BI_DRAFTS_KEY, JSON.stringify(biDraftsStore)); }} catch(e) {{}}
    }}

    function getAiSettings() {{
      try {{
        const raw = localStorage.getItem(STORAGE_AI_SETTINGS_KEY);
        if (raw) {{
          const parsed = JSON.parse(raw);
          return {{
            apiKey: String(parsed.apiKey || '').trim(),
            model: String(parsed.model || 'gemini-4-hydrogen').trim() || 'gemini-4-hydrogen'
          }};
        }}
      }} catch(e) {{}}
      return {{ apiKey: '', model: 'gemini-4-hydrogen' }};
    }}

    function updateAiEngineBadge() {{
      const cfg = getAiSettings();
      const el = document.getElementById('aiEngineBadgeText');
      if (el) {{
        el.textContent = cfg.apiKey ? 'Gemini AI (Actief)' : 'AI-instellingen';
      }}
    }}

    function openAiSettingsModal() {{
      const cfg = getAiSettings();
      const keyIn = document.getElementById('geminiApiKeyInput');
      const modSel = document.getElementById('geminiModelSelect');
      const stEl = document.getElementById('aiApiTestStatus');
      if (keyIn) keyIn.value = cfg.apiKey || '';
      if (modSel) {{
        const wanted = cfg.model || 'gemini-4-hydrogen';
        const hasOpt = Array.from(modSel.options).some(o => o.value === wanted);
        if (!hasOpt && wanted) {{
          const opt = document.createElement('option');
          opt.value = wanted;
          opt.textContent = wanted;
          modSel.appendChild(opt);
        }}
        modSel.value = wanted;
      }}
      if (stEl) {{
        stEl.className = 'ppgi-api-test-status';
        stEl.textContent = '';
      }}
      document.getElementById('aiSettingsModal')?.classList.add('active');
    }}

    function closeAiSettingsModal() {{
      document.getElementById('aiSettingsModal')?.classList.remove('active');
    }}

    async function discoverAvailableGeminiModels(apiKey) {{
      const resp = await fetch(`https://generativelanguage.googleapis.com/v1beta/models?key=${{encodeURIComponent(apiKey)}}`);
      const data = await resp.json().catch(() => ({{}}));
      if (!resp.ok) {{
        const msg = data?.error?.message || `HTTP ${{resp.status}}`;
        throw new Error(`HTTP ${{resp.status}}: ${{msg}}`);
      }}
      const models = Array.isArray(data.models) ? data.models : [];
      const genModels = models
        .filter(m => Array.isArray(m.supportedGenerationMethods) && m.supportedGenerationMethods.includes('generateContent'))
        .map(m => String(m.name || '').replace(/^models\//, ''))
        .filter(name => /^gemini/i.test(name) && !/(embedding|imagen|veo|tts|audio|robotics|aqa|bison|gecko|image|live|computer-use|deep-research|customtools|banana)/i.test(name));

      // Rangschik: stabiele Flash/Hydrogen tekstmodellen (met ruime free-tier quota) eerst
      const scoreModel = (m) => {{
        const low = m.toLowerCase();
        let s = 0;
        if (low === 'gemini-2.5-flash') s += 500;
        else if (low === 'gemini-flash-latest') s += 480;
        else if (low === 'gemini-2.5-flash-lite') s += 460;
        else if (low === 'gemini-4-hydrogen') s += 450;
        else if (low === 'gemini-3.8-flash') s += 440;
        else if (low.includes('gemini-3') && low.includes('flash')) s += 420;
        else if (low.includes('gemini-2.5') && low.includes('flash')) s += 400;
        else if (low.includes('gemini-2.0') && low.includes('flash')) s += 350;
        else if (low.includes('gemini-4')) s += 320;
        else if (low.includes('gemini-3')) s += 300;
        else if (low.includes('gemini-2.5')) s += 260;
        else if (low.includes('pro-latest')) s += 220;
        if (low.includes('flash')) s += 30;
        if (low.includes('preview') || low.includes('exp')) s -= 40;
        return s;
      }};
      return Array.from(new Set(genModels)).sort((a, b) => scoreModel(b) - scoreModel(a));
    }}

    async function testGeminiApiConnection() {{
      const apiKey = (document.getElementById('geminiApiKeyInput')?.value || '').trim();
      const modSel = document.getElementById('geminiModelSelect');
      const stEl = document.getElementById('aiApiTestStatus');
      const btn = document.getElementById('btnTestGeminiApi');
      if (!stEl) return;

      if (!apiKey) {{
        stEl.className = 'ppgi-api-test-status err';
        stEl.textContent = 'Vul eerst een Gemini API-sleutel in.';
        return;
      }}

      stEl.className = 'ppgi-api-test-status loading';
      stEl.textContent = 'Verbinding testen met Google Gemini API...';
      if (btn) btn.disabled = true;

      try {{
        const genModels = await discoverAvailableGeminiModels(apiKey);
        if (genModels.length === 0) {{
          stEl.className = 'ppgi-api-test-status err';
          stEl.innerHTML = '<strong>Geen geschikte Gemini-tekstmodellen gevonden op deze sleutel.</strong>';
          return;
        }}

        const chosen = modSel ? modSel.value : '';
        const bestAvailable = genModels.includes(chosen) ? chosen : genModels[0];

        if (modSel) {{
          modSel.innerHTML = '';
          genModels.slice(0, 12).forEach((m, idx) => {{
            const opt = document.createElement('option');
            opt.value = m;
            opt.textContent = idx === 0 ? `${{m}} (Aanbevolen voor jouw sleutel)` : m;
            modSel.appendChild(opt);
          }});
          modSel.value = bestAvailable;
        }}

        stEl.className = 'ppgi-api-test-status ok';
        stEl.innerHTML = `<strong>Verbinding geslaagd.</strong> ${{genModels.length}} werkende modellen gedetecteerd. Geselecteerd: <strong>${{bestAvailable}}</strong> (klik op Opslaan).`;
      }} catch(err) {{
        stEl.className = 'ppgi-api-test-status err';
        stEl.innerHTML = `<strong>Verbinding mislukt:</strong> ${{err.message || err}}`;
      }} finally {{
        if (btn) btn.disabled = false;
      }}
    }}

    function saveAiSettings() {{
      const apiKey = (document.getElementById('geminiApiKeyInput')?.value || '').trim();
      const model = document.getElementById('geminiModelSelect')?.value || 'gemini-4-hydrogen';
      try {{
        localStorage.setItem(STORAGE_AI_SETTINGS_KEY, JSON.stringify({{ apiKey, model }}));
      }} catch(e) {{}}
      updateAiEngineBadge();
      closeAiSettingsModal();
      showToast(apiKey ? `Gemini AI-sleutel opgeslagen (${{model}}).` : 'Lokale PPGI-analyser actief.', 'success');
    }}

    function clearAiSettings() {{
      try {{ localStorage.removeItem(STORAGE_AI_SETTINGS_KEY); }} catch(e) {{}}
      const keyIn = document.getElementById('geminiApiKeyInput');
      if (keyIn) keyIn.value = '';
      updateAiEngineBadge();
      closeAiSettingsModal();
      showToast('Gemini API-sleutel gewist. Lokale PPGI-analyser actief.', 'info');
    }}

    // ========================================================
    // SUPABASE SYNCHRONISATIE VOOR GEPUBLICEERDE BI-VERSIES
    // ========================================================
    async function syncPublishedBiVersionsFromSupabase() {{
      if (typeof supabaseClient === 'undefined' || !supabaseClient || typeof supabaseConnected === 'undefined' || !supabaseConnected) return;
      try {{
        const {{ data, error }} = await supabaseClient.from('bi_versions').select('*');
        if (error || !data) return;
        let updated = false;
        data.forEach(row => {{
          if (row && row.terminal_id) {{
            customVersionsStore[row.terminal_id] = {{
              huidige_versie: row.huidige_versie,
              versie_datum: row.versie_datum,
              auteurs: row.auteurs,
              overrides: row.overrides || {{}},
              versiebeheer: row.versiebeheer || []
            }};
            updated = true;
          }}
        }});
        if (updated) {{
          try {{ localStorage.setItem(STORAGE_CUSTOM_BI_VERSIONS_KEY, JSON.stringify(customVersionsStore)); }} catch(e) {{}}
          if (currentMainTab === 'bi' && currentSelectedBiTerminalId) {{
            renderBiDocument(currentSelectedBiTerminalId);
          }}
        }}
      }} catch(e) {{
        console.warn('Supabase bi_versions sync skipped:', e);
      }}
    }}

    async function pushPublishedBiToSupabase(termId, bi, record) {{
      if (typeof supabaseClient === 'undefined' || !supabaseClient || typeof supabaseConnected === 'undefined' || !supabaseConnected) return false;
      try {{
        const payload = {{
          terminal_id: termId,
          regio_id: (bi.hierarchie_levels && bi.hierarchie_levels.level_2_regio && bi.hierarchie_levels.level_2_regio.code) || 'west_vlaanderen',
          zone_id: (bi.hierarchie_levels && bi.hierarchie_levels.level_3_zone && bi.hierarchie_levels.level_3_zone.code) || 'zeebrugge',
          huidige_versie: record.huidige_versie,
          versie_datum: record.versie_datum,
          auteurs: record.auteurs,
          overrides: record.overrides || {{}},
          versiebeheer: record.versiebeheer || [],
          updated_at: new Date().toISOString()
        }};
        const {{ error }} = await supabaseClient.from('bi_versions').upsert(payload, {{ onConflict: 'terminal_id' }});
        return !error;
      }} catch(e) {{
        return false;
      }}
    }}

    // ========================================================
    // GEIJKTE BI-EDITOR & AUTOMATISCHE DIFF-DETECTIE
    // ========================================================
    function getBasePublishedBi(termId) {{
      // Haalt de laatst gepubliceerde BI op ZONDER actieve concept-wijzigingen
      const savedDraft = biDraftsStore[termId];
      delete biDraftsStore[termId];
      const base = getResolvedBiForTerminal(termId);
      if (savedDraft) biDraftsStore[termId] = savedDraft;
      return base;
    }}

    const BI_TEXT_SECTIONS_META = [
      {{ key: 'doel', label: 'Hoofdstuk 1.1 — Doel' }},
      {{ key: 'ontsnappingsroutes', label: 'Hoofdstuk 3.1 — Ontsnappingsroutes' }},
      {{ key: 'bijzonderheden', label: 'Hoofdstuk 6 — Bijzonderheden' }},
      {{ key: 'rangeringen', label: 'Hoofdstuk 7.3.1 — Toegelaten rangeringen' }},
      {{ key: 'snelheden', label: 'Hoofdstuk 7.3.2 — Snelheden' }},
      {{ key: 'immobilisatie', label: 'Hoofdstuk 7.3.3 — Immobilisatie' }},
      {{ key: 'remproeven', label: 'Hoofdstuk 7.3.4 — Remproeven & technische controles' }}
    ];

    function getBiSectionTexts(bi) {{
      const tid = bi.terminal_id || '';
      const mbNaam = (bi.installaties && bi.installaties.moederbundel && bi.installaties.moederbundel.naam) || '';
      const zoneNaam = (bi.hierarchie_levels && bi.hierarchie_levels.level_3_zone && bi.hierarchie_levels.level_3_zone.naam) || '';
      const defaults = {{
        doel: `Het beschrijven van een uniforme en veilige werkwijze op de bediening van ${{bi.metadata.terminal_naam}} en omliggende bundelsporen.`,
        ontsnappingsroutes: `Op de terminal ${{bi.metadata.terminal_naam}} zijn er geen specifieke gemarkeerde ontsnappingsroutes aangeduid. Bij nood verlaat men het spoor via de breedste veilige zijde weg van het spoorverkeer.`,
        bijzonderheden: tid === 'cro_brit'
          ? 'Lijnkennis van L202B en havenlijnen Zeebrugge is te allen tijde vereist.'
          : `Lijnkennis van ${{mbNaam}} en actiezone ${{zoneNaam}} is te allen tijde vereist.`,
        rangeringen: 'Enkel de “Gewone rangering” is toegelaten (= opgeduwde of getrokken beweging in kleine beweging).',
        snelheden: 'De maximumsnelheid op heel de site bedraagt 5 km/h, zowel voor een getrokken als opgeduwde beweging.',
        immobilisatie: 'Stellen moeten geïmmobiliseerd worden door middel van schroefremmen. In alle omstandigheden is een rempercentage van 2% vereist voor het immobiliseren van voertuigen.',
        remproeven: 'Technische controle, remproeven en onderzoek van wagens en lading mag enkel worden uitgevoerd door een bevoegde schouwer/rangeerder in het bezit van een geldig attest. Remproeven mogen ook door de bestuurder alleen uitgevoerd worden bij afwezigheid van ander personeel.'
      }};
      return Object.assign(defaults, (bi && bi.teksten) || {{}});
    }}

    function ensureBiDraft(termId) {{
      if (!biDraftsStore[termId]) {{
        const base = getBasePublishedBi(termId);
        const infra = base.infrastructuur || (base.installaties && base.installaties.terminal) || {{}};
        biDraftsStore[termId] = {{
          overrides: {{
            bron_referentie: base.metadata.bron_referentie || '',
            bedieningstijden: (base.plaatselijke_regelgeving && base.plaatselijke_regelgeving.bedieningstijden) || '',
            beveiliging_infrabel: infra.beveiliging_infrabel || '',
            richting_lading: infra.richting_lading || '',
            toegangsspoor: infra.toegangsspoor || '',
            teksten: JSON.parse(JSON.stringify(getBiSectionTexts(base))),
            specifieke_risicos: JSON.parse(JSON.stringify((base.veiligheid_en_risicos || []).filter(r => r.type !== 'Bedrijfsvoorschrift'))),
            procedures: JSON.parse(JSON.stringify(base.procedures || {{}})),
            contacten_extra: JSON.parse(JSON.stringify((base.contactpersonen && base.contactpersonen.realtime) || []))
          }},
          adoptedProposalIds: [],
          adoptedNotes: []
        }};
      }} else if (!biDraftsStore[termId].overrides.teksten) {{
        const base = getBasePublishedBi(termId);
        biDraftsStore[termId].overrides.teksten = JSON.parse(JSON.stringify(getBiSectionTexts(base)));
      }}
      return biDraftsStore[termId];
    }}

    function computeBiDraftDiffs(termId) {{
      const draft = biDraftsStore[termId];
      if (!draft || !draft.overrides) return [];
      const base = getBasePublishedBi(termId);
      const infra = base.infrastructuur || (base.installaties && base.installaties.terminal) || {{}};
      const ov = draft.overrides;
      const diffs = [];

      if ((ov.bron_referentie || '') !== (base.metadata.bron_referentie || '')) {{
        diffs.push(`Bronreferentie bijgewerkt naar: "${{ov.bron_referentie}}"`);
      }}
      if ((ov.bedieningstijden || '') !== ((base.plaatselijke_regelgeving && base.plaatselijke_regelgeving.bedieningstijden) || '')) {{
        diffs.push(`Bedieningstijden aangepast naar: "${{ov.bedieningstijden}}"`);
      }}
      if ((ov.beveiliging_infrabel || '') !== (infra.beveiliging_infrabel || '')) {{
        diffs.push(`Beveiliging aansluiting bijgewerkt: "${{ov.beveiliging_infrabel}}"`);
      }}
      if ((ov.richting_lading || '') !== (infra.richting_lading || '')) {{
        diffs.push(`Richting lading aangepast: "${{ov.richting_lading}}"`);
      }}
      if ((ov.toegangsspoor || '') !== (infra.toegangsspoor || '')) {{
        diffs.push(`Toegangsspoor aangepast: "${{ov.toegangsspoor}}"`);
      }}

      const baseRisks = (base.veiligheid_en_risicos || []).filter(r => r.type !== 'Bedrijfsvoorschrift');
      if (JSON.stringify(ov.specifieke_risicos || []) !== JSON.stringify(baseRisks)) {{
        const added = (ov.specifieke_risicos || []).length - baseRisks.length;
        if (added > 0) diffs.push(`${{added}} risico/veiligheidsclausule(s) toegevoegd aan Hoofdstuk 5`);
        else if (added < 0) diffs.push(`${{Math.abs(added)}} risico('s) verwijderd uit Hoofdstuk 5`);
        else diffs.push(`Risico's en veiligheidsclausules (Hoofdstuk 5) inhoudelijk aangepast`);
      }}

      if (JSON.stringify(ov.procedures || {{}}) !== JSON.stringify(base.procedures || {{}})) {{
        diffs.push(`Bedieningsprocedures / stappenplannen (Hoofdstuk 7.4) bijgewerkt`);
      }}

      const baseContacts = (base.contactpersonen && base.contactpersonen.realtime) || [];
      const ovContacts = ov.contacten_extra || [];
      let hasContactDiff = false;
      if (JSON.stringify(ovContacts) !== JSON.stringify(baseContacts)) {{
        hasContactDiff = true;
        const baseContactKeys = new Set(baseContacts.map(c => `${{(c.dienst||'').trim()}}||${{(c.telefoon||'').trim()}}`));
        const changedContacts = ovContacts.filter(c => !baseContactKeys.has(`${{(c.dienst||'').trim()}}||${{(c.telefoon||'').trim()}}`));
        const hasEmail = changedContacts.some(c => /@/.test(c.telefoon || '') || /mail/i.test(c.dienst || ''));
        const hasNonEmail = changedContacts.some(c => !/@/.test(c.telefoon || '') && !/mail/i.test(c.dienst || ''));
        if (hasEmail && !hasNonEmail) {{
          diffs.push('E-mailadressen en mailboxen (Hoofdstuk 2.1) bijgewerkt');
        }} else if (hasEmail && hasNonEmail) {{
          diffs.push('Contactpersonen en e-mailadressen (Hoofdstuk 2.1) bijgewerkt');
        }} else {{
          diffs.push('Contactpersonen (Hoofdstuk 2.1) bijgewerkt');
        }}
      }}

      const baseTexts = getBiSectionTexts(base);
      const ovTexts = ov.teksten || {{}};
      const changedTextLabels = [];
      BI_TEXT_SECTIONS_META.forEach(m => {{
        if (ovTexts[m.key] !== undefined && ovTexts[m.key].trim() !== (baseTexts[m.key] || '').trim()) {{
          changedTextLabels.push(m.label);
        }}
      }});
      if (changedTextLabels.length === 1) {{
        diffs.push(`${{changedTextLabels[0]}} tekstueel aangepast`);
      }} else if (changedTextLabels.length > 1) {{
        const shortHeads = changedTextLabels.map(l => l.split('—')[0].trim());
        diffs.push(`Tekstsecties aangepast (${{shortHeads.join(', ')}})`);
      }}

      // Vat PPGI-notities samen per categorie (geen opsomming van elk apart e-mailadres of dubbele bronreferentie)
      const notes = Array.isArray(draft.adoptedNotes) ? draft.adoptedNotes : [];
      if (notes.length > 0) {{
        const ppgiDocs = new Set();
        let remainingOtherNotes = [];
        notes.forEach(n => {{
          const docMatch = n.match(/\(([^()]*\.(?:pdf|txt)[^()]*)\)/i);
          if (docMatch) ppgiDocs.add(docMatch[1].trim());
          const isEmailNote = /mailbox|e-?mail|contactadres|@/i.test(n);
          const isRefNote = /ppgi-referentie|versie\s+\d/i.test(n);
          const isRiskNote = /veiligheidsclausule|voorschrift|risico/i.test(n);
          const isBevNote = /beveiliging|stuitklamp|ontspoortong|siemensslot/i.test(n);
          // Sla individuele details over als die categorie al netjes is samengevat hierboven
          if (isEmailNote && hasContactDiff) return;
          if (isRefNote && (ov.bron_referentie || '') !== (base.metadata.bron_referentie || '')) return;
          if (isRiskNote && JSON.stringify(ov.specifieke_risicos || []) !== JSON.stringify(baseRisks)) return;
          if (isBevNote && (ov.beveiliging_infrabel || '') !== (infra.beveiliging_infrabel || '')) return;
          remainingOtherNotes.push(n);
        }});
        if (remainingOtherNotes.length === 1) {{
          if (!diffs.includes(remainingOtherNotes[0])) diffs.push(remainingOtherNotes[0]);
        }} else if (remainingOtherNotes.length > 1) {{
          diffs.push(`${{remainingOtherNotes.length}} bijkomende PPGI-aanpassingen verwerkt`);
        }}
        if (ppgiDocs.size > 0 && diffs.length > 0) {{
          const srcLabel = `Verwerkt conform PPGI: ${{Array.from(ppgiDocs).join(', ')}}`;
          if (!diffs.includes(srcLabel)) diffs.push(srcLabel);
        }}
      }}

      return diffs;
    }}

    function computeBiDraftChangeDetails(termId) {{
      const empty = {{
        hasConcept: false,
        total: 0,
        counts: {{ algemeen: 0, teksten: 0, risicos: 0, procedures: 0, contacten: 0 }},
        fields: {{ bron_referentie: false, beveiliging_infrabel: false, toegangsspoor: false, richting_lading: false, bedieningstijden: false }},
        texts: {{}},
        risicoSet: new Set(),
        contactSet: new Set(),
        procStepSet: new Set()
      }};
      const draft = biDraftsStore[termId];
      if (!draft || !draft.overrides) return empty;
      const base = getBasePublishedBi(termId);
      if (!base) return empty;
      const ov = draft.overrides;
      const baseInfra = base.infrastructuur || (base.installaties && base.installaties.terminal) || {{}};

      const res = {{
        hasConcept: false,
        total: 0,
        counts: {{ algemeen: 0, teksten: 0, risicos: 0, procedures: 0, contacten: 0 }},
        fields: {{ bron_referentie: false, beveiliging_infrabel: false, toegangsspoor: false, richting_lading: false, bedieningstijden: false }},
        texts: {{}},
        risicoSet: new Set(),
        contactSet: new Set(),
        procStepSet: new Set()
      }};

      // 1. Algemeen
      if (ov.bron_referentie !== undefined && ov.bron_referentie.trim() !== (base.metadata.bron_referentie || '').trim()) {{
        res.fields.bron_referentie = true;
        res.counts.algemeen++;
      }}
      if (ov.beveiliging_infrabel !== undefined && ov.beveiliging_infrabel.trim() !== (baseInfra.beveiliging_infrabel || '').trim()) {{
        res.fields.beveiliging_infrabel = true;
        res.counts.algemeen++;
      }}
      if (ov.toegangsspoor !== undefined && ov.toegangsspoor.trim() !== (baseInfra.toegangsspoor || '').trim()) {{
        res.fields.toegangsspoor = true;
        res.counts.algemeen++;
      }}
      if (ov.richting_lading !== undefined && ov.richting_lading.trim() !== (baseInfra.richting_lading || '').trim()) {{
        res.fields.richting_lading = true;
        res.counts.algemeen++;
      }}
      if (ov.bedieningstijden !== undefined && ov.bedieningstijden.trim() !== ((base.plaatselijke_regelgeving && base.plaatselijke_regelgeving.bedieningstijden) || '').trim()) {{
        res.fields.bedieningstijden = true;
        res.counts.algemeen++;
      }}

      // 2. Tekstsecties
      const baseTexts = getBiSectionTexts(base);
      const ovTexts = ov.teksten || {{}};
      BI_TEXT_SECTIONS_META.forEach(m => {{
        if (ovTexts[m.key] !== undefined && ovTexts[m.key].trim() !== (baseTexts[m.key] || '').trim()) {{
          res.texts[m.key] = true;
          res.counts.teksten++;
        }}
      }});

      // 3. Risico's
      const baseRisks = (base.veiligheid_en_risicos || []).filter(r => r.type !== 'Bedrijfsvoorschrift');
      const baseRiskKeys = new Set(baseRisks.map(r => `${{(r.type||'').trim()}}||${{(r.omschrijving||'').trim()}}`));
      const ovRisks = Array.isArray(ov.specifieke_risicos) ? ov.specifieke_risicos : baseRisks;
      let addedOrChangedRisks = 0;
      ovRisks.forEach(r => {{
        const k = `${{(r.type||'').trim()}}||${{(r.omschrijving||'').trim()}}`;
        if (!baseRiskKeys.has(k)) {{
          res.risicoSet.add((r.omschrijving || '').trim());
          addedOrChangedRisks++;
        }}
      }});
      const removedRisks = baseRisks.filter(r => !ovRisks.some(o => (o.omschrijving||'').trim() === (r.omschrijving||'').trim())).length;
      res.counts.risicos = addedOrChangedRisks + (addedOrChangedRisks === 0 ? removedRisks : 0);

      // 4. Procedures
      if (ov.procedures && base.procedures) {{
        ['procedure_1_toegang', 'procedure_2_rangering_spoor_872', 'procedure_3_verlaten'].forEach(pk => {{
          const bArr = base.procedures[pk] || [];
          const oArr = ov.procedures[pk] || [];
          const bStepKeys = new Set(bArr.map(s => `${{s.stap}}||${{(s.titel||'').trim()}}||${{(s.beschrijving||'').trim()}}`));
          let procDiffs = 0;
          oArr.forEach(s => {{
            const sk = `${{s.stap}}||${{(s.titel||'').trim()}}||${{(s.beschrijving||'').trim()}}`;
            if (!bStepKeys.has(sk)) {{
              res.procStepSet.add(`${{pk}}||${{sk}}`);
              procDiffs++;
            }}
          }});
          if (procDiffs === 0 && oArr.length !== bArr.length) procDiffs = Math.abs(oArr.length - bArr.length);
          res.counts.procedures += procDiffs;
        }});
      }}

      // 5. Contacten
      const baseContacts = (base.contactpersonen && base.contactpersonen.realtime) || [];
      const baseContactKeys = new Set(baseContacts.map(c => `${{(c.dienst||'').trim()}}||${{(c.rol||'').trim()}}||${{(c.telefoon||'').trim()}}`));
      const ovContacts = Array.isArray(ov.contacten_extra) ? ov.contacten_extra : baseContacts;
      let contactDiffs = 0;
      ovContacts.forEach(c => {{
        const ck = `${{(c.dienst||'').trim()}}||${{(c.rol||'').trim()}}||${{(c.telefoon||'').trim()}}`;
        if (!baseContactKeys.has(ck)) {{
          res.contactSet.add(ck);
          contactDiffs++;
        }}
      }});
      const removedContacts = baseContacts.filter(c => !ovContacts.some(o => (o.dienst||'').trim() === (c.dienst||'').trim() && (o.telefoon||'').trim() === (c.telefoon||'').trim())).length;
      res.counts.contacten = contactDiffs + (contactDiffs === 0 ? removedContacts : 0);

      res.total = res.counts.algemeen + res.counts.teksten + res.counts.risicos + res.counts.procedures + res.counts.contacten;
      res.hasConcept = res.total > 0;
      return res;
    }}

    function updateBiEditorTabBadges(termId) {{
      const details = computeBiDraftChangeDetails(termId);
      const labels = {{
        algemeen: 'Algemeen',
        teksten: 'Tekstsecties',
        risicos: "Risico's",
        procedures: 'Procedures',
        contacten: 'Contacten'
      }};
      document.querySelectorAll('#biEditorTabs .bi-editor-tab').forEach(btn => {{
        const tabKey = btn.getAttribute('data-tab');
        if (!tabKey || !labels[tabKey]) return;
        const cnt = details.counts[tabKey] || 0;
        btn.innerHTML = cnt > 0
          ? `<span>${{labels[tabKey]}}</span><span class="bi-tab-change-badge" title="${{cnt}} wijziging${{cnt === 1 ? '' : 'en'}} in concept">${{cnt}}</span>`
          : `<span>${{labels[tabKey]}}</span>`;
      }});
    }}

    function getAllActiveDraftTerminalIds() {{
      return Object.keys(biDraftsStore || {{}}).filter(id => computeBiDraftDiffs(id).length > 0);
    }}

    function switchToDraftBi(tid) {{
      currentSelectedBiTerminalId = tid;
      renderBiDocument(tid);
      if (biEditorOpen) renderBiEditor();
    }}

    function discardAllBiDrafts() {{
      biDraftsStore = {{}};
      saveBiDraftsStore();
      toggleBiEditor(false);
      populateBiSelectDropdown(true);
      renderBiDocument(currentSelectedBiTerminalId);
      showToast('Alle openstaande concept-wijzigingen verwijderd.', 'info');
    }}

    function updateBiDraftUI(termId) {{
      const diffs = computeBiDraftDiffs(termId);
      const allDraftIds = getAllActiveDraftTerminalIds();
      const badge = document.getElementById('biDraftCountBadge');
      const banner = document.getElementById('biDraftBanner');
      const bannerTxt = document.getElementById('biDraftBannerText');
      const editorSum = document.getElementById('biEditorDiffSummary');

      if (badge) {{
        badge.textContent = diffs.length;
        badge.style.display = diffs.length > 0 ? 'inline-block' : 'none';
      }}
      if (banner) {{
        banner.classList.toggle('active', diffs.length > 0);
      }}
      if (bannerTxt && diffs.length > 0) {{
        if (allDraftIds.length > 1) {{
          const activeDraftIds = allDraftIds.filter(id => getBiLifecycleStatus(id) === 'active');
          const designDraftIds = allDraftIds.filter(id => getBiLifecycleStatus(id) !== 'active');
          const renderChip = (id, isDesign) => {{
            const b = rawResolvedBIs[id];
            const nm = b ? b.metadata.terminal_naam : id;
            const isCur = id === termId;
            const bg = isCur ? '#d9232e' : (isDesign ? '#fffbeb' : '#ffffff');
            const bd = isCur ? '#d9232e' : (isDesign ? '#fcd34d' : '#cbd5e1');
            const col = isCur ? '#ffffff' : (isDesign ? '#92400e' : '#334155');
            const tag = isDesign ? ' · Ontwerp' : '';
            return `<button type="button" onclick="switchToDraftBi('${{id}}')" style="padding:3px 9px; border-radius:999px; font-size:11px; font-weight:600; cursor:pointer; border:1px solid ${{bd}}; background:${{bg}}; color:${{col}};">${{nm}}${{tag}}</button>`;
          }};
          const summaryParts = [];
          if (activeDraftIds.length > 0) summaryParts.push(`<strong>${{activeDraftIds.length}} actieve BI${{activeDraftIds.length === 1 ? '' : "'s"}}</strong>`);
          if (designDraftIds.length > 0) summaryParts.push(`<strong>${{designDraftIds.length}} conceptontwerp${{designDraftIds.length === 1 ? '' : 'en'}}</strong> (nog niet actief)`);
          const chipsHtml = activeDraftIds.map(id => renderChip(id, false)).concat(designDraftIds.map(id => renderChip(id, true))).join('');
          bannerTxt.innerHTML = `Concept actief in ${{summaryParts.join(' en ')}}. Klik op een BI om te bekijken, of klik op <strong>Publiceren</strong> om de actieve BI's bij te werken (conceptontwerpen blijven in opmaak).`
            + `<div style="display:flex; flex-wrap:wrap; gap:5px; margin-top:8px;">${{chipsHtml}}</div>`;
        }} else {{
          const isDesignOnly = getBiLifecycleStatus(termId) !== 'active';
          bannerTxt.textContent = isDesignOnly
            ? `${{diffs.length}} wijziging${{diffs.length === 1 ? '' : 'en'}} bijgewerkt in dit conceptontwerp (nog geen actieve BI).`
            : `${{diffs.length}} wijziging${{diffs.length === 1 ? '' : 'en'}} bewaard als concept. Ga gerust verder met aanpassen en klik op 'Publiceren' zodra alles klaar is.`;
        }}
      }}
      if (editorSum) {{
        editorSum.textContent = diffs.length > 0
          ? `✓ ${{diffs.length}} wijziging${{diffs.length === 1 ? '' : 'en'}} gedetecteerd voor nieuwe versie` + (allDraftIds.length > 1 ? ` · Totaal ${{allDraftIds.length}} BI's in concept` : '')
          : 'Nog geen aanpassingen ten opzichte van de gepubliceerde versie';
      }}
      if (typeof updateBiEditorTabBadges === 'function') updateBiEditorTabBadges(termId);
      if (typeof syncBiEditorFieldHighlights === 'function') syncBiEditorFieldHighlights(termId);
    }}

    function toggleBiEditor(forceState) {{
      biEditorOpen = (typeof forceState === 'boolean') ? forceState : !biEditorOpen;
      const panel = document.getElementById('biEditorPanel');
      if (panel) panel.classList.toggle('active', biEditorOpen);
      if (biEditorOpen) {{
        ensureBiDraft(currentSelectedBiTerminalId);
        renderBiEditor();
      }}
      renderBiDocument(currentSelectedBiTerminalId);
    }}

    function saveAndCloseBiEditor() {{
      saveBiDraftsStore();
      populateBiSelectDropdown(true);
      const diffs = computeBiDraftDiffs(currentSelectedBiTerminalId);
      toggleBiEditor(false);
      if (diffs.length > 0) {{
        showToast('Concept-wijzigingen opgeslagen.', 'success');
      }}
    }}

    function switchBiEditorTab(tabName) {{
      biEditorActiveTab = tabName;
      document.querySelectorAll('#biEditorTabs .bi-editor-tab').forEach(btn => {{
        btn.classList.toggle('active', btn.getAttribute('data-tab') === tabName);
      }});
      renderBiEditor();
    }}

    function syncBiEditorFieldHighlights(termId) {{
      const ch = computeBiDraftChangeDetails(termId);
      document.querySelectorAll('#biEditorBody [data-draft-field]').forEach(el => {{
        const fk = el.getAttribute('data-draft-field');
        const isCh = !!(ch.hasConcept && ch.fields[fk]);
        el.classList.toggle('is-changed', isCh);
        const tag = el.querySelector('.bi-draft-hl-tag');
        if (tag) tag.style.display = isCh ? 'inline-block' : 'none';
      }});
      document.querySelectorAll('#biEditorBody [data-draft-text]').forEach(el => {{
        const tk = el.getAttribute('data-draft-text');
        const isCh = !!(ch.hasConcept && ch.texts[tk]);
        el.classList.toggle('is-changed', isCh);
        const tag = el.querySelector('.bi-draft-hl-tag');
        if (tag) tag.style.display = isCh ? 'inline-block' : 'none';
      }});
    }}

    function renderBiEditor() {{
      const termId = currentSelectedBiTerminalId;
      const bi = getResolvedBiForTerminal(termId);
      const draft = ensureBiDraft(termId);
      const ov = draft.overrides;
      const titleEl = document.getElementById('biEditorTitle');
      const bodyEl = document.getElementById('biEditorBody');
      if (!bodyEl || !bi) return;

      if (titleEl) titleEl.textContent = `BI Bewerken — ${{bi.metadata.terminal_naam}} (huidige v${{bi.metadata.huidige_versie}})`;

      const esc = (s) => String(s || '').replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
      const ch = computeBiDraftChangeDetails(termId);
      const chTag = (show) => `<span class="bi-draft-hl-tag" style="display:${{show ? 'inline-block' : 'none'}};">Gewijzigd</span>`;

      if (biEditorActiveTab === 'algemeen') {{
        bodyEl.innerHTML = `
          <div class="bi-editor-field ${{ch.fields.bron_referentie ? 'is-changed' : ''}}" data-draft-field="bron_referentie">
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <label style="margin:0;">Bronreferentie (PPGI / SSP)${{chTag(ch.fields.bron_referentie)}}</label>
              <label style="display:inline-flex; align-items:center; gap:5px; font-size:11px; color:#0284c7; text-transform:none; cursor:pointer;">
                <input type="checkbox" id="cascadeBronCheckbox" checked style="width:auto;" />
                Gedeeld: wijzig mee in alle BI's van deze bundel (${{getSharedBiSiblings(termId, 'moederbundel').length}} BI's)
              </label>
            </div>
            <input type="text" value="${{esc(ov.bron_referentie)}}" oninput="updateDraftSimpleField('bron_referentie', this.value, document.getElementById('cascadeBronCheckbox')?.checked)" />
          </div>
          <div class="bi-editor-field ${{ch.fields.beveiliging_infrabel ? 'is-changed' : ''}}" data-draft-field="beveiliging_infrabel">
            <label>Beveiliging Infrabel (stuitklampen, sloten, ontspoortongen)${{chTag(ch.fields.beveiliging_infrabel)}}</label>
            <textarea rows="2" oninput="updateDraftSimpleField('beveiliging_infrabel', this.value)">${{esc(ov.beveiliging_infrabel)}}</textarea>
          </div>
          <div class="bi-editor-field ${{ch.fields.toegangsspoor ? 'is-changed' : ''}}" data-draft-field="toegangsspoor">
            <label>Toegangsspoor${{chTag(ch.fields.toegangsspoor)}}</label>
            <input type="text" value="${{esc(ov.toegangsspoor)}}" oninput="updateDraftSimpleField('toegangsspoor', this.value)" />
          </div>
          <div class="bi-editor-field ${{ch.fields.bedieningstijden ? 'is-changed' : ''}}" data-draft-field="bedieningstijden">
            <label>Bedieningstijden (Hoofdstuk 7.2)${{chTag(ch.fields.bedieningstijden)}}</label>
            <input type="text" value="${{esc(ov.bedieningstijden)}}" oninput="updateDraftSimpleField('bedieningstijden', this.value)" />
          </div>
          <div class="bi-editor-field ${{ch.fields.richting_lading ? 'is-changed' : ''}}" data-draft-field="richting_lading">
            <label>Richting lading / opmerking plaatsing (Hoofdstuk 4.3.2)${{chTag(ch.fields.richting_lading)}}</label>
            <input type="text" value="${{esc(ov.richting_lading)}}" oninput="updateDraftSimpleField('richting_lading', this.value)" />
          </div>
        `;
      }} else if (biEditorActiveTab === 'teksten') {{
        const curTexts = ov.teksten || getBiSectionTexts(bi);
        bodyEl.innerHTML = `
          <div style="font-size:12px; color:#0369a1; background:#f0f9ff; border:1px solid #bae6fd; padding:8px 12px; border-radius:6px;">
            Je kunt onderstaande teksten hier aanpassen <strong>óf rechtstreeks op de alinea's in het A4-document klikken en typen</strong>.
          </div>
          ${{BI_TEXT_SECTIONS_META.map(m => `
            <div class="bi-editor-field ${{ch.texts[m.key] ? 'is-changed' : ''}}" data-draft-text="${{m.key}}">
              <label>${{m.label}}${{chTag(ch.texts[m.key])}}</label>
              <textarea rows="2" id="editorText_${{m.key}}" oninput="updateDraftSectionText('${{m.key}}', this.value)">${{esc(curTexts[m.key] || '')}}</textarea>
            </div>
          `).join('')}}
        `;
      }} else if (biEditorActiveTab === 'risicos') {{
        const risks = ov.specifieke_risicos || [];
        bodyEl.innerHTML = `
          ${{risks.map((r, idx) => {{
            const isCh = ch.hasConcept && ch.risicoSet.has((r.omschrijving || '').trim());
            return `
            <div class="bi-editor-item-card ${{isCh ? 'is-changed' : ''}}">
              <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:2px;">
                <span style="font-size:10.5px; font-weight:600; color:${{getRiskScope(r) === 'zone' ? '#0284c7' : '#64748b'}}; background:${{getRiskScope(r) === 'zone' ? '#eff6ff' : '#f1f5f9'}}; padding:2px 8px; border-radius:6px;">
                  ${{getRiskScope(r) === 'zone' ? `Gedeeld · ${{bi.hierarchie_levels.level_3_zone.naam}} (${{getSharedBiSiblings(termId, 'zone').length}} BI's)` : 'Alleen deze BI'}}
                </span>
                ${{chTag(isCh)}}
              </div>
              <div class="bi-editor-item-row">
                <input type="text" style="flex:1;" value="${{esc(r.type)}}" placeholder="Type risico" oninput="updateDraftRisk(${{idx}}, 'type', this.value)" />
                <input type="text" style="flex:1;" value="${{esc(r.bron)}}" placeholder="Bron (bijv. PPGI v38.0)" oninput="updateDraftRisk(${{idx}}, 'bron', this.value)" />
                <button class="btn-ppgi-dismiss" onclick="removeDraftRisk(${{idx}})" title="Verwijder risico">✕</button>
              </div>
              <textarea rows="2" placeholder="Omschrijving risico..." oninput="updateDraftRisk(${{idx}}, 'omschrijving', this.value)">${{esc(r.omschrijving)}}</textarea>
            </div>
          `;
          }}).join('')}}
          <button class="btn-bi-secondary" style="align-self:flex-start;" onclick="addDraftRisk()">+ Risico / Veiligheidsclausule toevoegen</button>
        `;
      }} else if (biEditorActiveTab === 'procedures') {{
        const procs = ov.procedures || {{}};
        const procDefs = [
          {{ key: 'procedure_1_toegang', label: '7.4.2 Rit naar aansluiting (Aanvoer / Toegang)' }},
          {{ key: 'procedure_2_rangering_spoor_872', label: '7.4.3b Tussentijdse rangeringen' }},
          {{ key: 'procedure_3_verlaten', label: '7.4.4 Verlaten aansluiting (Afvoer)' }}
        ];
        bodyEl.innerHTML = procDefs.map(pd => {{
          const steps = procs[pd.key] || [];
          return `
            <div style="border-bottom:1px solid #e2e8f0; padding-bottom:12px;">
              <div style="font-size:12.5px; font-weight:700; color:#0f172a; margin-bottom:8px;">${{pd.label}}</div>
              ${{steps.map((s, idx) => {{
                const sk = `${{pd.key}}||${{s.stap}}||${{(s.titel||'').trim()}}||${{(s.beschrijving||'').trim()}}`;
                const isCh = ch.hasConcept && ch.procStepSet.has(sk);
                return `
                <div class="bi-editor-item-card ${{isCh ? 'is-changed' : ''}}" style="margin-bottom:8px;">
                  <div class="bi-editor-item-row">
                    <strong style="color:#475569; font-size:12px;">Stap ${{idx + 1}}</strong>
                    <input type="text" style="flex:1;" value="${{esc(s.titel)}}" placeholder="Titel stap" oninput="updateDraftStep('${{pd.key}}', ${{idx}}, 'titel', this.value)" />
                    ${{chTag(isCh)}}
                    <button class="btn-ppgi-dismiss" onclick="removeDraftStep('${{pd.key}}', ${{idx}})" title="Verwijder stap">✕</button>
                  </div>
                  <textarea rows="2" placeholder="Beschrijving..." oninput="updateDraftStep('${{pd.key}}', ${{idx}}, 'beschrijving', this.value)">${{esc(s.beschrijving)}}</textarea>
                </div>
              `;
              }}).join('')}}
              <button class="btn-bi-secondary" style="font-size:12px; padding:5px 10px;" onclick="addDraftStep('${{pd.key}}')">+ Stap toevoegen</button>
            </div>
          `;
        }}).join('');
      }} else if (biEditorActiveTab === 'contacten') {{
        const contacts = ov.contacten_extra || [];
        bodyEl.innerHTML = `
          ${{contacts.map((c, idx) => {{
            const ck = `${{(c.dienst||'').trim()}}||${{(c.rol||'').trim()}}||${{(c.telefoon||'').trim()}}`;
            const isCh = ch.hasConcept && ch.contactSet.has(ck);
            return `
            <div class="bi-editor-item-card ${{isCh ? 'is-changed' : ''}}">
              <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:2px;">
                <span style="font-size:10.5px; font-weight:600; color:${{getContactScope(c) !== 'terminal' ? '#0284c7' : '#64748b'}}; background:${{getContactScope(c) !== 'terminal' ? '#eff6ff' : '#f1f5f9'}}; padding:2px 8px; border-radius:6px;">
                  ${{getContactScope(c) === 'operator' ? `Gedeeld · Alle BI's (${{getSharedBiSiblings(termId, 'operator').length}} BI's)` : (getContactScope(c) === 'zone' ? `Gedeeld · ${{bi.hierarchie_levels.level_3_zone.naam}} (${{getSharedBiSiblings(termId, 'zone').length}} BI's)` : 'Alleen deze BI')}}
                </span>
                ${{chTag(isCh)}}
              </div>
              <div class="bi-editor-item-row" style="flex-wrap:wrap;">
                <input type="text" style="flex:1; min-width:140px;" value="${{esc(c.dienst)}}" placeholder="Dienst" oninput="updateDraftContact(${{idx}}, 'dienst', this.value)" />
                <input type="text" style="flex:1; min-width:120px;" value="${{esc(c.rol)}}" placeholder="Rol" oninput="updateDraftContact(${{idx}}, 'rol', this.value)" />
                <input type="text" style="flex:1; min-width:140px;" value="${{esc(c.telefoon)}}" placeholder="Telefoon of e-mail" oninput="updateDraftContact(${{idx}}, 'telefoon', this.value)" />
                <button class="btn-ppgi-dismiss" onclick="removeDraftContact(${{idx}})">✕</button>
              </div>
            </div>
          `;
          }}).join('')}}
          <button class="btn-bi-secondary" style="align-self:flex-start;" onclick="addDraftContact()">+ Contactpersoon / Mailbox toevoegen</button>
        `;
      }}

      updateBiDraftUI(termId);
    }}

    function getSharedBiSiblings(termId, scope) {{
      const curBi = rawResolvedBIs[termId];
      if (!curBi) return [termId];
      const allIds = Object.keys(rawResolvedBIs || {{}});
      if (scope === 'operator') return allIds;
      if (scope === 'zone') {{
        const zCode = curBi.hierarchie_levels && curBi.hierarchie_levels.level_3_zone && curBi.hierarchie_levels.level_3_zone.code;
        return allIds.filter(id => rawResolvedBIs[id]?.hierarchie_levels?.level_3_zone?.code === zCode);
      }}
      if (scope === 'moederbundel') {{
        const mbCode = curBi.hierarchie_levels && curBi.hierarchie_levels.level_4_moederbundel && curBi.hierarchie_levels.level_4_moederbundel.code;
        return allIds.filter(id => rawResolvedBIs[id]?.hierarchie_levels?.level_4_moederbundel?.code === mbCode);
      }}
      return [termId];
    }}

    function getContactScope(contact) {{
      const niv = String((contact && contact.niveau) || '').toLowerCase();
      if (niv.includes('operator') || niv.includes('niveau 1')) return 'operator';
      if (niv.includes('seinhuis') || niv.includes('dispatch') || niv.includes('haven') || niv.includes('niveau 3')) return 'zone';
      return 'terminal';
    }}

    function getRiskScope(risk) {{
      const typ = String((risk && risk.type) || '').toLowerCase();
      const brn = String((risk && risk.bron) || '').toLowerCase();
      if (typ.includes('zonerisico') || brn.includes('niveau 3')) return 'zone';
      return 'terminal';
    }}

    function updateDraftSimpleField(field, value, cascadeShared) {{
      const termId = currentSelectedBiTerminalId;
      const draft = ensureBiDraft(termId);
      draft.overrides[field] = value;

      if (field === 'bron_referentie' && cascadeShared) {{
        const siblings = getSharedBiSiblings(termId, 'moederbundel');
        siblings.forEach(sid => {{
          if (sid === termId) return;
          const sDraft = ensureBiDraft(sid);
          sDraft.overrides.bron_referentie = value;
        }});
      }}

      saveBiDraftsStore();
      renderBiDocument(termId);
    }}

    function updateDraftSectionText(key, value) {{
      const draft = ensureBiDraft(currentSelectedBiTerminalId);
      if (!draft.overrides.teksten) draft.overrides.teksten = {{}};
      draft.overrides.teksten[key] = value;
      saveBiDraftsStore();
      const docEl = document.querySelector(`#biDocumentCard [data-edit-text="${{key}}"]`);
      if (docEl && docEl !== document.activeElement) docEl.innerText = value;
      updateBiDraftUI(currentSelectedBiTerminalId);
    }}

    function onInlineDocTextEdit(key, value) {{
      const draft = ensureBiDraft(currentSelectedBiTerminalId);
      if (!draft.overrides.teksten) draft.overrides.teksten = {{}};
      draft.overrides.teksten[key] = value;
      saveBiDraftsStore();
      const edEl = document.getElementById(`editorText_${{key}}`);
      if (edEl && edEl !== document.activeElement) edEl.value = value;
      updateBiDraftUI(currentSelectedBiTerminalId);
    }}

    function updateDraftRisk(idx, field, value) {{
      const termId = currentSelectedBiTerminalId;
      const draft = ensureBiDraft(termId);
      const item = draft.overrides.specifieke_risicos[idx];
      if (!item) return;
      const prevVal = item[field];
      const scope = getRiskScope(item);
      item[field] = value;

      if (scope === 'zone') {{
        const siblings = getSharedBiSiblings(termId, 'zone');
        siblings.forEach(sid => {{
          if (sid === termId) return;
          const sDraft = ensureBiDraft(sid);
          const match = (sDraft.overrides.specifieke_risicos || []).find(r => getRiskScope(r) === 'zone' && r[field] === prevVal);
          if (match) match[field] = value;
        }});
      }}
      saveBiDraftsStore();
      renderBiDocument(termId);
    }}

    function addDraftRisk() {{
      const draft = ensureBiDraft(currentSelectedBiTerminalId);
      draft.overrides.specifieke_risicos.push({{ type: 'PPGI Veiligheidsclausule', omschrijving: '', bron: 'PPGI Update' }});
      saveBiDraftsStore();
      renderBiEditor();
      renderBiDocument(currentSelectedBiTerminalId);
    }}

    function removeDraftRisk(idx) {{
      const draft = ensureBiDraft(currentSelectedBiTerminalId);
      draft.overrides.specifieke_risicos.splice(idx, 1);
      saveBiDraftsStore();
      renderBiEditor();
      renderBiDocument(currentSelectedBiTerminalId);
    }}

    function updateDraftStep(procKey, idx, field, value) {{
      const draft = ensureBiDraft(currentSelectedBiTerminalId);
      if (!draft.overrides.procedures[procKey]) draft.overrides.procedures[procKey] = [];
      if (draft.overrides.procedures[procKey][idx]) {{
        draft.overrides.procedures[procKey][idx][field] = value;
        saveBiDraftsStore();
        renderBiDocument(currentSelectedBiTerminalId);
      }}
    }}

    function addDraftStep(procKey) {{
      const draft = ensureBiDraft(currentSelectedBiTerminalId);
      if (!draft.overrides.procedures[procKey]) draft.overrides.procedures[procKey] = [];
      const nextNum = draft.overrides.procedures[procKey].length + 1;
      draft.overrides.procedures[procKey].push({{ stap: nextNum, titel: `Stap ${{nextNum}}`, beschrijving: '' }});
      saveBiDraftsStore();
      renderBiEditor();
      renderBiDocument(currentSelectedBiTerminalId);
    }}

    function removeDraftStep(procKey, idx) {{
      const draft = ensureBiDraft(currentSelectedBiTerminalId);
      if (draft.overrides.procedures[procKey]) {{
        draft.overrides.procedures[procKey].splice(idx, 1);
        draft.overrides.procedures[procKey].forEach((s, i) => s.stap = i + 1);
        saveBiDraftsStore();
        renderBiEditor();
        renderBiDocument(currentSelectedBiTerminalId);
      }}
    }}

    function updateDraftContact(idx, field, value) {{
      const termId = currentSelectedBiTerminalId;
      const draft = ensureBiDraft(termId);
      const item = draft.overrides.contacten_extra[idx];
      if (!item) return;
      const prevDienst = item.dienst;
      const prevVal = item[field];
      const scope = getContactScope(item);
      item[field] = value;

      if (scope === 'operator' || scope === 'zone') {{
        const siblings = getSharedBiSiblings(termId, scope);
        siblings.forEach(sid => {{
          if (sid === termId) return;
          const sDraft = ensureBiDraft(sid);
          const match = (sDraft.overrides.contacten_extra || []).find(ct =>
            getContactScope(ct) === scope && (ct.dienst === prevDienst || ct[field] === prevVal)
          );
          if (match) match[field] = value;
        }});
      }}
      saveBiDraftsStore();
      renderBiDocument(termId);
    }}

    function addDraftContact() {{
      const termId = currentSelectedBiTerminalId;
      const draft = ensureBiDraft(termId);
      const newContact = {{ dienst: 'Nieuwe dienst', rol: 'Contact', telefoon: '', niveau: 'Niveau 3: Seinhuis' }};
      draft.overrides.contacten_extra.push(Object.assign({{}}, newContact));

      // Gedeeld niveau 3 contact meteen meenemen in alle BI's van deze zone
      const siblings = getSharedBiSiblings(termId, 'zone');
      siblings.forEach(sid => {{
        if (sid === termId) return;
        const sDraft = ensureBiDraft(sid);
        sDraft.overrides.contacten_extra.push(Object.assign({{}}, newContact));
      }});

      saveBiDraftsStore();
      renderBiEditor();
      renderBiDocument(termId);
    }}

    function removeDraftContact(idx) {{
      const termId = currentSelectedBiTerminalId;
      const draft = ensureBiDraft(termId);
      const item = draft.overrides.contacten_extra[idx];
      if (!item) return;
      const scope = getContactScope(item);
      draft.overrides.contacten_extra.splice(idx, 1);

      if (scope === 'operator' || scope === 'zone') {{
        const siblings = getSharedBiSiblings(termId, scope);
        siblings.forEach(sid => {{
          if (sid === termId) return;
          const sDraft = ensureBiDraft(sid);
          sDraft.overrides.contacten_extra = (sDraft.overrides.contacten_extra || []).filter(ct =>
            !(getContactScope(ct) === scope && ct.dienst === item.dienst && ct.telefoon === item.telefoon)
          );
        }});
      }}
      saveBiDraftsStore();
      renderBiEditor();
      renderBiDocument(termId);
    }}

    function discardBiDraft() {{
      const termId = currentSelectedBiTerminalId;
      delete biDraftsStore[termId];
      saveBiDraftsStore();
      toggleBiEditor(false);
      renderBiDocument(termId);
      showToast('Concept-wijzigingen verwijderd.', 'info');
    }}

    // ========================================================
    // MODAL: BI PUBLICEREN (AUTOMATISCHE VERSIE + CHANGELOG)
    // ========================================================
    function openNewVersionModal() {{
      const termId = currentSelectedBiTerminalId;
      const bi = getResolvedBiForTerminal(termId);
      if (!bi) return;

      const modal = document.getElementById('newVersionModal');
      const intro = document.getElementById('newVersionModalIntro');
      const verInput = document.getElementById('newVersionNumberInput');
      const dateInput = document.getElementById('newVersionDateInput');
      const changelogInput = document.getElementById('newVersionChangelogInput');
      const diffWrap = document.getElementById('publishAutoDiffWrap');
      const diffList = document.getElementById('publishAutoDiffList');

      const otherDraftIds = getAllActiveDraftTerminalIds().filter(id => id !== termId);
      const otherActiveDraftIds = otherDraftIds.filter(id => getBiLifecycleStatus(id) === 'active');
      const otherDesignDraftIds = otherDraftIds.filter(id => getBiLifecycleStatus(id) !== 'active');
      let multiNote = '';
      if (otherActiveDraftIds.length > 0) {{
        multiNote += `<br/><span style="color:#047857; font-weight:600;">+ ${{otherActiveDraftIds.length}} andere actieve BI${{otherActiveDraftIds.length === 1 ? '' : "'s"}} met openstaand concept worden automatisch mee gepubliceerd.</span>`;
      }}
      if (otherDesignDraftIds.length > 0) {{
        multiNote += `<br/><span style="color:#b45309; font-size:12px;">${{otherDesignDraftIds.length}} conceptontwerp${{otherDesignDraftIds.length === 1 ? '' : 'en'}} (nog niet actief) blijven netjes bijgewerkt in Opmaak en worden nog niet gepubliceerd.</span>`;
      }}
      intro.innerHTML = `Publiceer een nieuwe officiële versie van de Bedieningsinstructie voor <strong>${{bi.metadata.terminal_naam}}</strong> (huidige versie: <strong>v${{bi.metadata.huidige_versie}}</strong>).${{multiNote}}`;

      const currentVerNum = parseFloat(String(bi.metadata.huidige_versie).replace(/[^0-9.]/g, '')) || 1.0;
      verInput.value = (currentVerNum + 0.1).toFixed(1);

      const now = new Date();
      dateInput.value = now.toISOString().split('T')[0];

      const autoDiffs = computeBiDraftDiffs(termId);
      if (diffWrap && diffList) {{
        if (autoDiffs.length > 0) {{
          diffWrap.style.display = 'block';
          diffList.innerHTML = autoDiffs.map(d => `<div class="publish-diff-item"><span>✓</span><span>${{d}}</span></div>`).join('');
          changelogInput.value = autoDiffs.map(d => '• ' + d).join('\\n');
        }} else {{
          diffWrap.style.display = 'none';
          diffList.innerHTML = '';
          changelogInput.value = '';
        }}
      }}

      modal.classList.add('active');
    }}

    function closeNewVersionModal() {{
      const modal = document.getElementById('newVersionModal');
      if (modal) modal.classList.remove('active');
    }}

    async function submitNewBiVersion() {{
      const verInput = document.getElementById('newVersionNumberInput');
      const dateInput = document.getElementById('newVersionDateInput');
      const authorInput = document.getElementById('newVersionAuthorInput');
      const changelogInput = document.getElementById('newVersionChangelogInput');

      const newVer = (verInput.value || '').trim();
      const newDate = (dateInput.value || '').trim();
      const newAuthor = (authorInput.value || '').trim();
      const newChanges = (changelogInput.value || '').trim();

      if (!newVer || !newChanges) {{
        alert('Vul a.u.b. een versienummer en een omschrijving van de wijzigingen (changelog) in.');
        return;
      }}

      let formattedDate = newDate;
      if (newDate.includes('-')) {{
        const parts = newDate.split('-');
        if (parts.length === 3 && parts[0].length === 4) {{
          formattedDate = `${{parts[2]}}-${{parts[1]}}-${{parts[0]}}`;
        }}
      }}

      const termId = currentSelectedBiTerminalId;
      const bi = getResolvedBiForTerminal(termId);
      const draft = biDraftsStore[termId];

      function mergeAuthorsList(existingStr, addedAuthor) {{
        const cleanNew = (addedAuthor || '').trim();
        const existingParts = String(existingStr || '')
          .split(/[;,]/)
          .map(s => s.trim())
          .filter(Boolean);
        if (!cleanNew) return existingParts.join('; ');
        const normNew = cleanNew.toLowerCase();
        const alreadyPresent = existingParts.some(p => {{
          const np = p.toLowerCase();
          return np === normNew || np.includes(normNew) || normNew.includes(np);
        }});
        if (!alreadyPresent) {{
          existingParts.push(cleanNew);
        }}
        return existingParts.join('; ');
      }}

      let versions = bi.versiebeheer ? JSON.parse(JSON.stringify(bi.versiebeheer)) : [];
      versions.push({{
        "versie": newVer,
        "datum": formattedDate,
        "auteur": newAuthor || 'DB Cargo Belgium',
        "wijziging": newChanges.replace(/\\n+/g, ' | ')
      }});

      const prevOverrides = (customVersionsStore[termId] && customVersionsStore[termId].overrides) || {{}};
      const finalOverrides = (draft && draft.overrides) ? JSON.parse(JSON.stringify(draft.overrides)) : prevOverrides;
      const mergedAuthors = mergeAuthorsList(bi.metadata.auteurs, newAuthor);

      const record = {{
        "huidige_versie": newVer,
        "versie_datum": formattedDate,
        "auteurs": mergedAuthors,
        "overrides": finalOverrides,
        "versiebeheer": versions
      }};

      customVersionsStore[termId] = record;

      // Markeer eventuele meegenomen PPGI-voorstellen als gepubliceerd
      if (draft && Array.isArray(draft.adoptedProposalIds)) {{
        draft.adoptedProposalIds.forEach(pid => {{
          appliedProposalsStore[pid] = true;
          const found = (activePpgiProposals || []).find(x => x.id === pid);
          if (found && !archivedPpgiProposals.some(a => a.id === pid)) {{
            archivedPpgiProposals.unshift(Object.assign({{}}, found, {{ archived_at: formattedDate, published_version: newVer }}));
          }}
        }});
        activePpgiProposals = (activePpgiProposals || []).filter(x => !draft.adoptedProposalIds.includes(x.id));
        try {{
          localStorage.setItem(STORAGE_APPLIED_PROPOSALS_KEY, JSON.stringify(appliedProposalsStore));
          localStorage.setItem(STORAGE_PPGI_PROPOSALS_KEY, JSON.stringify(activePpgiProposals));
          localStorage.setItem(STORAGE_PPGI_ARCHIVE_KEY, JSON.stringify(archivedPpgiProposals));
        }} catch(e) {{}}
      }}

      // Verwijder concept van huidige BI na publiceren
      delete biDraftsStore[termId];

      // Publiceer ook eventuele andere ACTIEVE BI-concepten mee (niet-actieve conceptontwerpen blijven in Opmaak!)
      let extraPublishedCount = 0;
      const otherDraftIds = Object.keys(biDraftsStore || {{}}).filter(id => id !== termId && getBiLifecycleStatus(id) === 'active');
      for (const sid of otherDraftIds) {{
        const sDiffs = computeBiDraftDiffs(sid);
        if (sDiffs.length > 0) {{
          const sBi = getResolvedBiForTerminal(sid);
          const sDraft = biDraftsStore[sid];
          const sCurVer = parseFloat(String(sBi.metadata.huidige_versie).replace(/[^0-9.]/g, '')) || 1.0;
          const sNewVer = (sCurVer + 0.1).toFixed(1);
          const sVersions = sBi.versiebeheer ? JSON.parse(JSON.stringify(sBi.versiebeheer)) : [];
          sVersions.push({{
            "versie": sNewVer,
            "datum": formattedDate,
            "auteur": newAuthor || 'DB Cargo Belgium',
            "wijziging": `Gedeelde update via ${{bi.metadata.terminal_naam}}: ${{sDiffs.join(' | ')}}`
          }});
          const sRecord = {{
            "huidige_versie": sNewVer,
            "versie_datum": formattedDate,
            "auteurs": mergeAuthorsList(sBi.metadata.auteurs, newAuthor),
            "overrides": JSON.parse(JSON.stringify(sDraft.overrides)),
            "versiebeheer": sVersions
          }};
          customVersionsStore[sid] = sRecord;
          delete biDraftsStore[sid];
          extraPublishedCount++;
          pushPublishedBiToSupabase(sid, sBi, sRecord);
        }}
      }}

      saveBiDraftsStore();
      try {{
        localStorage.setItem(STORAGE_CUSTOM_BI_VERSIONS_KEY, JSON.stringify(customVersionsStore));
      }} catch(e) {{}}

      closeNewVersionModal();
      toggleBiEditor(false);
      populateBiSelectDropdown(true);
      renderBiDocument(termId);
      renderPpgiProposals();

      const syncedCloud = await pushPublishedBiToSupabase(termId, bi, record);
      const extraMsg = extraPublishedCount > 0 ? ` (+ ${{extraPublishedCount}} gedeelde BI's bijgewerkt)` : '';
      showToast(
        syncedCloud
          ? `Versie v${{newVer}} gepubliceerd${{extraMsg}} en gesynchroniseerd met Supabase.`
          : `Versie v${{newVer}} gepubliceerd${{extraMsg}} en opgelijst in Hoofdstuk 1.4 & 8.`,
        'success'
      );
    }}

    // Directe NATIVE VECTOR TEKST PDF-generatie & download (jsPDF + autoTable)
    // Alle tekst is selecteerbaar/doorzoekbaar, geen geknipte headers/footers, geen grijze randen
    async function printBiDocument(isDraft) {{
      const bi = (typeof getResolvedBiForTerminal === 'function') ? getResolvedBiForTerminal(currentSelectedBiTerminalId) : null;
      if (!bi) return;

      if (!window.jspdf || !window.jspdf.jsPDF) {{
        showToast('PDF-bibliotheek niet geladen (offline?), val terug op afdrukken...', 'warning');
        window.print();
        return;
      }}

      const meta = bi.metadata || {{}};
      const termName = meta.terminal_naam || 'BI';
      const ver = meta.huidige_versie || '1.0';
      const safeName = (`${{isDraft ? 'DRAFT_' : ''}}Bedieningsinstructie_${{termName}}_${{ver}}`)
        .replace(/[^a-zA-Z0-9._-]+/g, '_')
        .replace(/_+/g, '_')
        .replace(/^_|_$/g, '') + '.pdf';

      showToast(isDraft ? '📄 DRAFT PDF (vector-tekst) wordt aangemaakt...' : '📄 PDF (vector-tekst) wordt aangemaakt...');

      try {{
        const {{ jsPDF }} = window.jspdf;
        const pdf = new jsPDF({{ unit: 'mm', format: 'a4', orientation: 'portrait', compress: true }});
        const pageW = pdf.internal.pageSize.getWidth();   // 210
        const pageH = pdf.internal.pageSize.getHeight();  // 297
        const M = 15;                                     // linker/rechter marge
        const CW = pageW - M * 2;                         // 180mm inhoudsbreedte
        const TOP_Y = 26;                                 // start-Y vanaf pagina 2 (onder header)
        const BOT_Y = 278;                                // max-Y vóór footer

        // Volledige WinAnsi-sanitization: voorkomt jsPDF UTF-16 spatie-bug (zoals 'R 4 W e s t !'')
        const clean = (v) => String(v == null ? '' : v)
          .replace(/<[^>]+>/g, ' ')
          .replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ')
          .replace(/[\u2192\u2794\u279C\u27A1]/g, ' -> ')
          .replace(/[\u2190]/g, ' <- ')
          .replace(/[\u2014\u2013]/g, '-')
          .replace(/[\u2018\u2019]/g, "'")
          .replace(/[\u201C\u201D]/g, '"')
          .replace(/\u2026/g, '...')
          .replace(/\u2030/g, ' promille')
          .replace(/[\u2022\u00B7]/g, '-')
          .replace(/[^\x20-\x7E\xA0-\xFF]/g, '')
          .replace(/\s+/g, ' ').trim();

        // Bereken aspect ratio van DB-logo éénmalig voor scherpe plaatsing
        let logoInfo = null;
        if (typeof ASSET_DB_LOGO !== 'undefined' && ASSET_DB_LOGO) {{
          try {{
            const img = new Image();
            await new Promise((res) => {{
              img.onload = res;
              img.onerror = res;
              img.src = ASSET_DB_LOGO;
            }});
            if (img.naturalWidth > 0 && img.naturalHeight > 0) {{
              const fmt = ASSET_DB_LOGO.includes('image/png') ? 'PNG' : 'JPEG';
              logoInfo = {{ src: ASSET_DB_LOGO, fmt, ratio: img.naturalWidth / img.naturalHeight }};
            }}
          }} catch (e) {{}}
        }}

        // ======================================================
        // PAGINA 1: VOORBLAD (rode lijn + DB-logo bovenaan, footer echt onderaan)
        // ======================================================
        pdf.setDrawColor(220, 38, 38);
        pdf.setLineWidth(1.0);
        pdf.line(M, 15, pageW - M, 15);

        if (logoInfo) {{
          const lh = 11.5;
          const lw = lh * logoInfo.ratio;
          pdf.addImage(logoInfo.src, logoInfo.fmt, pageW - M - lw, 19, lw, lh);
        }} else {{
          pdf.setFillColor(220, 38, 38);
          pdf.rect(pageW - M - 44, 19, 12, 8, 'F');
          pdf.setTextColor(255, 255, 255);
          pdf.setFont('helvetica', 'bold');
          pdf.setFontSize(10);
          pdf.text('DB', pageW - M - 38, 24.5, {{ align: 'center' }});
          pdf.setTextColor(15, 23, 42);
          pdf.text('DB CARGO BELGIUM', pageW - M - 30, 24.5);
        }}

        if (isDraft) {{
          const verLabel = clean(ver).replace(/\s*\(draft\)\s*/ig, '').trim();
          const draftMsg = `CONCEPT / DRAFT (v${{verLabel || '0.1'}}) - NIET GOEDGEKEURD VOOR OPERATIONEEL GEBRUIK - Enkel voor nazicht & review`;
          pdf.setFont('helvetica', 'bold');
          pdf.setFontSize(8.5);
          const draftLines = pdf.splitTextToSize(draftMsg, CW - 12);
          const draftBoxH = draftLines.length * 4.5 + 7;
          pdf.setFillColor(254, 242, 242);
          pdf.setDrawColor(220, 38, 38);
          pdf.setLineWidth(0.5);
          pdf.roundedRect(M, 37, CW, draftBoxH, 1.5, 1.5, 'FD');
          pdf.setTextColor(153, 27, 27);
          pdf.text(draftLines, pageW / 2, 37 + 5.6, {{ align: 'center', lineHeightFactor: 1.25 }});
        }}

        // Gecentreerde titels op voorblad
        pdf.setTextColor(15, 23, 42);
        pdf.setFont('helvetica', 'bold');
        pdf.setFontSize(30);
        pdf.text('Bedieningsinstructie', pageW / 2, 118, {{ align: 'center' }});

        // Subtiele rode accentlijn onder hoofdtitel
        pdf.setDrawColor(220, 38, 38);
        pdf.setLineWidth(0.9);
        pdf.line(pageW / 2 - 22, 124, pageW / 2 + 22, 124);

        pdf.setFontSize(20);
        pdf.setTextColor(15, 23, 42);
        const titleLines = pdf.splitTextToSize(clean(termName), CW - 12);
        pdf.text(titleLines, pageW / 2, 138, {{ align: 'center', lineHeightFactor: 1.3 }});

        const subY = 138 + titleLines.length * 9.5 + 6;
        pdf.setFont('helvetica', 'normal');
        pdf.setFontSize(13);
        pdf.setTextColor(71, 85, 105);
        pdf.text(clean(meta.moederbundel_naam || ''), pageW / 2, subY, {{ align: 'center' }});

        // Footer voorblad ECHT ONDERAAN pagina 1
        pdf.setDrawColor(30, 41, 59);
        pdf.setLineWidth(0.45);
        pdf.line(M, 274, pageW - M, 274);
        pdf.setFont('helvetica', 'bold');
        pdf.setFontSize(9);
        pdf.setTextColor(30, 41, 59);
        pdf.text('DB Cargo Belgium  |  Buitendienst Documentatie', M, 280);
        pdf.text(`Versie ${{clean(ver)}} (${{clean(meta.versie_datum || '')}})`, pageW - M, 280, {{ align: 'right' }});

        // Helpers voor inhoudspagina's (vanaf pagina 2)
        let curY = TOP_Y;
        const ensureSpace = (neededMm) => {{
          if (curY + neededMm > BOT_Y) {{
            pdf.addPage();
            curY = TOP_Y;
          }}
        }};

        const addH1 = (text) => {{
          ensureSpace(18);
          curY += 4;
          // DB-rood verticaal accentblokje naast hoofdstuktitel
          pdf.setFillColor(220, 38, 38);
          pdf.rect(M, curY - 4.2, 2.2, 5.4, 'F');
          pdf.setFont('helvetica', 'bold');
          pdf.setFontSize(12.5);
          pdf.setTextColor(15, 23, 42);
          pdf.text(clean(text), M + 4.5, curY);
          curY += 2.5;
          pdf.setDrawColor(203, 213, 225);
          pdf.setLineWidth(0.35);
          pdf.line(M, curY, pageW - M, curY);
          curY += 6;
        }};

        const addH2 = (text) => {{
          ensureSpace(13);
          curY += 2.5;
          pdf.setFont('helvetica', 'bold');
          pdf.setFontSize(10);
          pdf.setTextColor(30, 58, 138);
          pdf.text(clean(text), M, curY);
          curY += 5.2;
        }};

        const addPara = (text, opts = {{}}) => {{
          const t = clean(text);
          if (!t) return;
          pdf.setFont('helvetica', opts.bold ? 'bold' : 'normal');
          pdf.setFontSize(opts.size || 9.4);
          pdf.setTextColor(...(opts.color || [30, 41, 59]));
          const lines = pdf.splitTextToSize(t, CW);
          for (const line of lines) {{
            ensureSpace(5.5);
            pdf.text(line, M, curY);
            curY += 4.8;
          }}
          curY += 2.5;
        }};

        const addCallout = (text, isWarn) => {{
          const t = clean(text);
          if (!t) return;
          pdf.setFont('helvetica', isWarn ? 'bold' : 'normal');
          pdf.setFontSize(8.8);
          const lines = pdf.splitTextToSize(t, CW - 10);
          const boxH = lines.length * 4.5 + 6.5;
          ensureSpace(boxH + 4);
          pdf.setFillColor(...(isWarn ? [254, 242, 242] : [241, 245, 249]));
          pdf.setDrawColor(...(isWarn ? [252, 165, 165] : [203, 213, 225]));
          pdf.setLineWidth(0.25);
          pdf.roundedRect(M, curY, CW, boxH, 1, 1, 'FD');
          pdf.setFillColor(...(isWarn ? [220, 38, 38] : [30, 58, 138]));
          pdf.rect(M, curY, 1.8, boxH, 'F');
          pdf.setTextColor(...(isWarn ? [153, 27, 27] : [30, 41, 59]));
          pdf.text(lines, M + 5, curY + 5.2, {{ lineHeightFactor: 1.28 }});
          curY += boxH + 4.5;
        }};

        const addTable = (head, body, colStyles) => {{
          if (!body || body.length === 0) return;
          ensureSpace(16);
          pdf.autoTable({{
            startY: curY,
            tableWidth: CW,
            margin: {{ left: M, right: M, top: TOP_Y, bottom: 20 }},
            head: head ? [head] : undefined,
            body: body,
            theme: 'grid',
            styles: {{
              font: 'helvetica',
              fontSize: 8.6,
              cellPadding: {{ top: 2.8, right: 3, bottom: 2.8, left: 3 }},
              textColor: [15, 23, 42],
              lineColor: [203, 213, 225],
              lineWidth: 0.2,
              overflow: 'linebreak',
              valign: 'middle'
            }},
            headStyles: {{
              fillColor: [30, 41, 59],
              textColor: [255, 255, 255],
              fontStyle: 'bold',
              fontSize: 8.6,
              cellPadding: {{ top: 3, right: 3, bottom: 3, left: 3 }}
            }},
            alternateRowStyles: head ? {{ fillColor: [248, 250, 252] }} : {{}},
            columnStyles: colStyles || {{}}
          }});
          curY = pdf.lastAutoTable.finalY + 5.5;
        }};

        // ======================================================
        // PAGINA 2: INHOUDSTAFEL
        // ======================================================
        pdf.addPage();
        curY = TOP_Y;
        addH1('Inhoudstafel');
        const tocRows = [
          ['1', 'Doel en Identificatie document'],
          ['2', 'Contactpersonen (Real Time Beheer)'],
          ['3', 'Calamiteiten & Noodcontacten'],
          ['4', 'Installaties, Moederbundel & Spooroverzicht'],
          ['5', "Risico's & Veiligheidsvoorschriften"],
          ['6', 'Bijzonderheden, Snelheden & Bedieningstijden'],
          ['7', 'Bedieningsprocedures & Stappenplannen'],
          ['8', 'Versiebeheer']
        ];
        addTable(['Nr.', 'Hoofdstuk'], tocRows, {{ 0: {{ cellWidth: 16, fontStyle: 'bold' }} }});

        // ======================================================
        // HOOFDSTUK 1: DOEL EN IDENTIFICATIE
        // ======================================================
        pdf.addPage();
        curY = TOP_Y;
        addH1('1. Doel en Identificatie document');
        addH2('1.1 Doel');
        addPara(`Het beschrijven van een uniforme en veilige werkwijze voor de bediening van ${{clean(termName)}} (Zone ${{clean(meta.zone_naam)}}, Regio ${{clean(meta.regio_naam)}}).`);

        addH2('1.2 Identificatie');
        addTable(null, [
          ['Documentcode', clean(meta.documentcode)],
          ['Terminal / Aansluiting', clean(termName)],
          ['Moederbundel', clean(meta.moederbundel_naam)],
          ['Zone / Regio', `${{clean(meta.zone_naam)}} — ${{clean(meta.regio_naam)}}`],
          ['Versie & Datum', `${{clean(ver)}} (${{clean(meta.versie_datum)}})`],
          ['Auteur(s)', clean(meta.auteurs)],
          ['Bronreferentie (PPGI / SSP)', clean(meta.bron_referentie)]
        ], {{ 0: {{ cellWidth: 52, fillColor: [241, 245, 249], fontStyle: 'bold' }} }});

        addH2('1.3 Gebruikersgroep & 1.4 Autorisatie');
        addPara(meta.gebruikersgroep || 'Alle medewerkers buitendienst (Treinbestuurders & Rangeerders/Schouwers + omkadering + hulpondernemingen).');
        addTable(null, [
          ['Autorisatie functionaris', clean(meta.autorisatie_functionaris || 'Head of Cargo Management')],
          ['Ingangsdatum', clean(meta.autorisatie_ingangsdatum || 'Onmiddellijk')],
          ['Goedkeuring', clean(meta.goedkeuring_systeem || 'Digitaal via Zenya')]
        ], {{ 0: {{ cellWidth: 52, fillColor: [241, 245, 249], fontStyle: 'bold' }} }});

        // ======================================================
        // HOOFDSTUK 2: CONTACTPERSONEN
        // ======================================================
        addH1('2. Contactpersonen (Real Time Beheer)');
        const rtContacts = (bi.contactpersonen && bi.contactpersonen.realtime) || [];
        addTable(
          ['Niveau', 'Dienst / Contact', 'Rol', 'Telefoon / E-mail'],
          rtContacts.map(c => [clean(c.niveau), clean(c.dienst), clean(c.rol), clean(c.telefoon)]),
          {{ 0: {{ cellWidth: 38 }}, 1: {{ cellWidth: 48, fontStyle: 'bold' }}, 2: {{ cellWidth: 46 }}, 3: {{ cellWidth: 48 }} }}
        );

        // ======================================================
        // HOOFDSTUK 3: CALAMITEITEN & NOODCONTACTEN
        // ======================================================
        addH1('3. Calamiteiten & Noodcontacten');
        const emergContacts = (bi.contactpersonen && bi.contactpersonen.calamiteiten) || [];
        addTable(
          ['Niveau', 'Nooddienst', 'Rol', 'Noodnummer'],
          emergContacts.map(c => [clean(c.niveau), clean(c.dienst), clean(c.rol), clean(c.telefoon)]),
          {{ 0: {{ cellWidth: 40 }}, 1: {{ cellWidth: 48, fontStyle: 'bold' }}, 2: {{ cellWidth: 46 }}, 3: {{ cellWidth: 46, fontStyle: 'bold', textColor: [185, 28, 28] }} }}
        );

        // ======================================================
        // HOOFDSTUK 4: INSTALLATIES & SPOOROVERZICHT
        // ======================================================
        addH1('4. Installaties & Spooroverzicht');
        const sit = (bi.installaties && bi.installaties.situering) || {{}};
        const mb = (bi.installaties && bi.installaties.moederbundel) || {{}};
        const termInfra = (bi.installaties && bi.installaties.terminal) || {{}};

        addH2('4.1 Situering & Bereikbaarheid');
        addTable(null, [
          ['Adres', clean(sit.adres)],
          ['Bereikbaarheid per spoor', clean(sit.bereikbaarheid && sit.bereikbaarheid.trein)],
          ['Bereikbaarheid per wagen', clean(sit.bereikbaarheid && sit.bereikbaarheid.auto)]
        ], {{ 0: {{ cellWidth: 48, fillColor: [241, 245, 249], fontStyle: 'bold' }} }});

        addH2(`4.2 Moederbundel: ${{clean(mb.naam)}}`);
        addTable(null, [
          ['PPGI Referentie', clean(mb.ppgi_referentie)],
          ['Seininrichting', clean(mb.seinen_info)],
          ['Bovenleiding', clean(mb.bovenleiding_info)],
          ['Tankinstallatie', clean(mb.tankinstallatie)],
          ['Rangeerdienst / Bijzonderheden', clean(mb.schuifrangering)]
        ], {{ 0: {{ cellWidth: 48, fillColor: [241, 245, 249], fontStyle: 'bold' }} }});

        const mbTracks = mb.spooroverzicht || [];
        if (mbTracks.length > 0) {{
          addTable(
            ['Spoor', 'Bovenl.', 'LTL', 'LOL', 'Helling', 'Dood', 'Functie & Bestemming'],
            mbTracks.map(t => [clean(t.spoor), clean(t.bovenleiding), clean(t.ltl), clean(t.lol), clean(t.helling), clean(t.doodspoor), clean(t.functie)]),
            {{ 0: {{ cellWidth: 24, fontStyle: 'bold' }}, 1: {{ cellWidth: 16 }}, 2: {{ cellWidth: 20 }}, 3: {{ cellWidth: 20 }}, 4: {{ cellWidth: 24 }}, 5: {{ cellWidth: 14 }}, 6: {{ cellWidth: 62 }} }}
          );
        }}

        addH2(`4.3 Terminal / Aansluiting: ${{clean(termName)}}`);
        if (termInfra.helling_waarschuwing) {{
          addCallout(termInfra.helling_waarschuwing, true);
        }}
        addTable(null, [
          ['Toegangsspoor', clean(termInfra.toegangsspoor)],
          ['Terminalsporen', clean(termInfra.terminal_sporen)],
          ['Beveiliging Infrabel', clean(termInfra.beveiliging_infrabel)],
          ['Laad- & Loskade', clean(termInfra.laadkade)]
        ], {{ 0: {{ cellWidth: 48, fillColor: [241, 245, 249], fontStyle: 'bold' }} }});

        const termTracks = termInfra.spooroverzicht || [];
        if (termTracks.length > 0) {{
          addTable(
            ['Spoor', 'Bestemming', 'Bovenl.', 'LOL / LTL', 'Helling', 'Dood', 'Opmerkingen'],
            termTracks.map(t => [clean(t.spoor), clean(t.bestemming), clean(t.bovenleiding), clean(t.lol || t.ltl), clean(t.helling || termInfra.hellingsgraad), clean(t.doodspoor), clean(t.opmerkingen)]),
            {{ 0: {{ cellWidth: 28, fontStyle: 'bold' }}, 1: {{ cellWidth: 40 }}, 2: {{ cellWidth: 15 }}, 3: {{ cellWidth: 18 }}, 4: {{ cellWidth: 22 }}, 5: {{ cellWidth: 12 }}, 6: {{ cellWidth: 45 }} }}
          );
        }}
        addCallout('Veiligheidsvoorschrift Hellingsgraad & Stormweer: Conform Infrabel reglementering (PPGI & AR/RG) geldt bij aangekondigde storm of ontruiming steeds een minimale hellingswaarde van 6 ‰ voor het berekenen van de immobilisatie van wagens.', false);
        if (termInfra.richting_lading) {{
          addH2('4.3.2 Richting van de lading & Immobilisatie');
          addPara(termInfra.richting_lading);
        }}

        // ======================================================
        // HOOFDSTUK 5: RISICO'S & VEILIGHEIDSVOORSCHRIFTEN
        // ======================================================
        addH1("5. Risico's & Veiligheidsvoorschriften");
        const risicos = bi.risicos || [];
        addTable(
          ['Categorie', 'Omschrijving', 'Bron'],
          risicos.map(r => [clean(r.type), clean(r.omschrijving), clean(r.bron)]),
          {{ 0: {{ cellWidth: 34, fontStyle: 'bold' }}, 1: {{ cellWidth: 108 }}, 2: {{ cellWidth: 38 }} }}
        );

        // ======================================================
        // HOOFDSTUK 6: BIJZONDERHEDEN & BEDIENINGSTIJDEN
        // ======================================================
        addH1('6. Bijzonderheden, Snelheden & Bedieningstijden');
        const snelheden = (bi.bijzonderheden && bi.bijzonderheden.snelheden) || {{}};
        addTable(null, [
          ['Bedieningstijden', clean(bi.bijzonderheden && bi.bijzonderheden.bedieningstijden)],
          ['Snelheid haven-/bundellijnen', clean(snelheden.havenlijnen)],
          ['Snelheid aansluitingen', clean(snelheden.aansluitingen)],
          ['Snelheid laadkaden / loodsen', clean(snelheden.kaden)]
        ], {{ 0: {{ cellWidth: 52, fillColor: [241, 245, 249], fontStyle: 'bold' }} }});

        // ======================================================
        // HOOFDSTUK 7: STAPPENPLANNEN / PROCEDURES
        // ======================================================
        addH1('7. Bedieningsprocedures & Stappenplannen');
        const procs = bi.procedures || {{}};
        const procTitles = {{
          procedure_1_toegang: '7.1 Procedure: Toegang & Plaatsen',
          procedure_2_rangering_spoor_872: '7.2 Procedure: Rangering',
          procedure_2_rangering_en_beveiliging: '7.2 Procedure: Rangering & Persoonsbeveiliging',
          procedure_3_verlaten: '7.3 Procedure: Verlaten & Terugrit'
        }};
        Object.keys(procs).forEach((pk, idx) => {{
          const steps = procs[pk];
          if (!Array.isArray(steps) || steps.length === 0) return;
          addH2(procTitles[pk] || `7.${{idx + 1}} Procedure (${{pk.replace(/_/g, ' ')}})`);
          addTable(
            ['Stap', 'Actie', 'Uitvoering & Veiligheidsvoorschriften'],
            steps.map(s => [String(s.stap || ''), clean(s.titel), clean(s.beschrijving)]),
            {{ 0: {{ cellWidth: 13, halign: 'center', fontStyle: 'bold' }}, 1: {{ cellWidth: 44, fontStyle: 'bold' }}, 2: {{ cellWidth: 123 }} }}
          );
        }});

        // ======================================================
        // HOOFDSTUK 8: VERSIEBEHEER
        // ======================================================
        addH1('8. Versiebeheer');
        const versions = bi.versiebeheer || [];
        addTable(
          ['Versie', 'Datum', 'Omschrijving wijziging'],
          versions.map(v => [clean(v.versie), clean(v.datum), clean(v.wijziging)]),
          {{ 0: {{ cellWidth: 26, fontStyle: 'bold' }}, 1: {{ cellWidth: 28 }}, 2: {{ cellWidth: 126 }} }}
        );

        // ======================================================
        // RUNNING HEADERS (vanaf p.2, 1x DB-logo), FOOTERS & DRAFT WATERMERK
        // ======================================================
        const totalPages = pdf.internal.getNumberOfPages();
        for (let i = 1; i <= totalPages; i++) {{
          pdf.setPage(i);

          // Running header & footer vanaf pagina 2
          if (i >= 2) {{
            if (logoInfo) {{
              const lh = 5.5;
              const lw = lh * logoInfo.ratio;
              pdf.addImage(logoInfo.src, logoInfo.fmt, M, 9.5, lw, lh);
            }} else {{
              pdf.setFont('helvetica', 'bold');
              pdf.setFontSize(8.5);
              pdf.setTextColor(220, 38, 38);
              pdf.text('DB CARGO BELGIUM', M, 13.5);
            }}
            pdf.setFont('helvetica', 'bold');
            pdf.setFontSize(8.2);
            pdf.setTextColor(30, 41, 59);
            const hdrTitle = clean(`Bedieningsinstructie ${{termName}} (Versie ${{ver}})`);
            pdf.text(hdrTitle.length > 78 ? hdrTitle.slice(0, 75) + '...' : hdrTitle, pageW - M, 13.5, {{ align: 'right' }});

            pdf.setDrawColor(29, 78, 216);
            pdf.setLineWidth(0.4);
            pdf.line(M, 17, pageW - M, 17);

            // Footer vanaf pagina 2
            pdf.setDrawColor(203, 213, 225);
            pdf.setLineWidth(0.25);
            pdf.line(M, 284, pageW - M, 284);
            pdf.setFont('helvetica', 'normal');
            pdf.setFontSize(8);
            pdf.setTextColor(100, 116, 139);
            pdf.text('DB Cargo Belgium  |  Buitendienst Documentatie', M, 289);
            pdf.text(`Pagina ${{i}} van ${{totalPages}}`, pageW - M, 289, {{ align: 'right' }});
          }}

          // Diagonaal DRAFT watermerk op elke pagina indien DRAFT
          if (isDraft) {{
            try {{
              if (pdf.GState) pdf.setGState(new pdf.GState({{ opacity: 0.13 }}));
              pdf.setTextColor(220, 38, 38);
            }} catch (e) {{
              pdf.setTextColor(242, 195, 195);
            }}
            pdf.setFont('helvetica', 'bold');
            pdf.setFontSize(54);
            pdf.text('DRAFT - CONCEPT', pageW / 2, pageH / 2 + 12, {{ align: 'center', angle: 35 }});
            try {{
              if (pdf.GState) pdf.setGState(new pdf.GState({{ opacity: 1 }}));
            }} catch (e) {{}}
          }}
        }}

        pdf.save(safeName);
        showToast(`✓ ${{safeName}} gedownload (selecteerbare vector-PDF)!`);
      }} catch (err) {{
        console.error('Native PDF export fout:', err);
        showToast('⚠️ Fout bij aanmaken PDF: ' + (err.message || err), 'warning');
      }}
    }}

    // Modal: Master Data Inspection (Levels 1 to 4 — Clean Light Enterprise Layout)
    function openMasterDataModal(levelKey) {{
      const modal = document.getElementById('masterDataModal');
      const title = document.getElementById('masterDataModalTitle');
      const body = document.getElementById('masterDataModalBody');

      const boxStyle = 'background:#f8fafc; padding:14px 16px; border-radius:10px; border:1px solid #e2e8f0; margin-bottom:16px; color:#0f172a; font-size:13px; line-height:1.6;';
      const h4Style = 'color:#0f172a; font-size:12.5px; font-weight:700; text-transform:uppercase; letter-spacing:0.04em; margin:14px 0 8px 0;';
      const ulStyle = 'padding-left:20px; line-height:1.65; color:#334155; font-size:13px; margin-bottom:12px;';
      const tblStyle = 'width:100%; border-collapse:collapse; font-size:12.5px; margin-top:4px;';
      const thStyle = 'text-align:left; padding:8px 10px; background:#f1f5f9; color:#0f172a; border:1px solid #e2e8f0; font-weight:600;';
      const tdStyle = 'padding:8px 10px; border:1px solid #e2e8f0; color:#334155; background:#ffffff;';
      const codeStyle = 'background:#f1f5f9; color:#0f172a; padding:2px 6px; border-radius:4px; font-family:Consolas,monospace; font-size:12px;';

      let contentHtml = '';

      if (levelKey === 'operator' || !levelKey) {{
        const op = rawHierarchicalLevels.operator;
        title.textContent = `Niveau 1 · Operator (${{op.naam}})`;
        contentHtml = `
          <div style="${{boxStyle}}">
            <div><strong>Doel:</strong> ${{op.doel}}</div>
            <div style="margin-top:6px;"><strong>Autorisatie:</strong> ${{op.autorisatie_functionaris}} (${{op.goedkeuring_systeem}})</div>
            <div style="margin-top:6px;"><strong>Gebruikersgroep:</strong> ${{op.gebruikersgroep}}</div>
          </div>
          <h4 style="${{h4Style}}">Algemene Bedrijfsvoorschriften (Alle BI's)</h4>
          <ul style="${{ulStyle}}">
            ${{op.algemene_veiligheidsregels.map(r => `<li>${{r}}</li>`).join('')}}
          </ul>
          <h4 style="${{h4Style}} color:#b91c1c;">Landelijke Noodcentrales &amp; Dispatch</h4>
          <table style="${{tblStyle}}">
            <thead><tr><th style="${{thStyle}}">Dienst</th><th style="${{thStyle}}">Rol</th><th style="${{thStyle}}">Contact</th></tr></thead>
            <tbody>
              ${{op.noodcontacten.map(n => `<tr><td style="${{tdStyle}}"><strong>${{n.dienst}}</strong></td><td style="${{tdStyle}}">${{n.rol}}</td><td style="${{tdStyle}}"><span style="${{codeStyle}}">${{n.telefoon}}</span></td></tr>`).join('')}}
            </tbody>
          </table>
        `;
      }} else if (levelKey === 'regio') {{
        const bi = getResolvedBiForTerminal(currentSelectedBiTerminalId);
        const rId = (bi && bi.hierarchie_levels && bi.hierarchie_levels.level_2_regio && bi.hierarchie_levels.level_2_regio.code) || 'west_vlaanderen';
        const reg = rawHierarchicalLevels.regio[rId] || rawHierarchicalLevels.regio.west_vlaanderen;
        title.textContent = `Niveau 2 · Regio (${{reg.naam}})`;
        contentHtml = `
          <div style="${{boxStyle}}">
            <div><strong>Infrabel District:</strong> ${{reg.infrabel_district}}</div>
            <div style="margin-top:6px;"><strong>Permanentie I-TO:</strong> ${{reg.permanentie_ito}}</div>
            <div style="margin-top:6px;"><strong>Traffic Officer Area NW:</strong> ${{reg.traffic_officer_nw}}</div>
            <div style="margin-top:6px;"><strong>SSP Zone:</strong> ${{reg.ssp_zone}}</div>
          </div>
          <p style="font-size:13px; color:#475569; line-height:1.55;">Regio's West-Vlaanderen en Oost-Vlaanderen (Area North-West) zijn actief; deze structuur schaalt 1-op-1 uit naar alle overige Belgische regio's (Antwerpen, Henegouwen, Luik, Limburg).</p>
        `;
      }} else if (levelKey === 'zone') {{
        const bi = getResolvedBiForTerminal(currentSelectedBiTerminalId);
        const zId = bi.hierarchie_levels.level_3_zone.code || 'zeebrugge';
        const z = rawHierarchicalLevels.zones[zId] || rawHierarchicalLevels.zones['zeebrugge'];
        title.textContent = `Niveau 3 · ${{z.naam}}`;
        contentHtml = `
          <div style="${{boxStyle}}">
            <div><strong>Centraal Seinhuis:</strong> ${{z.centraal_seinhuis}}</div>
            ${{z.havenautoriteit ? `<div style="margin-top:6px;"><strong>Havenkapiteinsdienst:</strong> ${{z.havenautoriteit.naam}} (${{z.havenautoriteit.telefoon}}) · VHF: ${{z.havenautoriteit.vhf_kanalen}}</div>` : ''}}
          </div>
          <h4 style="${{h4Style}}">Seinhuis Contactpersonen</h4>
          <table style="${{tblStyle}}">
            <thead><tr><th style="${{thStyle}}">Functie</th><th style="${{thStyle}}">Rol</th><th style="${{thStyle}}">Contact</th></tr></thead>
            <tbody>
              ${{z.seinhuis_contacten.map(c => `<tr><td style="${{tdStyle}}"><strong>${{c.dienst}}</strong></td><td style="${{tdStyle}}">${{c.rol}}</td><td style="${{tdStyle}}"><span style="${{codeStyle}}">${{c.telefoon}}</span></td></tr>`).join('')}}
            </tbody>
          </table>
          <h4 style="${{h4Style}}">Specifieke Zonerisico's</h4>
          <ul style="${{ulStyle}}">
            ${{z.zone_risicos.map(r => `<li>${{r}}</li>`).join('')}}
          </ul>
        `;
      }} else if (levelKey === 'moederbundel') {{
        const bi = getResolvedBiForTerminal(currentSelectedBiTerminalId);
        const mbId = bi.hierarchie_levels.level_4_moederbundel.code || 'ramskapelle';
        const mb = rawHierarchicalLevels.moederbundels[mbId] || rawHierarchicalLevels.moederbundels['ramskapelle'];
        title.textContent = `Niveau 4 · ${{mb.naam}}`;
        contentHtml = `
          <div style="${{boxStyle}}">
            <div><strong>Infrabel PPGI Referentie:</strong> ${{mb.ppgi_referentie}}</div>
            <div style="margin-top:6px;"><strong>SSP Referentie:</strong> ${{mb.ssp_referentie}}</div>
            <div style="margin-top:6px;"><strong>Beseind:</strong> ${{mb.beseind ? 'Ja (met stopseinen en dwergseinen)' : 'Nee'}}</div>
            <div style="margin-top:6px;"><strong>Bovenleiding:</strong> ${{mb.bovenleiding_info}}</div>
            <div style="margin-top:6px;"><strong>Tankinstallatie:</strong> ${{mb.tankinstallatie}}</div>
            <div style="margin-top:6px;"><strong>Cameratoezicht:</strong> ${{mb.cameras}}</div>
          </div>
          ${{mb.bundel_sporen && mb.bundel_sporen.length > 0 ? `
            <h4 style="${{h4Style}}">Bundelsporen &amp; Beveiliging</h4>
            <table style="${{tblStyle}}">
              <thead><tr><th style="${{thStyle}}">Spoor</th><th style="${{thStyle}}">Type</th><th style="${{thStyle}}">Beveiliging</th></tr></thead>
              <tbody>
                ${{mb.bundel_sporen.map(s => `<tr><td style="${{tdStyle}}"><strong>${{s.spoor}}</strong></td><td style="${{tdStyle}}">${{s.type}}</td><td style="${{tdStyle}}"><span style="${{codeStyle}}">${{s.beveiliging || s.lengte || '-'}}</span></td></tr>`).join('')}}
              </tbody>
            </table>
          ` : ''}}
        `;
      }}

      body.innerHTML = contentHtml;
      modal.classList.add('active');
    }}

    function closeMasterDataModal() {{
      const modal = document.getElementById('masterDataModal');
      if (modal) modal.classList.remove('active');
    }}

    // ========================================================
    // STAP 1 & 2: PPGI UPLOAD, PDF-EXTRACTIE & AI-VERGELIJKING
    // ========================================================
    function initPpgiDropzone() {{
      const dz = document.getElementById('ppgiDropzone');
      if (!dz || dz.dataset.bound) return;
      dz.dataset.bound = '1';
      dz.addEventListener('dragover', (e) => {{ e.preventDefault(); dz.classList.add('dragover'); }});
      dz.addEventListener('dragleave', () => dz.classList.remove('dragover'));
      dz.addEventListener('drop', (e) => {{
        e.preventDefault();
        dz.classList.remove('dragover');
        if (e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0]) {{
          processUploadedPpgiFile(e.dataTransfer.files[0]);
        }}
      }});
      updateAiEngineBadge();
    }}

    function handlePpgiFileSelect(evt) {{
      const file = evt.target && evt.target.files && evt.target.files[0];
      if (file) processUploadedPpgiFile(file);
    }}

    function detectZoneFromPpgi(fileName, text) {{
      const sample = (fileName + ' ' + text.slice(0, 6000)).toLowerCase();
      if (/fgsp[_\/-]?[abc]|gent[-_\s]?zeehaven|kluizendok|zandeken|sifferdok|mercatordok|rodenhuize|gent[-_\s]?noord|arcelor|langerbrugge|wondelgem|stukwerkers|darsen|l204|l219/.test(sample)) return 'gent_zeehaven';
      if (/fgsp[_\/-]?[def]|dendermonde|denderleeuw|gent[-_\s]?sint[-_\s]?pieters|merelbeke|aalst[-_\s]?oost|remitrans|tereos|oudenaarde|lokeren|sint[-_\s]?niklaas/.test(sample)) return 'oost_vlaanderen_overig';
      if (/fr[_\/-]?d|kortrijk|poperinge|lauwe|lijn\s*69|l69/.test(sample)) return 'kortrijk';
      if (/pp[-_\s]?341|oostende|plassendale|proviron|tilbury/.test(sample)) return 'oostende';
      if (/fr[_\/-]?b|alstom|lichtervelde|roeselare|blankenberge|de\s*panne|otwd/.test(sample)) return 'brugge';
      if (/fr[_\/-]?a|pp[-_\s]?311|pp[-_\s]?321|zeebrugge|ramskapelle|pelikaan|zwankendamme|brittaniadok/.test(sample)) return 'zeebrugge';
      return 'zeebrugge';
    }}

    function detectVersionFromPpgi(fileName, text) {{
      const sample = fileName + ' ' + text.slice(0, 4000);
      const m = sample.match(/(?:versie|version|v\.?)\s*(\d+(?:[.,]\d+)?)/i);
      return m ? `v${{m[1].replace(',', '.')}}` : 'Nieuwe versie';
    }}

    function getTerminalsInZone(zoneId) {{
      const result = [];
      Object.keys(rawResolvedBIs || {{}}).forEach(tid => {{
        const bi = getResolvedBiForTerminal(tid);
        if (bi && bi.hierarchie_levels && bi.hierarchie_levels.level_3_zone && bi.hierarchie_levels.level_3_zone.code === zoneId) {{
          result.push(bi);
        }}
      }});
      return result;
    }}

    function onPpgiRegionChanged() {{
      updatePpgiZonePreview();
    }}

    function getEffectivePpgiZone() {{
      const sel = document.getElementById('ppgiZoneSelect')?.value || 'auto';
      if (sel !== 'auto') return sel;
      return uploadedPpgiState.detectedZone || 'zeebrugge';
    }}

    let currentPpgiWizardStep = 1;

    function goToPpgiWizardStep(stepNum) {{
      if (stepNum === 2 && !uploadedPpgiState.text) {{
        showToast('Stap 1: Upload eerst een PPGI-bestand (PDF of TXT).', 'info');
        return;
      }}
      currentPpgiWizardStep = Math.max(1, Math.min(3, stepNum));
      updatePpgiStepperUI(currentPpgiWizardStep);
    }}

    function ppgiWizardPrev() {{
      if (currentPpgiWizardStep === 3) {{
        goToPpgiWizardStep(uploadedPpgiState.text ? 2 : 1);
      }} else if (currentPpgiWizardStep === 2) {{
        goToPpgiWizardStep(1);
      }}
    }}

    function ppgiWizardNext() {{
      if (currentPpgiWizardStep === 1) {{
        if (uploadedPpgiState.text) goToPpgiWizardStep(2);
        else {{
          const openCnt = getCurrentPpgiProposalsList().filter(p => !dismissedProposalsStore[p.id] && !appliedProposalsStore[p.id]).length;
          if (openCnt > 0 || (archivedPpgiProposals && archivedPpgiProposals.length > 0)) goToPpgiWizardStep(3);
          else showToast('Stap 1: Kies eerst een PPGI-bestand om door te gaan.', 'info');
        }}
      }} else if (currentPpgiWizardStep === 2) {{
        runPpgiAiComparison();
      }}
    }}

    function updatePpgiStepperUI(forcedStep, customInfo) {{
      const s1 = document.getElementById('ppgiStep1Pill');
      const s2 = document.getElementById('ppgiStep2Pill');
      const s3 = document.getElementById('ppgiStep3Pill');
      const n1 = document.getElementById('ppgiStep1Num');
      const n2 = document.getElementById('ppgiStep2Num');
      const n3 = document.getElementById('ppgiStep3Num');
      const sub1 = document.getElementById('ppgiStep1Sub');
      const sub2 = document.getElementById('ppgiStep2Sub');
      const sub3 = document.getElementById('ppgiStep3Sub');
      const p1 = document.getElementById('ppgiWizardStep1');
      const p2 = document.getElementById('ppgiWizardStep2');
      const p3 = document.getElementById('ppgiWizardStep3');
      const prevBtn = document.getElementById('btnPpgiPrevStep');
      const nextBtn = document.getElementById('btnPpgiNextStep');
      const jumpBtn = document.getElementById('btnPpgiJumpToExistingOverview');
      const step1NextBtn = document.getElementById('btnPpgiStep1Next');

      if (!s1 || !s2 || !s3) return;
      if (forcedStep) currentPpgiWizardStep = forcedStep;
      const step = currentPpgiWizardStep || 1;

      // Toon uitsluitend het paneel van de actieve stap
      if (p1) p1.classList.toggle('active', step === 1);
      if (p2) p2.classList.toggle('active', step === 2);
      if (p3) p3.classList.toggle('active', step === 3);

      const openCnt = getCurrentPpgiProposalsList().filter(p => !dismissedProposalsStore[p.id] && !appliedProposalsStore[p.id]).length;
      const hasOverviewData = openCnt > 0 || (archivedPpgiProposals && archivedPpgiProposals.length > 0) || !!activePpgiAnalysisMeta;

      if (jumpBtn) {{
        jumpBtn.style.display = (step === 1 && hasOverviewData) ? 'inline-flex' : 'none';
        if (openCnt > 0) jumpBtn.textContent = `Naar bestaand overzicht (${{openCnt}} open) →`;
        else jumpBtn.textContent = 'Naar archief / overzicht →';
      }}
      if (step1NextBtn) {{
        step1NextBtn.disabled = !uploadedPpgiState.text;
        step1NextBtn.style.opacity = uploadedPpgiState.text ? '1' : '0.5';
        step1NextBtn.style.cursor = uploadedPpgiState.text ? 'pointer' : 'not-allowed';
      }}

      // Topbar Vorige / Volgende knoppen
      if (prevBtn) {{
        prevBtn.style.display = (step > 1) ? 'inline-flex' : 'none';
        prevBtn.textContent = step === 3 ? (uploadedPpgiState.text ? '← Vorige: Vergelijken' : '← Vorige: Uploaden') : '← Vorige: Uploaden';
      }}
      if (nextBtn) {{
        if (step === 1 && (uploadedPpgiState.text || hasOverviewData)) {{
          nextBtn.style.display = 'inline-flex';
          nextBtn.textContent = uploadedPpgiState.text ? 'Volgende: Vergelijken →' : `Overzicht (${{openCnt}}) →`;
        }} else if (step === 2 && uploadedPpgiState.text) {{
          nextBtn.style.display = 'inline-flex';
          nextBtn.textContent = 'Start vergelijking →';
        }} else {{
          nextBtn.style.display = 'none';
        }}
      }}

      [s1, s2, s3].forEach(el => el.classList.remove('active', 'done'));

      if (step === 1) {{
        s1.classList.add('active');
        if (n1) n1.textContent = '1';
        if (n2) n2.textContent = '2';
        if (n3) n3.textContent = '3';
        if (sub1) sub1.textContent = uploadedPpgiState.fileName || 'Kies of sleep PPGI (PDF/TXT)';
        if (sub2) sub2.textContent = "Controleer alle BI's in de zone";
        if (sub3) sub3.textContent = openCnt > 0 ? `${{openCnt}} open verschil(len)` : 'Beoordeel verschillen & publiceer';
      }} else if (step === 2) {{
        s1.classList.add('done');
        s2.classList.add('active');
        if (n1) n1.textContent = '✓';
        if (n2) n2.textContent = '2';
        if (n3) n3.textContent = '3';
        const zoneId = getEffectivePpgiZone();
        const zoneObj = rawHierarchicalLevels.zones[zoneId];
        const zoneBis = getTerminalsInZone(zoneId);
        if (sub1) sub1.textContent = uploadedPpgiState.fileName || 'Bestand ingelezen';
        if (sub2) sub2.textContent = customInfo || `Klaar · ${{zoneBis.length}} BI's (${{zoneObj ? zoneObj.naam : zoneId}})`;
        if (sub3) sub3.textContent = openCnt > 0 ? `${{openCnt}} open verschil(len)` : 'Beoordeel verschillen & publiceer';
      }} else {{
        s1.classList.add('done');
        s2.classList.add('done');
        s3.classList.add('active');
        if (n1) n1.textContent = '✓';
        if (n2) n2.textContent = '✓';
        if (n3) n3.textContent = '3';
        if (sub1 && (uploadedPpgiState.fileName || activePpgiAnalysisMeta?.fileName)) {{
          sub1.textContent = uploadedPpgiState.fileName || activePpgiAnalysisMeta.fileName;
        }}
        if (sub2 && activePpgiAnalysisMeta) {{
          sub2.textContent = `${{activePpgiAnalysisMeta.biCount}} BI's vergeleken`;
        }}
        if (sub3) {{
          sub3.textContent = openCnt > 0 ? `${{openCnt}} open verschil(len)` : '0 open verschillen';
        }}
      }}
    }}

    function onPpgiStepClick(stepNum) {{
      if (stepNum === 1) {{
        goToPpgiWizardStep(1);
      }} else if (stepNum === 2) {{
        if (uploadedPpgiState.text) {{
          goToPpgiWizardStep(2);
        }} else {{
          showToast('Stap 1: Upload eerst een PPGI-bestand (PDF of TXT).', 'info');
          goToPpgiWizardStep(1);
        }}
      }} else if (stepNum === 3) {{
        goToPpgiWizardStep(3);
      }}
    }}

    function updatePpgiZonePreview() {{
      const infoEl = document.getElementById('ppgiZoneBisInfo');
      const docSumEl = document.getElementById('ppgiStep2DocSummary');
      const btn = document.getElementById('btnRunPpgiAnalysis');
      const zoneId = getEffectivePpgiZone();
      const zoneObj = rawHierarchicalLevels.zones[zoneId];
      const zoneBis = getTerminalsInZone(zoneId);
      const activeCount = zoneBis.filter(b => getBiLifecycleStatus(b.terminal_id) === 'active').length;
      const designCount = zoneBis.length - activeCount;

      if (uploadedPpgiState.text) {{
        if (docSumEl) {{
          docSumEl.innerHTML = `
            <div><span style="color:#64748b; font-size:11px; display:block;">Bestand</span><strong>${{uploadedPpgiState.fileName}}</strong></div>
            <div><span style="color:#64748b; font-size:11px; display:block;">PPGI-versie &amp; omvang</span><strong>${{uploadedPpgiState.detectedVersion}} · ${{uploadedPpgiState.pageCount}} pag.</strong></div>
            <div><span style="color:#64748b; font-size:11px; display:block;">Gedetecteerde zone</span><strong>${{zoneObj ? zoneObj.naam : zoneId}}</strong></div>
          `;
        }}
        if (infoEl) {{
          infoEl.innerHTML = `Klaar om te vergelijken met <strong>${{zoneBis.length}} BI's</strong> in <strong>${{zoneObj ? zoneObj.naam : zoneId}}</strong> (${{activeCount}} actieve BI's · ${{designCount}} conceptontwerpen).`;
        }}
        if (btn) {{
          btn.disabled = false;
          btn.style.opacity = '1';
          btn.style.cursor = 'pointer';
        }}
      }} else {{
        if (infoEl && zoneObj) {{
          infoEl.innerHTML = `Upload eerst een PPGI-bestand in Stap 1.`;
        }}
      }}
    }}

    async function extractTextFromPdfFile(file) {{
      if (typeof pdfjsLib === 'undefined') {{
        throw new Error('PDF.js bibliotheek is niet geladen (controleer internetverbinding).');
      }}
      pdfjsLib.GlobalWorkerOptions.workerSrc = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
      const buf = await file.arrayBuffer();
      const pdf = await pdfjsLib.getDocument({{ data: buf }}).promise;
      let fullText = '';
      const maxPages = Math.min(pdf.numPages, 250);
      for (let i = 1; i <= maxPages; i++) {{
        const page = await pdf.getPage(i);
        const tc = await page.getTextContent();
        const pageStr = tc.items.map(it => it.str).join(' ');
        fullText += `\\n--- PAGINA ${{i}} ---\\n` + pageStr;
      }}
      return {{ text: fullText, pageCount: pdf.numPages }};
    }}

    function computePpgiFingerprint(fileName, text) {{
      const norm = String(text || '').replace(/\s+/g, ' ').trim();
      let h = 2166136261;
      const step = norm.length > 60000 ? Math.floor(norm.length / 30000) : 1;
      for (let i = 0; i < norm.length; i += step) {{
        h ^= norm.charCodeAt(i);
        h = Math.imul(h, 16777619);
      }}
      return `${{norm.length}}_${{(h >>> 0).toString(16)}}`;
    }}

    function savePpgiUploadHistory() {{
      try {{ localStorage.setItem(STORAGE_PPGI_HISTORY_KEY, JSON.stringify(ppgiUploadHistory.slice(0, 30))); }} catch(e) {{}}
    }}

    function findDuplicatePpgiRecord(fileName, text, version) {{
      const fp = computePpgiFingerprint(fileName, text);
      const normName = String(fileName || '').trim().toLowerCase();
      const normVer = String(version || '').trim().toLowerCase();
      return (ppgiUploadHistory || []).find(rec => {{
        if (!rec) return false;
        if (rec.fingerprint && rec.fingerprint === fp) return true;
        if (normName && rec.fileName && rec.fileName.toLowerCase() === normName) {{
          if (!normVer || normVer === 'nieuwe versie' || (rec.version || '').toLowerCase() === normVer) return true;
        }}
        return false;
      }}) || null;
    }}

    function recordPpgiUploadHistory(entry) {{
      if (!entry || !entry.fileName) return;
      const idx = (ppgiUploadHistory || []).findIndex(r => r.fingerprint === entry.fingerprint || (r.fileName.toLowerCase() === entry.fileName.toLowerCase() && (r.version || '') === (entry.version || '')));
      if (idx >= 0) {{
        ppgiUploadHistory.splice(idx, 1);
      }}
      ppgiUploadHistory.unshift(entry);
      if (ppgiUploadHistory.length > 30) ppgiUploadHistory = ppgiUploadHistory.slice(0, 30);
      savePpgiUploadHistory();
      renderPpgiHistoryBar();
    }}

    function loadHistoryPpgiEntry(idx) {{
      const rec = (ppgiUploadHistory || [])[idx];
      if (!rec) return;
      activePpgiProposals = Array.isArray(rec.proposals) ? JSON.parse(JSON.stringify(rec.proposals)) : [];
      ppgiListMode = 'open';
      try {{ localStorage.setItem(STORAGE_PPGI_PROPOSALS_KEY, JSON.stringify(activePpgiProposals)); }} catch(e) {{}}
      activePpgiAnalysisMeta = {{
        fileName: rec.fileName,
        zoneName: rec.zoneName,
        biCount: rec.biCount || 0,
        engine: `${{rec.engine || 'Opgeslagen resultaat'}} (herladen · 0 tokens)`
      }};
      updatePpgiStepperUI(3);
      renderPpgiProposals();
      showToast(`Vorige resultaten van ${{rec.fileName}} (${{rec.version}}) herladen (0 tokens verbruikt).`, 'info');
    }}

    function renderPpgiHistoryBar() {{
      const bar = document.getElementById('ppgiUploadHistoryBar');
      if (!bar) return;
      if (!Array.isArray(ppgiUploadHistory) || ppgiUploadHistory.length === 0) {{
        bar.style.display = 'none';
        return;
      }}
      bar.style.display = 'block';
      const chips = ppgiUploadHistory.slice(0, 6).map((rec, idx) => `
        <button type="button" onclick="loadHistoryPpgiEntry(${{idx}})" title="Klik om vorige resultaten van ${{rec.fileName}} zonder tokens te herladen" style="display:inline-flex; align-items:center; gap:6px; padding:4px 10px; border-radius:8px; border:1px solid #cbd5e1; background:#ffffff; color:#1e293b; font-size:11.5px; cursor:pointer;">
          <strong style="color:#0f172a;">${{rec.fileName}}</strong>
          <span style="color:#047857; font-weight:600;">${{rec.version}}</span>
          <span style="color:#64748b;">· ${{rec.comparedAt}} (${{rec.proposalsCount}} voorst.)</span>
        </button>
      `).join('');
      bar.innerHTML = `
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px; gap:8px;">
          <strong style="color:#0f172a; font-size:12px;">Reeds gecontroleerde PPGI-versies (${{ppgiUploadHistory.length}})</strong>
          <span style="font-size:11px; color:#64748b;">Klik om vorig resultaat gratis te herladen</span>
        </div>
        <div style="display:flex; flex-wrap:wrap; gap:6px;">${{chips}}</div>
      `;
    }}

    function openPpgiDuplicateModal(existingRec, context) {{
      pendingDuplicatePpgiContext = Object.assign({{}}, context, {{ existingRec }});
      const box = document.getElementById('ppgiDuplicateInfoBox');
      const reloadBtn = document.getElementById('btnReloadPrevPpgi');
      if (box && existingRec) {{
        box.innerHTML = `
          <div><strong>Bestand:</strong> ${{existingRec.fileName}} (${{existingRec.version || 'Onbekende versie'}})</div>
          <div><strong>Zone:</strong> ${{existingRec.zoneName || '-'}} (${{existingRec.biCount || 0}} BI's)</div>
          <div><strong>Eerder gecontroleerd op:</strong> ${{existingRec.comparedAt || '-'}} via ${{existingRec.engine || 'AI'}}</div>
          <div><strong>Resultaat toen:</strong> ${{existingRec.proposalsCount ?? 0}} gevonden wijziging(en)</div>
        `;
      }}
      if (reloadBtn) {{
        reloadBtn.style.display = (existingRec && Array.isArray(existingRec.proposals)) ? 'inline-flex' : 'none';
      }}
      document.getElementById('ppgiDuplicateModal')?.classList.add('active');
    }}

    function closePpgiDuplicateModal() {{
      pendingDuplicatePpgiContext = null;
      document.getElementById('ppgiDuplicateModal')?.classList.remove('active');
      const fi = document.getElementById('ppgiFileInput');
      if (fi) fi.value = '';
    }}

    function reloadPreviousPpgiResult() {{
      const ctx = pendingDuplicatePpgiContext;
      const rec = ctx && ctx.existingRec;
      closePpgiDuplicateModal();
      if (!rec) return;
      const idx = (ppgiUploadHistory || []).findIndex(r => r.fingerprint === rec.fingerprint && r.fileName === rec.fileName);
      if (idx >= 0) {{
        loadHistoryPpgiEntry(idx);
      }}
    }}

    function proceedDuplicatePpgiAction() {{
      const ctx = pendingDuplicatePpgiContext;
      closePpgiDuplicateModal();
      if (!ctx) return;
      if (ctx.mode === 'upload') {{
        loadPpgiTextForAnalysis(ctx.fileName, ctx.text, ctx.pageCount, true);
      }} else if (ctx.mode === 'compare') {{
        runPpgiAiComparison(true);
      }}
    }}

    async function processUploadedPpgiFile(file) {{
      const dz = document.getElementById('ppgiDropzone');
      const dzTitle = document.getElementById('ppgiDropzoneTitle');
      const dzSub = document.getElementById('ppgiDropzoneSub');

      // Verouderde Zeebrugge-protocollen (PP-311 / PP-321) zijn vervangen door PPGI_1_FR_A_Zeebrugge_Haven
      if (/pp[-_\s]?(311|321)/i.test(file.name || '')) {{
        const fi = document.getElementById('ppgiFileInput');
        if (fi) fi.value = '';
        if (dzTitle) dzTitle.textContent = `Verouderd protocol (${{file.name}}) — niet ingelezen`;
        if (dzSub) dzSub.textContent = 'PP-311 en PP-321 zijn vervangen door PPGI_1_FR_A_Zeebrugge_Haven.pdf. Upload FR/A in plaats daarvan.';
        showToast(`${{file.name}} is vervangen door PPGI_1_FR_A_Zeebrugge_Haven.pdf en hoeft niet meer geanalyseerd te worden.`, 'warning');
        return;
      }}

      if (dzTitle) dzTitle.textContent = `Bezig met inlezen van "${{file.name}}"...`;

      try {{
        let extractedText = '';
        let pageCount = 1;
        if (file.name.toLowerCase().endsWith('.pdf')) {{
          const res = await extractTextFromPdfFile(file);
          extractedText = res.text;
          pageCount = res.pageCount;
        }} else {{
          extractedText = await file.text();
          pageCount = Math.max(1, Math.ceil(extractedText.length / 3000));
        }}

        const detectedVer = detectVersionFromPpgi(file.name, extractedText);
        const dup = findDuplicatePpgiRecord(file.name, extractedText, detectedVer);
        if (dup) {{
          if (dzTitle) dzTitle.textContent = `Stap 1: Sleep een PPGI (PDF of TXT) hierheen of klik om te uploaden`;
          openPpgiDuplicateModal(dup, {{ mode: 'upload', fileName: file.name, text: extractedText, pageCount }});
          return;
        }}

        loadPpgiTextForAnalysis(file.name, extractedText, pageCount, false);
      }} catch(err) {{
        console.error('PPGI upload error:', err);
        if (dzTitle) dzTitle.textContent = `Kon "${{file.name}}" niet uitlezen`;
        if (dzSub) dzSub.textContent = err.message || 'Probeer een leesbare PDF of TXT-bestand.';
        showToast('Fout bij uitlezen van PPGI-bestand: ' + (err.message || err), 'warning');
      }}
    }}

    // Ook direct aanroepbaar voor testen of plakken van PPGI-inhoud
    function loadPpgiTextForAnalysis(fileName, text, pageCount, confirmedDuplicate) {{
      const detectedZone = detectZoneFromPpgi(fileName, text);
      const detectedVersion = detectVersionFromPpgi(fileName, text);

      uploadedPpgiState = {{
        fileName: fileName,
        pageCount: pageCount || 1,
        text: text,
        fingerprint: computePpgiFingerprint(fileName, text),
        confirmedDuplicate: !!confirmedDuplicate,
        detectedZone: detectedZone,
        detectedVersion: detectedVersion,
        selectedZone: document.getElementById('ppgiZoneSelect')?.value || 'auto'
      }};
      activePpgiAnalysisMeta = null;

      const dz = document.getElementById('ppgiDropzone');
      const dzTitle = document.getElementById('ppgiDropzoneTitle');
      const dzSub = document.getElementById('ppgiDropzoneSub');
      if (dz) {{
        dz.classList.add('has-file');
        dz.classList.remove('compact');
      }}
      if (dzTitle) dzTitle.textContent = `${{fileName}} ingelezen (${{uploadedPpgiState.pageCount}} pag. · ${{Math.max(1, Math.round(text.length / 1000))}} KB tekst)`;
      if (dzSub) dzSub.textContent = `Gedetecteerde zone: ${{(rawHierarchicalLevels.zones[detectedZone]?.naam) || detectedZone}} · PPGI ${{detectedVersion}} — Klik op 'Start vergelijking'`;

      updatePpgiZonePreview();
      updatePpgiStepperUI(2);
    }}

    function extractJsonFromGeminiResponse(data) {{
      const parts = data?.candidates?.[0]?.content?.parts || [];
      // Filter thinking parts (thought: true) uit bij Gemini 4 / 3.8 / 2.5 thinking-modellen
      const answerParts = parts.filter(p => !p.thought && typeof p.text === 'string' && p.text.trim().length > 0);
      const fallbackParts = parts.filter(p => typeof p.text === 'string' && p.text.trim().length > 0);
      let rawTxt = (answerParts.length > 0 ? answerParts : fallbackParts).map(p => p.text).join('\\n').trim();
      if (!rawTxt) throw new Error('Leeg antwoord ontvangen van Gemini API.');

      // Strip eventuele markdown code-fences (```json ... ```)
      rawTxt = rawTxt.replace(/^```(?:json)?\\s*/i, '').replace(/\\s*```$/i, '').trim();

      try {{
        return JSON.parse(rawTxt);
      }} catch(parseErr) {{
        // Extraheer buitenste JSON-object indien model tekst rondom JSON plaatste
        const firstBrace = rawTxt.indexOf('{{');
        const lastBrace = rawTxt.lastIndexOf('}}');
        if (firstBrace >= 0 && lastBrace > firstBrace) {{
          return JSON.parse(rawTxt.slice(firstBrace, lastBrace + 1));
        }}
        throw new Error('Ongeldige JSON van Gemini: ' + (parseErr.message || parseErr));
      }}
    }}

    async function callGeminiPpgiComparison(ppgiText, fileName, zoneObj, zoneBis) {{
      const cfg = getAiSettings();
      const apiKey = String(cfg.apiKey || '').trim();
      if (!apiKey) throw new Error('Geen API-sleutel ingevuld.');

      const biDigest = zoneBis.map(b => {{
        const termSporen = (b.installaties && b.installaties.terminal && Array.isArray(b.installaties.terminal.sporen))
          ? b.installaties.terminal.sporen.map(s => `${{s.spoor}} (LTL:${{s.ltl||'-'}}, LOL:${{s.lol||'-'}}, helling:${{s.helling||'-'}}, bov:${{s.bovenleiding||'-'}})`).slice(0, 20)
          : [];
        const procSamenvatting = b.procedures
          ? Object.entries(b.procedures).map(([k, arr]) => Array.isArray(arr) ? `${{k}}: ${{arr.map(x => x.titel || '').filter(Boolean).join(' > ')}}` : '').filter(Boolean).slice(0, 4)
          : [];
        return {{
          terminal_id: b.terminal_id,
          naam: b.metadata.terminal_naam,
          moederbundel: (b.hierarchie_levels && b.hierarchie_levels.level_4_moederbundel && b.hierarchie_levels.level_4_moederbundel.naam) || '',
          huidige_versie: b.metadata.huidige_versie,
          bron_referentie: b.metadata.bron_referentie,
          beveiliging: (b.infrastructuur && b.infrastructuur.beveiliging_infrabel) || '',
          bedieningstijden: (b.plaatselijke_regelgeving && b.plaatselijke_regelgeving.bedieningstijden) || '',
          sporen: termSporen,
          procedures: procSamenvatting,
          risicos: (b.veiligheid_en_risicos || []).filter(r => r.type !== 'Bedrijfsvoorschrift').map(r => r.omschrijving).slice(0, 12),
          contacten: (b.contactpersonen && b.contactpersonen.realtime || []).map(c => `${{c.dienst}}: ${{c.telefoon}}`).slice(0, 12)
        }};
      }});

      const MAX_PPGI_CHARS = 250000;
      const ppgiPayload = ppgiText.slice(0, MAX_PPGI_CHARS);
      const isTruncated = ppgiText.length > MAX_PPGI_CHARS;

      const prompt = `Je bent een spoorwegveiligheidsexpert voor DB Cargo Belgium.
Vergelijk de VOLLEDIGE nieuwe Infrabel PPGI ("${{fileName}}", ${{uploadedPpgiState.pageCount || '?'}} pagina's${{isTruncated ? ', ingekort op 250.000 tekens' : ''}}) voor zone "${{zoneObj.naam}}" grondig van pagina 1 t.e.m. de laatste pagina met alle recentste Bedieningsinstructies (BI's) in deze zone.

CONTROLEER SYSTEMATISCH OP ALLE CONCRETE AFWIJKINGEN:
1. PPGI-versienummer, datum of referentie t.o.v. bron_referentie van de BI's.
2. Spoornummers, nuttige lengtes (LTL/LOL), hellingen, bovenleiding of doodsporen die afwijken of nieuw/geschrapt zijn.
3. Snelheidsbeperkingen, overwegen (OW), stuitklampen, ontspoortongen, siemenssloten, sleutels of immobilisatievoorschriften.
4. Contactgegevens, telefoonnummers, Infrabel-mailboxen of bedieningstijden.
5. Specifieke veiligheidsclausules, verbodsbepalingen of gewijzigde aanvoer-/afvoer-/rangeerprocedures per terminal of moederbundel.

Rapporteer ELK reëel inhoudelijk verschil (zowel op zoneniveau als per specifieke terminal), maar verzin geen verschillen en vermeld geen zaken die inhoudelijk al exact in de BI staan. Vermeld steeds de exacte paginareferentie uit de PPGI (--- PAGINA X ---).

RECENTSTE BI's IN DEZE ZONE (JSON):
${{JSON.stringify(biDigest)}}

VOLLEDIGE INHOUD NIEUWE PPGI:
${{ppgiPayload}}

Geef UITSLUITEND een geldig JSON-object terug met structuur:
{{
  "voorstellen": [
    {{
      "id": "AI-PPGI-001",
      "titel": "Korte duidelijke titel van het verschil",
      "urgentie": "HOOG" | "MEDIUM" | "INFO",
      "bron_sectie": "Rubriek / Pagina uit de PPGI (bv. Pagina 14 - Bundel X)",
      "target_terminals": ["terminal_id1"],
      "doel_veld": "risico" | "beveiliging" | "bron_referentie" | "contact" | "procedure_aanvoer" | "bedieningstijden",
      "huidige_waarde_bi": "Wat er nu in de BI('s) staat",
      "voorgestelde_waarde_ppgi": "Concrete tekst om in de BI op te nemen",
      "motivering": "Korte veiligheidsmotivering"
    }}
  ]
}}`;

      // Haal live de beschikbare modellen op voor deze API-sleutel zodat we altijd een geldig model gebruiken
      updatePpgiProgressOverlay(30, 'Verbinding met Gemini AI', 'Beschikbaar AI-model op jouw API-sleutel controleren...', 'Stap 2/4 · Model kiezen');
      let candidateModels = [];
      try {{
        const liveModels = await discoverAvailableGeminiModels(apiKey);
        if (cfg.model && liveModels.includes(cfg.model)) {{
          candidateModels = [cfg.model].concat(liveModels.filter(m => m !== cfg.model));
        }} else {{
          candidateModels = liveModels;
        }}
      }} catch(discErr) {{
        if (/api key not valid|invalid api key|HTTP 401|HTTP 403/i.test(String(discErr.message || discErr))) {{
          throw discErr;
        }}
      }}
      if (candidateModels.length === 0) {{
        candidateModels = Array.from(new Set([
          cfg.model || 'gemini-flash-latest',
          'gemini-flash-latest',
          'gemini-2.5-flash',
          'gemini-3-flash-preview',
          'gemini-4-hydrogen'
        ].filter(Boolean)));
      }}
      // Probeer maximaal de top 8 beschikbare tekstmodellen (slaat automatisch modellen zonder free-tier quota over)
      candidateModels = candidateModels.slice(0, 8);

      let lastErr = null;
      let successData = null;
      let usedModel = candidateModels[0];

      for (const modelName of candidateModels) {{
        updatePpgiProgressOverlay(60, 'Volledige PPGI analyseren', `${{modelName}} vergelijkt ${{fileName}} (${{uploadedPpgiState.pageCount || '?'}} pag.) met ${{zoneBis.length}} BI's in ${{zoneObj.naam}}...`, 'Stap 3/4 · AI-analyse');
        const url = `https://generativelanguage.googleapis.com/v1beta/models/${{encodeURIComponent(modelName)}}:generateContent?key=${{encodeURIComponent(apiKey)}}`;
        try {{
          const resp = await fetch(url, {{
            method: 'POST',
            headers: {{ 'Content-Type': 'application/json' }},
            body: JSON.stringify({{
              contents: [{{ role: 'user', parts: [{{ text: prompt }}] }}],
              generationConfig: {{ responseMimeType: 'application/json', temperature: 0.2 }}
            }})
          }});

          if (!resp.ok) {{
            const errJson = await resp.json().catch(() => ({{}}));
            const errMsg = errJson?.error?.message || `HTTP ${{resp.status}}`;
            lastErr = new Error(`HTTP ${{resp.status}} (${{modelName}}): ${{errMsg}}`);
            if (resp.status === 401 || resp.status === 403 || /api key not valid|invalid api key/i.test(errMsg)) {{
              throw lastErr;
            }}
            continue;
          }}

          successData = await resp.json();
          usedModel = modelName;
          // Bewaar werkend model automatisch zodat volgende runs direct slagen
          if (usedModel && usedModel !== cfg.model) {{
            try {{
              localStorage.setItem(STORAGE_AI_SETTINGS_KEY, JSON.stringify({{ apiKey, model: usedModel }}));
            }} catch(e) {{}}
          }}
          break;
        }} catch(fetchErr) {{
          lastErr = fetchErr;
          if (/api key not valid|invalid api key|HTTP 401|HTTP 403/i.test(String(fetchErr.message || fetchErr))) {{
            throw fetchErr;
          }}
        }}
      }}

      if (!successData) {{
        throw lastErr || new Error('Geen werkend Gemini-model bereikbaar.');
      }}

      const parsed = extractJsonFromGeminiResponse(successData);
      const list = Array.isArray(parsed.voorstellen) ? parsed.voorstellen : (Array.isArray(parsed) ? parsed : []);
      const proposals = list.map((p, i) => ({{
        id: p.id || `AI-PPGI-${{String(i + 1).padStart(3, '0')}}`,
        titel: p.titel || 'PPGI Wijziging',
        urgentie: p.urgentie || 'MEDIUM',
        urgentie_badge: p.urgentie === 'HOOG' ? 'danger' : (p.urgentie === 'INFO' ? 'info' : 'warning'),
        bron_document: `${{fileName}} (${{uploadedPpgiState.detectedVersion}})`,
        bron_sectie: p.bron_sectie || 'Geüploade PPGI',
        niveau: (p.target_terminals && p.target_terminals.length > 1) ? `Niveau 3: ${{zoneObj.naam}} (${{p.target_terminals.length}} BI's)` : `Niveau 5: Terminal`,
        target_terminals: (Array.isArray(p.target_terminals) && p.target_terminals.length > 0) ? p.target_terminals : [zoneBis[0]?.terminal_id].filter(Boolean),
        doel_veld: p.doel_veld || 'risico',
        huidige_waarde_bi: p.huidige_waarde_bi || 'Niet vermeld in huidige BI.',
        voorgestelde_waarde_ppgi: p.voorgestelde_waarde_ppgi || '',
        motivering: p.motivering || 'Gedetecteerd door Gemini AI bij vergelijking met nieuwe PPGI.',
        status: 'Klaar om over te nemen in BI-Editor'
      }}));
      return {{ proposals, modelUsed: usedModel }};
    }}

    function runLocalPpgiComparison(ppgiText, fileName, zoneObj, zoneBis) {{
      const proposals = [];
      let seq = 1;
      const mkId = () => `PPGI-DIFF-${{String(seq++).padStart(3, '0')}}`;
      const docLabel = `${{fileName}} (${{uploadedPpgiState.detectedVersion}})`;
      const allTermIds = zoneBis.map(b => b.terminal_id);

      // 1. Controleer PPGI-versiereferentie t.o.v. alle BI's in deze zone
      const verMatch = (fileName + ' ' + ppgiText.slice(0, 3000)).match(/(?:versie|version|v\.?)\s*(\d+(?:[.,]\d+)?)/i);
      if (verMatch) {{
        const newVerStr = verMatch[1].replace(',', '.');
        const outdatedBis = zoneBis.filter(b => !(b.metadata.bron_referentie || '').includes(newVerStr));
        if (outdatedBis.length > 0) {{
          proposals.push({{
            id: mkId(),
            titel: `PPGI-referentie bijwerken naar Versie ${{newVerStr}}`,
            urgentie: 'INFO',
            urgentie_badge: 'info',
            bron_document: docLabel,
            bron_sectie: 'Titelblad / Documentbeheer',
            niveau: `Niveau 3: ${{zoneObj.naam}} (${{outdatedBis.length}} BI's)`,
            target_terminals: outdatedBis.map(b => b.terminal_id),
            doel_veld: 'bron_referentie',
            huidige_waarde_bi: outdatedBis[0].metadata.bron_referentie || 'Oudere PPGI-versie',
            voorgestelde_waarde_ppgi: `${{fileName.replace(/\.[^.]+$/, '')}} (Versie ${{newVerStr}}) & SSP ${{zoneObj.naam}}`,
            motivering: `De geüploade PPGI heeft versie ${{newVerStr}}, terwijl ${{outdatedBis.length}} BI('s) in ${{zoneObj.naam}} nog naar een oudere versie verwijzen.`,
            status: 'Klaar om over te nemen in BI-Editor'
          }});
        }}
      }}

      // 2. Detecteer nieuwe / gewijzigde e-mailadressen (Infrabel mailboxen)
      const foundEmails = Array.from(new Set((ppgiText.match(/[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{{2,}}/g) || []).map(e => e.toLowerCase())));
      foundEmails.forEach(email => {{
        const missingIn = zoneBis.filter(b => !JSON.stringify(b.contactpersonen || {{}}).toLowerCase().includes(email));
        if (missingIn.length > 0 && proposals.length < 12) {{
          proposals.push({{
            id: mkId(),
            titel: `Nieuwe mailbox / contactadres in PPGI: ${{email}}`,
            urgentie: 'MEDIUM',
            urgentie_badge: 'warning',
            bron_document: docLabel,
            bron_sectie: 'Contactgegevens / Overdrachten',
            niveau: `Niveau 3: ${{zoneObj.naam}} (${{missingIn.length}} BI's)`,
            target_terminals: missingIn.map(b => b.terminal_id),
            doel_veld: 'contact',
            huidige_waarde_bi: `E-mailadres "${{email}}" ontbreekt in de contacttabel van ${{missingIn.length}} BI('s) in ${{zoneObj.naam}}.`,
            voorgestelde_waarde_ppgi: `Mailbox Infrabel (${{zoneObj.centraal_seinhuis || zoneObj.naam}}): ${{email}}`,
            motivering: `Nieuw of gewijzigd e-mailadres aangetroffen in de geüploade PPGI voor schriftelijke communicatie.`,
            status: 'Klaar om over te nemen in BI-Editor'
          }});
        }}
      }});

      // 3. Scan specifieke zinnen met veiligheids-/infrastructuurwijzigingen per terminal in de zone
      const lines = ppgiText.split(/[\\r\\n]+|(?<=[.!?])\\s+/).map(l => l.trim()).filter(l => l.length >= 25 && l.length <= 360);
      const safetyKeywords = /(stuitklamp|ontspoortong|siemensslot|sleutel|snelheid|km\/u|km\/h|helling|schaats|verboden|overweg|ow\s*\d+|spoor\s*\d+|wissel\s*\d+|immobilis)/i;

      zoneBis.forEach(bi => {{
        if (proposals.length >= 12) return;
        const termTokens = bi.metadata.terminal_naam
          .replace(/[()\/\-]/g, ' ')
          .split(/\s+/)
          .filter(w => w.length >= 4 && !/^(bundel|goederen|vorming|terminal|station|spoor|haven|aansluiting|kade)$/i.test(w));

        const biFullText = JSON.stringify(bi).toLowerCase();
        for (const line of lines) {{
          const low = line.toLowerCase();
          const matchesTerm = termTokens.some(tok => low.includes(tok.toLowerCase()));
          if (matchesTerm && safetyKeywords.test(line)) {{
            // Check of de kern van deze zin (min. 25 tekens) al in de BI staat
            const probe = low.replace(/[^a-z0-9]/g, '').slice(0, 32);
            const biCompact = biFullText.replace(/[^a-z0-9]/g, '');
            if (probe.length > 15 && !biCompact.includes(probe)) {{
              const isHigh = /(verboden|schaats|ontspoortong|helling|stuitklamp|siemensslot|overweg)/i.test(line);
              proposals.push({{
                id: mkId(),
                titel: `PPGI-voorschrift voor ${{bi.metadata.terminal_naam}}`,
                urgentie: isHigh ? 'HOOG' : 'MEDIUM',
                urgentie_badge: isHigh ? 'danger' : 'warning',
                bron_document: docLabel,
                bron_sectie: `Rubriek ${{bi.metadata.terminal_naam}}`,
                niveau: `Niveau 5: Terminal (${{bi.metadata.terminal_naam}})`,
                target_terminals: [bi.terminal_id],
                doel_veld: /(stuitklamp|ontspoortong|siemensslot|sleutel)/i.test(line) ? 'beveiliging' : 'risico',
                huidige_waarde_bi: `Deze specifieke PPGI-bepaling staat nog niet letterlijk in BI ${{bi.metadata.terminal_naam}} (v${{bi.metadata.huidige_versie}}).`,
                voorgestelde_waarde_ppgi: line,
                motivering: `Afwijking gedetecteerd tussen geüploade PPGI en de huidige BI voor ${{bi.metadata.terminal_naam}}.`,
                status: 'Klaar om over te nemen in BI-Editor'
              }});
              break; // max 1-2 per terminal om overzicht rustig te houden
            }}
          }}
        }}
      }});

      // 4. Algemene zonerisico's uit de PPGI die nog niet in de zone-BI's staan
      if (proposals.length === 0) {{
        const firstSafetyLine = lines.find(l => safetyKeywords.test(l));
        if (firstSafetyLine) {{
          proposals.push({{
            id: mkId(),
            titel: `Algemene PPGI-wijziging in ${{zoneObj.naam}}`,
            urgentie: 'MEDIUM',
            urgentie_badge: 'warning',
            bron_document: docLabel,
            bron_sectie: 'Algemene bepalingen PPGI',
            niveau: `Niveau 3: ${{zoneObj.naam}} (${{zoneBis.length}} BI's)`,
            target_terminals: allTermIds,
            doel_veld: 'risico',
            huidige_waarde_bi: `Controleer of deze nieuwe PPGI-bepaling reeds is opgenomen in de BI's van ${{zoneObj.naam}}.`,
            voorgestelde_waarde_ppgi: firstSafetyLine,
            motivering: `Aangetroffen in de geüploade PPGI voor ${{zoneObj.naam}}.`,
            status: 'Klaar om over te nemen in BI-Editor'
          }});
        }}
      }}

      return proposals;
    }}

    function updatePpgiProgressOverlay(pct, title, sub, stage) {{
      const ov = document.getElementById('ppgiProgressOverlay');
      if (!ov) return;
      ov.classList.add('active');
      const tEl = document.getElementById('ppgiProgressTitle');
      const sEl = document.getElementById('ppgiProgressSub');
      const stEl = document.getElementById('ppgiProgressStage');
      const pEl = document.getElementById('ppgiProgressPct');
      const fill = document.getElementById('ppgiProgressFill');
      if (tEl && title) tEl.textContent = title;
      if (sEl && sub) sEl.textContent = sub;
      if (stEl && stage) stEl.textContent = stage;
      if (pEl) pEl.textContent = `${{Math.round(pct)}}%`;
      if (fill) fill.style.width = `${{Math.min(100, Math.max(5, pct))}}%`;
    }}

    function hidePpgiProgressOverlay() {{
      document.getElementById('ppgiProgressOverlay')?.classList.remove('active');
    }}

    async function runPpgiAiComparison(forceRepeat) {{
      if (!uploadedPpgiState.text) {{
        showToast('Stap 1: Upload eerst een PPGI-bestand (PDF of TXT).', 'warning');
        return;
      }}
      // Dubbele controle voorkomen (verbruikt onnodig AI-tokens) tenzij gebruiker expliciet bevestigt
      if (!forceRepeat && !uploadedPpgiState.confirmedDuplicate) {{
        const dup = findDuplicatePpgiRecord(uploadedPpgiState.fileName, uploadedPpgiState.text, uploadedPpgiState.detectedVersion);
        if (dup) {{
          openPpgiDuplicateModal(dup, {{ mode: 'compare' }});
          return;
        }}
      }}
      uploadedPpgiState.confirmedDuplicate = false;
      const btn = document.getElementById('btnRunPpgiAnalysis');
      const inlineBtn = document.getElementById('btnRunPpgiAnalysisInline');
      const zoneId = getEffectivePpgiZone();
      const zoneObj = rawHierarchicalLevels.zones[zoneId] || {{ id: zoneId, naam: zoneId }};
      const zoneBis = getTerminalsInZone(zoneId);

      if (btn) {{
        btn.disabled = true;
        btn.textContent = 'Bezig met vergelijken...';
      }}
      if (inlineBtn) {{
        inlineBtn.disabled = true;
        inlineBtn.textContent = 'Bezig met vergelijken...';
      }}
      updatePpgiStepperUI(2, 'Bezig met vergelijken...');
      updatePpgiProgressOverlay(
        15,
        'PPGI vergelijken met Zone-BI’s',
        `Voorbereiden van ${{zoneBis.length}} BI's in ${{zoneObj.naam}} voor vergelijking met ${{uploadedPpgiState.fileName}}...`,
        'Stap 1/4 · Gegevens bundelen'
      );

      const cfg = getAiSettings();
      let proposals = [];
      let engineUsed = 'Lokale PPGI-Analyser';
      let apiFallbackReason = '';

      try {{
        if (cfg.apiKey) {{
          try {{
            const aiRes = await callGeminiPpgiComparison(uploadedPpgiState.text, uploadedPpgiState.fileName, zoneObj, zoneBis);
            proposals = aiRes.proposals || [];
            engineUsed = `Gemini AI (${{aiRes.modelUsed || cfg.model || 'gemini-4-hydrogen'}})`;
          }} catch(aiErr) {{
            console.warn('Gemini API fallback naar lokale analyser:', aiErr);
            updatePpgiProgressOverlay(75, 'Lokale PPGI-analyser', 'API niet bereikbaar, lokale controle wordt uitgevoerd...', 'Stap 3/4 · Lokale scan');
            proposals = runLocalPpgiComparison(uploadedPpgiState.text, uploadedPpgiState.fileName, zoneObj, zoneBis);
            const rawReason = String(aiErr && aiErr.message ? aiErr.message : aiErr || 'Onbekende fout');
            apiFallbackReason = rawReason.length > 140 ? rawReason.slice(0, 140) + '...' : rawReason;
            engineUsed = 'Lokale PPGI-Analyser (fallback na API-fout)';
          }}
        }} else {{
          updatePpgiProgressOverlay(60, 'Lokale PPGI-analyser', `Scannen van ${{uploadedPpgiState.fileName}} t.o.v. ${{zoneBis.length}} BI's in ${{zoneObj.naam}}...`, 'Stap 3/4 · Lokale scan');
          proposals = runLocalPpgiComparison(uploadedPpgiState.text, uploadedPpgiState.fileName, zoneObj, zoneBis);
        }}

        updatePpgiProgressOverlay(92, 'Overzicht opbouwen', `${{proposals.length}} gevonden wijziging(en) koppelen aan betrokken BI's...`, 'Stap 4/4 · Afronden');

        activePpgiProposals = proposals;
        ppgiListMode = 'open';
        try {{ localStorage.setItem(STORAGE_PPGI_PROPOSALS_KEY, JSON.stringify(activePpgiProposals)); }} catch(e) {{}}
        activePpgiAnalysisMeta = {{
          fileName: uploadedPpgiState.fileName,
          zoneName: zoneObj.naam,
          biCount: zoneBis.length,
          engine: engineUsed,
          errorDetail: apiFallbackReason
        }};

        // Sla deze gecontroleerde PPGI-versie op in de uploadhistoriek (voor dubbele-upload detectie & 0-token herladen)
        const nowH = new Date();
        const tsStr = `${{String(nowH.getDate()).padStart(2,'0')}}-${{String(nowH.getMonth()+1).padStart(2,'0')}}-${{nowH.getFullYear()}} ${{String(nowH.getHours()).padStart(2,'0')}}:${{String(nowH.getMinutes()).padStart(2,'0')}}`;
        recordPpgiUploadHistory({{
          fingerprint: uploadedPpgiState.fingerprint || computePpgiFingerprint(uploadedPpgiState.fileName, uploadedPpgiState.text),
          fileName: uploadedPpgiState.fileName,
          version: uploadedPpgiState.detectedVersion,
          zoneId: zoneId,
          zoneName: zoneObj.naam,
          biCount: zoneBis.length,
          pageCount: uploadedPpgiState.pageCount || 1,
          comparedAt: tsStr,
          engine: engineUsed,
          proposalsCount: proposals.length,
          proposals: proposals
        }});

        updatePpgiStepperUI(3);
        renderPpgiProposals();
        showToast(
          apiFallbackReason
            ? `Vergelijking voltooid met lokale analyser (Gemini API-fout: ${{apiFallbackReason}}).`
            : `Vergelijking voltooid (${{engineUsed}}): ${{proposals.length}} voorstel(len) voor ${{zoneObj.naam}}.`,
          apiFallbackReason ? 'warning' : 'success'
        );
      }} finally {{
        hidePpgiProgressOverlay();
        if (btn) {{
          btn.disabled = false;
          btn.textContent = 'Vergelijk';
        }}
        if (inlineBtn) {{
          inlineBtn.disabled = false;
          inlineBtn.textContent = 'Start vergelijking →';
        }}
      }}
    }}

    // ========================================================
    // STAP 3: PPGI VOORSTELLEN RENDEREN & OVERNEMEN NAAR BI-EDITOR
    // ========================================================
    function getCurrentPpgiProposalsList() {{
      return Array.isArray(activePpgiProposals) ? activePpgiProposals : [];
    }}

    function setPpgiListMode(mode) {{
      ppgiListMode = mode;
      selectedPpgiPropId = null;
      document.getElementById('ppgiTabOpen')?.classList.toggle('active', mode === 'open');
      document.getElementById('ppgiTabArchive')?.classList.toggle('active', mode === 'archive');
      renderPpgiProposals();
    }}

    function archivePpgiProposal(propId) {{
      const idx = (activePpgiProposals || []).findIndex(p => p.id === propId);
      if (idx >= 0) {{
        const item = activePpgiProposals.splice(idx, 1)[0];
        const now = new Date();
        const dStr = `${{String(now.getDate()).padStart(2,'0')}}-${{String(now.getMonth()+1).padStart(2,'0')}}-${{now.getFullYear()}}`;
        if (!archivedPpgiProposals.some(a => a.id === propId)) {{
          archivedPpgiProposals.unshift(Object.assign({{}}, item, {{ archived_at: dStr }}));
        }}
        try {{
          localStorage.setItem(STORAGE_PPGI_PROPOSALS_KEY, JSON.stringify(activePpgiProposals));
          localStorage.setItem(STORAGE_PPGI_ARCHIVE_KEY, JSON.stringify(archivedPpgiProposals));
        }} catch(e) {{}}
      }}
      renderPpgiProposals();
      showToast(`Voorstel ${{propId}} verplaatst naar Archief.`, 'info');
    }}

    function clearPpgiArchive() {{
      archivedPpgiProposals = [];
      try {{ localStorage.removeItem(STORAGE_PPGI_ARCHIVE_KEY); }} catch(e) {{}}
      renderPpgiProposals();
      showToast('PPGI-archief gewist.', 'info');
    }}

    let selectedPpgiPropId = null;

    function scrollToBiSection(secId, btn) {{
      document.querySelectorAll('#biOutlineToc .bi-outline-link').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      const el = document.getElementById(secId);
      if (el) el.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
    }}

    function selectPpgiProposal(propId) {{
      selectedPpgiPropId = propId;
      renderPpgiProposals();
    }}

    function renderPpgiProposals() {{
      initPpgiDropzone();
      const container = document.getElementById('ppgiProposalsContainer');
      const detailPane = document.getElementById('ppgiSelectedDetailPane');
      if (!container) return;

      const openProps = getCurrentPpgiProposalsList().filter(p => !dismissedProposalsStore[p.id] && !appliedProposalsStore[p.id]);
      const archiveProps = Array.isArray(archivedPpgiProposals) ? archivedPpgiProposals : [];
      const allProps = (ppgiListMode === 'archive') ? archiveProps : openProps;

      let highCount = 0;
      let medCount = 0;
      openProps.forEach(p => {{
        if (p.urgentie === 'HOOG') highCount++;
        if (p.urgentie === 'MEDIUM') medCount++;
      }});

      const openCntEl = document.getElementById('ppgiOpenCount');
      const archCntEl = document.getElementById('ppgiArchiveCount');
      if (openCntEl) openCntEl.textContent = openProps.length;
      if (archCntEl) archCntEl.textContent = archiveProps.length;
      document.getElementById('ppgiTabOpen')?.classList.toggle('active', ppgiListMode === 'open');
      document.getElementById('ppgiTabArchive')?.classList.toggle('active', ppgiListMode === 'archive');

      const ppgiBadge = document.getElementById('ppgiBadgeCount');
      if (ppgiBadge) {{
        ppgiBadge.textContent = openProps.length;
        ppgiBadge.style.display = openProps.length > 0 ? 'inline-flex' : 'none';
      }}

      const mTotal = document.getElementById('ppgiMetricTotal');
      const mApplied = document.getElementById('ppgiMetricApplied');
      const mHigh = document.getElementById('ppgiMetricHigh');
      const mMed = document.getElementById('ppgiMetricMedium');
      if (mTotal) mTotal.textContent = openProps.length;
      if (mApplied) mApplied.textContent = archiveProps.length;
      if (mHigh) mHigh.textContent = highCount;
      if (mMed) mMed.textContent = medCount;

      const metaText = document.getElementById('ppgiAnalysisMetaText');
      if (metaText && activePpgiAnalysisMeta) {{
        const errPart = activePpgiAnalysisMeta.errorDetail
          ? ` <span style="color:#be123c;">· Reden: ${{activePpgiAnalysisMeta.errorDetail}} (<a href="#" onclick="openAiSettingsModal(); return false;" style="color:#be123c; text-decoration:underline;">Test sleutel</a>)</span>`
          : '';
        metaText.innerHTML = `<strong>${{activePpgiAnalysisMeta.engine}}</strong> · ${{activePpgiAnalysisMeta.fileName}} · ${{activePpgiAnalysisMeta.zoneName}} (${{activePpgiAnalysisMeta.biCount}} BI's vergeleken)${{errPart}}`;
      }}

      // Update Stap 3 Overzicht Actiebalk (Impact op Actieve BI's vs Conceptontwerpen + 1-klik knop)
      const actionBar = document.getElementById('ppgiOverviewActionBar');
      const sumTitle = document.getElementById('ppgiOverviewSummaryTitle');
      const sumSub = document.getElementById('ppgiOverviewSummarySub');
      const btnAll = document.getElementById('btnAdoptAllPpgi');
      if (actionBar) {{
        if (ppgiListMode === 'open' && openProps.length > 0) {{
          const allImpactedIds = new Set();
          openProps.forEach(p => (p.target_terminals || []).forEach(tid => {{ if (tid) allImpactedIds.add(tid); }}));
          const activeImpacted = Array.from(allImpactedIds).filter(tid => getBiLifecycleStatus(tid) === 'active');
          const designImpacted = Array.from(allImpactedIds).filter(tid => getBiLifecycleStatus(tid) !== 'active');
          actionBar.style.display = 'flex';
          if (sumTitle) {{
            sumTitle.textContent = `${{openProps.length}} gevonden wijziging${{openProps.length === 1 ? '' : 'en'}} klaar om door te voeren`;
          }}
          if (sumSub) {{
            const parts = [];
            if (activeImpacted.length > 0) parts.push(`<strong>${{activeImpacted.length}} actieve BI${{activeImpacted.length === 1 ? '' : "'s"}}</strong>`);
            if (designImpacted.length > 0) parts.push(`<strong>${{designImpacted.length}} conceptontwerp${{designImpacted.length === 1 ? '' : 'en'}}</strong> (nog niet actief — enkel ontwerp wordt bijgewerkt)`);
            sumSub.innerHTML = parts.length > 0 ? `Impact op ${{parts.join(' en ')}}.` : 'Klik op de knop om alle wijzigingen in concept te zetten.';
          }}
          if (btnAll) {{
            btnAll.textContent = `Alles doorvoeren (${{openProps.length}}) →`;
          }}
        }} else {{
          actionBar.style.display = 'none';
        }}
      }}
      updatePpgiStepperUI();
      renderPpgiHistoryBar();

      if (allProps.length === 0) {{
        container.innerHTML = ppgiListMode === 'archive'
          ? `<div style="padding:18px; color:#64748b; font-size:12.5px;">Nog geen gearchiveerde PPGI-wijzigingen.</div>`
          : (activePpgiAnalysisMeta
            ? `<div style="padding:18px; color:#047857; font-size:12.5px; font-weight:600;">✓ 0 verschillen gevonden (${{activePpgiAnalysisMeta.biCount}} BI's up-to-date).</div>`
            : `<div style="padding:18px; color:#64748b; font-size:12.5px;">Geen openstaande PPGI-verschillen.</div>`);
        if (detailPane) {{
          if (ppgiListMode === 'archive') {{
            detailPane.innerHTML = `<div class="ppgi-detail-card"><strong style="color:#0f172a;">Archief is leeg</strong><p style="font-size:13px; color:#64748b;">Zodra je een PPGI-voorstel publiceert of archiveert, verschijnt het hier als naslagwerk.</p></div>`;
          }} else if (activePpgiAnalysisMeta) {{
            detailPane.innerHTML = `
              <div class="ppgi-detail-card" style="border-left:4px solid #059669;">
                <div style="display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap;">
                  <div style="display:flex; align-items:center; gap:10px;">
                    <span style="width:28px; height:28px; border-radius:50%; background:#ecfdf5; color:#059669; border:1px solid #a7f3d0; display:inline-flex; align-items:center; justify-content:center; font-weight:700; font-size:14px;">✓</span>
                    <div>
                      <strong style="color:#0f172a; font-size:16px;">Uitslag: Geen verschillen gevonden</strong>
                      <div style="font-size:12px; color:#047857; font-weight:500;">Alle ${{activePpgiAnalysisMeta.biCount}} BI's in ${{activePpgiAnalysisMeta.zoneName}} zijn up-to-date.</div>
                    </div>
                  </div>
                  <button class="btn-bi-secondary" type="button" onclick="document.getElementById('ppgiFileInput').click()">Andere PPGI uploaden</button>
                </div>
                <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:10px; padding:12px 14px; font-size:12.5px; color:#334155; display:grid; grid-template-columns:repeat(auto-fit, minmax(180px, 1fr)); gap:10px;">
                  <div><span style="color:#64748b; font-size:11px; display:block;">Geüpload document</span><strong>${{activePpgiAnalysisMeta.fileName}}</strong></div>
                  <div><span style="color:#64748b; font-size:11px; display:block;">Gecontroleerde zone</span><strong>${{activePpgiAnalysisMeta.zoneName}} (${{activePpgiAnalysisMeta.biCount}} BI's)</strong></div>
                  <div><span style="color:#64748b; font-size:11px; display:block;">Analyser</span><strong>${{activePpgiAnalysisMeta.engine}}</strong></div>
                </div>
                <p style="font-size:13px; color:#475569; margin:0;">De inhoud van deze PPGI vertoont geen nieuwe of afwijkende bepalingen t.o.v. de huidige Bedieningsinstructies in deze zone. Er zijn geen aanpassingen nodig.</p>
              </div>
            `;
          }} else {{
            detailPane.innerHTML = `<div class="ppgi-detail-card"><strong style="color:#0f172a;">Klaar voor een nieuwe PPGI</strong><p style="font-size:13px; color:#64748b;">Upload hierboven een Infrabel PPGI (PDF of TXT) en klik op <strong>Vergelijk</strong> om alle BI's binnen die zone automatisch te controleren.</p></div>`;
          }}
        }}
        return;
      }}

      if (!selectedPpgiPropId || !allProps.some(p => p.id === selectedPpgiPropId)) {{
        selectedPpgiPropId = allProps[0].id;
      }}

      // Render left master list
      container.innerHTML = allProps.map(prop => {{
        const isSelected = prop.id === selectedPpgiPropId;
        const isApplied = !!appliedProposalsStore[prop.id];
        const targets = prop.target_terminals || ['cro_brit'];
        const firstBi = rawResolvedBIs[targets[0]];
        const biLabel = targets.length > 1 ? `${{targets.length}} BI's in zone` : (firstBi ? firstBi.metadata.terminal_naam : targets[0]);
        return `
          <div class="ppgi-proposal-card ${{isSelected ? 'selected' : ''}}" onclick="selectPpgiProposal('${{prop.id}}')">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
              <span style="font-size:13px; font-weight:600; color:#0f172a;">${{prop.titel}}</span>
              <span class="badge-urgency badge-urgency-${{prop.urgentie_badge || 'warning'}}" style="font-size:10px; padding:2px 7px; border-radius:10px;">${{prop.urgentie}}</span>
            </div>
            <div style="font-size:11.5px; color:#64748b; margin-top:4px; display:flex; justify-content:space-between;">
              <span>${{biLabel}}</span>
              <span>${{isApplied ? 'Gepubliceerd' : prop.id}}</span>
            </div>
          </div>
        `;
      }}).join('');

      // Render right detail card
      const activeProp = allProps.find(p => p.id === selectedPpgiPropId) || allProps[0];
      if (detailPane && activeProp) {{
        const isApplied = !!appliedProposalsStore[activeProp.id];
        const targets = Array.from(new Set((activeProp.target_terminals || ['cro_brit']).filter(Boolean)));
        const firstTarget = targets[0] || 'cro_brit';
        const activeTargets = targets.filter(tid => getBiLifecycleStatus(tid) === 'active');
        const designTargets = targets.filter(tid => getBiLifecycleStatus(tid) !== 'active');

        const renderImpactRow = (tid, isDesign) => {{
          const b = getResolvedBiForTerminal(tid);
          const nm = b ? b.metadata.terminal_naam : tid;
          const curVer = b && b.metadata ? (b.metadata.huidige_versie || '1.0') : '1.0';
          const nextVer = (parseFloat(String(curVer).replace(/[^0-9.]/g, '')) + 0.1).toFixed(1);
          const dotColor = isDesign ? '#d97706' : '#059669';
          const badgeStyle = isDesign
            ? 'background:#fffbeb; color:#92400e; border:1px solid #fcd34d;'
            : 'background:#ecfdf5; color:#065f46; border:1px solid #a7f3d0;';
          const badgeText = isDesign ? 'Conceptontwerp' : `v${{curVer}} → v${{nextVer}}`;
          const subAction = isDesign ? 'Ontwerp wordt bijgewerkt' : 'Actieve BI';
          return `
            <div onclick="openBiFromPpgiImpact('${{tid}}')" title="Klik om BI ${{nm}} te bekijken" style="display:flex; align-items:center; justify-content:space-between; gap:10px; padding:7px 10px; border-bottom:1px solid rgba(15,23,42,0.06); cursor:pointer; background:#ffffff; transition:background 0.12s;" onmouseover="this.style.background='#f8fafc'" onmouseout="this.style.background='#ffffff'">
              <div style="display:flex; align-items:center; gap:8px; min-width:0;">
                <span style="width:7px; height:7px; border-radius:50%; background:${{dotColor}}; flex-shrink:0;"></span>
                <span style="font-size:12.5px; font-weight:600; color:#0f172a; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">${{nm}}</span>
                <span style="font-size:11px; color:#64748b;">· ${{subAction}}</span>
              </div>
              <span style="font-size:11px; font-weight:600; padding:2px 8px; border-radius:999px; flex-shrink:0; ${{badgeStyle}}">${{badgeText}}</span>
            </div>
          `;
        }};

        const impactedRowsHtml = activeTargets.map(t => renderImpactRow(t, false)).concat(designTargets.map(t => renderImpactRow(t, true))).join('');
        const impactNote = (activeTargets.length > 0 && designTargets.length > 0)
          ? `${{activeTargets.length}} actieve BI${{activeTargets.length === 1 ? '' : "'s"}} · ${{designTargets.length}} conceptontwerp${{designTargets.length === 1 ? '' : 'en'}}`
          : (designTargets.length > 0 ? `${{designTargets.length}} conceptontwerp${{designTargets.length === 1 ? '' : 'en'}} (nog niet actief)` : `${{activeTargets.length}} actieve BI${{activeTargets.length === 1 ? '' : "'s"}}`);

        detailPane.innerHTML = `
          <div class="ppgi-detail-card">
            <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:12px;">
              <div>
                <h3 style="font-size:17px; font-weight:600; color:#0f172a; letter-spacing:-0.015em;">${{activeProp.titel}}</h3>
                <div style="font-size:12px; color:#64748b; margin-top:4px;">${{activeProp.bron_document}} · ${{activeProp.bron_sectie}}</div>
              </div>
              <span class="badge-urgency badge-urgency-${{activeProp.urgentie_badge || 'warning'}}" style="font-size:11px; padding:3px 10px; border-radius:12px;">${{activeProp.urgentie}}</span>
            </div>

            <div class="ppgi-diff-grid">
              <div class="ppgi-diff-box ppgi-diff-current">
                <div class="ppgi-diff-label">Huidige BI</div>
                <p>${{activeProp.huidige_waarde_bi}}</p>
              </div>
              <div class="ppgi-diff-box ppgi-diff-proposed">
                <div class="ppgi-diff-label">Nieuwe PPGI</div>
                <p>${{activeProp.voorgestelde_waarde_ppgi}}</p>
              </div>
            </div>

            <div class="ppgi-rationale-box">
              <strong>Toelichting:</strong> ${{activeProp.motivering}}
            </div>

            <!-- Volledige oplijsting van alle geïmpacteerde BI's -->
            <div style="border:1px solid rgba(15,23,42,0.1); border-radius:10px; overflow:hidden;">
              <div style="background:#f8fafc; padding:8px 12px; border-bottom:1px solid rgba(15,23,42,0.08); display:flex; justify-content:space-between; align-items:center; gap:8px;">
                <span style="font-size:12px; font-weight:600; color:#0f172a;">Geïmpacteerde BI's (${{targets.length}})</span>
                <span style="font-size:11.5px; color:#64748b;">${{impactNote}}</span>
              </div>
              <div style="max-height:210px; overflow-y:auto;">
                ${{impactedRowsHtml}}
              </div>
            </div>

            <div style="padding-top:14px; border-top:1px solid rgba(15,23,42,0.08); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
              <span style="font-size:12px; color:#64748b;">${{isApplied ? 'Reeds gepubliceerd in BI' : (activeTargets.length > 0 ? 'Kies om direct te publiceren of eerst in concept na te kijken' : 'Alleen conceptontwerp(en) — wordt niet als actieve BI gepubliceerd')}}</span>
              <div style="display:flex; gap:8px; flex-wrap:wrap;">
                ${{ppgiListMode === 'archive' ? `
                  <button class="btn-ppgi-dismiss" onclick="clearPpgiArchive()">Wis archief</button>
                  <span style="font-size:12px; font-weight:600; color:#047857; background:#ecfdf5; padding:6px 12px; border-radius:8px; border:1px solid #a7f3d0;">Gearchiveerd ${{activeProp.published_version ? '(v' + activeProp.published_version + ')' : ''}}</span>
                ` : `
                  <button class="btn-ppgi-dismiss" onclick="archivePpgiProposal('${{activeProp.id}}')">Archiveer</button>
                  <button class="btn-bi-secondary" onclick="adoptProposalToBiEditor('${{activeProp.id}}', '${{firstTarget}}')">Naar concept</button>
                  ${{activeTargets.length > 0 ? `
                    <button class="btn-bi-primary" onclick="publishPpgiProposalDirectly('${{activeProp.id}}')">Publiceer wijziging (${{activeTargets.length}} BI${{activeTargets.length === 1 ? '' : "'s"}})</button>
                  ` : `
                    <button class="btn-bi-primary" onclick="adoptProposalToBiEditor('${{activeProp.id}}', '${{firstTarget}}')">Ontwerp bijwerken (${{designTargets.length}})</button>
                  `}}
                `}}
              </div>
            </div>
          </div>
        `;
      }}
    }}

    function openBiFromPpgiImpact(termId) {{
      if (!termId) return;
      currentSelectedBiTerminalId = termId;
      switchMainTab('bi');
    }}

    function publishPpgiProposalDirectly(propId) {{
      const allProps = getCurrentPpgiProposalsList();
      const prop = allProps.find(p => p.id === propId);
      if (!prop) return;

      const {{ validTargets }} = applySingleProposalToDrafts(prop);
      saveBiDraftsStore();

      const activeTargets = validTargets.filter(tid => getBiLifecycleStatus(tid) === 'active');
      const primaryTermId = activeTargets[0] || validTargets[0] || 'cro_brit';

      currentSelectedBiTerminalId = primaryTermId;
      switchMainTab('bi');
      populateBiSelectDropdown(true);
      openNewVersionModal();
    }}

    function dismissPpgiProposal(propId) {{
      dismissedProposalsStore[propId] = true;
      try {{ localStorage.setItem(STORAGE_DISMISSED_PROPS_KEY, JSON.stringify(dismissedProposalsStore)); }} catch(e) {{}}
      renderPpgiProposals();
      showToast(`Voorstel ${{propId}} genegeerd.`, 'info');
    }}

    // Helper: pas één PPGI-voorstel toe op alle betrokken BI's (actieve BI's in concept, niet-actieve enkel in conceptontwerp)
    function applySingleProposalToDrafts(prop, fallbackTerminalId) {{
      const rawTargets = (Array.isArray(prop.target_terminals) && prop.target_terminals.length > 0)
        ? prop.target_terminals
        : [fallbackTerminalId || 'cro_brit'];
      const validTargets = Array.from(new Set(rawTargets.filter(tid => tid && (rawResolvedBIs[tid] || tid === fallbackTerminalId))));
      if (validTargets.length === 0) validTargets.push(fallbackTerminalId || 'cro_brit');

      const doel = prop.doel_veld || 'risico';
      const note = `PPGI (${{prop.id}}): ${{prop.titel}} (${{prop.bron_document}})`;
      let targetTab = 'risicos';

      validTargets.forEach(tid => {{
        const draft = ensureBiDraft(tid);
        const ov = draft.overrides;

        if (doel === 'bron_referentie') {{
          ov.bron_referentie = prop.voorgestelde_waarde_ppgi;
          targetTab = 'algemeen';
        }} else if (doel === 'beveiliging') {{
          const val = prop.voorgestelde_waarde_ppgi || '';
          if (!ov.beveiliging_infrabel) {{
            ov.beveiliging_infrabel = val;
          }} else if (!ov.beveiliging_infrabel.includes(val)) {{
            ov.beveiliging_infrabel = `${{ov.beveiliging_infrabel}} | ${{val}}`;
          }}
          targetTab = 'algemeen';
        }} else if (doel === 'bedieningstijden') {{
          ov.bedieningstijden = prop.voorgestelde_waarde_ppgi;
          targetTab = 'algemeen';
        }} else if (doel === 'contact') {{
          const emailMatch = (prop.voorgestelde_waarde_ppgi || '').match(/[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{{2,}}/);
          const telVal = emailMatch ? emailMatch[0] : prop.voorgestelde_waarde_ppgi;
          if (!ov.contacten_extra.some(c => c.telefoon === telVal)) {{
            ov.contacten_extra.push({{
              dienst: prop.titel.replace(/^Nieuwe mailbox.*?:/i, 'Mailbox Infrabel').trim(),
              rol: 'PPGI Update',
              telefoon: telVal,
              niveau: 'Niveau 3: Seinhuis'
            }});
          }}
          targetTab = 'contacten';
        }} else if (doel === 'procedure_aanvoer' || doel === 'procedure_rangering') {{
          const pKey = doel === 'procedure_rangering' ? 'procedure_2_rangering_spoor_872' : 'procedure_1_toegang';
          if (!ov.procedures[pKey]) ov.procedures[pKey] = [];
          if (!ov.procedures[pKey].some(s => s.beschrijving === prop.voorgestelde_waarde_ppgi)) {{
            ov.procedures[pKey].push({{
              stap: ov.procedures[pKey].length + 1,
              titel: prop.titel,
              beschrijving: prop.voorgestelde_waarde_ppgi
            }});
          }}
          targetTab = 'procedures';
        }} else {{
          const riskDesc = `${{prop.titel}}: ${{prop.voorgestelde_waarde_ppgi}}`;
          if (!ov.specifieke_risicos.some(r => r.omschrijving === riskDesc)) {{
            ov.specifieke_risicos.push({{
              type: 'PPGI Veiligheidsclausule',
              omschrijving: riskDesc,
              bron: prop.bron_document
            }});
          }}
          targetTab = 'risicos';
        }}

        if (!draft.adoptedProposalIds.includes(prop.id)) draft.adoptedProposalIds.push(prop.id);
        if (!draft.adoptedNotes.includes(note)) draft.adoptedNotes.push(note);
      }});

      return {{ validTargets, targetTab }};
    }}

    // 1-klik knop: voer ALLE gevonden openstaande PPGI-wijzigingen door naar alle betrokken BI's & conceptontwerpen
    function adoptAllPpgiProposalsToConcept() {{
      const openProps = getCurrentPpgiProposalsList().filter(p => !dismissedProposalsStore[p.id] && !appliedProposalsStore[p.id]);
      if (openProps.length === 0) {{
        showToast('Geen openstaande PPGI-wijzigingen om door te voeren.', 'info');
        return;
      }}

      const impactedSet = new Set();
      let firstTab = 'algemeen';
      openProps.forEach((prop, idx) => {{
        const res = applySingleProposalToDrafts(prop);
        res.validTargets.forEach(t => impactedSet.add(t));
        if (idx === 0) firstTab = res.targetTab;
      }});

      saveBiDraftsStore();

      const allImpacted = Array.from(impactedSet);
      const activeImpacted = allImpacted.filter(tid => getBiLifecycleStatus(tid) === 'active');
      const designImpacted = allImpacted.filter(tid => getBiLifecycleStatus(tid) !== 'active');
      const primaryTermId = activeImpacted[0] || designImpacted[0] || 'cro_brit';

      biEditorActiveTab = firstTab;
      currentSelectedBiTerminalId = primaryTermId;
      switchMainTab('bi');
      populateBiSelectDropdown(true);
      toggleBiEditor(true);
      switchBiEditorTab(biEditorActiveTab);

      const parts = [];
      if (activeImpacted.length > 0) parts.push(`${{activeImpacted.length}} actieve BI${{activeImpacted.length === 1 ? '' : "'s"}}`);
      if (designImpacted.length > 0) parts.push(`${{designImpacted.length}} conceptontwerp${{designImpacted.length === 1 ? '' : 'en'}} (nog niet actief)`);
      showToast(
        `Alle ${{openProps.length}} wijzigingen doorgevoerd naar concept voor ${{parts.join(' en ')}}. Bekijk de gemarkeerde tekst en klik op 'Publiceren' voor de actieve BI's.`,
        'success'
      );
    }}

    // Geijkte overdracht van één PPGI-voorstel naar de BI-Editor (past toe op ALLE betrokken BI's in target_terminals)
    function adoptProposalToBiEditor(propId, targetTerminalId) {{
      const allProps = getCurrentPpgiProposalsList();
      const prop = allProps.find(p => p.id === propId);
      if (!prop) return;

      const {{ validTargets, targetTab }} = applySingleProposalToDrafts(prop, targetTerminalId);
      biEditorActiveTab = targetTab;
      saveBiDraftsStore();

      const activeTargets = validTargets.filter(tid => getBiLifecycleStatus(tid) === 'active');
      const primaryTermId = (targetTerminalId && validTargets.includes(targetTerminalId))
        ? targetTerminalId
        : (activeTargets[0] || validTargets[0]);

      currentSelectedBiTerminalId = primaryTermId;
      switchMainTab('bi');
      populateBiSelectDropdown(true);
      toggleBiEditor(true);
      switchBiEditorTab(biEditorActiveTab);
      showToast(
        validTargets.length > 1
          ? `Voorstel ${{prop.id}} overgenomen in concept voor ${{validTargets.length}} BI's (${{activeTargets.length}} actief, ${{validTargets.length - activeTargets.length}} conceptontwerp).`
          : `Voorstel ${{prop.id}} overgenomen in BI-Editor. Pas aan waar nodig en klik op 'Publiceren'.`,
        'success'
      );
    }}

    // Achterwaartse alias voor eventuele oude aanroepen
    function applyPpgiProposal(propId) {{
      adoptProposalToBiEditor(propId);
    }}
    '''
