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

    /* Spooroverzicht Tabel (Strakke 1-regel uitlijning zonder wrapping) */
    .bi-spoor-table {
      table-layout: fixed;
      width: 100%;
    }
    .bi-spoor-table th {
      padding: 6px 8px !important;
      font-size: 9pt !important;
      white-space: nowrap !important;
      vertical-align: middle !important;
    }
    .bi-spoor-table td {
      padding: 5px 8px !important;
      font-size: 9pt !important;
      white-space: nowrap !important;
      vertical-align: middle !important;
      overflow: hidden;
      text-overflow: ellipsis;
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
    /* ANTIGRAVITY REFINED UI THEME (INTER + SOFT GRADIENTS)    */
    /* ======================================================== */
    :root {
      --ag-bg: #0e1118;
      --ag-bg-grad: linear-gradient(160deg, #0d1017 0%, #121726 52%, #0f1420 100%);
      --ag-surface: linear-gradient(180deg, rgba(25, 31, 44, 0.92) 0%, rgba(19, 23, 34, 0.96) 100%);
      --ag-surface-elevated: linear-gradient(180deg, rgba(31, 39, 56, 0.94) 0%, rgba(23, 29, 42, 0.97) 100%);
      --ag-border: rgba(148, 163, 184, 0.16);
      --ag-border-strong: rgba(148, 163, 184, 0.26);
      --ag-text: #e6ebf5;
      --ag-text-muted: #98a3b8;
      --ag-text-subtle: #6e7a90;
      --ag-accent-grad: linear-gradient(135deg, #5b7cfa 0%, #7c6bf6 100%);
      --ag-accent-soft: rgba(107, 128, 250, 0.14);
      --ag-accent-border: rgba(124, 138, 255, 0.35);
      --ag-success-grad: linear-gradient(135deg, #2ea87e 0%, #248f70 100%);
      --ag-success-soft: rgba(52, 211, 153, 0.12);
      --ag-warn-soft: rgba(245, 180, 75, 0.11);
      --ag-danger-soft: rgba(244, 114, 130, 0.12);
    }

    body {
      background: var(--ag-bg-grad) !important;
      color: var(--ag-text) !important;
      font-size: 13px;
      font-weight: 400;
      -webkit-font-smoothing: antialiased;
      -moz-osx-font-smoothing: grayscale;
      letter-spacing: -0.006em;
    }

    /* Header & Main Navigation */
    header {
      background: linear-gradient(180deg, rgba(18, 22, 33, 0.97) 0%, rgba(14, 18, 27, 0.97) 100%) !important;
      border-bottom: 1px solid var(--ag-border) !important;
      backdrop-filter: blur(12px);
      height: 56px !important;
    }
    .app-logo {
      background: var(--ag-accent-grad) !important;
      border: none !important;
      border-radius: 7px !important;
      font-weight: 600 !important;
      font-size: 12px !important;
      letter-spacing: 0.02em;
      box-shadow: 0 2px 10px rgba(91, 124, 250, 0.28);
    }
    .brand-titles h1 {
      font-size: 14.5px !important;
      font-weight: 600 !important;
      color: var(--ag-text) !important;
      letter-spacing: -0.015em;
    }

    .nav-tab-btn {
      background: rgba(255, 255, 255, 0.03) !important;
      color: var(--ag-text-muted) !important;
      border: 1px solid var(--ag-border) !important;
      font-size: 12.5px !important;
      font-weight: 500 !important;
      height: 33px !important;
      padding: 0 12px !important;
      border-radius: 8px !important;
      transition: all 0.18s ease !important;
    }
    .nav-tab-btn:hover {
      background: rgba(255, 255, 255, 0.07) !important;
      color: var(--ag-text) !important;
      border-color: var(--ag-border-strong) !important;
    }
    .nav-tab-btn.active {
      background: var(--ag-accent-grad) !important;
      color: #ffffff !important;
      border-color: transparent !important;
      font-weight: 600 !important;
      box-shadow: 0 3px 12px rgba(99, 118, 248, 0.30) !important;
    }
    .tab-badge {
      background: rgba(244, 114, 130, 0.85) !important;
      font-weight: 600 !important;
      font-size: 10.5px !important;
    }

    /* Hub & Header Controls */
    .hub-btn, .btn-header-action, .layer-opt {
      background: rgba(255, 255, 255, 0.035) !important;
      color: var(--ag-text-muted) !important;
      border: 1px solid var(--ag-border) !important;
      font-size: 12px !important;
      font-weight: 500 !important;
      border-radius: 7px !important;
    }
    .hub-btn:hover, .btn-header-action:hover, .layer-opt:hover {
      background: rgba(255, 255, 255, 0.08) !important;
      color: var(--ag-text) !important;
      border-color: var(--ag-border-strong) !important;
    }
    .hub-btn.active, .btn-header-action.active, .layer-opt.active {
      background: var(--ag-accent-soft) !important;
      color: #b7c7ff !important;
      border-color: var(--ag-accent-border) !important;
      font-weight: 600 !important;
    }
    .hub-btn-gps {
      background: linear-gradient(135deg, rgba(56, 189, 248, 0.14) 0%, rgba(107, 128, 250, 0.16) 100%) !important;
      color: #a5d8ff !important;
      border-color: rgba(125, 211, 252, 0.30) !important;
    }
    .layer-selector {
      background: rgba(255, 255, 255, 0.025) !important;
      border: 1px solid var(--ag-border) !important;
      border-radius: 8px !important;
    }

    /* Sidebar & Location Cards */
    .sidebar {
      background: linear-gradient(180deg, #111520 0%, #0d111a 100%) !important;
      border-right: 1px solid var(--ag-border) !important;
    }
    .search-box {
      background: rgba(255, 255, 255, 0.04) !important;
      border: 1px solid var(--ag-border) !important;
      color: var(--ag-text) !important;
      font-size: 12.5px !important;
      font-weight: 400 !important;
      border-radius: 8px !important;
    }
    .search-box:focus {
      border-color: var(--ag-accent-border) !important;
      background: rgba(255, 255, 255, 0.06) !important;
    }
    .filter-chip {
      background: rgba(255, 255, 255, 0.035) !important;
      border: 1px solid var(--ag-border) !important;
      color: var(--ag-text-muted) !important;
      font-size: 11.5px !important;
      font-weight: 500 !important;
      border-radius: 7px !important;
    }
    .filter-chip.active {
      background: var(--ag-accent-soft) !important;
      border-color: var(--ag-accent-border) !important;
      color: #c7d4ff !important;
      font-weight: 600 !important;
    }
    .loc-card {
      background: var(--ag-surface) !important;
      border: 1px solid var(--ag-border) !important;
      border-radius: 10px !important;
      transition: all 0.18s ease !important;
    }
    .loc-card:hover {
      background: var(--ag-surface-elevated) !important;
      border-color: var(--ag-border-strong) !important;
      transform: translateY(-1px);
    }
    .loc-card.selected {
      border-color: var(--ag-accent-border) !important;
      background: linear-gradient(135deg, rgba(91, 124, 250, 0.14) 0%, rgba(124, 107, 246, 0.10) 100%) !important;
    }
    .loc-card-title {
      font-size: 13px !important;
      font-weight: 600 !important;
      color: var(--ag-text) !important;
    }
    .loc-card-details, .loc-card-meta {
      font-size: 11.5px !important;
      font-weight: 400 !important;
      color: var(--ag-text-muted) !important;
    }
    .badge-bi-yes {
      background: var(--ag-success-soft) !important;
      color: #7ee2b8 !important;
      border: 1px solid rgba(52, 211, 153, 0.28) !important;
      font-weight: 500 !important;
    }
    .badge-bi-no {
      background: var(--ag-danger-soft) !important;
      color: #f8a8b4 !important;
      border: 1px solid rgba(244, 114, 130, 0.28) !important;
      font-weight: 500 !important;
    }
    .badge-bundel {
      background: var(--ag-warn-soft) !important;
      color: #f6cf7c !important;
      border: 1px solid rgba(245, 180, 75, 0.28) !important;
      font-weight: 500 !important;
    }

    /* Map Detail Overlay */
    .detail-overlay, .gps-nearby-card, .map-legend {
      background: linear-gradient(170deg, rgba(22, 27, 39, 0.96) 0%, rgba(15, 19, 29, 0.98) 100%) !important;
      border: 1px solid var(--ag-border-strong) !important;
      backdrop-filter: blur(14px);
      box-shadow: 0 12px 36px rgba(0, 0, 0, 0.45) !important;
    }
    .detail-title {
      font-size: 16px !important;
      font-weight: 600 !important;
      color: var(--ag-text) !important;
      letter-spacing: -0.015em;
    }
    .detail-subtitle {
      font-size: 12px !important;
      font-weight: 400 !important;
      color: var(--ag-text-muted) !important;
    }
    .detail-item {
      background: rgba(255, 255, 255, 0.03) !important;
      border: 1px solid var(--ag-border) !important;
      border-radius: 9px !important;
    }
    .detail-item-label {
      font-size: 10.5px !important;
      font-weight: 600 !important;
      color: #93b4ff !important;
      letter-spacing: 0.04em;
    }
    .detail-item-val {
      font-size: 12.5px !important;
      font-weight: 400 !important;
      color: var(--ag-text) !important;
    }

    /* BI Generator & PPGI Views */
    #biGeneratorView, #ppgiReviewView {
      background: var(--ag-bg-grad) !important;
    }
    .bi-top-toolbar, .bi-breadcrumbs-wrap, .ppgi-audit-banner, .ppgi-upload-panel,
    .ppgi-proposal-card, .bi-editor-panel, .modal-box {
      background: var(--ag-surface) !important;
      border: 1px solid var(--ag-border) !important;
      box-shadow: 0 8px 28px rgba(0, 0, 0, 0.28) !important;
      border-radius: 12px !important;
    }
    .bi-selector-label, .bi-breadcrumbs-title {
      font-size: 12.5px !important;
      font-weight: 500 !important;
      color: var(--ag-text-muted) !important;
    }
    .bi-select-dropdown, .ppgi-select, .bi-editor-field input, .bi-editor-field textarea,
    .modal-input-group input, .modal-input-group textarea {
      background: rgba(10, 13, 21, 0.85) !important;
      border: 1px solid var(--ag-border-strong) !important;
      color: var(--ag-text) !important;
      font-size: 13px !important;
      font-weight: 400 !important;
      border-radius: 8px !important;
    }
    .bi-crumb-card {
      background: rgba(255, 255, 255, 0.03) !important;
      border: 1px solid var(--ag-border) !important;
      border-radius: 8px !important;
    }
    .bi-crumb-card:hover {
      background: var(--ag-accent-soft) !important;
      border-color: var(--ag-accent-border) !important;
    }
    .bi-crumb-level {
      font-size: 10.5px !important;
      font-weight: 500 !important;
      color: var(--ag-text-subtle) !important;
    }
    .bi-crumb-name {
      font-size: 12.5px !important;
      font-weight: 500 !important;
      color: var(--ag-text) !important;
    }

    /* Refined Buttons (Soft Gradients, Balanced Weights) */
    .btn-bi-primary, .btn-ppgi-apply, .btn-modal-primary {
      background: var(--ag-accent-grad) !important;
      color: #ffffff !important;
      border: 1px solid rgba(255, 255, 255, 0.12) !important;
      font-size: 12.5px !important;
      font-weight: 500 !important;
      border-radius: 8px !important;
      box-shadow: 0 3px 12px rgba(99, 118, 248, 0.26);
      transition: all 0.18s ease !important;
    }
    .btn-bi-primary:hover, .btn-ppgi-apply:hover, .btn-modal-primary:hover {
      filter: brightness(1.08);
      transform: translateY(-1px);
    }
    .btn-bi-success {
      background: var(--ag-success-grad) !important;
      color: #ffffff !important;
      border: 1px solid rgba(255, 255, 255, 0.12) !important;
      font-size: 12.5px !important;
      font-weight: 500 !important;
      border-radius: 8px !important;
      box-shadow: 0 3px 12px rgba(46, 168, 126, 0.22);
    }
    .btn-bi-secondary, .btn-modal-action {
      background: rgba(255, 255, 255, 0.045) !important;
      color: var(--ag-text) !important;
      border: 1px solid var(--ag-border-strong) !important;
      font-size: 12.5px !important;
      font-weight: 500 !important;
      border-radius: 8px !important;
    }
    .btn-bi-secondary:hover, .btn-modal-action:hover {
      background: rgba(255, 255, 255, 0.09) !important;
    }

    /* PPGI Cards & Soft Diffs */
    .ppgi-banner-title h2 {
      font-size: 17px !important;
      font-weight: 600 !important;
      color: var(--ag-text) !important;
      letter-spacing: -0.02em;
    }
    .ppgi-banner-title p {
      font-size: 13px !important;
      font-weight: 400 !important;
      color: var(--ag-text-muted) !important;
    }
    .ppgi-step-pill {
      background: rgba(255, 255, 255, 0.025) !important;
      border: 1px solid var(--ag-border) !important;
      font-weight: 400 !important;
    }
    .ppgi-step-pill.active {
      background: linear-gradient(135deg, rgba(91, 124, 250, 0.14) 0%, rgba(124, 107, 246, 0.10) 100%) !important;
      border-color: var(--ag-accent-border) !important;
    }
    .ppgi-step-pill.done {
      background: linear-gradient(135deg, rgba(46, 168, 126, 0.14) 0%, rgba(36, 143, 112, 0.08) 100%) !important;
      border-color: rgba(52, 211, 153, 0.30) !important;
    }
    .ppgi-dropzone {
      background: linear-gradient(180deg, rgba(16, 21, 33, 0.7) 0%, rgba(13, 17, 27, 0.85) 100%) !important;
      border: 1.5px dashed rgba(148, 163, 184, 0.28) !important;
    }
    .ppgi-dropzone:hover, .ppgi-dropzone.dragover {
      border-color: #7c8aff !important;
      background: linear-gradient(135deg, rgba(91, 124, 250, 0.09) 0%, rgba(124, 107, 246, 0.07) 100%) !important;
    }
    .ppgi-file-status, .ppgi-analysis-meta, .ppgi-card-header, .ppgi-card-footer,
    .bi-editor-header, .bi-editor-tabs, .bi-editor-footer {
      background: rgba(15, 19, 29, 0.72) !important;
      border-color: var(--ag-border) !important;
    }
    .ppgi-prop-title, .bi-editor-header h3 {
      font-size: 14px !important;
      font-weight: 600 !important;
      color: var(--ag-text) !important;
    }
    .ppgi-diff-current {
      background: var(--ag-danger-soft) !important;
      border-color: rgba(244, 114, 130, 0.22) !important;
      color: #f6c2ca !important;
    }
    .ppgi-diff-proposed {
      background: var(--ag-success-soft) !important;
      border-color: rgba(52, 211, 153, 0.22) !important;
      color: #b7ebd4 !important;
    }
    .ppgi-rationale-box {
      background: rgba(255, 255, 255, 0.03) !important;
      border-left: 3px solid #7c8aff !important;
      color: var(--ag-text-muted) !important;
    }
    .badge-urgency-danger {
      background: var(--ag-danger-soft) !important;
      color: #f8a8b4 !important;
      border: 1px solid rgba(244, 114, 130, 0.30) !important;
      font-weight: 600 !important;
    }
    .badge-urgency-warning {
      background: var(--ag-warn-soft) !important;
      color: #f6cf7c !important;
      border: 1px solid rgba(245, 180, 75, 0.30) !important;
      font-weight: 600 !important;
    }
    .badge-urgency-info {
      background: var(--ag-accent-soft) !important;
      color: #b7c7ff !important;
      border: 1px solid var(--ag-accent-border) !important;
      font-weight: 600 !important;
    }
    .bi-draft-banner {
      background: linear-gradient(135deg, rgba(245, 180, 75, 0.11) 0%, rgba(217, 138, 60, 0.08) 100%) !important;
      border: 1px solid rgba(245, 180, 75, 0.32) !important;
      color: #f7dfb0 !important;
      font-size: 12.5px !important;
    }
    .bi-editor-tab {
      font-size: 12px !important;
      font-weight: 500 !important;
      background: rgba(255, 255, 255, 0.03) !important;
      border-color: var(--ag-border) !important;
      color: var(--ag-text-muted) !important;
    }
    .bi-editor-tab.active {
      background: var(--ag-accent-grad) !important;
      color: #ffffff !important;
      border-color: transparent !important;
      font-weight: 600 !important;
    }
    .bi-editor-item-card {
      background: rgba(255, 255, 255, 0.025) !important;
      border: 1px solid var(--ag-border) !important;
    }

    /* ======================================================== */
    /* PRINT / PDF GENERATION STYLES (FULL MULTI-PAGE FIX)      */
    /* ======================================================== */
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
      header, .header-main-tabs, .mobile-hub-bar, .mobile-menu-drawer,
      .mobile-drawer-backdrop, .mobile-nav-pill, .modal-backdrop,
      #mapView, #ppgiReviewView, .bi-top-toolbar, .bi-breadcrumbs-wrap,
      .action-banner, .toast-notification, .sidebar-toggle, .map-legend,
      .detail-overlay, .btn-coord-tool, .bi-app-only, .bi-draft-banner, .bi-editor-panel {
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
    }
'''

def get_bi_html_markup(locations):
    return f'''
    <!-- VIEW 2: BI DOCUMENT, BEWERKEN & PUBLICEREN -->
    <div id="biGeneratorView">
      
      <!-- Top Action Toolbar (Rustig & Geijkt: 1 pad voor Bewerken, 1 pad voor Publiceren, 1 pad voor PDF) -->
      <div class="bi-top-toolbar bi-app-only">
        <div class="bi-selector-group">
          <label class="bi-selector-label" for="biTerminalSelect">📄 Bediening:</label>
          <select id="biTerminalSelect" class="bi-select-dropdown" onchange="onBiTerminalSelected(this.value)">
            <!-- Populated via JS -->
          </select>
        </div>

        <div class="bi-toolbar-actions">
          <button class="btn-bi-secondary" id="btnToggleBiEditor" onclick="toggleBiEditor()" title="Pas risico's, procedures, contacten of brongegevens van deze BI aan">
            <span>✏️</span> Bewerken <span class="bi-draft-badge" id="biDraftCountBadge" style="display:none;">0</span>
          </button>
          <button class="btn-bi-primary" id="btnPublishBi" onclick="openNewVersionModal()" title="Publiceer aanpassingen als nieuwe officiële versie met automatisch wijzigingenoverzicht">
            <span>🚀</span> Publiceren
          </button>
          <button class="btn-bi-success" onclick="printBiDocument()" title="Exporteer als officiële PDF of print het document">
            <span>🖨️</span> PDF
          </button>
        </div>
      </div>

      <!-- 5-Level Cascading Hierarchy Breadcrumbs -->
      <div class="bi-breadcrumbs-wrap bi-app-only">
        <div class="bi-breadcrumbs-title">
          <span>🏛️ Gelaagde Hiërarchie (België ➔ Regio ➔ Zone ➔ Moederbundel ➔ Terminal)</span>
          <span style="font-size: 11px; color: #38bdf8; font-weight: 600;">Klik op een niveau om gedeelde brongegevens te inspecteren</span>
        </div>
        <div class="bi-breadcrumbs-list" id="biBreadcrumbsContainer">
          <!-- Rendered via JS -->
        </div>
      </div>

      <!-- Concept-wijzigingen Balk (alleen zichtbaar wanneer er ongepubliceerde concept-wijzigingen zijn) -->
      <div class="bi-draft-banner bi-app-only" id="biDraftBanner">
        <div>
          <strong>📝 Concept bewaard (nog niet gepubliceerd):</strong> <span id="biDraftBannerText">Wijzigingen zijn lokaal bewaard. Klik pas op 'Publiceren' als alle aanpassingen klaar zijn.</span>
        </div>
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <button class="btn-bi-secondary" style="padding:5px 10px; font-size:12px;" onclick="switchMainTab('ppgi')">← Meer PPGI-voorstellen</button>
          <button class="btn-ppgi-dismiss" style="padding:5px 10px; font-size:12px;" onclick="discardBiDraft()">Verwijder concept</button>
        </div>
      </div>

      <!-- Geijkte BI-Editor (klapt alleen open in bewerkmodus) -->
      <div class="bi-editor-panel bi-app-only" id="biEditorPanel">
        <div class="bi-editor-header">
          <div>
            <h3 id="biEditorTitle">✏️ BI Bewerken</h3>
            <span style="font-size:11.5px; color:#94a3b8;">Alle wijzigingen worden automatisch opgelijst bij het publiceren van de nieuwe versie.</span>
          </div>
          <button class="btn-ppgi-dismiss" onclick="toggleBiEditor(false)">✕ Sluit editor</button>
        </div>
        <div class="bi-editor-tabs" id="biEditorTabs">
          <button class="bi-editor-tab active" data-tab="algemeen" onclick="switchBiEditorTab('algemeen')">📋 Algemeen & Bron</button>
          <button class="bi-editor-tab" data-tab="teksten" onclick="switchBiEditorTab('teksten')">📝 Tekstsecties</button>
          <button class="bi-editor-tab" data-tab="risicos" onclick="switchBiEditorTab('risicos')">⚠️ Risico's</button>
          <button class="bi-editor-tab" data-tab="procedures" onclick="switchBiEditorTab('procedures')">🚆 Stappenplannen</button>
          <button class="bi-editor-tab" data-tab="contacten" onclick="switchBiEditorTab('contacten')">📞 Contacten</button>
        </div>
        <div class="bi-editor-body" id="biEditorBody">
          <!-- Dynamically rendered -->
        </div>
        <div class="bi-editor-footer">
          <span style="font-size:12px; color:#94a3b8;" id="biEditorDiffSummary">Geen openstaande wijzigingen</span>
          <div style="display:flex; gap:8px;">
            <button class="btn-bi-secondary" onclick="toggleBiEditor(false)">✓ Sluit editor (concept blijft bewaard)</button>
          </div>
        </div>
      </div>

      <!-- Rendered BI Document Preview (IDENTIEK AAN WORD / PDF) -->
      <div class="bi-doc-card" id="biDocumentCard">
        <!-- Rendered via renderBiDocument(terminalId) -->
      </div>
    </div>

    <!-- VIEW 3: PPGI UPLOAD & AI-VERGELIJKER (ENIGE GEIJKTE PLEK VOOR PPGI-UPDATES) -->
    <div id="ppgiReviewView">
      
      <!-- Header Banner -->
      <div class="ppgi-audit-banner bi-app-only">
        <div class="ppgi-banner-header">
          <div class="ppgi-banner-title">
            <h2>🔍 PPGI Upload & AI-Vergelijker</h2>
            <p>Upload een nieuwe Infrabel PPGI, laat AI de wijzigingen vergelijken met alle recentste BI's in die zone, en neem goedgekeurde aanpassingen over om te publiceren.</p>
          </div>
          <div style="display:flex; gap:8px; align-items:center;">
            <button class="btn-bi-secondary" id="btnAiSettings" onclick="openAiSettingsModal()" title="Configureer optionele Gemini AI API-sleutel">
              <span>⚙️</span> <span id="aiEngineBadgeText">AI-instellingen</span>
            </button>
          </div>
        </div>

        <!-- 3-Stappen Geijkte Workflow Indicator -->
        <div class="ppgi-workflow-steps">
          <div class="ppgi-step-pill active" id="ppgiStep1Pill">
            <span class="ppgi-step-num">1</span>
            <div><strong>PPGI Uploaden</strong><div style="font-size:11px; opacity:0.8;">PDF of tekst + Zone kiezen</div></div>
          </div>
          <div class="ppgi-step-pill" id="ppgiStep2Pill">
            <span class="ppgi-step-num">2</span>
            <div><strong>AI-Vergelijking</strong><div style="font-size:11px; opacity:0.8;">Toetsen aan alle BI's in de zone</div></div>
          </div>
          <div class="ppgi-step-pill" id="ppgiStep3Pill">
            <span class="ppgi-step-num">3</span>
            <div><strong>Aanpassen & Publiceren</strong><div style="font-size:11px; opacity:0.8;">Nieuwe versie + changelog in BI</div></div>
          </div>
        </div>
      </div>

      <!-- Stap 1: Upload & Zone Selectie -->
      <div class="ppgi-upload-panel bi-app-only" id="ppgiUploadPanel">
        <div class="ppgi-scope-row">
          <div class="ppgi-field-group">
            <label for="ppgiRegionSelect">🗺️ Regio (België)</label>
            <select id="ppgiRegionSelect" class="ppgi-select" onchange="onPpgiRegionChanged()">
              <option value="west_vlaanderen" selected>West-Vlaanderen (Actief — Testregio)</option>
              <option value="antwerpen" disabled>Antwerpen (Gepland — Nationale uitrol)</option>
              <option value="oost_vlaanderen" disabled>Oost-Vlaanderen (Gepland — Nationale uitrol)</option>
              <option value="henegouwen" disabled>Henegouwen & Charleroi (Gepland — Nationale uitrol)</option>
              <option value="luik_limburg" disabled>Luik & Limburg (Gepland — Nationale uitrol)</option>
            </select>
          </div>
          <div class="ppgi-field-group">
            <label for="ppgiZoneSelect">⚓ Actiezone / PPGI-gebied</label>
            <select id="ppgiZoneSelect" class="ppgi-select" onchange="updatePpgiZonePreview()">
              <option value="auto" selected>✨ Automatisch detecteren uit geüploade PPGI</option>
              <option value="zeebrugge">Zone Zeebrugge (PP-311 / PP-321)</option>
              <option value="brugge">Zone Brugge & Midden-WVL (FR/B)</option>
              <option value="oostende">Zone Oostende & Plassendale (PP-341)</option>
              <option value="kortrijk">Zone Kortrijk & Zuidwest-WVL (FR/D)</option>
            </select>
          </div>
        </div>

        <div class="ppgi-dropzone" id="ppgiDropzone" onclick="document.getElementById('ppgiFileInput').click()">
          <input type="file" id="ppgiFileInput" accept=".pdf,.txt,.md" style="display:none;" onchange="handlePpgiFileSelect(event)" />
          <div style="font-size:26px;">📤</div>
          <div style="font-size:14px; font-weight:800; color:#f8fafc;" id="ppgiDropzoneTitle">Sleep een nieuwe Infrabel PPGI (PDF of TXT) hierheen of klik om te kiezen</div>
          <div style="font-size:12px; color:#94a3b8;" id="ppgiDropzoneSub">Ondersteunt officiële Infrabel PPGI PDF-bestanden (bijv. PP-321, PP-341, PPGI_1_FR_B, PPGI_1_FR_D)</div>
        </div>

        <div class="ppgi-file-status" id="ppgiFileStatus">
          <div style="font-size:12.5px; color:#cbd5e1;" id="ppgiZoneBisInfo">
            Selecteer een PPGI-bestand om te vergelijken met de recentste BI's van die zone.
          </div>
          <button class="btn-bi-primary" id="btnRunPpgiAnalysis" onclick="runPpgiAiComparison()" disabled style="opacity:0.5; cursor:not-allowed;">
            <span>🤖</span> Vergelijk PPGI met Zone-BI's
          </button>
        </div>
      </div>

      <!-- Stap 2: Analyse Status & Samenvatting -->
      <div class="ppgi-analysis-meta bi-app-only" id="ppgiAnalysisMeta">
        <span id="ppgiAnalysisMetaText">📌 Standaard Zone-audit actief (PP-321 Zeebrugge v37.0) — Upload hierboven een nieuwe PPGI om live te vergelijken.</span>
        <div style="display:flex; gap:12px; font-weight:800; font-size:12px;">
          <span>Totaal: <strong id="ppgiMetricTotal" style="color:#f8fafc;">5</strong></span>
          <span>Hoog: <strong id="ppgiMetricHigh" style="color:#ef4444;">2</strong></span>
          <span>Medium: <strong id="ppgiMetricMedium" style="color:#f59e0b;">2</strong></span>
          <span>Verwerkt: <strong id="ppgiMetricApplied" style="color:#10b981;">0</strong></span>
        </div>
      </div>

      <!-- Proposals List -->
      <div class="ppgi-proposals-list" id="ppgiProposalsContainer">
        <!-- Rendered via JS -->
      </div>
    </div>

    <!-- MODAL: BI PUBLICEREN (ENIGE GEIJKTE PUBLICATIE- & VERSIEBEHEER-MODAL) -->
    <div class="modal-backdrop" id="newVersionModal">
      <div class="modal-box" style="width: 620px; max-width: 95vw;">
        <h2>
          <span>🚀 Bedieningsinstructie Publiceren</span>
          <button class="modal-close" onclick="closeNewVersionModal()">&times;</button>
        </h2>
        <div class="modal-body">
          <p id="newVersionModalIntro">Publiceer een nieuwe officiële versie van deze Bedieningsinstructie. Het versienummer wordt automatisch verhoogd en alle wijzigingen worden vastgelegd in Hoofdstuk 1.4 &amp; Hoofdstuk 8.</p>
          
          <div id="publishAutoDiffWrap" style="margin-top:12px; display:none;">
            <label style="font-size:11.5px; font-weight:800; color:#38bdf8; text-transform:uppercase; display:block; margin-bottom:6px;">Automatisch gedetecteerde wijzigingen:</label>
            <div class="publish-diff-list" id="publishAutoDiffList"></div>
          </div>

          <div style="display:grid; grid-template-columns: 1fr 1fr; gap:12px; margin-top: 12px;">
            <div class="modal-input-group" style="margin:0;">
              <label>Nieuw Versienummer (automatisch)</label>
              <input type="text" id="newVersionNumberInput" placeholder="bijv. 2.3" spellcheck="false" />
            </div>
            <div class="modal-input-group" style="margin:0;">
              <label>Publicatiedatum</label>
              <input type="date" id="newVersionDateInput" />
            </div>
          </div>

          <div class="modal-input-group" style="margin-top: 12px;">
            <label>Auteur / Opsteller</label>
            <input type="text" id="newVersionAuthorInput" value="Bart VERCAEMPST Teamleader DBC.BE" spellcheck="false" />
          </div>

          <div class="modal-input-group">
            <label>Opgelijste Wijzigingen (Changelog — wordt opgenomen in Hoofdstuk 1.4 &amp; 8)</label>
            <textarea id="newVersionChangelogInput" rows="4" style="background:#090d16; border:1px solid #334155; color:#f1f5f9; padding:10px 12px; border-radius:6px; font-size:13px; outline:none; resize:vertical;" placeholder="Alle doorgevoerde aanpassingen worden hier opgelijst..."></textarea>
          </div>
        </div>
        <div class="modal-actions">
          <button class="btn-modal-action btn-modal-primary" onclick="submitNewBiVersion()">
            🚀 Definitief Publiceren
          </button>
          <button class="btn-modal-action" onclick="closeNewVersionModal()">
            Annuleren
          </button>
        </div>
      </div>
    </div>

    <!-- MODAL: AI INSTELLINGEN (GEMINI API SLEUTEL VOOR LIVE PPGI-ANALYSE) -->
    <div class="modal-backdrop" id="aiSettingsModal">
      <div class="modal-box" style="width: 540px; max-width: 95vw;">
        <h2>
          <span>⚙️ AI-Instellingen (PPGI Vergelijker)</span>
          <button class="modal-close" onclick="closeAiSettingsModal()">&times;</button>
        </h2>
        <div class="modal-body">
          <p style="font-size:13px; color:#cbd5e1; line-height:1.5;">
            Vul optioneel een <strong>Google Gemini API-sleutel</strong> in voor diepgaande AI-vergelijking van geüploade PPGI-documenten. Zonder API-sleutel gebruikt de app automatisch de ingebouwde lokale PPGI-analyser.
          </p>
          <div class="modal-input-group" style="margin-top: 14px;">
            <label>Gemini API Key (wordt enkel lokaal in jouw browser bewaard)</label>
            <input type="password" id="geminiApiKeyInput" placeholder="AIzaSy..." autocomplete="off" spellcheck="false" />
          </div>
          <div class="modal-input-group">
            <label>Gemini Model</label>
            <select id="geminiModelSelect" class="ppgi-select">
              <option value="gemini-4-hydrogen">Gemini 4 Hydrogen (Aanbevolen — snel &amp; nauwkeurig)</option>
              <option value="gemini-4-neon">Gemini 4 Neon (Uitgebreide documentanalyse)</option>
              <option value="gemini-4-carbon">Gemini 4 Carbon (Diepste redenering)</option>
              <option value="gemini-3.8-flash">Gemini 3.8 Flash (Stabiel Flash-model)</option>
            </select>
          </div>
        </div>
        <div class="modal-actions">
          <button class="btn-modal-action btn-modal-primary" onclick="saveAiSettings()">
            💾 Opslaan
          </button>
          <button class="btn-modal-action" onclick="clearAiSettings()" style="color:#f87171;">
            Wis sleutel
          </button>
          <button class="btn-modal-action" onclick="closeAiSettingsModal()">
            Sluiten
          </button>
        </div>
      </div>
    </div>

    <!-- MODAL: BRONGEGEVENS INSPECTIE (NIVEAU 1 T/M 4) -->
    <div class="modal-backdrop" id="masterDataModal">
      <div class="modal-box" style="width: 680px; max-width: 95vw;">
        <h2>
          <span id="masterDataModalTitle">🏢 Gedeelde Brongegevens Inspecteren</span>
          <button class="modal-close" onclick="closeMasterDataModal()">&times;</button>
        </h2>
        <div class="modal-body" id="masterDataModalBody" style="max-height: 65vh; overflow-y: auto;">
          <!-- Dynamically filled -->
        </div>
        <div class="modal-actions">
          <button class="btn-modal-action" onclick="closeMasterDataModal()">
            Sluiten
          </button>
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
        renderPpgiProposals();
      }}
    }}

    // Populate Terminal Dropdown
    function populateBiSelectDropdown() {{
      const select = document.getElementById('biTerminalSelect');
      if (!select || select.children.length > 0) return;

      const groupDetailed = document.createElement('optgroup');
      groupDetailed.label = "⭐ Gedetailleerde Bedieningsinstructies (Recentste V2.2)";

      const groupOthers = document.createElement('optgroup');
      groupOthers.label = "📍 Overige Bedieningen (Hiërarchisch Gekoppeld)";

      // Sort items
      const sorted = [...allItems].sort((a,b) => a.name.localeCompare(b.name));

      sorted.forEach(loc => {{
        const opt = document.createElement('option');
        opt.value = loc.id;
        const isDetailed = (rawDetailedTerminals && rawDetailedTerminals[loc.id]);
        opt.textContent = `${{loc.name}} ${{loc.has_bi ? '(Reeds BI)' : '(Nog geen BI)'}}`;
        if (isDetailed) {{
          groupDetailed.appendChild(opt);
        }} else {{
          groupOthers.appendChild(opt);
        }}
      }});

      select.appendChild(groupDetailed);
      select.appendChild(groupOthers);

      select.value = currentSelectedBiTerminalId;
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
      const editAttr = (k) => biEditorOpen
        ? `class="bi-p bi-editable-block" contenteditable="true" data-edit-text="${{k}}" title="Klik om deze tekst rechtstreeks aan te passen" oninput="onInlineDocTextEdit('${{k}}', this.innerText)"`
        : `class="bi-p bi-editable-block" data-edit-text="${{k}}"`;

      const container = document.getElementById('biDocumentCard');
      if (container) container.classList.toggle('bi-doc-editing', !!biEditorOpen);
      const breadcrumbs = document.getElementById('biBreadcrumbsContainer');

      if (typeof updateBiDraftUI === 'function') updateBiDraftUI(terminalId);

      // 1. Render Breadcrumbs
      const h = bi.hierarchie_levels;
      breadcrumbs.innerHTML = `
        <div class="bi-crumb-card" onclick="openMasterDataModal('operator')">
          <span class="bi-crumb-level">Niveau 1: Operator</span>
          <span class="bi-crumb-name">🚆 ${{h.level_1_operator.naam}}</span>
        </div>
        <span class="bi-crumb-arrow">➔</span>
        <div class="bi-crumb-card" onclick="openMasterDataModal('regio')">
          <span class="bi-crumb-level">Niveau 2: Regio</span>
          <span class="bi-crumb-name">🗺️ ${{h.level_2_regio.naam}}</span>
        </div>
        <span class="bi-crumb-arrow">➔</span>
        <div class="bi-crumb-card" onclick="openMasterDataModal('zone')">
          <span class="bi-crumb-level">Niveau 3: Zone</span>
          <span class="bi-crumb-name">⚓ ${{h.level_3_zone.naam}}</span>
        </div>
        <span class="bi-crumb-arrow">➔</span>
        <div class="bi-crumb-card" onclick="openMasterDataModal('moederbundel')">
          <span class="bi-crumb-level">Niveau 4: Moederbundel</span>
          <span class="bi-crumb-name">🟡 ${{h.level_4_moederbundel.naam}}</span>
        </div>
        <span class="bi-crumb-arrow">➔</span>
        <div class="bi-crumb-card" style="border-color:#3b82f6; background:rgba(37,99,235,0.15);">
          <span class="bi-crumb-level" style="color:#60a5fa;">Niveau 5: Terminal</span>
          <span class="bi-crumb-name" style="color:#93c5fd;">⭐ ${{h.level_5_terminal.naam}}</span>
        </div>
      `;

      // 2. Build Running Header HTML
      const runningHeaderHtml = `
        <div class="bi-running-header">
          <div class="bi-running-header-left">
            ${{ASSET_DB_LOGO ? `<img src="${{ASSET_DB_LOGO}}" style="height:18px; vertical-align:middle;" alt="DB Cargo">` : `<span style="background:#dc2626; color:#fff; padding:2px 5px; font-weight:900; border-radius:2px;">DB</span>`}}
            <span>DB Cargo Belgium</span>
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
              <td>${{bi.metadata.bron_referentie}}</td>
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
              <td>Goedkeuring</td>
              <td>${{bi.metadata.goedkeuring_systeem}}</td>
            </tr>
          </tbody>
        </table>
      `;

      // Table 3: Versiehistoriek
      const table3Html = `
        <table class="bi-word-table">
          <thead>
            <tr>
              <th style="width: 110px;">Datum</th>
              <th style="width: 80px;">Versie</th>
              <th>Wijziging & Autorisatie</th>
            </tr>
          </thead>
          <tbody>
            ${{(bi.versiebeheer || []).slice().reverse().map(v => `
              <tr>
                <td>${{v.datum}}</td>
                <td><strong>${{v.versie}}</strong></td>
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
              <tr>
                <td class="bi-bar-red"></td>
                <td style="width: 45%;">${{c.dienst}} ${{c.rol ? `(${{c.rol}})` : ''}}</td>
                <td><strong>${{c.telefoon}}</strong></td>
              </tr>
            `).join('')}}

            <tr>
              <td colspan="3" class="header-group">Infrabel Seinhuis & Lokale Opvolging (${{bi.hierarchie_levels.level_3_zone.seinhuis || bi.hierarchie_levels.level_3_zone.naam}})</td>
            </tr>
            ${{zoneContacts.map(c => `
              <tr>
                <td class="bi-bar-blue"></td>
                <td style="width: 45%;">${{c.dienst}} ${{c.rol ? `(${{c.rol}})` : ''}}</td>
                <td>${{c.telefoon && c.telefoon.includes('@') ? c.telefoon : `<strong>${{c.telefoon}}</strong>`}}</td>
              </tr>
            `).join('')}}

            <tr>
              <td colspan="3" class="header-group">${{bi.metadata.terminal_naam}} (Terminal / Klant)</td>
            </tr>
            ${{termContacts.length > 0 ? termContacts.map(c => `
              <tr>
                <td class="bi-bar-grey"></td>
                <td style="width: 45%;">${{c.dienst}} ${{c.rol ? `(${{c.rol}})` : ''}}</td>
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
      const table10Html = `
        <table class="bi-word-table">
          <tbody>
            <tr>
              <td class="bg-grey" style="width: 30%;">Plaatsen van wagens</td>
              <td>${{bi.plaatselijke_regelgeving.bedieningstijden || '24/7, niet gespecificeerd, op verzoek van de klant'}}</td>
            </tr>
            <tr>
              <td class="bg-grey">Uithalen van wagens</td>
              <td>${{bi.plaatselijke_regelgeving.bedieningstijden || '24/7, niet gespecificeerd, op verzoek van de klant'}}</td>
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
                <tr>
                  <td class="bi-step-num-cell">${{s.stap}}</td>
                  <td>
                    <strong>${{s.titel}}</strong>: ${{s.beschrijving}}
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
                <tr>
                  <td class="bi-step-num-cell">${{s.stap}}</td>
                  <td>
                    <strong>${{s.titel}}</strong>: ${{s.beschrijving}}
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
                <tr>
                  <td class="bi-step-num-cell">${{s.stap}}</td>
                  <td>
                    <strong>${{s.titel}}</strong>: ${{s.beschrijving}}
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
                  <th style="width: 11%;">Spoor</th>
                  <th style="width: 11%; text-align:center;">Bovenl.</th>
                  <th style="width: 10%; text-align:right;">LTL</th>
                  <th style="width: 10%; text-align:right;">LOL</th>
                  <th style="width: 13%; text-align:center;">Helling</th>
                  <th style="width: 8%; text-align:center;">Dood</th>
                  <th style="width: 37%;">Functie & Bestemming</th>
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
                  <th style="width: 12%;">Spoor</th>
                  <th style="width: 24%;">Bestemming</th>
                  <th style="width: 10%; text-align:center;">Bovenl.</th>
                  <th style="width: 11%; text-align:right;">LOL / LTL</th>
                  <th style="width: 13%; text-align:center;">Helling</th>
                  <th style="width: 8%; text-align:center;">Dood</th>
                  <th style="width: 22%;">Opmerkingen</th>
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
              <p class="bi-p"><strong>Toegangsspoor:</strong> ${{infra.toegangsspoor || `Toegang vanaf ${{bi.installaties.moederbundel.naam}}`}}</p>
              <p class="bi-p"><strong>Bedieningssporen:</strong> ${{infra.terminal_sporen || 'Bedienings- en laadsporen ter plaatse'}}</p>
              <p class="bi-p"><strong>Nominale hellingsgraad van de aansluiting:</strong> <strong>${{infra.hellingsgraad || '0-1 mm/m (vlak)'}}</strong></p>
              
              ${{hellingWarningHtml}}

              ${{termSpoorTableHtml}}

              <div style="background: #f1f5f9; border: 1px solid #cbd5e1; border-radius: 6px; padding: 10px 14px; margin: 12px 0; font-size: 9pt; color: #334155;">
                <strong>🌬️ Veiligheidsvoorschrift Hellingsgraad & Stormweer (Infrabel / DB Cargo):</strong> Conform Infrabel reglementering (PPGI & AR/RG) geldt bij aangekondigde storm of ontruiming steeds een minimale hellingswaarde van <strong>6 ‰</strong> voor de berekening van de immobilisatie van wagens, ongeacht de nominale hellingsgraad van het spoor.
              </div>
            </div>

            ${{terminalId === 'cro_brit' ? `
              <div id="sec4_3_2">
                <h4 class="bi-h3">4.3.2  Richting van de auto’s op de trein</h4>
                <div class="bi-word-callout">
                  <strong>RICHTING LADING:</strong> De neuzen van de auto’s op de trein dienen steeds gericht te zijn naar de <strong>ZEE (kust)</strong>. De koffers dienen steeds kant <strong>BRUGGE</strong> gericht te zijn bij binnenrijden/plaatsing.
                </div>
              </div>
            ` : (infra.richting_lading && infra.richting_lading !== 'NVT' && !infra.richting_lading.includes('dispatcher') ? `
              <div id="sec4_3_2">
                <h4 class="bi-h3">4.3.2  Richting van de lading</h4>
                <div class="bi-word-callout">
                  <strong>RICHTING LADING:</strong> ${{infra.richting_lading}}
                </div>
              </div>
            ` : '')}}

            <div id="sec4_3_3">
              <h4 class="bi-h3">4.3.3  Beveiliging van de aansluiting</h4>
              ${{terminalId === 'cro_brit' ? `
                <p class="bi-p">De aansluiting is beveiligd met een geslotteerde stuitklamp (stuitklamp 321) en een automatische spoorpoort. De sleutel (321) bevindt zich in de Siemensslotkast die is opgesteld nabij overweg 17 (afgesloten met Wilka G* sleutel).</p>
              ` : `
                <p class="bi-p">De aansluiting is beveiligd met: <strong>${{infra.beveiliging_infrabel || 'Handbediende wissels en/of stootjukken'}}</strong>.</p>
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
          ` : `
            ${{(bi.veiligheid_en_risicos || []).filter(r => r.type !== 'Bedrijfsvoorschrift').map((r, idx) => `
              <div id="sec5_${{idx+1}}">
                <h3 class="bi-h2">5.${{idx+1}}  ${{r.type}}: ${{r.omschrijving.split(':')[0]}}</h3>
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
    let activePpgiProposals = null; // null = standaard audit, array = live geüploade PPGI vergelijking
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
        if (raw) return JSON.parse(raw);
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
      if (keyIn) keyIn.value = cfg.apiKey || '';
      if (modSel) modSel.value = (cfg.model && !cfg.model.startsWith('gemini-2.')) ? cfg.model : 'gemini-4-hydrogen';
      document.getElementById('aiSettingsModal')?.classList.add('active');
    }}

    function closeAiSettingsModal() {{
      document.getElementById('aiSettingsModal')?.classList.remove('active');
    }}

    function saveAiSettings() {{
      const apiKey = (document.getElementById('geminiApiKeyInput')?.value || '').trim();
      const model = document.getElementById('geminiModelSelect')?.value || 'gemini-4-hydrogen';
      try {{
        localStorage.setItem(STORAGE_AI_SETTINGS_KEY, JSON.stringify({{ apiKey, model }}));
      }} catch(e) {{}}
      updateAiEngineBadge();
      closeAiSettingsModal();
      showToast(apiKey ? '✓ Gemini AI-sleutel opgeslagen voor live PPGI-vergelijking.' : 'Lokale PPGI-analyser actief.', 'success');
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
      if (JSON.stringify(ov.contacten_extra || []) !== JSON.stringify(baseContacts)) {{
        diffs.push(`Contactpersonen (Hoofdstuk 2.1) bijgewerkt`);
      }}

      const baseTexts = getBiSectionTexts(base);
      const ovTexts = ov.teksten || {{}};
      BI_TEXT_SECTIONS_META.forEach(m => {{
        if (ovTexts[m.key] !== undefined && ovTexts[m.key].trim() !== (baseTexts[m.key] || '').trim()) {{
          diffs.push(`${{m.label}} tekstueel aangepast`);
        }}
      }});

      (draft.adoptedNotes || []).forEach(n => {{
        if (!diffs.includes(n)) diffs.push(n);
      }});

      return diffs;
    }}

    function updateBiDraftUI(termId) {{
      const diffs = computeBiDraftDiffs(termId);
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
        bannerTxt.textContent = `${{diffs.length}} wijziging${{diffs.length === 1 ? '' : 'en'}} bewaard als concept. Ga gerust verder met aanpassen en klik op '🚀 Publiceren' zodra alles klaar is.`;
      }}
      if (editorSum) {{
        editorSum.textContent = diffs.length > 0
          ? `✓ ${{diffs.length}} wijziging${{diffs.length === 1 ? '' : 'en'}} gedetecteerd voor nieuwe versie`
          : 'Nog geen aanpassingen ten opzichte van de gepubliceerde versie';
      }}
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

    function switchBiEditorTab(tabName) {{
      biEditorActiveTab = tabName;
      document.querySelectorAll('#biEditorTabs .bi-editor-tab').forEach(btn => {{
        btn.classList.toggle('active', btn.getAttribute('data-tab') === tabName);
      }});
      renderBiEditor();
    }}

    function renderBiEditor() {{
      const termId = currentSelectedBiTerminalId;
      const bi = getResolvedBiForTerminal(termId);
      const draft = ensureBiDraft(termId);
      const ov = draft.overrides;
      const titleEl = document.getElementById('biEditorTitle');
      const bodyEl = document.getElementById('biEditorBody');
      if (!bodyEl || !bi) return;

      if (titleEl) titleEl.textContent = `✏️ BI Bewerken — ${{bi.metadata.terminal_naam}} (huidige v${{bi.metadata.huidige_versie}})`;

      const esc = (s) => String(s || '').replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

      if (biEditorActiveTab === 'algemeen') {{
        bodyEl.innerHTML = `
          <div class="bi-editor-field">
            <label>Bronreferentie (PPGI / SSP)</label>
            <input type="text" value="${{esc(ov.bron_referentie)}}" oninput="updateDraftSimpleField('bron_referentie', this.value)" />
          </div>
          <div class="bi-editor-field">
            <label>Beveiliging Infrabel (stuitklampen, sloten, ontspoortongen)</label>
            <textarea rows="2" oninput="updateDraftSimpleField('beveiliging_infrabel', this.value)">${{esc(ov.beveiliging_infrabel)}}</textarea>
          </div>
          <div class="bi-editor-field">
            <label>Toegangsspoor</label>
            <input type="text" value="${{esc(ov.toegangsspoor)}}" oninput="updateDraftSimpleField('toegangsspoor', this.value)" />
          </div>
          <div class="bi-editor-field">
            <label>Bedieningstijden (Hoofdstuk 7.2)</label>
            <input type="text" value="${{esc(ov.bedieningstijden)}}" oninput="updateDraftSimpleField('bedieningstijden', this.value)" />
          </div>
          <div class="bi-editor-field">
            <label>Richting lading / opmerking plaatsing (Hoofdstuk 4.3.2)</label>
            <input type="text" value="${{esc(ov.richting_lading)}}" oninput="updateDraftSimpleField('richting_lading', this.value)" />
          </div>
        `;
      }} else if (biEditorActiveTab === 'teksten') {{
        const curTexts = ov.teksten || getBiSectionTexts(bi);
        bodyEl.innerHTML = `
          <div style="font-size:12px; color:#7dd3fc; background:rgba(56,189,248,0.08); border:1px solid rgba(56,189,248,0.25); padding:8px 12px; border-radius:6px;">
            💡 Je kunt onderstaande teksten hier aanpassen <strong>óf rechtstreeks op de blauw omlijnde alinea's in het A4-document klikken en typen</strong>.
          </div>
          ${{BI_TEXT_SECTIONS_META.map(m => `
            <div class="bi-editor-field">
              <label>${{m.label}}</label>
              <textarea rows="2" id="editorText_${{m.key}}" oninput="updateDraftSectionText('${{m.key}}', this.value)">${{esc(curTexts[m.key] || '')}}</textarea>
            </div>
          `).join('')}}
        `;
      }} else if (biEditorActiveTab === 'risicos') {{
        const risks = ov.specifieke_risicos || [];
        bodyEl.innerHTML = `
          ${{risks.map((r, idx) => `
            <div class="bi-editor-item-card">
              <div class="bi-editor-item-row">
                <input type="text" style="flex:1;" value="${{esc(r.type)}}" placeholder="Type risico" oninput="updateDraftRisk(${{idx}}, 'type', this.value)" />
                <input type="text" style="flex:1;" value="${{esc(r.bron)}}" placeholder="Bron (bijv. PPGI v38.0)" oninput="updateDraftRisk(${{idx}}, 'bron', this.value)" />
                <button class="btn-ppgi-dismiss" onclick="removeDraftRisk(${{idx}})" title="Verwijder risico">🗑️</button>
              </div>
              <textarea rows="2" placeholder="Omschrijving risico..." oninput="updateDraftRisk(${{idx}}, 'omschrijving', this.value)">${{esc(r.omschrijving)}}</textarea>
            </div>
          `).join('')}}
          <button class="btn-bi-secondary" style="align-self:flex-start;" onclick="addDraftRisk()">➕ Risico / Veiligheidsclausule toevoegen</button>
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
            <div style="border-bottom:1px solid #243247; padding-bottom:12px;">
              <div style="font-size:12.5px; font-weight:800; color:#38bdf8; margin-bottom:8px;">${{pd.label}}</div>
              ${{steps.map((s, idx) => `
                <div class="bi-editor-item-card" style="margin-bottom:8px;">
                  <div class="bi-editor-item-row">
                    <strong style="color:#94a3b8; font-size:12px;">Stap ${{idx + 1}}</strong>
                    <input type="text" style="flex:1;" value="${{esc(s.titel)}}" placeholder="Titel stap" oninput="updateDraftStep('${{pd.key}}', ${{idx}}, 'titel', this.value)" />
                    <button class="btn-ppgi-dismiss" onclick="removeDraftStep('${{pd.key}}', ${{idx}})">🗑️</button>
                  </div>
                  <textarea rows="2" placeholder="Beschrijving..." oninput="updateDraftStep('${{pd.key}}', ${{idx}}, 'beschrijving', this.value)">${{esc(s.beschrijving)}}</textarea>
                </div>
              `).join('')}}
              <button class="btn-bi-secondary" style="font-size:12px; padding:5px 10px;" onclick="addDraftStep('${{pd.key}}')">➕ Stap toevoegen</button>
            </div>
          `;
        }}).join('');
      }} else if (biEditorActiveTab === 'contacten') {{
        const contacts = ov.contacten_extra || [];
        bodyEl.innerHTML = `
          ${{contacts.map((c, idx) => `
            <div class="bi-editor-item-card">
              <div class="bi-editor-item-row" style="flex-wrap:wrap;">
                <input type="text" style="flex:1; min-width:140px;" value="${{esc(c.dienst)}}" placeholder="Dienst" oninput="updateDraftContact(${{idx}}, 'dienst', this.value)" />
                <input type="text" style="flex:1; min-width:120px;" value="${{esc(c.rol)}}" placeholder="Rol" oninput="updateDraftContact(${{idx}}, 'rol', this.value)" />
                <input type="text" style="flex:1; min-width:140px;" value="${{esc(c.telefoon)}}" placeholder="Telefoon of e-mail" oninput="updateDraftContact(${{idx}}, 'telefoon', this.value)" />
                <button class="btn-ppgi-dismiss" onclick="removeDraftContact(${{idx}})">🗑️</button>
              </div>
            </div>
          `).join('')}}
          <button class="btn-bi-secondary" style="align-self:flex-start;" onclick="addDraftContact()">➕ Contactpersoon / Mailbox toevoegen</button>
        `;
      }}

      updateBiDraftUI(termId);
    }}

    function updateDraftSimpleField(field, value) {{
      const draft = ensureBiDraft(currentSelectedBiTerminalId);
      draft.overrides[field] = value;
      saveBiDraftsStore();
      renderBiDocument(currentSelectedBiTerminalId);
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
      const draft = ensureBiDraft(currentSelectedBiTerminalId);
      if (draft.overrides.specifieke_risicos[idx]) {{
        draft.overrides.specifieke_risicos[idx][field] = value;
        saveBiDraftsStore();
        renderBiDocument(currentSelectedBiTerminalId);
      }}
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
      const draft = ensureBiDraft(currentSelectedBiTerminalId);
      if (draft.overrides.contacten_extra[idx]) {{
        draft.overrides.contacten_extra[idx][field] = value;
        saveBiDraftsStore();
        renderBiDocument(currentSelectedBiTerminalId);
      }}
    }}

    function addDraftContact() {{
      const draft = ensureBiDraft(currentSelectedBiTerminalId);
      draft.overrides.contacten_extra.push({{ dienst: '', rol: '', telefoon: '', niveau: 'Niveau 3: Seinhuis' }});
      saveBiDraftsStore();
      renderBiEditor();
      renderBiDocument(currentSelectedBiTerminalId);
    }}

    function removeDraftContact(idx) {{
      const draft = ensureBiDraft(currentSelectedBiTerminalId);
      draft.overrides.contacten_extra.splice(idx, 1);
      saveBiDraftsStore();
      renderBiEditor();
      renderBiDocument(currentSelectedBiTerminalId);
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

      intro.innerHTML = `Publiceer een nieuwe officiële versie van de Bedieningsinstructie voor <strong>${{bi.metadata.terminal_naam}}</strong> (huidige versie: <strong>v${{bi.metadata.huidige_versie}}</strong>).`;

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

      let versions = bi.versiebeheer ? JSON.parse(JSON.stringify(bi.versiebeheer)) : [];
      versions.push({{
        "versie": newVer,
        "datum": formattedDate,
        "wijziging": newChanges.replace(/\\n+/g, ' | ')
      }});

      const prevOverrides = (customVersionsStore[termId] && customVersionsStore[termId].overrides) || {{}};
      const finalOverrides = (draft && draft.overrides) ? JSON.parse(JSON.stringify(draft.overrides)) : prevOverrides;

      const record = {{
        "huidige_versie": newVer,
        "versie_datum": formattedDate,
        "auteurs": newAuthor,
        "overrides": finalOverrides,
        "versiebeheer": versions
      }};

      customVersionsStore[termId] = record;

      // Markeer eventuele meegenomen PPGI-voorstellen als gepubliceerd
      if (draft && Array.isArray(draft.adoptedProposalIds)) {{
        draft.adoptedProposalIds.forEach(pid => {{ appliedProposalsStore[pid] = true; }});
        try {{ localStorage.setItem(STORAGE_APPLIED_PROPOSALS_KEY, JSON.stringify(appliedProposalsStore)); }} catch(e) {{}}
      }}

      // Verwijder concept na publiceren
      delete biDraftsStore[termId];
      saveBiDraftsStore();
      toggleBiEditor(false);

      try {{
        localStorage.setItem(STORAGE_CUSTOM_BI_VERSIONS_KEY, JSON.stringify(customVersionsStore));
      }} catch(e) {{}}

      closeNewVersionModal();
      renderBiDocument(termId);
      renderPpgiProposals();

      const syncedCloud = await pushPublishedBiToSupabase(termId, bi, record);
      showToast(
        syncedCloud
          ? `🚀 Versie v${{newVer}} gepubliceerd, opgelijst in Hoofdstuk 8 én gesynchroniseerd met Supabase!`
          : `🚀 Versie v${{newVer}} gepubliceerd en wijzigingen opgelijst in Hoofdstuk 1.4 & 8!`,
        'success'
      );
    }}

    // Print Document / PDF Trigger
    function printBiDocument() {{
      window.print();
    }}

    // Modal: Master Data Inspection (Levels 1 to 4)
    function openMasterDataModal(levelKey) {{
      const modal = document.getElementById('masterDataModal');
      const title = document.getElementById('masterDataModalTitle');
      const body = document.getElementById('masterDataModalBody');

      let contentHtml = '';

      if (levelKey === 'operator' || !levelKey) {{
        const op = rawHierarchicalLevels.operator;
        title.innerHTML = `🏢 Niveau 1: Bedrijf / Operator (${{op.naam}})`;
        contentHtml = `
          <div style="background:#1e293b; padding:14px; border-radius:8px; border:1px solid #334155; margin-bottom:14px;">
            <p><strong>Doel:</strong> ${{op.doel}}</p>
            <p style="margin-top:6px;"><strong>Autorisatie:</strong> ${{op.autorisatie_functionaris}} (${{op.goedkeuring_systeem}})</p>
            <p style="margin-top:6px;"><strong>Gebruikersgroep:</strong> ${{op.gebruikersgroep}}</p>
          </div>
          <h4 style="color:#38bdf8; font-size:13px; font-weight:800; margin: 10px 0;">Algemene Bedrijfsvoorschriften (Cascaderen naar ELKE BI):</h4>
          <ul style="padding-left:20px; line-height:1.6; color:#cbd5e1; font-size:13px;">
            ${{op.algemene_veiligheidsregels.map(r => `<li>${{r}}</li>`).join('')}}
          </ul>
          <h4 style="color:#ef4444; font-size:13px; font-weight:800; margin: 14px 0 6px 0;">Landelijke Noodcentrales & Dispatch:</h4>
          <table class="bi-table">
            <thead><tr><th>Dienst</th><th>Rol</th><th>Nummer</th></tr></thead>
            <tbody>
              ${{op.noodcontacten.map(n => `<tr><td><strong>${{n.dienst}}</strong></td><td>${{n.rol}}</td><td><code>${{n.telefoon}}</code></td></tr>`).join('')}}
            </tbody>
          </table>
        `;
      }} else if (levelKey === 'regio') {{
        const reg = rawHierarchicalLevels.regio.west_vlaanderen;
        title.innerHTML = `🗺️ Niveau 2: Regio (${{reg.naam}} — Testregio België)`;
        contentHtml = `
          <div style="background:#1e293b; padding:14px; border-radius:8px; border:1px solid #334155; margin-bottom:14px;">
            <p><strong>Infrabel District:</strong> ${{reg.infrabel_district}}</p>
            <p style="margin-top:6px;"><strong>Permanentie I-TO:</strong> ${{reg.permanentie_ito}}</p>
            <p style="margin-top:6px;"><strong>Traffic Officer Area NW:</strong> ${{reg.traffic_officer_nw}}</p>
            <p style="margin-top:6px;"><strong>SSP Zone:</strong> ${{reg.ssp_zone}}</p>
          </div>
          <p style="font-size:13px; color:#94a3b8; line-height:1.5;">Regio West-Vlaanderen fungeert als pilootregio; deze structuur schaalt 1-op-1 uit naar alle overige Belgische regio's (Antwerpen, Oost-Vlaanderen, Henegouwen, Luik, Limburg).</p>
        `;
      }} else if (levelKey === 'zone') {{
        const bi = getResolvedBiForTerminal(currentSelectedBiTerminalId);
        const zId = bi.hierarchie_levels.level_3_zone.code || 'zeebrugge';
        const z = rawHierarchicalLevels.zones[zId] || rawHierarchicalLevels.zones['zeebrugge'];
        title.innerHTML = `⚓ Niveau 3: Zone / Hub (${{z.naam}})`;
        contentHtml = `
          <div style="background:#1e293b; padding:14px; border-radius:8px; border:1px solid #334155; margin-bottom:14px;">
            <p><strong>Centraal Seinhuis:</strong> ${{z.centraal_seinhuis}}</p>
            ${{z.havenautoriteit ? `<p style="margin-top:6px;"><strong>Havenkapiteinsdienst:</strong> ${{z.havenautoriteit.naam}} (${{z.havenautoriteit.telefoon}}) • VHF: ${{z.havenautoriteit.vhf_kanalen}}</p>` : ''}}
          </div>
          <h4 style="color:#38bdf8; font-size:13px; font-weight:800; margin:10px 0;">Seinhuis Contactpersonen:</h4>
          <table class="bi-table">
            <thead><tr><th>Functie</th><th>Rol</th><th>Contact</th></tr></thead>
            <tbody>
              ${{z.seinhuis_contacten.map(c => `<tr><td><strong>${{c.dienst}}</strong></td><td>${{c.rol}}</td><td><code>${{c.telefoon}}</code></td></tr>`).join('')}}
            </tbody>
          </table>
          <h4 style="color:#f59e0b; font-size:13px; font-weight:800; margin:14px 0 6px 0;">Specifieke Zonerisico's:</h4>
          <ul style="padding-left:20px; line-height:1.6; color:#cbd5e1; font-size:13px;">
            ${{z.zone_risicos.map(r => `<li>${{r}}</li>`).join('')}}
          </ul>
        `;
      }} else if (levelKey === 'moederbundel') {{
        const bi = getResolvedBiForTerminal(currentSelectedBiTerminalId);
        const mbId = bi.hierarchie_levels.level_4_moederbundel.code || 'ramskapelle';
        const mb = rawHierarchicalLevels.moederbundels[mbId] || rawHierarchicalLevels.moederbundels['ramskapelle'];
        title.innerHTML = `🟡 Niveau 4: Moederbundel (${{mb.naam}})`;
        contentHtml = `
          <div style="background:#1e293b; padding:14px; border-radius:8px; border:1px solid #334155; margin-bottom:14px;">
            <p><strong>Infrabel PPGI Referentie:</strong> ${{mb.ppgi_referentie}}</p>
            <p style="margin-top:6px;"><strong>SSP Referentie:</strong> ${{mb.ssp_referentie}}</p>
            <p style="margin-top:6px;"><strong>Beseind:</strong> ${{mb.beseind ? 'Ja (met stopseinen en dwergseinen)' : 'Nee'}}</p>
            <p style="margin-top:6px;"><strong>Bovenleiding:</strong> ${{mb.bovenleiding_info}}</p>
            <p style="margin-top:6px;"><strong>Tankinstallatie:</strong> ${{mb.tankinstallatie}}</p>
            <p style="margin-top:6px;"><strong>Cameratoezicht:</strong> ${{mb.cameras}}</p>
          </div>
          ${{mb.bundel_sporen && mb.bundel_sporen.length > 0 ? `
            <h4 style="color:#38bdf8; font-size:13px; font-weight:800; margin:10px 0;">Bundelsporen & Beveiliging:</h4>
            <table class="bi-table">
              <thead><tr><th>Spoor</th><th>Type</th><th>Beveiliging</th></tr></thead>
              <tbody>
                ${{mb.bundel_sporen.map(s => `<tr><td><strong>${{s.spoor}}</strong></td><td>${{s.type}}</td><td><code>${{s.beveiliging}}</code></td></tr>`).join('')}}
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
      if (/fr[_\/-]?d|kortrijk|poperinge|lauwe|lijn\s*69|l69/.test(sample)) return 'kortrijk';
      if (/pp[-_\s]?341|oostende|plassendale|proviron|tilbury/.test(sample)) return 'oostende';
      if (/fr[_\/-]?b|alstom|lichtervelde|roeselare|blankenberge|de\s*panne|otwd/.test(sample)) return 'brugge';
      if (/pp[-_\s]?311|pp[-_\s]?321|zeebrugge|ramskapelle|pelikaan|zwankendamme|brittaniadok/.test(sample)) return 'zeebrugge';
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

    function updatePpgiZonePreview() {{
      const infoEl = document.getElementById('ppgiZoneBisInfo');
      const btn = document.getElementById('btnRunPpgiAnalysis');
      const zoneId = getEffectivePpgiZone();
      const zoneObj = rawHierarchicalLevels.zones[zoneId];
      const zoneBis = getTerminalsInZone(zoneId);

      if (uploadedPpgiState.text) {{
        if (infoEl) {{
          infoEl.innerHTML = `✅ <strong>${{uploadedPpgiState.fileName}}</strong> (${{uploadedPpgiState.detectedVersion}}) • Gekoppeld aan <strong>${{zoneObj ? zoneObj.naam : zoneId}}</strong> (${{zoneBis.length}} BI's worden vergeleken)`;
        }}
        if (btn) {{
          btn.disabled = false;
          btn.style.opacity = '1';
          btn.style.cursor = 'pointer';
        }}
      }} else {{
        if (infoEl && zoneObj) {{
          const selVal = document.getElementById('ppgiZoneSelect')?.value || 'auto';
          infoEl.innerHTML = selVal === 'auto'
            ? `Upload een PPGI-bestand: de zone en bijhorende BI's worden automatisch gedetecteerd.`
            : `⚓ <strong>${{zoneObj.naam}}</strong>: ${{zoneBis.length}} actieve BI's klaar voor vergelijking zodra je een PPGI uploadt.`;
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
      const maxPages = Math.min(pdf.numPages, 80);
      for (let i = 1; i <= maxPages; i++) {{
        const page = await pdf.getPage(i);
        const tc = await page.getTextContent();
        const pageStr = tc.items.map(it => it.str).join(' ');
        fullText += `\\n--- PAGINA ${{i}} ---\\n` + pageStr;
      }}
      return {{ text: fullText, pageCount: pdf.numPages }};
    }}

    async function processUploadedPpgiFile(file) {{
      const dz = document.getElementById('ppgiDropzone');
      const dzTitle = document.getElementById('ppgiDropzoneTitle');
      const dzSub = document.getElementById('ppgiDropzoneSub');
      if (dzTitle) dzTitle.textContent = `⏳ Bezig met inlezen van "${{file.name}}"...`;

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

        loadPpgiTextForAnalysis(file.name, extractedText, pageCount);
      }} catch(err) {{
        console.error('PPGI upload error:', err);
        if (dzTitle) dzTitle.textContent = `❌ Kon "${{file.name}}" niet uitlezen`;
        if (dzSub) dzSub.textContent = err.message || 'Probeer een leesbare PDF of TXT-bestand.';
        showToast('Fout bij uitlezen van PPGI-bestand: ' + (err.message || err), 'warning');
      }}
    }}

    // Ook direct aanroepbaar voor testen of plakken van PPGI-inhoud
    function loadPpgiTextForAnalysis(fileName, text, pageCount) {{
      const detectedZone = detectZoneFromPpgi(fileName, text);
      const detectedVersion = detectVersionFromPpgi(fileName, text);

      uploadedPpgiState = {{
        fileName: fileName,
        pageCount: pageCount || 1,
        text: text,
        detectedZone: detectedZone,
        detectedVersion: detectedVersion,
        selectedZone: document.getElementById('ppgiZoneSelect')?.value || 'auto'
      }};

      const dz = document.getElementById('ppgiDropzone');
      const dzTitle = document.getElementById('ppgiDropzoneTitle');
      const dzSub = document.getElementById('ppgiDropzoneSub');
      if (dz) dz.classList.add('has-file');
      if (dzTitle) dzTitle.textContent = `📄 ${{fileName}} ingelezen (${{uploadedPpgiState.pageCount}} pag. • ${{Math.round(text.length / 1000)}} KB tekst)`;
      if (dzSub) dzSub.textContent = `Gedetecteerde zone: ${{(rawHierarchicalLevels.zones[detectedZone]?.naam) || detectedZone}} • PPGI ${{detectedVersion}} — Klik op 'Vergelijk PPGI met Zone-BI's'`;

      document.getElementById('ppgiStep1Pill')?.classList.add('done');
      document.getElementById('ppgiStep2Pill')?.classList.add('active');
      updatePpgiZonePreview();
    }}

    async function callGeminiPpgiComparison(ppgiText, fileName, zoneObj, zoneBis) {{
      const cfg = getAiSettings();
      const biDigest = zoneBis.map(b => ({{
        terminal_id: b.terminal_id,
        naam: b.metadata.terminal_naam,
        huidige_versie: b.metadata.huidige_versie,
        bron_referentie: b.metadata.bron_referentie,
        beveiliging: (b.infrastructuur && b.infrastructuur.beveiliging_infrabel) || '',
        bedieningstijden: (b.plaatselijke_regelgeving && b.plaatselijke_regelgeving.bedieningstijden) || '',
        risicos: (b.veiligheid_en_risicos || []).filter(r => r.type !== 'Bedrijfsvoorschrift').map(r => r.omschrijving).slice(0, 6),
        contacten: (b.contactpersonen && b.contactpersonen.realtime || []).map(c => `${{c.dienst}}: ${{c.telefoon}}`).slice(0, 8)
      }}));

      const prompt = `Je bent een spoorwegveiligheidsexpert voor DB Cargo Belgium.
Vergelijk onderstaande nieuwe Infrabel PPGI ("${{fileName}}") voor zone "${{zoneObj.naam}}" met de recentste Bedieningsinstructies (BI's) die onder deze zone vallen.

RECENTSTE BI's IN DEZE ZONE (JSON):
${{JSON.stringify(biDigest)}}

INHOUD NIEUWE PPGI (fragment, max 28000 tekens):
${{ppgiText.slice(0, 28000)}}

Geef UITSLUITEND een geldig JSON-object terug met structuur:
{{
  "voorstellen": [
    {{
      "id": "AI-PPGI-001",
      "titel": "Korte duidelijke titel van het verschil",
      "urgentie": "HOOG" | "MEDIUM" | "INFO",
      "bron_sectie": "Rubriek / Pagina uit de PPGI",
      "target_terminals": ["terminal_id1"],
      "doel_veld": "risico" | "beveiliging" | "bron_referentie" | "contact" | "procedure_aanvoer" | "bedieningstijden",
      "huidige_waarde_bi": "Wat er nu in de BI('s) staat",
      "voorgestelde_waarde_ppgi": "Concrete tekst om in de BI op te nemen",
      "motivering": "Korte veiligheidsmotivering"
    }}
  ]
}}`;

      const url = `https://generativelanguage.googleapis.com/v1beta/models/${{(cfg.model && !cfg.model.startsWith('gemini-2.')) ? cfg.model : 'gemini-4-hydrogen'}}:generateContent?key=${{encodeURIComponent(cfg.apiKey)}}`;
      const resp = await fetch(url, {{
        method: 'POST',
        headers: {{ 'Content-Type': 'application/json' }},
        body: JSON.stringify({{
          contents: [{{ parts: [{{ text: prompt }}] }}],
          generationConfig: {{ responseMimeType: 'application/json', temperature: 0.2 }}
        }})
      }});
      if (!resp.ok) throw new Error(`Gemini API HTTP ${{resp.status}}`);
      const data = await resp.json();
      const rawTxt = data?.candidates?.[0]?.content?.parts?.[0]?.text || '';
      const parsed = JSON.parse(rawTxt);
      const list = Array.isArray(parsed.voorstellen) ? parsed.voorstellen : [];
      return list.map((p, i) => ({{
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

    async function runPpgiAiComparison() {{
      if (!uploadedPpgiState.text) {{
        showToast('Upload eerst een PPGI-bestand (PDF of TXT).', 'warning');
        return;
      }}
      const btn = document.getElementById('btnRunPpgiAnalysis');
      const metaText = document.getElementById('ppgiAnalysisMetaText');
      const zoneId = getEffectivePpgiZone();
      const zoneObj = rawHierarchicalLevels.zones[zoneId] || {{ id: zoneId, naam: zoneId }};
      const zoneBis = getTerminalsInZone(zoneId);

      if (btn) {{
        btn.disabled = true;
        btn.innerHTML = '<span>⏳</span> Bezig met vergelijken...';
      }}

      const cfg = getAiSettings();
      let proposals = [];
      let engineUsed = 'Lokale PPGI-Analyser';

      try {{
        if (cfg.apiKey) {{
          try {{
            proposals = await callGeminiPpgiComparison(uploadedPpgiState.text, uploadedPpgiState.fileName, zoneObj, zoneBis);
            engineUsed = `Gemini AI (${{(cfg.model && !cfg.model.startsWith('gemini-2.')) ? cfg.model : 'gemini-4-hydrogen'}})`;
          }} catch(aiErr) {{
            console.warn('Gemini API fallback naar lokale analyser:', aiErr);
            proposals = runLocalPpgiComparison(uploadedPpgiState.text, uploadedPpgiState.fileName, zoneObj, zoneBis);
            engineUsed = 'Lokale PPGI-Analyser (fallback na API-fout)';
          }}
        }} else {{
          proposals = runLocalPpgiComparison(uploadedPpgiState.text, uploadedPpgiState.fileName, zoneObj, zoneBis);
        }}

        activePpgiProposals = proposals;
        activePpgiAnalysisMeta = {{
          fileName: uploadedPpgiState.fileName,
          zoneName: zoneObj.naam,
          biCount: zoneBis.length,
          engine: engineUsed
        }};

        document.getElementById('ppgiStep2Pill')?.classList.add('done');
        document.getElementById('ppgiStep3Pill')?.classList.add('active');

        renderPpgiProposals();
        showToast(`✓ Vergelijking voltooid (${{engineUsed}}): ${{proposals.length}} voorstel(len) voor ${{zoneObj.naam}}.`, 'success');
      }} finally {{
        if (btn) {{
          btn.disabled = false;
          btn.innerHTML = "<span>🤖</span> Vergelijk PPGI met Zone-BI's";
        }}
      }}
    }}

    // ========================================================
    // STAP 3: PPGI VOORSTELLEN RENDEREN & OVERNEMEN NAAR BI-EDITOR
    // ========================================================
    function getCurrentPpgiProposalsList() {{
      if (Array.isArray(activePpgiProposals)) return activePpgiProposals;
      return rawPpgiProposals.map(p => ({{
        ...p,
        target_terminals: p.target_terminals || (p.id === 'PROP-2026-004' ? getTerminalsInZone('zeebrugge').map(b => b.terminal_id) : ['cro_brit']),
        doel_veld: p.doel_veld || (p.id === 'PROP-2026-004' ? 'contact' : (p.id === 'PROP-2026-001' ? 'procedure_rangering' : 'risico'))
      }}));
    }}

    function renderPpgiProposals() {{
      initPpgiDropzone();
      const container = document.getElementById('ppgiProposalsContainer');
      if (!container) return;

      const allProps = getCurrentPpgiProposalsList().filter(p => !dismissedProposalsStore[p.id]);
      let appliedCount = 0;
      let highCount = 0;
      let medCount = 0;

      allProps.forEach(p => {{
        if (appliedProposalsStore[p.id]) appliedCount++;
        if (p.urgentie === 'HOOG') highCount++;
        if (p.urgentie === 'MEDIUM') medCount++;
      }});

      const ppgiBadge = document.getElementById('ppgiBadgeCount');
      if (ppgiBadge) {{
        const remaining = allProps.length - appliedCount;
        ppgiBadge.textContent = remaining;
        ppgiBadge.style.display = remaining > 0 ? 'inline-block' : 'none';
      }}

      const mTotal = document.getElementById('ppgiMetricTotal');
      const mApplied = document.getElementById('ppgiMetricApplied');
      const mHigh = document.getElementById('ppgiMetricHigh');
      const mMed = document.getElementById('ppgiMetricMedium');
      if (mTotal) mTotal.textContent = allProps.length;
      if (mApplied) mApplied.textContent = appliedCount;
      if (mHigh) mHigh.textContent = highCount;
      if (mMed) mMed.textContent = medCount;

      const metaText = document.getElementById('ppgiAnalysisMetaText');
      if (metaText && activePpgiAnalysisMeta) {{
        metaText.innerHTML = `🤖 <strong>${{activePpgiAnalysisMeta.engine}}</strong> • Document: <strong>${{activePpgiAnalysisMeta.fileName}}</strong> • Zone: <strong>${{activePpgiAnalysisMeta.zoneName}}</strong> (${{activePpgiAnalysisMeta.biCount}} BI's gecontroleerd)`;
      }}

      if (allProps.length === 0) {{
        container.innerHTML = `
          <div style="background:#131c2e; border:1px solid #243247; border-radius:12px; padding:28px; text-align:center; color:#94a3b8;">
            <div style="font-size:28px; margin-bottom:8px;">✅</div>
            <strong style="color:#f8fafc;">Geen openstaande afwijkingen gevonden!</strong>
            <p style="font-size:13px; margin-top:6px;">Alle BI's in deze zone komen overeen met de geüploade PPGI (of alle voorstellen zijn reeds verwerkt).</p>
          </div>
        `;
        return;
      }}

      container.innerHTML = allProps.map(prop => {{
        const isApplied = !!appliedProposalsStore[prop.id];
        const targets = prop.target_terminals || ['cro_brit'];
        const firstTarget = targets[0] || 'cro_brit';
        const targetChipsHtml = targets.slice(0, 6).map(tid => {{
          const b = rawResolvedBIs[tid];
          return `<span class="ppgi-target-chip">${{b ? b.metadata.terminal_naam : tid}}</span>`;
        }}).join('') + (targets.length > 6 ? `<span class="ppgi-target-chip">+${{targets.length - 6}} meer</span>` : '');

        return `
          <div class="ppgi-proposal-card urgency-${{prop.urgentie_badge || 'warning'}}">
            <div class="ppgi-card-header">
              <div class="ppgi-card-title-group">
                <span class="ppgi-prop-id">${{prop.id}}</span>
                <span class="ppgi-prop-title">${{prop.titel}}</span>
              </div>
              <span class="badge-urgency badge-urgency-${{prop.urgentie_badge || 'warning'}}">${{prop.urgentie}} URGENTIE</span>
            </div>

            <div class="ppgi-card-body">
              <div class="ppgi-ref-badge-row">
                <span>📄 Bron: <strong class="ppgi-ref-tag">${{prop.bron_document}}</strong></span>
                <span>📌 Sectie: <strong class="ppgi-ref-tag">${{prop.bron_sectie}}</strong></span>
                <span>🏛️ Niveau: <strong class="ppgi-ref-tag" style="color:#38bdf8;">${{prop.niveau}}</strong></span>
              </div>

              <div class="ppgi-target-chips">
                <span style="font-size:11px; color:#94a3b8; font-weight:700;">Getroffen BI('s):</span>
                ${{targetChipsHtml}}
              </div>

              <div class="ppgi-diff-grid" style="margin-top:10px;">
                <div class="ppgi-diff-box ppgi-diff-current">
                  <div class="ppgi-diff-label">❌ Huidige situatie in BI:</div>
                  <p>${{prop.huidige_waarde_bi}}</p>
                </div>
                <div class="ppgi-diff-box ppgi-diff-proposed">
                  <div class="ppgi-diff-label">✅ Voorgestelde aanpassing conform PPGI:</div>
                  <p>${{prop.voorgestelde_waarde_ppgi}}</p>
                </div>
              </div>

              <div class="ppgi-rationale-box">
                <strong>💡 Motivering:</strong> ${{prop.motivering}}
              </div>
            </div>

            <div class="ppgi-card-footer">
              <span style="font-size:12px; color:#94a3b8;">
                Status: <strong>${{isApplied ? '✓ Gepubliceerd in BI' : prop.status}}</strong>
              </span>

              <div style="display:flex; gap:8px; align-items:center;">
                ${{!isApplied ? `<button class="btn-ppgi-dismiss" onclick="dismissPpgiProposal('${{prop.id}}')">Negeren</button>` : ''}}
                ${{isApplied ? `
                  <div class="btn-ppgi-applied">
                    <span>✓</span> Gepubliceerd in BI
                  </div>
                ` : `
                  <button class="btn-ppgi-apply" onclick="adoptProposalToBiEditor('${{prop.id}}', '${{firstTarget}}')">
                    <span>✏️</span> Overnemen &amp; Bewerken in BI
                  </button>
                `}}
              </div>
            </div>
          </div>
        `;
      }}).join('');
    }}

    function dismissPpgiProposal(propId) {{
      dismissedProposalsStore[propId] = true;
      try {{ localStorage.setItem(STORAGE_DISMISSED_PROPS_KEY, JSON.stringify(dismissedProposalsStore)); }} catch(e) {{}}
      renderPpgiProposals();
      showToast(`Voorstel ${{propId}} genegeerd.`, 'info');
    }}

    // Geijkte overdracht van PPGI-voorstel naar de BI-Editor (stap 3: aanpassen & publiceren)
    function adoptProposalToBiEditor(propId, targetTerminalId) {{
      const allProps = getCurrentPpgiProposalsList();
      const prop = allProps.find(p => p.id === propId);
      if (!prop) return;

      const termId = targetTerminalId || (prop.target_terminals && prop.target_terminals[0]) || 'cro_brit';
      const draft = ensureBiDraft(termId);
      const ov = draft.overrides;
      const doel = prop.doel_veld || 'risico';

      if (doel === 'bron_referentie') {{
        ov.bron_referentie = prop.voorgestelde_waarde_ppgi;
        biEditorActiveTab = 'algemeen';
      }} else if (doel === 'beveiliging') {{
        ov.beveiliging_infrabel = ov.beveiliging_infrabel
          ? `${{ov.beveiliging_infrabel}} | ${{prop.voorgestelde_waarde_ppgi}}`
          : prop.voorgestelde_waarde_ppgi;
        biEditorActiveTab = 'algemeen';
      }} else if (doel === 'bedieningstijden') {{
        ov.bedieningstijden = prop.voorgestelde_waarde_ppgi;
        biEditorActiveTab = 'algemeen';
      }} else if (doel === 'contact') {{
        const emailMatch = (prop.voorgestelde_waarde_ppgi || '').match(/[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{{2,}}/);
        ov.contacten_extra.push({{
          dienst: prop.titel.replace(/^Nieuwe mailbox.*?:/i, 'Mailbox Infrabel').trim(),
          rol: 'PPGI Update',
          telefoon: emailMatch ? emailMatch[0] : prop.voorgestelde_waarde_ppgi,
          niveau: 'Niveau 3: Seinhuis'
        }});
        biEditorActiveTab = 'contacten';
      }} else if (doel === 'procedure_aanvoer' || doel === 'procedure_rangering') {{
        const pKey = doel === 'procedure_rangering' ? 'procedure_2_rangering_spoor_872' : 'procedure_1_toegang';
        if (!ov.procedures[pKey]) ov.procedures[pKey] = [];
        ov.procedures[pKey].push({{
          stap: ov.procedures[pKey].length + 1,
          titel: prop.titel,
          beschrijving: prop.voorgestelde_waarde_ppgi
        }});
        biEditorActiveTab = 'procedures';
      }} else {{
        ov.specifieke_risicos.push({{
          type: 'PPGI Veiligheidsclausule',
          omschrijving: `${{prop.titel}}: ${{prop.voorgestelde_waarde_ppgi}}`,
          bron: prop.bron_document
        }});
        biEditorActiveTab = 'risicos';
      }}

      if (!draft.adoptedProposalIds.includes(prop.id)) draft.adoptedProposalIds.push(prop.id);
      const note = `PPGI (${{prop.id}}): ${{prop.titel}} (${{prop.bron_document}})`;
      if (!draft.adoptedNotes.includes(note)) draft.adoptedNotes.push(note);

      saveBiDraftsStore();

      currentSelectedBiTerminalId = termId;
      switchMainTab('bi');
      toggleBiEditor(true);
      switchBiEditorTab(biEditorActiveTab);
      showToast(`✓ Voorstel ${{prop.id}} overgenomen in BI-Editor. Pas aan waar nodig en klik op 'Publiceren'.`, 'success');
    }}

    // Achterwaartse alias voor eventuele oude aanroepen
    function applyPpgiProposal(propId) {{
      adoptProposalToBiEditor(propId);
    }}
    '''
