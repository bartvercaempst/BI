import json
import os
import sys

workspace_dir = os.path.dirname(os.path.abspath(__file__))
if workspace_dir not in sys.path:
    sys.path.insert(0, workspace_dir)
import bi_hierarchical_data as bhd
import bi_views_html as bvh

def build_map_html(locations, bundels):
    resolved_bis = { loc['id']: bhd.resolve_bi(loc['id']) for loc in locations }
    hierarchical_levels = {
        'operator': bhd.LEVEL_1_OPERATOR,
        'regio': bhd.LEVEL_2_REGIO,
        'zones': bhd.LEVEL_3_ZONES,
        'moederbundels': bhd.LEVEL_4_MOEDERBUNDELS,
        'terminals': bhd.LEVEL_5_DETAILED_TERMINALS
    }
    ppgi_proposals = bhd.PPGI_REVIEW_PROPOSALS
    detailed_terminals = bhd.LEVEL_5_DETAILED_TERMINALS

    html = f'''<!DOCTYPE html>
<html lang="nl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
  <title>BI Generator</title>
  
  <!-- PWA & Mobile WebApp Capabilities -->
  <meta name="theme-color" content="#0f172a">
  <meta name="mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
  <meta name="apple-mobile-web-app-title" content="BI Generator">
  <meta name="application-name" content="BI Generator">
  
  <link rel="manifest" href="manifest.json">
  <link rel="icon" type="image/svg+xml" href="icon.svg">
  <link rel="apple-touch-icon" href="icon-192.png">
  
  <!-- Google Fonts: Google Sans Flex & Google Sans (Antigravity UI Typography) -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Google+Sans+Flex:opsz,wght@8..144,400..700&family=Google+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">

  <!-- Leaflet CSS -->
  <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
  
  <style>
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: 'Google Sans Flex', 'Google Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
    }}
    html {{
      width: 100%;
      height: 100%;
      max-width: 100vw;
      overflow-x: hidden;
    }}
    body {{
      font-family: 'Google Sans Flex', 'Google Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
      background: #0f172a;
      color: #e2e8f0;
      overflow: hidden;
      width: 100%;
      max-width: 100vw;
      height: 100vh;
      display: flex;
      flex-direction: column;
    }}
    button, input, select, textarea, .leaflet-container, .leaflet-tooltip {{
      font-family: 'Google Sans Flex', 'Google Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
    }}

    /* Header Bar */
    header {{
      background: #0a0f1d;
      border-bottom: 2px solid #334155;
      height: 60px;
      padding: 0 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      z-index: 1000;
      flex-shrink: 0;
      width: 100%;
      max-width: 100vw;
      box-sizing: border-box;
      overflow: hidden;
    }}
    .brand {{
      display: flex;
      align-items: center;
      gap: 10px;
      flex-shrink: 0;
    }}
    .app-logo {{
      background: #2563eb;
      color: white;
      font-weight: 900;
      font-size: 13px;
      padding: 5px 10px;
      border-radius: 6px;
      letter-spacing: 0.5px;
      box-shadow: 0 2px 8px rgba(37, 99, 235, 0.45);
      flex-shrink: 0;
    }}
    .brand-titles h1 {{
      font-size: 16px;
      font-weight: 900;
      color: #ffffff;
      letter-spacing: -0.2px;
      line-height: 1;
      white-space: nowrap;
    }}

    .header-center {{
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: nowrap;
    }}
    .hub-btn {{
      background: #162032;
      color: #ffffff;
      border: 1.5px solid #475569;
      padding: 0 12px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 800;
      cursor: pointer;
      transition: all 0.15s ease;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
      white-space: nowrap;
      min-width: 90px;
      height: 34px;
      box-sizing: border-box;
    }}
    .hub-btn:hover {{
      background: #25334d;
      color: #ffffff;
      border-color: #94a3b8;
    }}
    .hub-btn.active {{
      background: #2563eb;
      color: #ffffff;
      border-color: #93c5fd;
      box-shadow: 0 0 12px rgba(37, 99, 235, 0.55);
    }}

    .header-right {{
      display: flex;
      align-items: center;
      gap: 8px;
      flex-shrink: 0;
    }}

    /* Server sync indicator */
    .sync-status-indicator {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 11px;
      font-weight: 700;
      padding: 4px 9px;
      border-radius: 20px;
      background: #162032;
      border: 1.5px solid #475569;
      color: #cbd5e1;
    }}
    .sync-dot {{
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: #f59e0b;
    }}
    .sync-dot.connected {{
      background: #10b981;
      box-shadow: 0 0 6px #10b981;
    }}
    .sync-dot.cloud {{
      background: #38bdf8;
      box-shadow: 0 0 8px #38bdf8;
    }}
    #btnSupabaseCloud.connected {{
      border-color: #38bdf8;
      color: #38bdf8;
      background: rgba(56, 189, 248, 0.12);
    }}
    .modal-input-group {{
      display: flex;
      flex-direction: column;
      gap: 6px;
      margin-bottom: 12px;
      text-align: left;
    }}
    .modal-input-group label {{
      font-size: 11px;
      font-weight: 800;
      color: #cbd5e1;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }}
    .modal-input-group input {{
      background: #090d16;
      border: 1.5px solid #475569;
      color: #ffffff;
      padding: 9px 12px;
      border-radius: 6px;
      font-size: 13px;
      font-weight: 600;
      outline: none;
      transition: border 0.15s;
    }}
    .modal-input-group input:focus {{
      border-color: #38bdf8;
      box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.3);
    }}

    /* Modified Coordinates Badge */
    .saved-count-pill {{
      background: rgba(245, 158, 11, 0.2);
      border: 1.5px solid #f59e0b;
      color: #fde047;
      font-size: 11px;
      font-weight: 800;
      padding: 5px 10px;
      border-radius: 6px;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 5px;
      transition: all 0.15s;
    }}
    .saved-count-pill:hover {{
      background: rgba(245, 158, 11, 0.3);
    }}

    .btn-header-action {{
      background: #162032;
      color: #ffffff;
      border: 1.5px solid #475569;
      padding: 0 12px;
      height: 36px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 800;
      cursor: pointer;
      transition: all 0.15s;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      box-sizing: border-box;
      white-space: nowrap;
      flex-shrink: 0;
    }}
    .btn-header-action:hover {{
      background: #25334d;
      color: white;
      border-color: #94a3b8;
    }}
    .btn-header-action.active {{
      background: #1d4ed8;
      border-color: #93c5fd;
      color: #ffffff;
      box-shadow: 0 0 10px rgba(37, 99, 235, 0.45);
    }}

    .layer-selector {{
      display: inline-flex;
      align-items: center;
      background: #131c2e;
      padding: 3px;
      height: 36px;
      box-sizing: border-box;
      border-radius: 6px;
      border: 1.5px solid #475569;
      gap: 2px;
      flex-shrink: 0;
    }}
    .layer-opt {{
      background: transparent;
      border: none;
      color: #cbd5e1;
      font-size: 12px;
      font-weight: 800;
      padding: 0 10px;
      height: 28px;
      border-radius: 4px;
      cursor: pointer;
      transition: all 0.15s;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      white-space: nowrap;
      flex-shrink: 0;
    }}
    .layer-opt:hover {{
      color: #ffffff;
      background: #1e293b;
    }}
    .layer-opt.active {{
      background: #2563eb;
      color: #ffffff;
      font-weight: 800;
    }}

    /* Main Container */
    .main-container {{
      flex: 1;
      display: flex;
      position: relative;
      overflow: hidden;
    }}

    /* Floating Alert Banner (During Drag or Point-Pick mode) */
    .action-banner {{
      position: absolute;
      top: 14px;
      left: 50%;
      transform: translateX(-50%);
      background: rgba(15, 23, 42, 0.96);
      border: 2px solid #38bdf8;
      border-radius: 8px;
      padding: 8px 16px;
      color: #f8fafc;
      font-size: 12px;
      z-index: 1200;
      display: none;
      align-items: center;
      gap: 12px;
      box-shadow: 0 6px 20px rgba(0,0,0,0.7);
      animation: fadeInDown 0.2s ease-out;
    }}
    .action-banner.active {{
      display: flex;
    }}
    @keyframes fadeInDown {{
      from {{ opacity: 0; transform: translate(-50%, -10px); }}
      to {{ opacity: 1; transform: translate(-50%, 0); }}
    }}
    .action-banner-btn {{
      background: #38bdf8;
      color: #0f172a;
      border: none;
      padding: 4px 10px;
      border-radius: 4px;
      font-weight: 800;
      font-size: 11px;
      cursor: pointer;
    }}
    .action-banner-cancel {{
      background: transparent;
      color: #94a3b8;
      border: 1px solid #475569;
      padding: 4px 8px;
      border-radius: 4px;
      font-size: 11px;
      cursor: pointer;
    }}

    /* Toast Notification */
    .toast-notification {{
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: #0f172a;
      border: 1px solid #10b981;
      color: #f1f5f9;
      padding: 12px 18px;
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
      z-index: 2000;
      box-shadow: 0 10px 25px rgba(0,0,0,0.6);
      display: flex;
      align-items: center;
      gap: 8px;
      transform: translateY(100px);
      opacity: 0;
      transition: all 0.25s ease;
      pointer-events: none;
    }}
    .toast-notification.active {{
      transform: translateY(0);
      opacity: 1;
    }}
    .toast-notification.toast-warn {{
      border-color: #f59e0b;
    }}

    /* Sidebar */
    .sidebar {{
      width: 390px;
      background: #0a0f1d;
      border-right: 2px solid #334155;
      display: flex;
      flex-direction: column;
      z-index: 900;
      transition: transform 0.25s ease;
      flex-shrink: 0;
    }}
    .sidebar.collapsed {{
      transform: translateX(-390px);
      margin-right: -390px;
    }}
    .sidebar-header {{
      padding: 12px 16px;
      border-bottom: 2px solid #334155;
      background: #0f172a;
    }}
    .search-input-wrap {{
      position: relative;
      margin-bottom: 8px;
    }}
    .search-input {{
      width: 100%;
      background: #131c2e;
      border: 1.5px solid #475569;
      color: #ffffff;
      border-radius: 6px;
      padding: 8px 12px 8px 34px;
      font-size: 12px;
      font-weight: 600;
      outline: none;
      transition: border-color 0.15s;
    }}
    .search-input::placeholder {{
      color: #94a3b8;
    }}
    .search-input:focus {{
      border-color: #38bdf8;
      box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.35);
    }}
    .search-icon {{
      position: absolute;
      left: 10px;
      top: 50%;
      transform: translateY(-50%);
      color: #94a3b8;
      pointer-events: none;
    }}

    .filter-tabs {{
      display: flex;
      gap: 5px;
      flex-wrap: wrap;
    }}
    .filter-chip {{
      background: #162032;
      border: 1.5px solid #475569;
      color: #f1f5f9;
      border-radius: 20px;
      font-size: 11px;
      font-weight: 800;
      padding: 3px 10px;
      cursor: pointer;
      transition: all 0.15s;
    }}
    .filter-chip:hover {{
      background: #25334d;
      color: #ffffff;
      border-color: #94a3b8;
    }}
    .filter-chip.active {{
      background: #2563eb;
      color: #ffffff;
      border-color: #93c5fd;
      box-shadow: 0 0 8px rgba(37, 99, 235, 0.45);
    }}
    .filter-chip.chip-green.active {{
      background: #059669;
      border-color: #34d399;
      box-shadow: 0 0 8px rgba(5, 150, 105, 0.45);
    }}
    .filter-chip.chip-red.active {{
      background: #dc2626;
      border-color: #f87171;
      box-shadow: 0 0 8px rgba(220, 38, 38, 0.45);
    }}
    .filter-chip.chip-gold.active {{
      background: #d97706;
      border-color: #fde047;
      box-shadow: 0 0 8px rgba(217, 119, 6, 0.45);
    }}

    .sidebar-stats {{
      padding: 8px 16px;
      background: #0d1424;
      border-bottom: 2px solid #334155;
      font-size: 11px;
      font-weight: 700;
      color: #cbd5e1;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}

    .locations-list {{
      flex: 1;
      overflow-y: auto;
      padding: 8px;
    }}
    .locations-list::-webkit-scrollbar {{
      width: 6px;
    }}
    .locations-list::-webkit-scrollbar-thumb {{
      background: #475569;
      border-radius: 3px;
    }}

    .loc-card {{
      background: #131d31;
      border: 1.5px solid #334155;
      border-radius: 8px;
      padding: 10px 12px;
      margin-bottom: 6px;
      cursor: pointer;
      transition: all 0.15s ease;
      position: relative;
      box-shadow: 0 2px 6px rgba(0, 0, 0, 0.35);
    }}
    .loc-card:hover {{
      border-color: #475569;
      background: #1a2742;
    }}
    .loc-card.selected {{
      border: 2px solid #38bdf8;
      background: #1a2742;
      box-shadow: 0 0 14px rgba(56, 189, 248, 0.45);
    }}
    .loc-card-header {{
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 6px;
      margin-bottom: 4px;
    }}
    .loc-card-title {{
      font-size: 13.5px;
      font-weight: 800;
      color: #ffffff;
      line-height: 1.3;
    }}
    .loc-status-badge {{
      font-size: 10px;
      font-weight: 800;
      padding: 2px 6px;
      border-radius: 4px;
      white-space: nowrap;
      flex-shrink: 0;
    }}
    .badge-bi-yes {{
      background: rgba(16, 185, 129, 0.2);
      color: #34d399;
      border: 1px solid #10b981;
    }}
    .badge-bi-no {{
      background: rgba(239, 68, 68, 0.2);
      color: #f87171;
      border: 1px solid #ef4444;
    }}
    .badge-bundel {{
      background: rgba(245, 158, 11, 0.2);
      color: #fbbf24;
      border: 1px solid #f59e0b;
    }}
    .badge-custom-coord {{
      background: rgba(56, 189, 248, 0.2);
      color: #38bdf8;
      border: 1px solid #38bdf8;
      font-size: 9px;
      font-weight: 800;
      padding: 1px 4px;
      border-radius: 3px;
    }}

    .loc-card-details {{
      font-size: 11.5px;
      color: #cbd5e1;
      font-weight: 600;
      line-height: 1.4;
      display: flex;
      flex-direction: column;
      gap: 2px;
    }}
    
    /* Alias chip list in card */
    .loc-card-aliases {{
      display: flex;
      align-items: center;
      gap: 4px;
      margin-top: 4px;
      font-size: 10px;
      color: #38bdf8;
      flex-wrap: wrap;
    }}
    .loc-card-aliases-tag {{
      background: rgba(56, 189, 248, 0.15);
      border: 1px solid rgba(56, 189, 248, 0.4);
      color: #38bdf8;
      padding: 1px 5px;
      border-radius: 3px;
      font-weight: 700;
    }}

    .loc-card-meta {{
      display: flex;
      align-items: center;
      gap: 6px;
      margin-top: 5px;
      font-size: 10px;
      color: #94a3b8;
    }}
    .loc-card-meta span {{
      background: #0f172a;
      border: 1px solid #334155;
      color: #cbd5e1;
      padding: 2px 6px;
      border-radius: 4px;
      font-weight: 700;
    }}

    /* Map Area */
    #map {{
      flex: 1;
      height: 100%;
      background: #0b1120;
    }}

    /* ========================================= */
    /* GPS LOCATIE & BUNDEL DETECTIE STYLING     */
    /* ========================================= */
    .btn-map-gps {{
      position: absolute;
      bottom: 85px;
      right: 12px;
      z-index: 800;
      background: #0f172a;
      border: 2px solid #3b82f6;
      color: #60a5fa;
      width: 42px;
      height: 42px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      box-shadow: 0 4px 14px rgba(0, 0, 0, 0.6), 0 0 10px rgba(59, 130, 246, 0.3);
      transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
      font-size: 20px;
    }}
    .btn-map-gps:hover {{
      background: #1e293b;
      color: #93c5fd;
      border-color: #60a5fa;
      transform: scale(1.08);
      box-shadow: 0 6px 18px rgba(0, 0, 0, 0.7), 0 0 16px rgba(59, 130, 246, 0.5);
    }}
    .btn-map-gps.locating {{
      border-color: #f59e0b;
      color: #fbbf24;
      animation: pulse-gps-btn 1.2s infinite;
    }}
    .btn-map-gps.active {{
      background: #1d4ed8;
      color: #ffffff;
      border-color: #93c5fd;
      box-shadow: 0 0 14px rgba(37, 99, 235, 0.8);
    }}
    @keyframes pulse-gps-btn {{
      0% {{ transform: scale(1); box-shadow: 0 0 0 0 rgba(245, 158, 11, 0.6); }}
      70% {{ transform: scale(1.08); box-shadow: 0 0 0 12px rgba(245, 158, 11, 0); }}
      100% {{ transform: scale(1); box-shadow: 0 0 0 0 rgba(245, 158, 11, 0); }}
    }}

    /* Hub & Filter GPS Buttons */
    .hub-btn.hub-btn-gps {{
      background: rgba(37, 99, 235, 0.25);
      border-color: #3b82f6;
      color: #93c5fd;
      font-weight: 800;
    }}
    .hub-btn.hub-btn-gps:hover, .hub-btn.hub-btn-gps.active {{
      background: #2563eb;
      color: #ffffff;
      border-color: #60a5fa;
    }}
    .filter-chip.chip-gps {{
      border-color: #3b82f6;
      color: #60a5fa;
    }}
    .filter-chip.chip-gps.active {{
      background: #2563eb;
      color: #ffffff;
      border-color: #60a5fa;
    }}

    /* Distance Badges in Sidebar Loc Cards */
    .loc-card-distance {{
      font-size: 10px;
      font-weight: 800;
      font-family: Consolas, monospace;
      background: rgba(56, 189, 248, 0.15);
      color: #38bdf8;
      border: 1px solid rgba(56, 189, 248, 0.35);
      padding: 1px 6px;
      border-radius: 4px;
      white-space: nowrap;
    }}
    .loc-card-distance.closest {{
      background: rgba(16, 185, 129, 0.2);
      color: #34d399;
      border-color: #10b981;
      box-shadow: 0 0 6px rgba(16, 185, 129, 0.4);
    }}

    /* User GPS Marker on Map */
    .user-gps-marker {{
      position: relative;
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .user-gps-pulse {{
      position: absolute;
      width: 34px;
      height: 34px;
      border-radius: 50%;
      background: rgba(37, 99, 235, 0.4);
      animation: gpsPulse 2s cubic-bezier(0.25, 0.46, 0.45, 0.94) infinite;
    }}
    .user-gps-dot {{
      position: relative;
      width: 14px;
      height: 14px;
      border-radius: 50%;
      background: #2563eb;
      border: 2.5px solid #ffffff;
      box-shadow: 0 0 10px rgba(37, 99, 235, 0.9), 0 2px 4px rgba(0,0,0,0.4);
      z-index: 2;
    }}
    @keyframes gpsPulse {{
      0% {{ transform: scale(0.5); opacity: 1; }}
      100% {{ transform: scale(2.5); opacity: 0; }}
    }}

    /* Floating Nearby Bundels & Bedieningen Card */
    .gps-nearby-card {{
      position: absolute;
      top: 14px;
      left: 50%;
      transform: translateX(-50%);
      z-index: 850;
      width: calc(100% - 32px);
      max-width: 540px;
      background: rgba(15, 23, 42, 0.96);
      backdrop-filter: blur(12px);
      border: 1.5px solid #3b82f6;
      border-radius: 12px;
      padding: 12px 14px;
      box-shadow: 0 12px 32px rgba(0, 0, 0, 0.7), 0 0 20px rgba(59, 130, 246, 0.25);
      animation: slideDownFade 0.3s cubic-bezier(0.16, 1, 0.3, 1);
    }}
    @keyframes slideDownFade {{
      from {{ opacity: 0; transform: translate(-50%, -15px); }}
      to {{ opacity: 1; transform: translate(-50%, 0); }}
    }}
    .gps-nearby-header {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 4px;
    }}
    .gps-nearby-title {{
      display: flex;
      align-items: center;
      gap: 8px;
      font-weight: 800;
      font-size: 13px;
      color: #f8fafc;
    }}
    .gps-live-dot {{
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: #10b981;
      box-shadow: 0 0 8px #10b981;
      animation: blinkDot 1.5s infinite;
    }}
    @keyframes blinkDot {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.4; }}
    }}
    .gps-accuracy-badge {{
      font-size: 10px;
      font-weight: 700;
      background: rgba(59, 130, 246, 0.2);
      color: #93c5fd;
      border: 1px solid rgba(59, 130, 246, 0.4);
      padding: 2px 6px;
      border-radius: 10px;
    }}
    .gps-nearby-actions {{
      display: flex;
      align-items: center;
      gap: 6px;
    }}
    .gps-btn-icon {{
      background: rgba(51, 65, 85, 0.6);
      border: 1px solid #475569;
      color: #cbd5e1;
      width: 26px;
      height: 26px;
      border-radius: 6px;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      font-size: 13px;
      transition: all 0.15s;
    }}
    .gps-btn-icon:hover {{
      background: #334155;
      color: white;
      border-color: #94a3b8;
    }}
    .gps-nearby-sub {{
      font-size: 11px;
      color: #94a3b8;
      margin-bottom: 8px;
    }}
    .gps-nearby-list {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
      gap: 8px;
    }}
    .gps-nearby-item {{
      display: flex;
      align-items: center;
      gap: 10px;
      background: rgba(30, 41, 59, 0.85);
      border: 1.5px solid #334155;
      padding: 8px 10px;
      border-radius: 8px;
      cursor: pointer;
      transition: all 0.15s ease;
    }}
    .gps-nearby-item:hover {{
      background: rgba(51, 65, 85, 0.95);
      border-color: #3b82f6;
      transform: translateY(-1px);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
    }}
    .gps-nearby-item.is-bundel {{
      border-left: 3px solid #fbbf24;
    }}
    .gps-nearby-item.has-bi {{
      border-left: 3px solid #10b981;
    }}
    .gps-nearby-icon {{
      font-size: 14px;
    }}
    .gps-nearby-info {{
      flex: 1;
      min-width: 0;
    }}
    .gps-nearby-name {{
      display: block;
      font-weight: 800;
      font-size: 12px;
      color: #f1f5f9;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}
    .gps-nearby-type {{
      display: block;
      font-size: 10px;
      color: #94a3b8;
    }}
    .gps-nearby-dist {{
      font-family: Consolas, monospace;
      font-weight: 800;
      font-size: 12px;
      color: #38bdf8;
      background: rgba(56, 189, 248, 0.1);
      border: 1px solid rgba(56, 189, 248, 0.3);
      padding: 3px 6px;
      border-radius: 6px;
      white-space: nowrap;
    }}

    /* Simulator / Fallback Modal */
    .gps-quick-pick-grid {{
      display: grid;
      grid-template-columns: 1fr;
      gap: 8px;
    }}
    .gps-pick-btn {{
      display: flex;
      align-items: center;
      gap: 12px;
      padding: 10px 14px;
      background: #1e293b;
      border: 1px solid #334155;
      border-radius: 8px;
      color: #f1f5f9;
      text-align: left;
      cursor: pointer;
      transition: all 0.15s;
    }}
    .gps-pick-btn:hover {{
      background: #273549;
      border-color: #3b82f6;
      transform: translateX(3px);
    }}
    .gps-pick-btn span {{
      font-size: 20px;
    }}

    /* Sidebar Toggle Button */
    .sidebar-toggle {{
      position: absolute;
      top: 14px;
      left: 14px;
      z-index: 800;
      background: #0f172a;
      border: 1.5px solid #475569;
      color: #ffffff;
      width: 34px;
      height: 34px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      box-shadow: 0 4px 12px rgba(0,0,0,0.6);
      transition: all 0.15s;
    }}
    .sidebar-toggle:hover {{
      background: #1e293b;
      color: white;
      border-color: #94a3b8;
    }}

    /* Floating Legend */
    .map-legend {{
      position: absolute;
      bottom: 20px;
      left: 20px;
      background: rgba(15, 23, 42, 0.96);
      backdrop-filter: blur(8px);
      border: 2px solid #334155;
      border-radius: 8px;
      padding: 10px 14px;
      z-index: 800;
      font-size: 11px;
      display: flex;
      flex-direction: column;
      gap: 6px;
      box-shadow: 0 8px 24px rgba(0,0,0,0.6);
      pointer-events: auto;
    }}
    .legend-header {{
      display: none;
    }}
    .legend-body {{
      display: flex;
      flex-direction: column;
      gap: 6px;
    }}
    .legend-row {{
      display: flex;
      align-items: center;
      gap: 8px;
      color: #ffffff;
      font-weight: 700;
    }}
    .legend-dot {{
      width: 14px;
      height: 14px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 9px;
      font-weight: bold;
      color: white;
      flex-shrink: 0;
    }}
    .legend-dot.green {{
      background: #10b981;
      box-shadow: 0 0 6px rgba(16, 185, 129, 0.6);
    }}
    .legend-dot.red {{
      background: #ef4444;
      box-shadow: 0 0 6px rgba(239, 68, 68, 0.6);
    }}
    .legend-dot.gold {{
      background: #f59e0b;
      box-shadow: 0 0 6px rgba(245, 158, 11, 0.6);
    }}
    .legend-line {{
      width: 16px;
      height: 4px;
      border-radius: 2px;
      background: #eab308;
    }}

    /* Leaflet Attribution Dark & Compact Styling */
    .leaflet-container .leaflet-control-attribution {{
      background: rgba(15, 23, 42, 0.92) !important;
      color: #94a3b8 !important;
      font-size: 9px !important;
      line-height: 1.3 !important;
      padding: 2px 8px !important;
      border-radius: 4px 0 0 0 !important;
      backdrop-filter: blur(4px);
      margin: 0 !important;
      border-top: 1.5px solid #334155;
      border-left: 1.5px solid #334155;
      box-shadow: 0 -2px 6px rgba(0,0,0,0.4);
    }}
    .leaflet-container .leaflet-control-attribution a {{
      color: #cbd5e1 !important;
      text-decoration: none !important;
    }}
    .leaflet-container .leaflet-control-attribution a:hover {{
      color: #38bdf8 !important;
      text-decoration: underline !important;
    }}

    /* Floating Detail Card */
    .detail-overlay {{
      position: absolute;
      top: 14px;
      right: 14px;
      width: 410px;
      max-height: calc(100% - 28px);
      background: #0f172a;
      backdrop-filter: blur(12px);
      border: 2px solid #334155;
      border-radius: 12px;
      padding: 18px;
      z-index: 850;
      box-shadow: 0 16px 45px rgba(0,0,0,0.75);
      display: none;
      flex-direction: column;
      overflow-y: auto;
    }}
    .detail-overlay.active {{
      display: flex;
    }}
    .detail-overlay > * {{
      flex-shrink: 0;
    }}
    .detail-overlay::-webkit-scrollbar {{
      width: 5px;
    }}
    .detail-overlay::-webkit-scrollbar-thumb {{
      background: #475569;
      border-radius: 3px;
    }}
    .detail-close {{
      position: absolute;
      top: 14px;
      right: 14px;
      background: #1e293b;
      border: 1.5px solid #475569;
      color: #ffffff;
      width: 26px;
      height: 26px;
      border-radius: 6px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 14px;
      transition: all 0.15s;
    }}
    .detail-close:hover {{
      color: white;
      background: #334155;
    }}
    .detail-header {{
      margin-bottom: 12px;
      padding-right: 28px;
    }}
    .detail-status-pill {{
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 3px 8px;
      border-radius: 20px;
      font-size: 11px;
      font-weight: 800;
      margin-bottom: 6px;
    }}
    .detail-title {{
      font-size: 18px;
      font-weight: 900;
      color: #ffffff;
      line-height: 1.25;
    }}
    .detail-subtitle {{
      font-size: 12px;
      color: #cbd5e1;
      margin-top: 3px;
      font-weight: 700;
    }}

    .detail-grid {{
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin-top: 10px;
    }}
    .detail-item {{
      background: #131d31;
      border: 1.5px solid #334155;
      border-radius: 8px;
      padding: 9px 12px;
    }}
    .detail-item-label {{
      font-size: 10.5px;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      color: #38bdf8;
      margin-bottom: 3px;
    }}
    .detail-item-val {{
      font-size: 12.5px;
      color: #ffffff;
      line-height: 1.4;
      font-weight: 600;
    }}

    .gradient-badge {{
      display: inline-flex;
      align-items: center;
      gap: 4px;
      padding: 2px 8px;
      border-radius: 12px;
      font-size: 11px;
      font-weight: 800;
    }}
    .badge-gradient-ok {{
      background: rgba(14, 165, 233, 0.2);
      color: #38bdf8;
      border: 1px solid #0284c7;
    }}
    .badge-gradient-warn {{
      background: rgba(239, 68, 68, 0.25);
      color: #f87171;
      border: 1.5px solid #ef4444;
    }}
    .detail-helling-alert {{
      background: rgba(220, 38, 38, 0.2);
      border: 1px solid #ef4444;
      color: #fca5a5;
      padding: 8px 10px;
      border-radius: 6px;
      font-size: 11.5px;
      line-height: 1.4;
      font-weight: 700;
      margin: 6px 0 8px 0;
    }}
    .detail-track-table {{
      width: 100%;
      border-collapse: collapse;
      margin-top: 6px;
      font-size: 11px;
    }}
    .detail-track-table th {{
      background: #1e293b;
      color: #94a3b8;
      text-align: left;
      padding: 4px 6px;
      border: 1px solid #334155;
      font-weight: 700;
      font-size: 10px;
      text-transform: uppercase;
      white-space: nowrap;
      vertical-align: middle;
    }}
    .detail-track-table td {{
      padding: 5px 6px;
      border: 1px solid #334155;
      color: #f1f5f9;
      white-space: nowrap;
      vertical-align: middle;
    }}
    .detail-track-table tr:nth-child(even) td {{
      background: rgba(30, 41, 59, 0.5);
    }}

    /* ========================================= */
    /* ADMIN & EDIT COLLAPSIBLE ACCORDION        */
    /* ========================================= */
    .admin-edit-accordion {{
      margin-top: 10px;
      border: 1.5px dashed #334155;
      background: rgba(15, 23, 42, 0.6);
      border-radius: 8px;
      overflow: visible;
      flex-shrink: 0;
      transition: all 0.2s ease;
    }}
    .admin-edit-accordion[open] {{
      border-style: solid;
      border-color: #0284c7;
      background: rgba(15, 23, 42, 0.95);
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.4);
    }}
    .admin-edit-summary {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 9px 12px;
      cursor: pointer;
      font-size: 11.5px;
      font-weight: 700;
      color: #94a3b8;
      user-select: none;
      transition: color 0.15s, background 0.15s;
      list-style: none;
    }}
    .admin-edit-summary:hover {{
      color: #38bdf8;
      background: rgba(30, 41, 59, 0.6);
    }}
    .admin-edit-summary::-webkit-details-marker,
    .admin-edit-summary::marker {{
      display: none !important;
    }}
    .admin-edit-summary-left {{
      display: flex;
      align-items: center;
      gap: 7px;
    }}
    .admin-edit-arrow {{
      font-size: 10px;
      color: #64748b;
      transition: transform 0.2s ease;
    }}
    .admin-edit-accordion[open] .admin-edit-arrow {{
      transform: rotate(180deg);
      color: #38bdf8;
    }}
    .admin-edit-body {{
      padding: 10px 10px 12px 10px;
      display: flex;
      flex-direction: column;
      gap: 10px;
      border-top: 1px solid #1e293b;
    }}

    /* ========================================= */
    /* ALIASES & LINKING STYLES (TASK 2)         */
    /* ========================================= */
    .alias-section {{
      background: rgba(15, 23, 42, 0.9);
      border: 1px solid #0284c7;
      border-radius: 8px;
      padding: 11px 12px;
    }}
    .alias-section-header {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 6px;
    }}
    .alias-section-header .detail-item-label {{
      color: #38bdf8;
      font-size: 11px;
    }}
    .alias-count-tag {{
      font-size: 10px;
      background: rgba(56, 189, 248, 0.15);
      color: #38bdf8;
      padding: 1px 6px;
      border-radius: 10px;
      font-weight: 700;
    }}
    .alias-chips-wrap {{
      display: flex;
      flex-wrap: wrap;
      gap: 5px;
      margin-bottom: 8px;
      min-height: 22px;
    }}
    .alias-chip {{
      background: #1e293b;
      border: 1px solid #475569;
      color: #f1f5f9;
      font-size: 11px;
      font-weight: 600;
      padding: 2px 7px;
      border-radius: 4px;
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }}
    .alias-chip-del {{
      background: transparent;
      border: none;
      color: #94a3b8;
      cursor: pointer;
      font-size: 12px;
      line-height: 1;
      padding: 0;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }}
    .alias-chip-del:hover {{
      color: #f87171;
    }}
    .alias-controls-box {{
      display: flex;
      flex-direction: column;
      gap: 6px;
      margin-top: 6px;
      border-top: 1px solid #1e293b;
      padding-top: 6px;
    }}
    .alias-add-row {{
      display: flex;
      gap: 6px;
    }}
    .alias-input {{
      flex: 1;
      background: #1e293b;
      border: 1px solid #334155;
      color: #ffffff;
      border-radius: 5px;
      padding: 5px 8px;
      font-size: 11px;
      outline: none;
    }}
    .alias-input:focus {{
      border-color: #38bdf8;
    }}
    .btn-alias-add {{
      background: #0284c7;
      color: white;
      border: none;
      border-radius: 5px;
      padding: 5px 9px;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      transition: background 0.15s;
      white-space: nowrap;
    }}
    .btn-alias-add:hover {{
      background: #0369a1;
    }}
    .alias-merge-row {{
      display: flex;
      gap: 6px;
    }}
    .merge-select {{
      flex: 1;
      background: #1e293b;
      border: 1px solid #334155;
      color: #cbd5e1;
      border-radius: 5px;
      padding: 5px 6px;
      font-size: 11px;
      outline: none;
    }}
    .btn-alias-merge {{
      background: #475569;
      color: white;
      border: none;
      border-radius: 5px;
      padding: 5px 9px;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      transition: background 0.15s;
      white-space: nowrap;
    }}
    .btn-alias-merge:hover {{
      background: #64748b;
    }}

    /* Editable GPS Coordinates Box */
    .edit-coord-box {{
      background: rgba(15, 23, 42, 0.85);
      border: 1px solid #3b82f6;
      border-radius: 8px;
      padding: 10px 12px;
      margin-top: 4px;
    }}
    .edit-coord-title {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 8px;
    }}
    .edit-coord-title span {{
      font-size: 11px;
      font-weight: 800;
      color: #93c5fd;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }}
    .coord-inputs-row {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      margin-bottom: 8px;
    }}
    .coord-field label {{
      display: block;
      font-size: 10px;
      font-weight: 600;
      color: #94a3b8;
      margin-bottom: 3px;
    }}
    .coord-input {{
      width: 100%;
      background: #1e293b;
      border: 1px solid #475569;
      color: #ffffff;
      border-radius: 5px;
      padding: 6px 8px;
      font-size: 12px;
      font-family: monospace;
      outline: none;
      transition: border-color 0.15s;
    }}
    .coord-input:focus {{
      border-color: #38bdf8;
    }}

    .coord-tools-row {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px;
      margin-bottom: 8px;
    }}
    .btn-coord-tool {{
      background: #1e293b;
      color: #cbd5e1;
      border: 1px solid #334155;
      padding: 6px;
      border-radius: 5px;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
      transition: all 0.15s;
    }}
    .btn-coord-tool:hover {{
      background: #334155;
      color: white;
    }}
    .btn-coord-tool.active {{
      background: #0284c7;
      color: white;
      border-color: #38bdf8;
      box-shadow: 0 0 8px rgba(56, 189, 248, 0.4);
    }}

    .coord-save-row {{
      display: flex;
      gap: 6px;
    }}
    .btn-coord-save {{
      flex: 2;
      background: #10b981;
      color: white;
      border: none;
      padding: 8px 12px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 800;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
      transition: background 0.15s;
    }}
    .btn-coord-save:hover {{
      background: #059669;
    }}
    .btn-coord-reset {{
      flex: 1;
      background: #1e293b;
      color: #94a3b8;
      border: 1px solid #334155;
      padding: 8px 8px;
      border-radius: 6px;
      font-size: 10px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s;
      text-align: center;
    }}
    .btn-coord-reset:hover {{
      color: white;
      border-color: #64748b;
    }}

    .detail-actions {{
      margin-top: 14px;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }}
    .btn-action-secondary {{
      background: #1e293b;
      color: #93c5fd;
      border: 1px solid #3b82f6;
      padding: 8px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 600;
      cursor: pointer;
      text-align: center;
      text-decoration: none;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      transition: background 0.15s;
    }}
    .btn-action-secondary:hover {{
      background: #1e3a8a;
      color: white;
    }}

    /* Custom Leaflet Marker Pins - FIXED SIZE & ANCHOR (ZERO HOVER JITTER & ZERO ZOOM DRIFT) */
    .leaflet-marker-icon.custom-marker,
    .custom-marker {{
      position: absolute !important;
      cursor: pointer;
      background: transparent !important;
      border: none !important;
    }}
    .marker-pin {{
      width: 26px;
      height: 26px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: bold;
      font-size: 11px;
      color: #ffffff;
      border: 2px solid #ffffff;
      box-shadow: 0 2px 8px rgba(0,0,0,0.6);
      transition: box-shadow 0.15s ease, border-color 0.15s ease;
      background-clip: padding-box;
    }}
    .marker-pin:hover {{
      box-shadow: 0 0 12px #ffffff, 0 2px 8px rgba(0,0,0,0.8);
    }}
    .marker-pin.pin-green {{
      background: #10b981;
    }}
    .marker-pin.pin-red {{
      background: #ef4444;
    }}
    .marker-pin.pin-gold {{
      background: #f59e0b;
      border-radius: 4px;
      transform: rotate(45deg);
    }}
    .marker-pin.pin-gold span {{
      transform: rotate(-45deg);
    }}
    
    /* When marker is being actively dragged */
    .custom-marker.is-being-dragged .marker-pin {{
      border-color: #38bdf8;
      box-shadow: 0 0 16px #38bdf8, 0 0 28px rgba(56, 189, 248, 0.8) !important;
      transform: scale(1.15);
    }}
    .custom-marker.has-custom-coord::after {{
      content: '';
      position: absolute;
      top: -3px;
      right: -3px;
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #38bdf8;
      border: 1px solid #0f172a;
    }}

    .marker-pulse {{
      position: absolute;
      top: -3px;
      left: -3px;
      right: -3px;
      bottom: -3px;
      border-radius: 50%;
      border: 2px solid rgba(239, 68, 68, 0.7);
      animation: markerPulse 2s infinite ease-out;
      pointer-events: none;
    }}
    @keyframes markerPulse {{
      0% {{ transform: scale(1); opacity: 0.9; }}
      100% {{ transform: scale(1.8); opacity: 0; }}
    }}

    /* Permanent Label Tag */
    .marker-label-tag {{
      position: absolute;
      top: 28px;
      left: 50%;
      transform: translateX(-50%);
      background: rgba(15, 23, 42, 0.92);
      border: 1px solid #334155;
      color: #f1f5f9;
      padding: 2px 6px;
      border-radius: 4px;
      font-size: 10px;
      font-weight: 700;
      white-space: nowrap;
      pointer-events: none;
      box-shadow: 0 2px 6px rgba(0,0,0,0.6);
      z-index: 10;
      display: none;
    }}
    body.show-labels .marker-label-tag {{
      display: block;
    }}

    /* Leaflet Tooltip Custom Styling */
    .leaflet-tooltip-pane .leaflet-tooltip.custom-tip {{
      background: rgba(15, 23, 42, 0.95);
      border: 1px solid #38bdf8;
      border-radius: 6px;
      color: #ffffff;
      padding: 4px 8px;
      font-size: 11px;
      font-weight: 700;
      box-shadow: 0 4px 12px rgba(0,0,0,0.6);
    }}
    .leaflet-tooltip-pane .leaflet-tooltip.custom-tip::before {{
      border-top-color: #38bdf8;
    }}

    /* Modal Overlay */
    .modal-backdrop {{
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      bottom: 0;
      background: rgba(0, 0, 0, 0.75);
      backdrop-filter: blur(4px);
      z-index: 3000;
      display: none;
      align-items: center;
      justify-content: center;
    }}
    .modal-backdrop.active {{
      display: flex;
    }}
    .modal-box {{
      background: #0f172a;
      border: 1px solid #334155;
      border-radius: 12px;
      width: 520px;
      max-width: 90vw;
      padding: 24px;
      box-shadow: 0 20px 40px rgba(0,0,0,0.8);
      display: flex;
      flex-direction: column;
      gap: 16px;
    }}
    .modal-box h2 {{
      font-size: 18px;
      font-weight: 800;
      color: #f8fafc;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}
    .modal-close {{
      background: transparent;
      border: none;
      color: #94a3b8;
      font-size: 18px;
      cursor: pointer;
    }}
    .modal-body {{
      font-size: 13px;
      color: #cbd5e1;
      line-height: 1.5;
    }}
    .modal-body ul {{
      margin: 10px 0 10px 20px;
    }}
    .modal-actions {{
      display: flex;
      flex-direction: column;
      gap: 8px;
      margin-top: 10px;
    }}
    .btn-modal-action {{
      background: #1e293b;
      border: 1px solid #334155;
      color: #f1f5f9;
      padding: 10px 14px;
      border-radius: 8px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 8px;
      transition: all 0.15s;
    }}
    .btn-modal-action:hover {{
      background: #334155;
      border-color: #64748b;
    }}
    .btn-modal-primary {{
      background: #2563eb;
      border-color: #3b82f6;
    }}
    .btn-modal-primary:hover {{
      background: #1d4ed8;
    }}
    .btn-modal-danger {{
      background: rgba(239, 68, 68, 0.1);
      border-color: rgba(239, 68, 68, 0.3);
      color: #f87171;
    }}
    .btn-modal-danger:hover {{
      background: rgba(239, 68, 68, 0.2);
    }}

    /* =================================================== */
    /* RESPONSIVE DESIGN: TABLET & GSM / SMARTPHONE        */
    /* =================================================== */

    /* Hamburger Menu Button (Mobile & Tablet) */
    .hamburger-btn {{
      display: none;
      width: 38px;
      height: 38px;
      background: #162032;
      border: 1.5px solid #475569;
      border-radius: 8px;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 5px;
      cursor: pointer;
      padding: 0;
      transition: all 0.2s ease;
      flex-shrink: 0;
      z-index: 1001;
    }}
    .hamburger-btn:hover, .hamburger-btn:active {{
      background: #25334d;
      border-color: #94a3b8;
    }}
    .hamburger-btn.active {{
      background: #2563eb;
      border-color: #93c5fd;
    }}
    .hamburger-line {{
      width: 18px;
      height: 2px;
      background: #ffffff;
      border-radius: 2px;
      transition: all 0.25s ease;
      transform-origin: center;
    }}
    .hamburger-btn.active .hamburger-line:nth-child(1) {{
      transform: translateY(7px) rotate(45deg);
      background: #ffffff;
    }}
    .hamburger-btn.active .hamburger-line:nth-child(2) {{
      opacity: 0;
      transform: scaleX(0);
    }}
    .hamburger-btn.active .hamburger-line:nth-child(3) {{
      transform: translateY(-7px) rotate(-45deg);
      background: #ffffff;
    }}

    /* Mobile Drawer Backdrop */
    .mobile-drawer-backdrop {{
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      bottom: 0;
      background: rgba(0, 0, 0, 0.65);
      backdrop-filter: blur(4px);
      -webkit-backdrop-filter: blur(4px);
      z-index: 3400;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.25s ease;
    }}
    .mobile-drawer-backdrop.active {{
      opacity: 1;
      pointer-events: auto;
    }}

    /* Mobile Drawer Panel */
    .mobile-menu-drawer {{
      position: fixed;
      top: 0;
      right: 0;
      bottom: 0;
      width: 320px;
      max-width: 86vw;
      background: #090d16;
      border-left: 2px solid #334155;
      box-shadow: -10px 0 35px rgba(0, 0, 0, 0.85);
      z-index: 3500;
      display: flex;
      flex-direction: column;
      transform: translateX(100%);
      transition: transform 0.28s cubic-bezier(0.16, 1, 0.3, 1);
    }}
    .mobile-menu-drawer.active {{
      transform: translateX(0);
    }}

    .drawer-header {{
      height: 56px;
      padding: 0 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 2px solid #334155;
      background: #0f172a;
      flex-shrink: 0;
    }}
    .drawer-brand {{
      display: flex;
      align-items: center;
      gap: 8px;
    }}
    .drawer-title {{
      font-size: 15px;
      font-weight: 900;
      color: #ffffff;
    }}
    .drawer-close-btn {{
      background: #1e293b;
      border: 1.5px solid #475569;
      color: #ffffff;
      width: 32px;
      height: 32px;
      border-radius: 6px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 18px;
      line-height: 1;
      transition: all 0.15s;
    }}
    .drawer-close-btn:hover {{
      background: #334155;
      color: #ffffff;
    }}

    .drawer-content {{
      flex: 1;
      overflow-y: auto;
      padding: 16px;
      display: flex;
      flex-direction: column;
      gap: 18px;
    }}
    .drawer-content::-webkit-scrollbar {{
      width: 4px;
    }}
    .drawer-content::-webkit-scrollbar-thumb {{
      background: #334155;
      border-radius: 2px;
    }}

    .drawer-section {{
      display: flex;
      flex-direction: column;
      gap: 8px;
    }}
    .drawer-section-title {{
      font-size: 10px;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.6px;
      color: #94a3b8;
      padding: 0 2px;
    }}

    /* Layer Switcher inside Drawer */
    .drawer-layer-toggle-group {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }}
    .drawer-layer-btn {{
      background: #162032;
      border: 1.5px solid #475569;
      color: #ffffff;
      padding: 10px 8px;
      border-radius: 8px;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 3px;
      transition: all 0.15s;
      text-align: center;
      font-family: inherit;
    }}
    .drawer-layer-btn:hover {{
      background: #25334d;
      color: #ffffff;
      border-color: #94a3b8;
    }}
    .drawer-layer-btn.active {{
      background: #2563eb;
      border-color: #93c5fd;
      color: #ffffff;
      box-shadow: 0 0 10px rgba(37, 99, 235, 0.35);
    }}
    .drawer-layer-icon {{
      font-size: 18px;
      line-height: 1;
    }}
    .drawer-layer-name {{
      font-size: 12px;
      font-weight: 700;
    }}
    .drawer-layer-sub {{
      font-size: 9.5px;
      color: #64748b;
    }}
    .drawer-layer-btn.active .drawer-layer-sub {{
      color: #93c5fd;
    }}

    /* Rail Toggle Row */
    .drawer-toggle-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      background: #162032;
      border: 1.5px solid #475569;
      border-radius: 8px;
      padding: 10px 12px;
      cursor: pointer;
      transition: all 0.15s;
      user-select: none;
    }}
    .drawer-toggle-row:hover {{
      background: #25334d;
      border-color: #94a3b8;
    }}
    .drawer-toggle-info {{
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    .drawer-toggle-icon {{
      font-size: 16px;
    }}
    .drawer-toggle-label {{
      font-size: 12px;
      font-weight: 700;
      color: #f1f5f9;
    }}
    .drawer-toggle-sub {{
      font-size: 10px;
      color: #94a3b8;
    }}
    .drawer-switch {{
      width: 38px;
      height: 22px;
      background: #334155;
      border-radius: 12px;
      position: relative;
      transition: background 0.2s ease;
      flex-shrink: 0;
    }}
    .drawer-switch.active {{
      background: #2563eb;
    }}
    .drawer-switch-thumb {{
      width: 16px;
      height: 16px;
      background: white;
      border-radius: 50%;
      position: absolute;
      top: 3px;
      left: 3px;
      transition: transform 0.2s ease;
      box-shadow: 0 1px 3px rgba(0,0,0,0.4);
    }}
    .drawer-switch.active .drawer-switch-thumb {{
      transform: translateX(16px);
    }}

    /* Hub Jump Grid inside Drawer */
    .drawer-hub-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px;
    }}
    .drawer-hub-btn {{
      background: #162032;
      border: 1.5px solid #475569;
      color: #ffffff;
      padding: 9px 10px;
      border-radius: 6px;
      font-size: 11.5px;
      font-weight: 800;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 6px;
      transition: all 0.15s;
      text-align: left;
      font-family: inherit;
    }}
    .drawer-hub-btn.full-width {{
      grid-column: span 2;
    }}
    .drawer-hub-btn:hover {{
      background: #25334d;
      color: white;
      border-color: #94a3b8;
    }}
    .drawer-hub-btn.active {{
      background: #2563eb;
      border-color: #93c5fd;
      color: white;
      box-shadow: 0 0 10px rgba(37, 99, 235, 0.45);
    }}

    /* Action Buttons in Drawer */
    .drawer-action-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      background: #162032;
      border: 1.5px solid #475569;
      border-radius: 8px;
      padding: 10px 12px;
      cursor: pointer;
      text-align: left;
      width: 100%;
      box-sizing: border-box;
      gap: 10px;
      transition: all 0.15s;
      color: #ffffff;
      font-family: inherit;
    }}
    .drawer-action-row:hover {{
      background: #25334d;
      border-color: #94a3b8;
    }}
    .drawer-action-left {{
      display: flex;
      align-items: center;
      gap: 10px;
      min-width: 0;
    }}
    .drawer-action-icon {{
      font-size: 16px;
      flex-shrink: 0;
    }}
    .drawer-action-text {{
      display: flex;
      flex-direction: column;
      gap: 2px;
      min-width: 0;
    }}
    .drawer-action-title {{
      font-size: 12px;
      font-weight: 800;
      color: #ffffff;
    }}
    .drawer-action-sub {{
      font-size: 10px;
      color: #cbd5e1;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}
    .drawer-action-badge {{
      background: rgba(245, 158, 11, 0.25);
      border: 1px solid #f59e0b;
      color: #fde047;
      font-size: 10px;
      font-weight: 800;
      padding: 2px 7px;
      border-radius: 10px;
      flex-shrink: 0;
    }}
    .drawer-chevron {{
      color: #94a3b8;
      font-size: 15px;
      font-weight: bold;
      flex-shrink: 0;
    }}

    /* Legend List in Drawer */
    .drawer-legend-list {{
      background: #131d31;
      border: 1.5px solid #334155;
      border-radius: 8px;
      padding: 10px 12px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }}
    .drawer-legend-item {{
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 11px;
      color: #ffffff;
      font-weight: 700;
    }}

    /* Drawer Footer */
    .drawer-footer {{
      margin-top: auto;
      padding-top: 10px;
      border-top: 1px solid #1e293b;
      text-align: center;
    }}
    .drawer-footer-title {{
      font-size: 11px;
      font-weight: 700;
      color: #64748b;
    }}
    .drawer-footer-sub {{
      font-size: 10px;
      color: #475569;
    }}

    /* Mobile Hub Carousel Bar (hidden on desktop & mobile when using hamburger) */
    .mobile-hub-bar {{
      display: none !important;
    }}

    /* Floating Mobile Navigation Pill (hidden on desktop) */
    .mobile-nav-pill {{
      display: none;
    }}

    .detail-handle {{
      display: none;
    }}

    /* Tablet breakpoint (769px - 1024px) */
    @media (max-width: 1024px) {{
      header {{
        height: 54px;
        padding: 0 14px;
        justify-content: space-between;
      }}
      .brand {{
        gap: 8px;
      }}
      .brand-titles h1 {{
        font-size: 15px;
      }}
      .header-center {{
        display: none !important;
      }}
      .header-right {{
        display: none !important;
      }}
      .mobile-hub-bar {{
        display: none !important;
      }}
      .hamburger-btn {{
        display: flex !important;
      }}
      .sidebar {{
        width: 320px;
      }}
      .detail-overlay {{
        width: 360px;
      }}
    }}

    /* Mobile / Smartphone breakpoint (<= 768px) */
    @media (max-width: 768px) {{
      header {{
        height: 52px;
        padding: 0 12px;
        justify-content: space-between;
      }}
      .brand {{
        gap: 8px;
      }}
      .app-logo {{
        font-size: 12px;
        padding: 4px 8px;
      }}
      .brand-titles h1 {{
        font-size: 14px;
      }}
      .header-center {{
        display: none !important;
      }}
      .header-right {{
        display: none !important;
      }}
      .mobile-hub-bar {{
        display: none !important;
      }}
      .hamburger-btn {{
        display: flex !important;
      }}

      /* Sidebar becomes full screen off-canvas */
      .sidebar {{
        position: absolute;
        top: 0;
        bottom: 0;
        left: 0;
        width: 100%;
        max-width: 100%;
        z-index: 1100;
        transform: translateX(-100%);
        transition: transform 0.25s ease;
        margin-right: 0;
      }}
      .sidebar.mobile-active {{
        transform: translateX(0);
      }}

      /* Detail Overlay becomes native Bottom Sheet */
      .detail-overlay {{
        top: auto !important;
        bottom: 0 !important;
        left: 0 !important;
        right: 0 !important;
        width: 100% !important;
        max-height: 80vh !important;
        border-radius: 20px 20px 0 0 !important;
        border: 1px solid #334155 !important;
        border-bottom: none !important;
        padding: 12px 16px 28px 16px !important;
        z-index: 2500 !important;
        box-shadow: 0 -12px 40px rgba(0, 0, 0, 0.85) !important;
      }}
      .detail-handle {{
        display: block;
        width: 44px;
        height: 5px;
        background: #475569;
        border-radius: 3px;
        margin: 0 auto 12px auto;
      }}

      /* Floating Bottom Navigation Pill */
      .mobile-nav-pill {{
        display: inline-flex !important;
        position: fixed !important;
        bottom: 18px !important;
        left: 50% !important;
        transform: translateX(-50%) !important;
        background: rgba(15, 23, 42, 0.98) !important;
        backdrop-filter: blur(12px) !important;
        border: 2px solid #475569 !important;
        border-radius: 30px !important;
        padding: 4px !important;
        z-index: 1500 !important;
        box-shadow: 0 12px 35px rgba(0, 0, 0, 0.85) !important;
        gap: 4px !important;
        white-space: nowrap !important;
      }}
      .mobile-nav-btn {{
        background: transparent;
        border: none;
        color: #cbd5e1;
        font-size: 13px;
        font-weight: 800;
        padding: 7px 16px;
        border-radius: 24px;
        cursor: pointer;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        gap: 6px;
        transition: all 0.2s;
        white-space: nowrap !important;
        line-height: 1;
      }}
      .mobile-nav-btn.active {{
        background: #2563eb;
        color: white;
        box-shadow: 0 2px 12px rgba(37, 99, 235, 0.6);
      }}
      .mob-pill-badge {{
        background: rgba(255, 255, 255, 0.25);
        color: white;
        font-size: 11px;
        font-weight: 800;
        padding: 2px 7px;
        border-radius: 12px;
        display: inline-block;
        line-height: 1.2;
      }}
      .mobile-nav-btn:not(.active) .mob-pill-badge {{
        background: #334155;
        color: #ffffff;
      }}

      /* Map controls & Legend position on phone */
      .map-legend {{
        bottom: 76px !important;
        left: 12px !important;
        max-width: calc(100vw - 24px) !important;
        z-index: 1200 !important;
        padding: 0 !important;
        background: rgba(15, 23, 42, 0.98) !important;
        box-shadow: 0 8px 24px rgba(0,0,0,0.7) !important;
        border: 2px solid #334155 !important;
        border-radius: 8px !important;
      }}
      .legend-header {{
        display: flex !important;
        align-items: center;
        justify-content: space-between;
        padding: 8px 12px;
        cursor: pointer;
        font-size: 11px;
        font-weight: 800;
        color: #ffffff;
        gap: 8px;
        user-select: none;
      }}
      .legend-header:hover {{
        color: #38bdf8;
      }}
      .legend-header-icon {{
        font-size: 9px;
        color: #cbd5e1;
        transition: transform 0.2s ease;
      }}
      .legend-body {{
        display: none !important;
        padding: 6px 12px 10px 12px;
        border-top: 1.5px solid #334155;
      }}
      .map-legend.open .legend-body {{
        display: flex !important;
      }}
      .map-legend.open .legend-header-icon {{
        transform: rotate(180deg);
      }}

      /* Zoom controls position on phone */
      .leaflet-control-zoom {{
        margin-bottom: 76px !important;
        margin-right: 12px !important;
      }}
      .leaflet-bottom.leaflet-right {{
        bottom: 0 !important;
      }}
      .leaflet-control-attribution {{
        position: fixed !important;
        bottom: 0 !important;
        right: 0 !important;
        font-size: 8px !important;
        max-width: 170px !important;
        white-space: nowrap !important;
        overflow: hidden !important;
        text-overflow: ellipsis !important;
        background: rgba(9, 13, 22, 0.85) !important;
        padding: 1px 6px !important;
        z-index: 400 !important;
      }}

      /* Action banner styling on mobile */
      .action-banner {{
        top: 10px !important;
        left: 50% !important;
        transform: translateX(-50%) !important;
        padding: 8px 12px !important;
        font-size: 11px !important;
        gap: 8px !important;
        max-width: 94vw !important;
        width: max-content !important;
        justify-content: space-between !important;
        flex-wrap: wrap !important;
        z-index: 2200 !important;
      }}
      .action-banner span {{
        line-height: 1.3;
      }}

      .modal-box {{
        width: 95vw !important;
        max-width: 95vw !important;
        padding: 18px !important;
      }}
    }}

    /* GSM / Smartphone Compact Header (<= 640px) */
    @media (max-width: 640px) {{
      header {{
        height: 50px;
        padding: 0 10px;
      }}
      .brand {{
        gap: 6px;
      }}
      .app-logo {{
        font-size: 11px;
        padding: 3px 6px;
        border-radius: 4px;
      }}
      .brand-titles h1 {{
        font-size: 14px;
        font-weight: 800;
      }}
    }}

    /* Compact Smartphones (<= 480px, e.g. iPhone standard / portrait) */
    @media (max-width: 480px) {{
      header {{
        height: 48px;
        padding: 0 10px;
      }}
      .brand-titles h1 {{
        font-size: 13px;
      }}
    }}

    /* Extra narrow screens (<= 380px, e.g. iPhone SE 1st gen, small Android) */
    @media (max-width: 380px) {{
      header {{
        padding: 0 8px;
        height: 46px;
      }}
      .brand-titles h1 {{
        font-size: 12px;
      }}
      .app-logo {{
        font-size: 10px;
        padding: 2px 5px;
      }}
      .hamburger-btn {{
        width: 34px;
        height: 34px;
      }}
    }}
    <!-- __BI_STYLES__ -->
  </style>
</head>
<body class="show-labels">

  <!-- Left Vertical Navigation Rail (Desktop) / Slim Top Bar (Mobile) -->
  <header class="app-rail">
    <div class="brand">
      <span class="app-logo" title="DB Cargo Belgium — BI Generator">BI</span>
      <span class="rail-region-pill" title="Area North-West: West- & Oost-Vlaanderen">NW</span>
      <div class="brand-titles">
        <h1>BI Generator</h1>
      </div>
    </div>

    <!-- Main Navigation (3 korte, bondige hoofdonderdelen) -->
    <div class="header-main-tabs">
      <button class="nav-tab-btn active" id="tabBtnMap" onclick="switchMainTab('map')" title="Kaart & locaties">
        <svg class="ui-ico" viewBox="0 0 24 24"><polygon points="1 6 1 22 8 18 16 22 23 18 23 2 16 6 8 2 1 6"></polygon><line x1="8" y1="2" x2="8" y2="18"></line><line x1="16" y1="6" x2="16" y2="22"></line></svg>
        <span class="tab-label">Kaart</span>
      </button>
      <button class="nav-tab-btn" id="tabBtnBi" onclick="switchMainTab('bi')" title="Bedieningsinstructies (BI)">
        <svg class="ui-ico" viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="8" y1="13" x2="16" y2="13"></line><line x1="8" y1="17" x2="13" y2="17"></line></svg>
        <span class="tab-label">BI's</span>
      </button>
      <button class="nav-tab-btn" id="tabBtnPpgi" onclick="switchMainTab('ppgi')" title="PPGI Upload & AI-vergelijking">
        <svg class="ui-ico" viewBox="0 0 24 24"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="17 8 12 3 7 8"></polyline><line x1="12" y1="3" x2="12" y2="15"></line></svg>
        <span class="tab-label">PPGI</span>
        <span class="tab-badge" id="ppgiBadgeCount" style="display:none;">0</span>
      </button>
    </div>

    <!-- Rail Footer Utilities (Cloud & AI Instellingen op 1 vaste plek) -->
    <div class="rail-footer-actions">
      <button class="rail-util-btn" onclick="openAiSettingsModal()" title="AI-instellingen (Gemini 4)">
        <svg class="ui-ico" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"></circle><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9c.26.6.85 1 1.51 1H21a2 2 0 0 1 0 4h-.09c-.66 0-1.25.4-1.51 1z"></path></svg>
      </button>
      <button class="rail-util-btn" onclick="openExportModal()" title="Coördinaten & Cloud-sync">
        <svg class="ui-ico" viewBox="0 0 24 24"><path d="M18 10h-1.26A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z"></path></svg>
      </button>
    </div>

    <!-- Hamburger Menu Button (Mobile & Tablet) -->
    <button class="hamburger-btn" id="hamburgerBtn" onclick="toggleMobileMenu()" aria-label="Menu" title="Menu openen">
      <span class="hamburger-line"></span>
      <span class="hamburger-line"></span>
      <span class="hamburger-line"></span>
    </button>
  </header>

  <!-- Mobile Hub Jump Bar (fallback) -->
  <div class="mobile-hub-bar" id="mobileHubBar">
    <button class="hub-btn hub-btn-gps" onclick="locateUserPosition()">🎯 Mijn Locatie</button>
    <button class="hub-btn active" data-hub="all" onclick="zoomToHub('all', this)">🌐 Alles</button>
    <button class="hub-btn" data-hub="gent_zeehaven" onclick="zoomToHub('gent_zeehaven', this)">⚓ Gent-Zeehaven</button>
    <button class="hub-btn" data-hub="ovl_overig" onclick="zoomToHub('ovl_overig', this)">🚂 OVL Overig</button>
    <button class="hub-btn" data-hub="zeebrugge" onclick="zoomToHub('zeebrugge', this)">⚓ Zeebrugge</button>
    <button class="hub-btn" data-hub="oostende" onclick="zoomToHub('oostende', this)">🚢 Oostende</button>
    <button class="hub-btn" data-hub="brugge" onclick="zoomToHub('brugge', this)">🏰 Brugge</button>
    <button class="hub-btn" data-hub="kortrijk" onclick="zoomToHub('kortrijk', this)">🏭 Kortrijk</button>
  </div>

  <!-- Mobile Navigation Drawer Overlay & Backdrop -->
  <div class="mobile-drawer-backdrop" id="mobileDrawerBackdrop" onclick="closeMobileMenu()"></div>
  <div class="mobile-menu-drawer" id="mobileMenuDrawer">
    <div class="drawer-header">
      <div class="drawer-brand">
        <span class="app-logo">BI</span>
        <span class="drawer-title">Menu</span>
      </div>
      <button class="drawer-close-btn" onclick="closeMobileMenu()" aria-label="Sluit menu">&times;</button>
    </div>

    <div class="drawer-content">
      <!-- Sectie 0: Hoofdweergave Switcher -->
      <div class="drawer-section">
        <div class="drawer-section-title">HOOFDWEERGAVE</div>
        <div class="drawer-view-selector">
          <button class="drawer-tab-btn active" id="mobTabMap" onclick="switchMainTab('map'); closeMobileMenu();">
            <span>🗺️ Kaart & Bedieningen</span>
            <span class="drawer-chevron">›</span>
          </button>
          <button class="drawer-tab-btn" id="mobTabBi" onclick="switchMainTab('bi'); closeMobileMenu();">
            <span>📄 BI Generator & PDF Export</span>
            <span class="drawer-chevron">›</span>
          </button>
          <button class="drawer-tab-btn" id="mobTabPpgi" onclick="switchMainTab('ppgi'); closeMobileMenu();">
            <span>🔍 PPGI Vergelijker (5 Voorstellen)</span>
            <span class="drawer-chevron">›</span>
          </button>
        </div>
      </div>

      <!-- Sectie 1: Kaartlagen & Weergave -->
      <div class="drawer-section">
        <div class="drawer-section-title">KAARTWEERGAVE & INFRASTRUCTUUR</div>
        <div class="drawer-layer-toggle-group">
          <button class="drawer-layer-btn active" id="mobBtnLayerSat" onclick="setBaseLayer('sat'); closeMobileMenu();">
            <span class="drawer-layer-icon">🛰️</span>
            <span class="drawer-layer-name">Satelliet</span>
            <span class="drawer-layer-sub">Esri Clarity</span>
          </button>
          <button class="drawer-layer-btn" id="mobBtnLayerStreet" onclick="setBaseLayer('street'); closeMobileMenu();">
            <span class="drawer-layer-icon">🗺️</span>
            <span class="drawer-layer-name">Stratenkaart</span>
            <span class="drawer-layer-sub">OpenStreetMap</span>
          </button>
        </div>

        <div class="drawer-toggle-row" onclick="toggleRailLayer()">
          <div class="drawer-toggle-info">
            <span class="drawer-toggle-icon">🚆</span>
            <div>
              <div class="drawer-toggle-label">Spoorlijnen Tonen</div>
              <div class="drawer-toggle-sub">OpenRailwayMap overlay</div>
            </div>
          </div>
          <div class="drawer-switch active" id="mobSwitchRail">
            <div class="drawer-switch-thumb"></div>
          </div>
        </div>
      </div>

      <!-- Sectie 2: Snelle Hub Sprongen -->
      <div class="drawer-section">
        <div class="drawer-section-title">SNEL NAAR HUB / ZONE</div>
        <div class="drawer-hub-grid">
          <button class="drawer-hub-btn full-width active" data-hub="all" onclick="zoomToHub('all', this); closeMobileMenu();">
            <span>🌐</span> Alles (WVL + OVL)
          </button>
          <button class="drawer-hub-btn" data-hub="gent_zeehaven" onclick="zoomToHub('gent_zeehaven', this); closeMobileMenu();">
            <span>⚓</span> Gent-Zeehaven
          </button>
          <button class="drawer-hub-btn" data-hub="ovl_overig" onclick="zoomToHub('ovl_overig', this); closeMobileMenu();">
            <span>🚂</span> OVL Overig
          </button>
          <button class="drawer-hub-btn" data-hub="zeebrugge" onclick="zoomToHub('zeebrugge', this); closeMobileMenu();">
            <span>⚓</span> Zeebrugge Haven
          </button>
          <button class="drawer-hub-btn" data-hub="oostende" onclick="zoomToHub('oostende', this); closeMobileMenu();">
            <span>🚢</span> Oostende Haven
          </button>
          <button class="drawer-hub-btn" data-hub="brugge" onclick="zoomToHub('brugge', this); closeMobileMenu();">
            <span>🏰</span> Brugge Station
          </button>
          <button class="drawer-hub-btn" data-hub="kortrijk" onclick="zoomToHub('kortrijk', this); closeMobileMenu();">
            <span>🏭</span> Kortrijk Zone
          </button>
        </div>
      </div>

      <!-- Sectie 3: Beheer & Functies -->
      <div class="drawer-section">
        <div class="drawer-section-title">BEHEER & FUNCTIES</div>
        <button class="drawer-action-row" onclick="closeMobileMenu(); locateUserPosition();" style="border-left: 3px solid #3b82f6;">
          <div class="drawer-action-left">
            <span class="drawer-action-icon" style="background:#1d4ed8; color:white; border-radius:6px;">🎯</span>
            <div class="drawer-action-text">
              <span class="drawer-action-title">Mijn GPS-locatie bepalen</span>
              <span class="drawer-action-sub">Toon direct de dichtstbijzijnde bundels</span>
            </div>
          </div>
          <span class="drawer-chevron">›</span>
        </button>
        <button class="drawer-action-row" onclick="closeMobileMenu(); openExportModal();">
          <div class="drawer-action-left">
            <span class="drawer-action-icon">💾</span>
            <div class="drawer-action-text">
              <span class="drawer-action-title">Coördinaten & Back-up</span>
              <span class="drawer-action-sub">Exporteren, overdragen of downloaden</span>
            </div>
          </div>
          <span class="drawer-action-badge" id="mobCustomBadge" style="display:none;">0</span>
        </button>

        <button class="drawer-action-row" onclick="closeMobileMenu(); openSupabaseModal();">
          <div class="drawer-action-left">
            <span class="drawer-action-icon">☁️</span>
            <div class="drawer-action-text">
              <span class="drawer-action-title">Cloud Synchronisatie</span>
              <span class="drawer-action-sub" id="mobCloudStatus">Lokale browser opslag</span>
            </div>
          </div>
          <span class="sync-dot" id="mobSyncDot"></span>
        </button>

        <button class="drawer-action-row" onclick="closeMobileMenu(); installApp();">
          <div class="drawer-action-left">
            <span class="drawer-action-icon">📲</span>
            <div class="drawer-action-text">
              <span class="drawer-action-title">Webapp Installeren (PWA)</span>
              <span class="drawer-action-sub">Installeer op smartphone of tablet</span>
            </div>
          </div>
          <span class="drawer-chevron">›</span>
        </button>
      </div>

      <!-- Sectie 4: Legende -->
      <div class="drawer-section">
        <div class="drawer-section-title">LEGENDE OVERZICHT</div>
        <div class="drawer-legend-list">
          <div class="drawer-legend-item">
            <div class="legend-dot green">✓</div>
            <span>Reeds een BI beschikbaar</span>
          </div>
          <div class="drawer-legend-item">
            <div class="legend-dot red">!</div>
            <span>Nog GEEN BI beschikbaar</span>
          </div>
          <div class="drawer-legend-item">
            <div class="legend-dot gold">◆</div>
            <span>Infrabel Moederbundels</span>
          </div>
          <div class="drawer-legend-item">
            <div class="legend-line"></div>
            <span>OpenRailwayMap spoorlijnen</span>
          </div>
        </div>
      </div>

      <!-- Drawer Footer -->
      <div class="drawer-footer">
        <div class="drawer-footer-title">BI Generator v2.0</div>
        <div class="drawer-footer-sub">{len(locations)} Bedieningen & {len(bundels)} Vormingsbundels</div>
      </div>
    </div>
  </div>

  <!-- Main Container -->
  <div class="main-container">
    
    <!-- View 1: Leaflet Map & Sidebar Container -->
    <div id="mapView">
    
    <!-- Floating Drag Action Banner -->
    <div class="action-banner" id="actionBanner">
      <span id="actionBannerText">📍 Sleep de marker naar het gewenste spoor op de satelliet en klik op <strong>'Positie Opslaan'</strong>.</span>
      <button class="action-banner-btn" id="actionBannerSaveBtn" onclick="saveCurrentCoords()">💾 Nu Opslaan</button>
      <button class="action-banner-cancel" onclick="cancelInteractiveTool()">Annuleren</button>
    </div>

    <!-- Toast Notification -->
    <div class="toast-notification" id="toastNotification">
      <span id="toastIcon">✓</span>
      <span id="toastMessage">Actie voltooid</span>
    </div>

    <!-- Sidebar: Search & Filterable List -->
    <aside class="sidebar" id="sidebar">
      <div class="sidebar-header">
        <div class="search-input-wrap">
          <svg class="search-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
          <input type="text" id="searchInput" class="search-input" placeholder="Zoek locatie of spoor..." oninput="handleFilter()" />
        </div>
        <div class="filter-tabs">
          <button class="filter-chip active" id="filterAll" onclick="setFilter('all', this)">Alle</button>
          <button class="filter-chip chip-green" id="filterBiYes" onclick="setFilter('bi-yes', this)"><span class="sdot sdot-green"></span>BI</button>
          <button class="filter-chip chip-red" id="filterBiNo" onclick="setFilter('bi-no', this)"><span class="sdot sdot-red"></span>Geen BI</button>
          <button class="filter-chip chip-gold" id="filterBundels" onclick="setFilter('bundel', this)"><span class="sdot sdot-amber"></span>Bundels</button>
          <button class="filter-chip chip-gps" id="filterGps" onclick="toggleGpsSort(this)" title="Sorteer op GPS-afstand">Dichtbij</button>
        </div>
      </div>

      <div class="sidebar-stats">
        <span id="resultCount">Laden...</span>
        <span>WVL &amp; OVL</span>
      </div>

      <div class="locations-list" id="locationsList">
        <!-- Rendered via JS -->
      </div>
    </aside>

    <!-- Sidebar Toggle -->
    <button class="sidebar-toggle" onclick="toggleSidebar()" title="Toggle lijst">
      <svg id="toggleIcon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="15 18 9 12 15 6"></polyline></svg>
    </button>

    <!-- Floating GPS Locate Button on Map -->
    <button class="btn-map-gps" id="btnMapGps" onclick="locateUserPosition()" title="Mijn GPS-locatie bepalen (vind direct de bundels op jouw locatie)" aria-label="Mijn GPS-locatie">
      <svg class="ui-ico" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"></circle><path d="M12 2v4M12 18v4M2 12h4M18 12h4"></path></svg>
    </button>

    <!-- Floating Nearby Bundels & Bedieningen Card -->
    <div class="gps-nearby-card" id="gpsNearbyCard" style="display:none;">
      <div class="gps-nearby-header">
        <div class="gps-nearby-title">
          <span class="gps-live-dot"></span>
          <span id="gpsNearbyTitleText">GPS-locatie actief</span>
          <span class="gps-accuracy-badge" id="gpsAccuracyBadge">±15m</span>
        </div>
        <div class="gps-nearby-actions">
          <button class="gps-btn-icon" onclick="locateUserPosition()" title="GPS positie verversen">🔄</button>
          <button class="gps-btn-icon" onclick="closeGpsNearbyCard()" title="Sluiten">&times;</button>
        </div>
      </div>
      <div class="gps-nearby-sub">Dichtstbijzijnde Infrabel bundels & bedieningen op jouw locatie:</div>
      <div class="gps-nearby-list" id="gpsNearbyList"></div>
    </div>

    <!-- Floating Zone Switcher (Map Only) -->
    <div class="header-center map-float-zones">
      <button class="hub-btn active" data-hub="all" onclick="zoomToHub('all', this)">Alles</button>
      <button class="hub-btn" data-hub="gent_zeehaven" onclick="zoomToHub('gent_zeehaven', this)">Gent-Zeehaven</button>
      <button class="hub-btn" data-hub="ovl_overig" onclick="zoomToHub('ovl_overig', this)">OVL Overig</button>
      <button class="hub-btn" data-hub="zeebrugge" onclick="zoomToHub('zeebrugge', this)">Zeebrugge</button>
      <button class="hub-btn" data-hub="brugge" onclick="zoomToHub('brugge', this)">Brugge</button>
      <button class="hub-btn" data-hub="oostende" onclick="zoomToHub('oostende', this)">Oostende</button>
      <button class="hub-btn" data-hub="kortrijk" onclick="zoomToHub('kortrijk', this)">Kortrijk</button>
      <button class="hub-btn hub-btn-gps" id="headerGpsBtn" onclick="locateUserPosition()" title="Mijn GPS-locatie">Dichtbij</button>
    </div>

    <!-- Floating Map Layer Controls (Bottom Right) -->
    <div class="header-right map-float-layers">
      <div class="layer-selector">
        <button class="layer-opt active" id="btnLayerSat" onclick="setBaseLayer('sat')">Satelliet</button>
        <button class="layer-opt" id="btnLayerStreet" onclick="setBaseLayer('street')">Kaart</button>
      </div>
      <button class="btn-header-action active" id="btnLayerRail" onclick="toggleRailLayer()">Sporen</button>
      <button class="btn-header-action" id="btnInstallPwa" onclick="installApp()" style="display:none;">App</button>
    </div>

    <!-- Leaflet Map Container -->
    <div id="map"></div>

    <!-- Map Legend -->
    <div class="map-legend" id="mapLegend">
      <div class="legend-header" id="legendHeader" onclick="toggleMobLegend()">
        <span class="legend-header-title">ℹ️ Legende</span>
        <span class="legend-header-icon" id="legendHeaderIcon">▲</span>
      </div>
      <div class="legend-body" id="legendBody">
        <div class="legend-row">
          <div class="legend-dot green">✓</div>
          <span id="legBiYesText">Reeds een BI</span>
        </div>
        <div class="legend-row">
          <div class="legend-dot red">!</div>
          <span id="legBiNoText">Nog GEEN BI</span>
        </div>
        <div class="legend-row">
          <div class="legend-dot gold">◆</div>
          <span>Infrabel Moederbundels</span>
        </div>
        <div class="legend-row" id="railLegendRow" style="display: flex;">
          <div class="legend-line"></div>
          <span>OpenRailwayMap spoorlijnen</span>
        </div>
      </div>
    </div>

    <!-- Floating Detail Card -->
    <div class="detail-overlay" id="detailOverlay">
      <div class="detail-handle"></div>
      <button class="detail-close" onclick="closeDetail()">&times;</button>
      <div class="detail-header">
        <div id="detailStatusPill" class="detail-status-pill badge-bi-yes">✓ BI BESCHIKBAAR</div>
        <h2 id="detailTitle" class="detail-title">Locatie</h2>
        <div id="detailSubtitle" class="detail-subtitle">Zone info</div>
      </div>

      <div class="detail-grid">
        <div class="detail-item">
          <div class="detail-item-label">Moederbundel (Infrabel)</div>
          <div id="detailMoederbundel" class="detail-item-val">-</div>
        </div>
        <div class="detail-item" id="detailTrackOverviewSection">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">
            <div class="detail-item-label" style="margin-bottom:0;">Sporen & Helling</div>
            <span id="detailGradientBadge" class="gradient-badge badge-gradient-ok">0-1 mm/m (vlak)</span>
          </div>
          <div id="detailHellingAlert" class="detail-helling-alert" style="display:none;"></div>
          <div id="detailSporen" class="detail-item-val" style="margin-bottom:6px;">-</div>
          <div id="detailTrackMiniContainer"></div>
        </div>
        <div class="detail-item">
          <div class="detail-item-label">Adres & Toegangsweg</div>
          <div id="detailAdres" class="detail-item-val">-</div>
        </div>
        <div class="detail-item">
          <div class="detail-item-label">Beveiliging & Wissels</div>
          <div id="detailBeveiliging" class="detail-item-val">-</div>
        </div>
        <div class="detail-item">
          <div class="detail-item-label">PPGI Bronreferentie</div>
          <div id="detailPpgi" class="detail-item-val">-</div>
        </div>
      </div>

      <div class="detail-actions">
        <button id="btnOpenBiFromDetail" class="btn-action-primary" onclick="openBiForActiveLocation()" style="margin-bottom:8px; width:100%; justify-content:center; background:#2563eb; color:white; border:1px solid #3b82f6; padding:10px 14px; border-radius:6px; font-weight:800; cursor:pointer; display:flex; align-items:center; gap:8px;">
          Open BI
        </button>
        <a id="detailNavBtn" href="#" target="_blank" class="btn-action-secondary">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="3 11 22 2 13 21 11 13 3 11"></polygon></svg>
          Google Maps
        </a>
      </div>

      <!-- GEAVANCEERD BEHEER: BI'S KOPPELEN & GPS AANPASSEN (STANDAARD VERBORGEN ONDERAAN) -->
      <details class="admin-edit-accordion" id="adminEditAccordion" ontoggle="if(this.open){{ setTimeout(() => {{ this.scrollIntoView({{ behavior: 'smooth', block: 'nearest' }}); }}, 40); }}">
        <summary class="admin-edit-summary">
          <div class="admin-edit-summary-left">
            <span>Beheer & GPS</span>
          </div>
          <span class="admin-edit-arrow">▾</span>
        </summary>
        <div class="admin-edit-body">
          <!-- SECTION: Gekoppelde Benamingen & Aliassen -->
          <div class="detail-item alias-section" id="detailAliasSection">
            <div class="alias-section-header">
              <div class="detail-item-label">🔗 Gekoppelde Benamingen (1 BI voor allen)</div>
              <span class="alias-count-tag" id="detailAliasCount">0 synoniemen</span>
            </div>
            <div id="detailAliasesContainer" class="alias-chips-wrap">
              <!-- Chips rendered dynamically -->
            </div>
            <div class="alias-controls-box">
              <div class="alias-add-row">
                <input type="text" id="newAliasInput" class="alias-input" placeholder="Voeg synoniem toe (bijv. SA ECS 1)..." onkeydown="if(event.key==='Enter') addCurrentAlias()" />
                <button class="btn-alias-add" onclick="addCurrentAlias()">+ Voeg toe</button>
              </div>
              <div class="alias-merge-row">
                <select id="mergeLocationSelect" class="merge-select">
                  <option value="">-- Koppel met andere bediening --</option>
                </select>
                <button class="btn-alias-merge" onclick="mergeSelectedLocation()">🔗 Koppel</button>
              </div>
            </div>
          </div>

          <!-- Editable GPS Coordinates Box -->
          <div class="edit-coord-box">
            <div class="edit-coord-title">
              <span>📍 GPS Coördinaten (Aanpasbaar)</span>
              <span id="coordCustomBadge" class="badge-custom-coord" style="display:none;">HANDMATIG AANGEPAST</span>
            </div>
            
            <div class="coord-inputs-row">
              <div class="coord-field">
                <label>Breedtegraad (Lat):</label>
                <input type="number" step="0.000001" id="editLat" class="coord-input" onchange="onManualCoordInputChange()" />
              </div>
              <div class="coord-field">
                <label>Lengtegraad (Lng):</label>
                <input type="number" step="0.000001" id="editLng" class="coord-input" onchange="onManualCoordInputChange()" />
              </div>
            </div>

            <div class="coord-tools-row">
              <button id="btnDragMarker" class="btn-coord-tool" onclick="toggleDragCurrentMarker()">
                <span>🎯</span> <span id="btnDragText">Marker Verslepen</span>
              </button>
              <button id="btnPickPoint" class="btn-coord-tool" onclick="togglePickPoint()">
                <span>📍</span> <span id="btnPickText">Prikken op Kaart</span>
              </button>
            </div>

            <div class="coord-save-row">
              <button class="btn-coord-save" onclick="saveCurrentCoords()">
                <span>💾</span> Positie Opslaan
              </button>
              <button id="btnResetCoords" class="btn-coord-reset" onclick="resetCurrentCoords()" title="Herstel de fabrieksinstelling van dit item">
                Herstel Origineel
              </button>
            </div>
          </div>
        </div>
      </details>
    </div>

    </div><!-- End #mapView -->

    <!-- __BI_HTML_MARKUP__ -->

  </div><!-- End .main-container -->

  <!-- Modal: Export & Coördinaten Beheer -->
  <div class="modal-backdrop" id="exportModal">
    <div class="modal-box">
      <h2>
        <span>💾 Coördinaten Beheer & Back-up</span>
        <button class="modal-close" onclick="closeExportModal()">&times;</button>
      </h2>
      <div class="modal-body">
        <p>Alle handmatig verplaatste GPS coördinaten en gekoppelde synoniemen worden <strong>automatisch bewaard</strong> in je browser (LocalStorage). Zelfs na herladen blijven al je aanpassingen behouden.</p>
        <div style="margin: 12px 0; background: #1e293b; padding: 10px 14px; border-radius: 6px; border: 1px solid #334155;">
          <strong>Huidige status:</strong> <span id="modalCustomCount">0</span> locaties handmatig aangepast.
        </div>
        <p>Gebruik onderstaande knoppen om je gegevens te exporteren of over te dragen naar GitHub:</p>
      </div>
      <div class="modal-actions">
        <button class="btn-modal-action btn-modal-primary" onclick="uploadLocalDataToSupabase()" id="btnSyncLocalToCloudExport" style="background:#0284c7; border-color:#38bdf8;">
          ☁️ Upload Lokale Aanpassingen (LocalStorage) naar Supabase Cloud
        </button>
        <button class="btn-modal-action" onclick="downloadUpdatedJson()">
          📥 Download bijgewerkte 'locs_gps.json' (inclusief aliassen)
        </button>
        <button class="btn-modal-action" onclick="downloadUpdatedHtml()">
          📄 Download complete 'kaart_bedieningen.html'
        </button>
        <button class="btn-modal-action" onclick="copyModifiedCoordsToClipboard()">
          📋 Kopieer gewijzigde coördinaten naar klembord
        </button>
        <button class="btn-modal-action btn-modal-danger" onclick="resetAllOverrides()">
          ⚠️ Wis alle handmatige aanpassingen (Herstel fabrieksinstellingen)
        </button>
      </div>
    </div>
  </div>

  <!-- Modal: Supabase Cloud Instellingen -->
  <div class="modal-backdrop" id="supabaseModal">
    <div class="modal-box" style="width: 580px;">
      <h2>
        <span>☁️ Realtime Cloud Synchronisatie (Supabase)</span>
        <button class="modal-close" onclick="closeSupabaseModal()">&times;</button>
      </h2>
      <div class="modal-body">
        <p>Verbind deze app met je gratis <strong>Supabase (PostgreSQL)</strong> database om wijzigingen in coördinaten en aliassen <strong>automatisch en realtime</strong> te delen met al je collega's.</p>

        <div style="margin: 14px 0; background: #1e293b; padding: 12px 14px; border-radius: 8px; border: 1px solid #334155; display: flex; align-items: center; justify-content: space-between;">
          <div>
            <strong>Status:</strong> <span id="supabaseModalStatusText">Niet verbonden (Lokale browser opslag)</span>
          </div>
          <span class="sync-dot" id="supabaseModalStatusDot"></span>
        </div>

        <div class="modal-input-group">
          <label>Supabase Project URL</label>
          <input type="text" id="supabaseUrlInput" placeholder="https://xyzcompany.supabase.co" spellcheck="false" />
        </div>

        <div class="modal-input-group">
          <label>Supabase Anon Public API Key</label>
          <input type="password" id="supabaseAnonKeyInput" placeholder="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." spellcheck="false" />
        </div>

        <div style="margin-top: 10px; font-size: 12px; color: #94a3b8; background: rgba(15, 23, 42, 0.6); padding: 10px 12px; border-radius: 6px; border: 1px dashed #334155;">
          💡 <strong>Tip voor team-samenwerking:</strong> Je kunt deze twee gegevens ook eenmalig invullen in het bestand <code>config.js</code> in je GitHub repository. Dan is elke collega die de site opent direct en automatisch verbonden!
        </div>
      </div>

      <div class="modal-actions">
        <button class="btn-modal-action btn-modal-primary" onclick="saveSupabaseSettings()">
          🔗 Verbinding Testen & Opslaan
        </button>
        <button class="btn-modal-action" onclick="uploadLocalDataToSupabase()" id="btnUploadLocalToCloud" style="background: rgba(56, 189, 248, 0.15); border-color: #38bdf8; color: #38bdf8;">
          📤 Upload Lokale Aanpassingen (LocalStorage) naar Supabase
        </button>
        <button class="btn-modal-action" onclick="copySqlSetupScript()">
          📋 Kopieer SQL Setup Script (voor Supabase SQL Editor)
        </button>
        <a href="supabase_setup.sql" download class="btn-modal-action" style="text-decoration:none; justify-content:center;">
          📥 Download 'supabase_setup.sql'
        </a>
        <button class="btn-modal-action btn-modal-danger" id="btnDisconnectSupabase" onclick="disconnectSupabase()" style="display:none;">
          🔌 Ontkoppel Cloud (Terug naar lokaal)
        </button>
      </div>
    </div>
  </div>

  <!-- Floating Mobile Navigation Pill (Kaart, Lijst, BI, PPGI) -->
  <div class="mobile-nav-pill" id="mobileNavPill">
    <button class="mobile-nav-btn active" id="btnMobMap" onclick="switchMainTab('map'); setMobileView('map');">
      <span>🗺️ Kaart</span>
    </button>
    <button class="mobile-nav-btn" id="btnMobList" onclick="switchMainTab('map'); setMobileView('list');">
      <span>📋 Lijst</span>
      <span class="mob-pill-badge" id="mobCount">39</span>
    </button>
    <button class="mobile-nav-btn" id="btnMobBi" onclick="switchMainTab('bi');">
      <span>📄 BI Doc</span>
    </button>
    <button class="mobile-nav-btn" id="btnMobPpgi" onclick="switchMainTab('ppgi');">
      <span>🔍 PPGI</span>
    </button>
  </div>

  <!-- Modal: PWA Installatie Gids -->
  <div class="modal-backdrop" id="installGuideModal">
    <div class="modal-box" style="width: 480px;">
      <h2>
        <span>📲 BI Generator App Installeren</span>
        <button class="modal-close" onclick="closeInstallModal()">&times;</button>
      </h2>
      <div class="modal-body" id="installModalBody">
      </div>
      <div class="modal-actions" id="installModalActions">
        <button class="btn-modal-action btn-modal-primary" id="btnTriggerNativeInstall" onclick="triggerNativeInstall()" style="display:none;">
          📲 Nu Installeren
        </button>
        <button class="btn-modal-action" onclick="closeInstallModal()">
          Begrepen / Sluiten
        </button>
      </div>
    </div>
  </div>

  <!-- Modal: GPS Fallback / Simulator -->
  <div class="modal-backdrop" id="gpsFallbackModal">
    <div class="modal-box" style="width: 480px;">
      <h2>
        <span>🎯 GPS-locatie bepalen / simuleren</span>
        <button class="modal-close" onclick="closeGpsModal()">&times;</button>
      </h2>
      <div class="modal-body" style="padding:16px;">
        <p style="font-size:13px; color:#cbd5e1; margin-bottom:14px; line-height:1.5;">
          Er kon geen live GPS-signaal van de browser ontvangen worden (bijvoorbeeld door browserpermissies of desktop-pc). Kies hieronder een rangeerstation of bundel om de GPS-detectie direct te testen:
        </p>
        <div class="gps-quick-pick-grid">
          <button class="gps-pick-btn" onclick="simulateGpsPosition(50.823, 3.264, 'Kortrijk Vorming (L75)')">
            <span>🏭</span>
            <div><strong>Kortrijk Vorming</strong><br/><small style="color:#94a3b8;">Lijn 75 • Bundels A, B, C, D</small></div>
          </button>
          <button class="gps-pick-btn" onclick="simulateGpsPosition(51.3125, 3.2255, 'Zeebrugge Ramskapelle')">
            <span>⚓</span>
            <div><strong>Zeebrugge Ramskapelle</strong><br/><small style="color:#94a3b8;">Sporen 881-897 (Zuidelijk Insteekdok)</small></div>
          </button>
          <button class="gps-pick-btn" onclick="simulateGpsPosition(51.2926, 3.2285, 'Zeebrugge Pelikaan')">
            <span>🚢</span>
            <div><strong>Zeebrugge Pelikaan</strong><br/><small style="color:#94a3b8;">Sporen 861-875 (Zuidelijk Insteekdok)</small></div>
          </button>
          <button class="gps-pick-btn" onclick="simulateGpsPosition(51.194, 3.221, 'Station Brugge / Bundel U')">
            <span>🏰</span>
            <div><strong>Station Brugge / Bundel U</strong><br/><small style="color:#94a3b8;">Centrale as L50A/L66</small></div>
          </button>
          <button class="gps-pick-btn" onclick="simulateGpsPosition(51.222, 2.946, 'Oostende Vorming')">
            <span>🌊</span>
            <div><strong>Oostende Vorming</strong><br/><small style="color:#94a3b8;">Achterhaven Oostende</small></div>
          </button>
        </div>
      </div>
      <div class="modal-actions">
        <button class="btn-modal-action" onclick="closeGpsModal()">Sluiten</button>
      </div>
    </div>
  </div>

  <!-- Leaflet JS, Supabase JS & PDF.js -->
  <script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js"></script>
  <script src="config.js"></script>
  <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>

  <script>
    // Embedded Base Data
    const rawLocations = {json.dumps(locations, ensure_ascii=False)};
    const rawBundels = {json.dumps(bundels, ensure_ascii=False)};


    // Local Storage Keys
    const STORAGE_KEY = 'db_cargo_saved_coords_v1';
    const STORAGE_ALIASES_KEY = 'db_cargo_saved_aliases_v1';
    const STORAGE_MERGED_KEY = 'db_cargo_saved_merged_v1';

    // Hub extents
    const HUB_COORDS = {{
      'all': {{ center: [51.08, 3.52], zoom: 9 }},
      'wvl': {{ center: [51.15, 3.12], zoom: 10 }},
      'ovl': {{ center: [51.05, 3.82], zoom: 10 }},
      'gent_zeehaven': {{ center: [51.125, 3.765], zoom: 12 }},
      'ovl_overig': {{ center: [50.96, 3.88], zoom: 10 }},
      'zeebrugge': {{ center: [51.325, 3.21], zoom: 13 }},
      'oostende': {{ center: [51.215, 3.00], zoom: 13 }},
      'brugge': {{ center: [51.15, 3.18], zoom: 12 }},
      'kortrijk': {{ center: [50.82, 3.25], zoom: 12 }}
    }};

    // State
    let currentFilter = 'all';
    let activeMarkerId = null;
    let markersMap = {{}};
    let isDraggingActive = false;
    let isPickPointActive = false;
    let serverAvailable = false;

    // Load persisted overrides from LocalStorage
    function loadPersistedOverrides() {{
      try {{
        const raw = localStorage.getItem(STORAGE_KEY);
        return raw ? JSON.parse(raw) : {{}};
      }} catch (e) {{
        return {{}};
      }}
    }}

    function savePersistedOverrides(overrides) {{
      try {{
        localStorage.setItem(STORAGE_KEY, JSON.stringify(overrides));
      }} catch (e) {{}}
      updateCustomCountBadge();
    }}

    function loadPersistedAliases() {{
      try {{
        const raw = localStorage.getItem(STORAGE_ALIASES_KEY);
        return raw ? JSON.parse(raw) : {{}};
      }} catch (e) {{
        return {{}};
      }}
    }}

    function savePersistedAliases(aliasesMap) {{
      try {{
        localStorage.setItem(STORAGE_ALIASES_KEY, JSON.stringify(aliasesMap));
      }} catch (e) {{}}
    }}

    // ==========================================
    // SUPABASE REALTIME CLOUD INTEGRATION
    // ==========================================
    let supabaseClient = null;
    let supabaseConnected = false;

    function getSupabaseConfig() {{
      const storedUrl = localStorage.getItem('db_cargo_supabase_url');
      const storedKey = localStorage.getItem('db_cargo_supabase_key');
      const fileUrl = (window.SUPABASE_CONFIG && window.SUPABASE_CONFIG.url) ? window.SUPABASE_CONFIG.url.trim() : '';
      const fileKey = (window.SUPABASE_CONFIG && window.SUPABASE_CONFIG.anonKey) ? window.SUPABASE_CONFIG.anonKey.trim() : '';
      let rawUrl = (fileUrl || storedUrl || '').trim();
      if (rawUrl.endsWith('/rest/v1/')) rawUrl = rawUrl.slice(0, -9);
      if (rawUrl.endsWith('/rest/v1')) rawUrl = rawUrl.slice(0, -8);
      if (rawUrl.endsWith('/')) rawUrl = rawUrl.slice(0, -1);
      return {{
        url: rawUrl,
        key: (fileKey || storedKey || '').trim()
      }};
    }}

    async function initSupabase() {{
      const cfg = getSupabaseConfig();
      if (!cfg.url || !cfg.key || !window.supabase) {{
        setCloudDisconnectedUI();
        return false;
      }}

      try {{
        supabaseClient = window.supabase.createClient(cfg.url, cfg.key);
        const {{ data, error }} = await supabaseClient.from('locations').select('id, lat, lng, aliases, is_merged, name').limit(100);
        if (error) {{
          console.warn('Supabase query error:', error);
          setCloudDisconnectedUI('Fout bij verbinden met Supabase: ' + (error.message || 'Controleer instellingen'));
          return false;
        }}

        supabaseConnected = true;
        setCloudConnectedUI();

        if (data && data.length > 0) {{
          data.forEach(row => {{
            const item = allItems.find(x => x.id === row.id);
            if (item) {{
              item.lat = row.lat;
              item.lng = row.lng;
              if (row.aliases && Array.isArray(row.aliases)) {{
                item.aliases = row.aliases;
              }}
              if (row.is_merged) {{
                item.is_merged = true;
              }}
              const itemObj = markersMap[row.id];
              if (itemObj) {{
                if (row.is_merged) {{
                  map.removeLayer(itemObj.marker);
                }} else {{
                  itemObj.marker.setLatLng([row.lat, row.lng]);
                }}
              }}
            }}
          }});
          handleFilter();
        }}

        subscribeSupabaseRealtime();
        if (typeof syncPublishedBiVersionsFromSupabase === 'function') syncPublishedBiVersionsFromSupabase();
        return true;
      }} catch (err) {{
        console.error('Supabase init error:', err);
        setCloudDisconnectedUI();
        return false;
      }}
    }}

    function setCloudConnectedUI() {{
      const dot = document.getElementById('syncStatusDot');
      const txt = document.getElementById('syncStatusText');
      const box = document.getElementById('syncStatusBox');
      const btn = document.getElementById('btnSupabaseCloud');
      const modalDot = document.getElementById('supabaseModalStatusDot');
      const modalTxt = document.getElementById('supabaseModalStatusText');
      const disBtn = document.getElementById('btnDisconnectSupabase');
      const mobDot = document.getElementById('mobSyncDot');
      const mobCloudStatus = document.getElementById('mobCloudStatus');

      if (dot) dot.className = 'sync-dot connected cloud';
      if (txt) txt.textContent = 'Supabase Cloud (Live)';
      if (box) box.title = 'Verbonden met Supabase Cloud. Wijzigingen worden realtime gesynchroniseerd!';
      if (btn) btn.classList.add('connected');
      if (modalDot) modalDot.className = 'sync-dot connected cloud';
      if (modalTxt) modalTxt.textContent = '🟢 Verbonden met Supabase Cloud (Live Realtime)';
      if (disBtn) disBtn.style.display = 'block';
      if (mobDot) mobDot.className = 'sync-dot connected cloud';
      if (mobCloudStatus) mobCloudStatus.textContent = 'Supabase Cloud (Live Realtime)';
    }}

    function setCloudDisconnectedUI(customMsg) {{
      supabaseConnected = false;
      const dot = document.getElementById('syncStatusDot');
      const txt = document.getElementById('syncStatusText');
      const box = document.getElementById('syncStatusBox');
      const btn = document.getElementById('btnSupabaseCloud');
      const modalDot = document.getElementById('supabaseModalStatusDot');
      const modalTxt = document.getElementById('supabaseModalStatusText');
      const disBtn = document.getElementById('btnDisconnectSupabase');
      const mobDot = document.getElementById('mobSyncDot');
      const mobCloudStatus = document.getElementById('mobCloudStatus');

      if (dot) dot.className = 'sync-dot';
      if (txt) txt.textContent = 'Browser Opslag (Klik voor Cloud)';
      if (box) box.title = 'Lokale browser opslag actief. Klik om Supabase cloud sync in te stellen.';
      if (btn) btn.classList.remove('connected');
      if (modalDot) modalDot.className = 'sync-dot';
      if (modalTxt) modalTxt.textContent = customMsg || '⚪ Niet verbonden (Lokale browser opslag)';
      if (disBtn) disBtn.style.display = 'none';
      if (mobDot) mobDot.className = 'sync-dot';
      if (mobCloudStatus) mobCloudStatus.textContent = 'Lokale browser opslag';
    }}

    function subscribeSupabaseRealtime() {{
      if (!supabaseClient) return;
      try {{
        supabaseClient
          .channel('public:locations')
          .on('postgres_changes', {{ event: '*', schema: 'public', table: 'locations' }}, (payload) => {{
            const row = payload.new;
            if (!row || !row.id) return;

            const item = allItems.find(x => x.id === row.id);
            const itemObj = markersMap[row.id];
            if (!item || !itemObj) return;

            if (activeMarkerId === row.id && (isDraggingActive || isPickPointActive)) return;

            const moved = (item.lat !== row.lat || item.lng !== row.lng);
            item.lat = row.lat;
            item.lng = row.lng;
            if (row.aliases && Array.isArray(row.aliases)) item.aliases = row.aliases;

            if (row.is_merged) {{
              item.is_merged = true;
              map.removeLayer(itemObj.marker);
              showToast(`🔗 "${{row.name || item.name}}" is zojuist door een collega samengevoegd!`, 4000);
            }} else {{
              itemObj.marker.setLatLng([row.lat, row.lng]);
              if (moved) {{
                showToast(`📍 Positie van "${{item.name}}" live bijgewerkt door een collega!`, 3500);
              }}
            }}

            handleFilter();
            if (activeMarkerId === row.id) {{
              document.getElementById('editLat').value = item.lat.toFixed(6);
              document.getElementById('editLng').value = item.lng.toFixed(6);
              renderDetailAliases(item);
            }}
          }})
          .subscribe();
      }} catch (e) {{
        console.warn('Realtime error:', e);
      }}
    }}

    function openSupabaseModal() {{
      const cfg = getSupabaseConfig();
      document.getElementById('supabaseUrlInput').value = cfg.url;
      document.getElementById('supabaseAnonKeyInput').value = cfg.key;
      document.getElementById('supabaseModal').classList.add('active');
    }}

    function closeSupabaseModal() {{
      document.getElementById('supabaseModal').classList.remove('active');
    }}

    async function saveSupabaseSettings() {{
      const url = document.getElementById('supabaseUrlInput').value.trim();
      const key = document.getElementById('supabaseAnonKeyInput').value.trim();

      if (!url || !key) {{
        showToast('Vul zowel de Project URL als de Anon Key in.', 'warning');
        return;
      }}

      localStorage.setItem('db_cargo_supabase_url', url);
      localStorage.setItem('db_cargo_supabase_key', key);

      showToast('Verbinding testen met Supabase...', 'info');
      const ok = await initSupabase();
      if (ok) {{
        showToast('✓ Succesvol verbonden met Supabase Cloud!');
        closeSupabaseModal();
      }} else {{
        showToast('Kon geen verbinding maken. Controleer URL en API Key.', 'warning');
      }}
    }}

    function disconnectSupabase() {{
      localStorage.removeItem('db_cargo_supabase_url');
      localStorage.removeItem('db_cargo_supabase_key');
      supabaseClient = null;
      supabaseConnected = false;
      setCloudDisconnectedUI('Verbinding verbroken. Lokale browser opslag actief.');
      showToast('Supabase verbinding verbroken. Lokale modus actief.');
    }}

    function copySqlSetupScript() {{
      fetch('supabase_setup.sql')
        .then(r => {{
          if (!r.ok) throw new Error('Kon bestand niet laden');
          return r.text();
        }})
        .then(sql => {{
          navigator.clipboard.writeText(sql).then(() => {{
            showToast('📋 supabase_setup.sql gekopieerd naar klembord! Plak dit in Supabase SQL Editor.');
          }});
        }})
        .catch(() => {{
          showToast('Gebruik de knop "Download supabase_setup.sql" hieronder.', 'info');
        }});
    }}

    async function uploadLocalDataToSupabase() {{
      if (!supabaseClient || !supabaseConnected) {{
        showToast('Verbind eerst met Supabase voordat je gegevens kunt uploaden.', 'warning');
        openSupabaseModal();
        return;
      }}

      const savedCoords = loadPersistedOverrides();
      const savedAliases = loadPersistedAliases();
      const coordKeys = Object.keys(savedCoords);
      const aliasKeys = Object.keys(savedAliases);

      if (coordKeys.length === 0 && aliasKeys.length === 0) {{
        showToast('Geen afwijkende aanpassingen gevonden in LocalStorage om te uploaden.', 'info');
        return;
      }}

      const msg = `Wil je ${{coordKeys.length}} aangepaste posities en ${{aliasKeys.length}} gekoppelde synoniemen uit je browser definitief opslaan in de Supabase online database?\\n\\nDit wordt het nieuwe beginpunt voor jou en al je collega\\'s.`;
      if (!confirm(msg)) return;

      showToast('Bezig met uploaden naar Supabase Cloud...', 'info');

      try {{
        let count = 0;
        for (const [id, coords] of Object.entries(savedCoords)) {{
          const {{ error }} = await supabaseClient
            .from('locations')
            .update({{ lat: coords.lat, lng: coords.lng, updated_at: new Date().toISOString() }})
            .eq('id', id);
          if (!error) count++;
        }}

        for (const [id, aliases] of Object.entries(savedAliases)) {{
          const {{ error }} = await supabaseClient
            .from('locations')
            .update({{ aliases: aliases, updated_at: new Date().toISOString() }})
            .eq('id', id);
          if (!error) count++;
        }}

        showToast(`☁️✓ Succes! ${{count}} aanpassingen zijn definitief opgeslagen in Supabase.`);
        closeSupabaseModal();
        closeExportModal();
      }} catch (err) {{
        console.error('Fout bij uploaden naar Supabase:', err);
        showToast('Fout bij uploaden: ' + err.message, 'warning');
      }}
    }}

    // Check Supabase Cloud or optional local Python server
    async function checkServerStatus() {{
      const isCloud = await initSupabase();
      if (isCloud) return;

      try {{
        const controller = new AbortController();
        const timeoutId = setTimeout(() => controller.abort(), 1200);
        const res = await fetch('http://localhost:8055/api/status', {{ signal: controller.signal }});
        clearTimeout(timeoutId);
        if (res.ok) {{
          serverAvailable = true;
          document.getElementById('syncStatusDot').className = 'sync-dot connected';
          document.getElementById('syncStatusText').textContent = 'Server Actief (Auto-Save)';
          return;
        }}
      }} catch (e) {{}}
      serverAvailable = false;
      setCloudDisconnectedUI();
    }}

    // Leaflet Layers
    const esriSatellite = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{{z}}/{{y}}/{{x}}', {{
      maxZoom: 19,
      attribution: '&copy; Esri, Maxar'
    }});

    const esriLabels = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{{z}}/{{y}}/{{x}}', {{
      maxZoom: 19
    }});

    const streetLayer = L.tileLayer('https://tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
      maxZoom: 19,
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright" target="_blank">OSM</a>'
    }});

    const railLayer = L.tileLayer('https://{{s}}.tiles.openrailwaymap.org/standard/{{z}}/{{x}}/{{y}}.png', {{
      maxZoom: 19,
      attribution: '&copy; <a href="https://www.openrailwaymap.org" target="_blank">OpenRailwayMap</a>'
    }});

    // Initialize Map
    const map = L.map('map', {{
      center: [51.15, 3.12],
      zoom: 10,
      layers: [esriSatellite, esriLabels, railLayer],
      zoomControl: false,
      attributionControl: true
    }});

    map.attributionControl.setPrefix('<a href="https://leafletjs.com" target="_blank">Leaflet</a>');
    L.control.zoom({{ position: 'bottomright' }}).addTo(map);

    function toggleMobLegend() {{
      const leg = document.getElementById('mapLegend');
      if (leg) leg.classList.toggle('open');
    }}

    let railLayerActive = true;
    let baseMode = 'sat';

    function setBaseLayer(mode) {{
      baseMode = mode;
      const btnSat = document.getElementById('btnLayerSat');
      const btnStreet = document.getElementById('btnLayerStreet');
      if (btnSat) btnSat.classList.toggle('active', mode === 'sat');
      if (btnStreet) btnStreet.classList.toggle('active', mode === 'street');

      const mobSat = document.getElementById('mobBtnLayerSat');
      const mobStreet = document.getElementById('mobBtnLayerStreet');
      if (mobSat) mobSat.classList.toggle('active', mode === 'sat');
      if (mobStreet) mobStreet.classList.toggle('active', mode === 'street');

      if (mode === 'sat') {{
        map.removeLayer(streetLayer);
        map.addLayer(esriSatellite);
        map.addLayer(esriLabels);
        if (railLayerActive) map.addLayer(railLayer);
      }} else {{
        map.removeLayer(esriSatellite);
        map.removeLayer(esriLabels);
        map.addLayer(streetLayer);
        if (railLayerActive) map.addLayer(railLayer);
      }}
    }}

    function toggleRailLayer() {{
      railLayerActive = !railLayerActive;
      const btn = document.getElementById('btnLayerRail');
      const legRow = document.getElementById('railLegendRow');
      const mobSwitch = document.getElementById('mobSwitchRail');
      if (btn) btn.classList.toggle('active', railLayerActive);
      if (legRow) legRow.style.display = railLayerActive ? 'flex' : 'none';
      if (mobSwitch) mobSwitch.classList.toggle('active', railLayerActive);

      if (railLayerActive) {{
        map.addLayer(railLayer);
      }} else {{
        map.removeLayer(railLayer);
      }}
    }}

    function toggleLabels() {{
      const b = document.body;
      const btn = document.getElementById('toggleLabelsBtn');
      if (b.classList.contains('show-labels')) {{
        b.classList.remove('show-labels');
        btn.classList.remove('active');
        btn.innerHTML = '🏷️ Labels Uit';
      }} else {{
        b.classList.add('show-labels');
        btn.classList.add('active');
        btn.innerHTML = '🏷️ Labels Aan';
      }}
    }}

    function zoomToHub(hubKey, btn) {{
      document.querySelectorAll('.hub-btn, .drawer-hub-btn').forEach(b => {{
        if (b.getAttribute('data-hub') === hubKey || (b.textContent && b.textContent.toLowerCase().includes(hubKey))) {{
          b.classList.add('active');
        }} else {{
          b.classList.remove('active');
        }}
      }});
      if (btn) btn.classList.add('active');
      const hub = HUB_COORDS[hubKey];
      if (hub) {{
        map.flyTo(hub.center, hub.zoom, {{ duration: 1.2 }});
      }}
    }}

    // Haversine Distance Formula in Meters
    function getDistanceFromLatLonInMeters(lat1, lon1, lat2, lon2) {{
      const R = 6371000;
      const dLat = (lat2 - lat1) * Math.PI / 180;
      const dLon = (lon2 - lon1) * Math.PI / 180;
      const a = 
        Math.sin(dLat/2) * Math.sin(dLat/2) +
        Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) * 
        Math.sin(dLon/2) * Math.sin(dLon/2);
      const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
      return Math.round(R * c);
    }}

    function formatDistance(meters) {{
      if (meters < 1000) {{
        return meters + ' m';
      }}
      return (meters / 1000).toFixed(1) + ' km';
    }}

    // GPS State
    let userGpsPosition = null;
    let userGpsMarker = null;
    let userGpsAccuracyCircle = null;
    let userGpsLine = null;
    let isGpsSorted = false;

    function locateUserPosition() {{
      const btn = document.getElementById('btnMapGps');
      if (btn) btn.classList.add('locating');
      showToast('📡 GPS-positie bepalen...', 'info');

      if (!navigator.geolocation) {{
        if (btn) btn.classList.remove('locating');
        showToast('⚠️ Geolocation wordt niet ondersteund door je browser.', 'warning');
        openGpsModal();
        return;
      }}

      navigator.geolocation.getCurrentPosition(
        function(pos) {{
          if (btn) {{
            btn.classList.remove('locating');
            btn.classList.add('active');
          }}
          setUserGpsPosition(pos.coords.latitude, pos.coords.longitude, Math.round(pos.coords.accuracy || 20));
        }},
        function(err) {{
          if (btn) btn.classList.remove('locating');
          console.warn('GPS fout:', err);
          showToast('⚠️ Kon GPS-positie niet bepalen (' + (err.code === 1 ? 'toegang geweigerd' : 'geen signaal') + ').', 'warning');
          openGpsModal();
        }},
        {{ enableHighAccuracy: true, timeout: 10000, maximumAge: 30000 }}
      );
    }}

    function setUserGpsPosition(lat, lng, accuracy = 20, locationLabel = 'Jouw GPS-locatie') {{
      userGpsPosition = {{ lat, lng, accuracy, label: locationLabel }};

      const btn = document.getElementById('btnMapGps');
      if (btn) btn.classList.add('active');

      // Calculate distance for all items
      allItems.forEach(item => {{
        item._distance = getDistanceFromLatLonInMeters(lat, lng, item.lat, item.lng);
        item._distanceText = formatDistance(item._distance);
      }});

      // Find nearest bundels and terminals
      const sortedBundels = allItems.filter(x => x.is_bundel).sort((a,b) => a._distance - b._distance);
      const sortedTerminals = allItems.filter(x => !x.is_bundel).sort((a,b) => a._distance - b._distance);
      const closestBundel = sortedBundels[0];

      // Update or create User Marker on Map
      if (userGpsMarker) {{
        map.removeLayer(userGpsMarker);
      }}
      if (userGpsAccuracyCircle) {{
        map.removeLayer(userGpsAccuracyCircle);
      }}
      if (userGpsLine) {{
        map.removeLayer(userGpsLine);
      }}

      const userIcon = L.divIcon({{
        className: 'user-gps-marker',
        html: `
          <div class="user-gps-pulse"></div>
          <div class="user-gps-dot"></div>
        `,
        iconSize: [34, 34],
        iconAnchor: [17, 17]
      }});

      userGpsMarker = L.marker([lat, lng], {{
        icon: userIcon,
        zIndexOffset: 1000
      }}).addTo(map);

      const tooltipText = `
        <strong>🎯 ${{locationLabel}}</strong><br/>
        <span style="font-size:10px; color:#93c5fd;">Nauwkeurigheid: ±${{accuracy}}m</span><br/>
        ${{closestBundel ? `<span style="font-size:10px; color:#fbbf24; font-weight:800;">Dichtste bundel: ${{closestBundel.name}} (${{closestBundel._distanceText}})</span>` : ''}}
      `;
      userGpsMarker.bindTooltip(tooltipText, {{
        className: 'custom-tip',
        direction: 'top',
        offset: [0, -14],
        opacity: 0.95
      }});

      userGpsAccuracyCircle = L.circle([lat, lng], {{
        radius: Math.max(accuracy, 25),
        color: '#3b82f6',
        weight: 1.5,
        fillColor: '#60a5fa',
        fillOpacity: 0.12
      }}).addTo(map);

      // Line of sight to closest bundel
      if (closestBundel) {{
        userGpsLine = L.polyline([[lat, lng], [closestBundel.lat, closestBundel.lng]], {{
          color: '#fbbf24',
          weight: 2,
          dashArray: '5, 8',
          opacity: 0.85
        }}).addTo(map);
      }}

      // Center on user location
      if (typeof map !== 'undefined') {{
        if (map.invalidateSize) map.invalidateSize();
        try {{
          const sz = map.getSize();
          if (sz && sz.x > 0 && sz.y > 0) {{
            map.flyTo([lat, lng], 15, {{ duration: 1.2 }});
          }} else {{
            map.setView([lat, lng], 15);
          }}
        }} catch(e) {{
          map.setView([lat, lng], 15);
        }}
      }}

      // Render Nearby Floating Card
      renderGpsNearbyCard(sortedBundels, sortedTerminals, accuracy, locationLabel);

      // Auto-sort list or update distances in current list
      isGpsSorted = true;
      const chipGps = document.getElementById('filterGps');
      if (chipGps) chipGps.classList.add('active');
      handleFilter();

      showToast(`🎯 GPS vergrendeld: dichtste bundel is ${{closestBundel ? closestBundel.name : 'onbekend'}} (${{closestBundel ? closestBundel._distanceText : ''}})!`);
    }}

    function renderGpsNearbyCard(sortedBundels, sortedTerminals, accuracy, label) {{
      const card = document.getElementById('gpsNearbyCard');
      const titleText = document.getElementById('gpsNearbyTitleText');
      const accBadge = document.getElementById('gpsAccuracyBadge');
      const listEl = document.getElementById('gpsNearbyList');
      if (!card || !listEl) return;

      if (titleText) titleText.textContent = label;
      if (accBadge) accBadge.textContent = `±${{accuracy}}m`;

      // Pick top 2 bundels + top 2 terminals
      const topBundels = sortedBundels.slice(0, 2);
      const topTerms = sortedTerminals.slice(0, 2);
      const combined = [...topBundels, ...topTerms];

      listEl.innerHTML = combined.map(item => `
        <div class="gps-nearby-item ${{item.is_bundel ? 'is-bundel' : (item.has_bi ? 'has-bi' : '')}}" onclick="selectLocation('${{item.id}}', true)">
          <span class="gps-nearby-icon">${{item.is_bundel ? '◆' : (item.has_bi ? '✓' : '!')}}</span>
          <div class="gps-nearby-info">
            <span class="gps-nearby-name">${{item.name}}</span>
            <span class="gps-nearby-type">${{item.is_bundel ? 'Infrabel Moederbundel' : (item.type || item.zone_name)}}</span>
          </div>
          <span class="gps-nearby-dist">📏 ${{item._distanceText}}</span>
        </div>
      `).join('');

      card.style.display = 'block';
    }}

    function closeGpsNearbyCard() {{
      const card = document.getElementById('gpsNearbyCard');
      if (card) card.style.display = 'none';
    }}

    function toggleGpsSort(btn) {{
      if (!userGpsPosition) {{
        locateUserPosition();
        return;
      }}
      isGpsSorted = !isGpsSorted;
      if (btn) btn.classList.toggle('active', isGpsSorted);
      handleFilter();
      showToast(isGpsSorted ? '📍 Gesorteerd op afstand vanaf jouw GPS-positie' : 'Hersteld naar standaard volgorde');
    }}

    function openGpsModal() {{
      const b = document.getElementById('gpsFallbackModal');
      if (b) b.classList.add('active');
    }}

    function closeGpsModal() {{
      const b = document.getElementById('gpsFallbackModal');
      if (b) b.classList.remove('active');
    }}

    function simulateGpsPosition(lat, lng, name) {{
      closeGpsModal();
      setUserGpsPosition(lat, lng, 15, `Gesimuleerd: ${{name}}`);
    }}

    // Toast message helper
    let toastTimeout = null;
    function showToast(msg, type = 'success') {{
      const t = document.getElementById('toastNotification');
      const icon = document.getElementById('toastIcon');
      const message = document.getElementById('toastMessage');
      
      message.textContent = msg;
      icon.textContent = type === 'warning' ? '⚠️' : '✓';
      t.className = 'toast-notification active ' + (type === 'warning' ? 'toast-warn' : '');
      
      clearTimeout(toastTimeout);
      toastTimeout = setTimeout(() => {{
        t.classList.remove('active');
      }}, 3500);
    }}

    // Create Marker Icons
    function createMarkerIcon(loc, isCustom) {{
      const customClass = isCustom ? 'has-custom-coord' : '';
      if (loc.is_bundel) {{
        return L.divIcon({{
          className: `custom-marker ${{customClass}}`,
          html: `
            <div class="marker-pin pin-gold">
              <span>◆</span>
            </div>
            <div class="marker-label-tag">${{loc.name}}</div>
          `,
          iconSize: [26, 26],
          iconAnchor: [13, 13]
        }});
      }}

      if (loc.has_bi) {{
        return L.divIcon({{
          className: `custom-marker ${{customClass}}`,
          html: `
            <div class="marker-pin pin-green">
              <span>✓</span>
            </div>
            <div class="marker-label-tag">${{loc.name}}</div>
          `,
          iconSize: [26, 26],
          iconAnchor: [13, 13]
        }});
      }} else {{
        return L.divIcon({{
          className: `custom-marker ${{customClass}}`,
          html: `
            <div class="marker-pulse"></div>
            <div class="marker-pin pin-red">
              <span>!</span>
            </div>
            <div class="marker-label-tag">${{loc.name}}</div>
          `,
          iconSize: [26, 26],
          iconAnchor: [13, 13]
        }});
      }}
    }}

    // Master Items Array
    let allItems = [];
    const persistedCoords = loadPersistedOverrides();
    const persistedAliases = loadPersistedAliases();

    // Populate locations
    rawLocations.forEach(l => {{
      const hasCustom = persistedCoords[l.id] !== undefined;
      const lat = hasCustom ? persistedCoords[l.id].lat : l.lat;
      const lng = hasCustom ? persistedCoords[l.id].lng : l.lng;
      
      // Merge base aliases with any stored aliases
      const storedAliases = persistedAliases[l.id] || [];
      const combinedAliases = Array.from(new Set([...(l.aliases || []), ...storedAliases]));

      allItems.push({{
        id: l.id,
        name: l.name,
        type: l.type || 'Privéaansluiting',
        cluster: l.cluster,
        zone: l.zone,
        zone_name: l.zone_name,
        has_bi: l.has_bi,
        bi_version: l.bi_version,
        moederbundel: l.moederbundel,
        sporen: l.sporen,
        adres: l.adres,
        toegang_weg: l.toegang_weg,
        beveiliging: l.beveiliging,
        ppgi_ref: l.ppgi_ref,
        original_lat: l.lat,
        original_lng: l.lng,
        lat: lat,
        lng: lng,
        aliases: combinedAliases,
        is_custom_coord: hasCustom,
        is_bundel: false
      }});
    }});

    // Populate bundels
    rawBundels.forEach((b, idx) => {{
      const bundelId = 'bundel_' + idx;
      const hasCustom = persistedCoords[bundelId] !== undefined;
      const lat = hasCustom ? persistedCoords[bundelId].lat : b.lat;
      const lng = hasCustom ? persistedCoords[bundelId].lng : b.lng;
      const targetTermId = b.target_terminal_id || (typeof BUNDEL_TO_TERMINAL_MAP !== 'undefined' ? BUNDEL_TO_TERMINAL_MAP[bundelId] : null);

      allItems.push({{
        id: bundelId,
        target_terminal_id: targetTermId,
        name: b.name,
        type: 'Infrabel Moederbundel / Rangeerstation',
        cluster: 'bundel',
        zone: 'INFRABEL',
        zone_name: 'Infrabel Vormingsbundel',
        has_bi: false,
        moederbundel: 'Hoofdspoor Infrabel',
        sporen: b.info || 'Rangeersporen',
        spoor_details: b.spoor_details || [],
        adres: b.name + ', West-Vlaanderen',
        toegang_weg: 'Spoorwegtoegang Infrabel',
        beveiliging: 'Bediend seinwezen / Centrale Blokpost',
        ppgi_ref: 'PPGI West-Vlaanderen',
        original_lat: b.lat,
        original_lng: b.lng,
        lat: lat,
        lng: lng,
        aliases: [b.name],
        is_custom_coord: hasCustom,
        is_bundel: true
      }});
    }});

    // Add Markers to Map
    function buildMapMarkers() {{
      // Clear existing
      Object.values(markersMap).forEach(mObj => map.removeLayer(mObj.marker));
      markersMap = {{}};

      allItems.forEach(item => {{
        const marker = L.marker([item.lat, item.lng], {{
          icon: createMarkerIcon(item, item.is_custom_coord),
          riseOnHover: true
        }}).addTo(map);

        const tipText = item.is_bundel 
          ? `<strong>${{item.name}}</strong><br/><span style="color:#fbbf24;font-size:10px;">Infrabel Moederbundel</span>`
          : `<strong>${{item.name}}</strong><br/><span style="color:${{item.has_bi ? '#34d399' : '#f87171'}};font-size:10px;">${{item.has_bi ? '🟢 Reeds BI' : '🔴 Nog GEEN BI'}}</span>`;

        marker.bindTooltip(tipText, {{
          className: 'custom-tip',
          direction: 'top',
          offset: [0, -14],
          opacity: 0.95
        }});

        marker.on('click', () => {{
          selectLocation(item.id, true);
        }});

        markersMap[item.id] = {{ marker, data: item }};
      }});
    }}
    buildMapMarkers();

    // Update Modified Counter Badge in Header
    function updateCustomCountBadge() {{
      const saved = loadPersistedOverrides();
      const count = Object.keys(saved).length;
      const badge = document.getElementById('savedCountPill');
      const num = document.getElementById('savedCountNum');
      const modalCount = document.getElementById('modalCustomCount');
      const mobBadge = document.getElementById('mobCustomBadge');

      if (modalCount) modalCount.textContent = count;
      if (num) num.textContent = count;

      if (badge) {{
        badge.style.display = count > 0 ? 'flex' : 'none';
      }}
      if (mobBadge) {{
        mobBadge.textContent = count;
        mobBadge.style.display = count > 0 ? 'inline-block' : 'none';
      }}
    }}
    updateCustomCountBadge();

    // Render Sidebar List
    function renderList(items) {{
      const listEl = document.getElementById('locationsList');
      listEl.innerHTML = '';

      items.forEach(item => {{
        const card = document.createElement('div');
        card.className = `loc-card ${{item.id === activeMarkerId ? 'selected' : ''}}`;
        card.id = `card_${{item.id}}`;

        const dotClass = item.is_bundel ? 'sdot-amber' : (item.has_bi ? 'sdot-green' : 'sdot-red');
        const statusTitle = item.is_bundel ? 'Moederbundel' : (item.has_bi ? 'Actieve BI' : 'Nog geen BI');
        const subMeta = item.is_bundel
          ? 'Moederbundel'
          : `${{item.moederbundel || item.adres}}${{item.zone ? ' · ' + item.zone : ''}}`;

        const distBadgeHtml = (item._distance !== undefined)
          ? `<span class="loc-card-distance" style="background:transparent !important; border:none !important; color:#64748b !important; font-size:11.5px; font-weight:500; padding:0; white-space:nowrap;">${{item._distanceText}}</span>`
          : '';

        card.innerHTML = `
          <div style="display:flex; align-items:center; justify-content:space-between; gap:10px;">
            <div style="display:flex; align-items:center; gap:9px; min-width:0; flex:1;">
              <span class="sdot ${{dotClass}}" title="${{statusTitle}}" style="margin:0; width:8px; height:8px; flex-shrink:0;"></span>
              <div style="min-width:0; flex:1;">
                <div class="loc-card-title" style="white-space:nowrap; overflow:hidden; text-overflow:ellipsis; line-height:1.3;">${{item.name}}</div>
                <div style="font-size:11.5px; color:#64748b; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; margin-top:1px;">${{subMeta}}</div>
              </div>
            </div>
            ${{distBadgeHtml}}
          </div>
        `;

        card.addEventListener('click', () => {{
          selectLocation(item.id, true);
        }});

        listEl.appendChild(card);
      }});

      // Update count statistics (strak & zonder emoji-drukte)
      const biYesCount = allItems.filter(x => !x.is_bundel && x.has_bi).length;
      const biNoCount = allItems.filter(x => !x.is_bundel && !x.has_bi).length;
      const bundelCount = allItems.filter(x => x.is_bundel).length;

      const sortSuffix = (isGpsSorted && userGpsPosition) ? ' · Op afstand' : '';
      document.getElementById('resultCount').textContent = `${{items.length}} locaties${{sortSuffix}}`;
      document.getElementById('filterAll').textContent = `Alle`;
      document.getElementById('filterBiYes').innerHTML = `<span class="sdot sdot-green"></span>BI (${{biYesCount}})`;
      document.getElementById('filterBiNo').innerHTML = `<span class="sdot sdot-red"></span>Geen BI (${{biNoCount}})`;
      document.getElementById('filterBundels').innerHTML = `<span class="sdot sdot-amber"></span>Bundels (${{bundelCount}})`;
      document.getElementById('legBiYesText').textContent = `Actieve BI (${{biYesCount}})`;
      document.getElementById('legBiNoText').textContent = `Geen BI (${{biNoCount}})`;
    }}

    // Filter Logic
    function handleFilter() {{
      const query = document.getElementById('searchInput').value.toLowerCase().trim();

      const filtered = allItems.filter(item => {{
        if (currentFilter === 'bi-yes' && (!item.has_bi || item.is_bundel)) return false;
        if (currentFilter === 'bi-no' && (item.has_bi || item.is_bundel)) return false;
        if (currentFilter === 'bundel' && !item.is_bundel) return false;

        if (query) {{
          const matchName = item.name.toLowerCase().includes(query);
          const matchSporen = (item.sporen || '').toLowerCase().includes(query);
          const matchAdres = (item.adres || '').toLowerCase().includes(query);
          const matchZone = (item.zone || '').toLowerCase().includes(query);
          const matchMoeder = (item.moederbundel || '').toLowerCase().includes(query);
          const matchAlias = (item.aliases || []).some(a => a.toLowerCase().includes(query));
          if (!matchName && !matchSporen && !matchAdres && !matchZone && !matchMoeder && !matchAlias) return false;
        }}
        return true;
      }});

      if (isGpsSorted && userGpsPosition) {{
        filtered.sort((a, b) => (a._distance !== undefined ? a._distance : 9999999) - (b._distance !== undefined ? b._distance : 9999999));
      }}

      allItems.forEach(item => {{
        if (!markersMap[item.id]) return;
        const m = markersMap[item.id].marker;
        const visible = filtered.some(f => f.id === item.id);
        if (visible) {{
          if (!map.hasLayer(m)) map.addLayer(m);
        }} else {{
          if (map.hasLayer(m)) map.removeLayer(m);
        }}
      }});

      renderList(filtered);
    }}

    function setFilter(type, btn) {{
      currentFilter = type;
      document.querySelectorAll('.filter-chip').forEach(c => c.classList.remove('active'));
      btn.classList.add('active');
      handleFilter();
    }}

    // Selection & Detail Overlay
    function selectLocation(id, zoomIn) {{
      cancelInteractiveTool();

      activeMarkerId = id;
      const target = allItems.find(x => x.id === id);
      if (!target) return;

      document.querySelectorAll('.loc-card').forEach(c => c.classList.remove('selected'));
      const card = document.getElementById(`card_${{id}}`);
      if (card) {{
        card.classList.add('selected');
        card.scrollIntoView({{ behavior: 'smooth', block: 'nearest' }});
      }}

      if (zoomIn) {{
        map.flyTo([target.lat, target.lng], 16, {{
          duration: 1.0,
          easeLinearity: 0.25
        }});
      }}

      // Populate Detail Card
      const overlay = document.getElementById('detailOverlay');
      const pill = document.getElementById('detailStatusPill');

      if (target.is_bundel) {{
        pill.className = 'detail-status-pill badge-bundel';
        pill.textContent = '◆ INFRABEL MOEDERBUNDEL';
      }} else if (target.has_bi) {{
        pill.className = 'detail-status-pill badge-bi-yes';
        pill.textContent = `✓ BI BESCHIKBAAR (${{target.bi_version || 'Actief'}})`;
      }} else {{
        pill.className = 'detail-status-pill badge-bi-no';
        pill.textContent = '! NOG GEEN BI OPGESTELD';
      }}

      document.getElementById('detailTitle').textContent = target.name;
      document.getElementById('detailSubtitle').textContent = `${{target.zone_name}} • ${{target.zone}} • ${{target.type}}`;
      document.getElementById('detailMoederbundel').textContent = target.moederbundel || 'N.v.t.';
      document.getElementById('detailSporen').textContent = target.sporen || 'N.v.t.';

      // Track Overview and Gradient in Detail Overlay
      const hBadge = document.getElementById('detailGradientBadge');
      const hAlert = document.getElementById('detailHellingAlert');
      const miniContainer = document.getElementById('detailTrackMiniContainer');

      const effectiveTermId = target.is_bundel ? (target.target_terminal_id || (typeof BUNDEL_TO_TERMINAL_MAP !== 'undefined' ? BUNDEL_TO_TERMINAL_MAP[target.id] : null) || target.id) : target.id;
      const resolvedObj = (typeof rawResolvedBIs !== 'undefined' && effectiveTermId && rawResolvedBIs[effectiveTermId]) ? rawResolvedBIs[effectiveTermId] : null;
      const helling = target.helling || (resolvedObj && resolvedObj.installaties && resolvedObj.installaties.terminal && resolvedObj.installaties.terminal.hellingsgraad) || '0-1 mm/m (vlak)';
      const isSteep = helling.includes('Sterke') || helling.includes('daling') || helling.includes('schaats') || helling.includes('5,1') || helling.includes('1,7');

      if (hBadge) {{
        hBadge.textContent = helling;
        hBadge.className = isSteep ? 'gradient-badge badge-gradient-warn' : 'gradient-badge badge-gradient-ok';
      }}

      const warnText = target.helling_waarschuwing || (resolvedObj && resolvedObj.installaties && resolvedObj.installaties.terminal && resolvedObj.installaties.terminal.helling_waarschuwing);
      if (hAlert) {{
        if (warnText) {{
          hAlert.style.display = 'block';
          hAlert.textContent = warnText;
        }} else {{
          hAlert.style.display = 'none';
        }}
      }}

      // Render track table
      const tracks = (target.spoor_details && target.spoor_details.length > 0) ? target.spoor_details : ((resolvedObj && resolvedObj.infrastructuur && resolvedObj.infrastructuur.spooroverzicht) || (resolvedObj && resolvedObj.installaties && resolvedObj.installaties.terminal && resolvedObj.installaties.terminal.spooroverzicht) || (resolvedObj && resolvedObj.installaties && resolvedObj.installaties.moederbundel && resolvedObj.installaties.moederbundel.spooroverzicht) || []);
      if (miniContainer) {{
        if (tracks && tracks.length > 0) {{
          let currentGroup = '';
          const rowsHtml = tracks.map(t => {{
            let headerRow = '';
            const bName = t.bundel || '';
            if (bName && bName !== currentGroup) {{
              currentGroup = bName;
              headerRow = `<tr class="track-group-row"><td colspan="4" style="background:#1e3a5f; color:#93c5fd; font-weight:800; font-size:10px; padding:4px 6px; letter-spacing:0.5px; border-top:1px solid #3b82f6;">📁 ${{bName}}</td></tr>`;
            }}
            return headerRow + `
              <tr>
                <td><strong>${{(t.spoor || '').replace(/\\s*\\([Bb]undel[^)]*\\)/g, '').trim()}}</strong></td>
                <td style="font-family:Consolas,monospace; font-weight:700; color:#38bdf8;">${{t.lol || t.ltl || '-'}}</td>
                <td>${{String(t.helling || helling).replace(/\s*\(vlak\)/gi, '').replace(/\s*\(r\.\s*Kortrijk\)/gi, '').trim()}}</td>
                <td>${{t.doodspoor || 'Ja'}}</td>
              </tr>
            `;
          }}).join('');

          miniContainer.innerHTML = `
            ${{tracks.length > 4 ? `<div style="font-size:10px; color:#94a3b8; margin:2px 0 4px 0; font-weight:600;">Overzicht van alle ${{tracks.length}} sporen (scrolbaar):</div>` : ''}}
            <div style="max-height:220px; overflow-y:auto; border:1px solid #334155; border-radius:4px;">
              <table class="detail-track-table" style="margin-top:0;">
                <thead style="position:sticky; top:0; z-index:2; background:#1e293b;">
                  <tr>
                    <th>Spoor</th>
                    <th>LOL</th>
                    <th>Helling</th>
                    <th>Dood</th>
                  </tr>
                </thead>
                <tbody>
                  ${{rowsHtml}}
                </tbody>
              </table>
            </div>
          `;
          miniContainer.style.display = 'block';
        }} else {{
          miniContainer.innerHTML = '';
          miniContainer.style.display = 'none';
        }}
      }}
      document.getElementById('detailAdres').textContent = target.adres || 'N.v.t.';
      document.getElementById('detailBeveiliging').textContent = target.beveiliging || 'Geen specifieke sloten vermeld';
      document.getElementById('detailPpgi').textContent = target.ppgi_ref || 'PPGI West-Vlaanderen';

      // Render Aliases Section
      renderDetailAliases(target);

      // GPS Inputs
      document.getElementById('editLat').value = target.lat.toFixed(6);
      document.getElementById('editLng').value = target.lng.toFixed(6);
      document.getElementById('coordCustomBadge').style.display = target.is_custom_coord ? 'inline-block' : 'none';

      // Google maps link
      document.getElementById('detailNavBtn').href = `https://www.google.com/maps/@?api=1&map_action=map&center=${{target.lat}},${{target.lng}}&zoom=18&basemap=satellite`;

            // Reset admin accordion to closed by default
      const adminAcc = document.getElementById('adminEditAccordion');
      if (adminAcc && !isPickPointActive && !isDraggingActive) {{
        adminAcc.open = false;
      }}
      overlay.classList.add('active');
    }}

    function closeDetail() {{
      cancelInteractiveTool();
      document.getElementById('detailOverlay').classList.remove('active');
      document.querySelectorAll('.loc-card').forEach(c => c.classList.remove('selected'));
      activeMarkerId = null;
    }}

    function toggleSidebar() {{
      const sidebar = document.getElementById('sidebar');
      sidebar.classList.toggle('collapsed');
      const isCollapsed = sidebar.classList.contains('collapsed');
      document.getElementById('toggleIcon').innerHTML = isCollapsed 
        ? '<polyline points="9 18 15 12 9 6"></polyline>' 
        : '<polyline points="15 18 9 12 15 6"></polyline>';
      setTimeout(() => map.invalidateSize(), 300);
    }}

    // ==========================================
    // ALIASES & LINKING LOGIC (TASK 2)
    // ==========================================

    function renderDetailAliases(target) {{
      const sec = document.getElementById('detailAliasSection');
      if (target.is_bundel) {{
        sec.style.display = 'none';
        return;
      }}
      sec.style.display = 'block';

      const countEl = document.getElementById('detailAliasCount');
      const container = document.getElementById('detailAliasesContainer');
      const selectEl = document.getElementById('mergeLocationSelect');

      const aliases = target.aliases || [];
      countEl.textContent = `${{aliases.length}} synoniem${{aliases.length === 1 ? '' : 'men'}}`;

      if (aliases.length === 0) {{
        container.innerHTML = '<span style="color:#64748b; font-size:11px; font-style:italic;">Nog geen synoniemen gekoppeld. Voeg er een toe om dubbele BI\\'s te voorkomen.</span>';
      }} else {{
        container.innerHTML = aliases.map(a => `
          <span class="alias-chip">
            <span>${{a}}</span>
            <button class="alias-chip-del" onclick="removeCurrentAlias('${{a.replace(/'/g, "\\\\'")}}')" title="Verwijder synoniem">&times;</button>
          </span>
        `).join('');
      }}

      // Populate merge dropdown with other non-bundel locations
      selectEl.innerHTML = '<option value="">-- Koppel met andere bediening --</option>';
      allItems.filter(x => !x.is_bundel && x.id !== target.id).forEach(other => {{
        const opt = document.createElement('option');
        opt.value = other.id;
        opt.textContent = `${{other.name}} (${{other.has_bi ? 'Reeds BI' : 'Geen BI'}})`;
        selectEl.appendChild(opt);
      }});
    }}

    function addCurrentAlias() {{
      if (!activeMarkerId) return;
      const target = allItems.find(x => x.id === activeMarkerId);
      if (!target) return;

      const input = document.getElementById('newAliasInput');
      const val = input.value.trim();
      if (!val) return;

      if (!target.aliases) target.aliases = [];
      if (!target.aliases.includes(val)) {{
        target.aliases.push(val);
        input.value = '';

        // Save aliases to localStorage
        const allStoredAliases = loadPersistedAliases();
        allStoredAliases[target.id] = target.aliases;
        savePersistedAliases(allStoredAliases);

        if (supabaseConnected && supabaseClient) {{
          supabaseClient
            .from('locations')
            .update({{ aliases: target.aliases, updated_at: new Date().toISOString() }})
            .eq('id', target.id)
            .then();
        }}

        renderDetailAliases(target);
        handleFilter();
        showToast(`✓ Synoniem "${{val}}" gekoppeld aan ${{target.name}}!`);
      }}
    }}

    function removeCurrentAlias(aliasVal) {{
      if (!activeMarkerId) return;
      const target = allItems.find(x => x.id === activeMarkerId);
      if (!target || !target.aliases) return;

      target.aliases = target.aliases.filter(a => a !== aliasVal);

      const allStoredAliases = loadPersistedAliases();
      allStoredAliases[target.id] = target.aliases;
      savePersistedAliases(allStoredAliases);

      if (supabaseConnected && supabaseClient) {{
        supabaseClient
          .from('locations')
          .update({{ aliases: target.aliases, updated_at: new Date().toISOString() }})
          .eq('id', target.id)
          .then();
      }}

      renderDetailAliases(target);
      handleFilter();
      showToast(`Synoniem "${{aliasVal}}" verwijderd.`);
    }}

    function mergeSelectedLocation() {{
      if (!activeMarkerId) return;
      const target = allItems.find(x => x.id === activeMarkerId);
      if (!target) return;

      const selectEl = document.getElementById('mergeLocationSelect');
      const otherId = selectEl.value;
      if (!otherId) {{
        showToast('Selecteer eerst een locatie om samen te voegen.', 'warning');
        return;
      }}

      const other = allItems.find(x => x.id === otherId);
      if (!other) return;

      const confirmMsg = `Weet je zeker dat je "${{other.name}}" wilt samenvoegen met "${{target.name}}"?\\n\\nBeide benamingen worden gekoppeld en vormen voortaan 1 GEZAMENLIJKE BI. De dubbele pin van "${{other.name}}" wordt verwijderd.`;
      if (!confirm(confirmMsg)) return;

      // Add other name and aliases to target
      if (!target.aliases) target.aliases = [];
      if (!target.aliases.includes(other.name)) target.aliases.push(other.name);
      if (other.aliases) {{
        other.aliases.forEach(a => {{
          if (!target.aliases.includes(a)) target.aliases.push(a);
        }});
      }}

      // If target had no BI but other had a BI, inherit the BI!
      if (!target.has_bi && other.has_bi) {{
        target.has_bi = true;
        target.bi_version = other.bi_version;
      }}

      // Remove other location from allItems
      allItems = allItems.filter(x => x.id !== otherId);

      // Save aliases and rebuild map markers
      const allStoredAliases = loadPersistedAliases();
      allStoredAliases[target.id] = target.aliases;
      savePersistedAliases(allStoredAliases);

      if (supabaseConnected && supabaseClient) {{
        supabaseClient
          .from('locations')
          .update({{ is_merged: true, merged_into: target.id, updated_at: new Date().toISOString() }})
          .eq('id', otherId)
          .then();
        supabaseClient
          .from('locations')
          .update({{ aliases: target.aliases, updated_at: new Date().toISOString() }})
          .eq('id', target.id)
          .then();
      }}

      buildMapMarkers();
      selectLocation(target.id, false);
      handleFilter();

      showToast(`✓ "${{other.name}}" succesvol gekoppeld aan "${{target.name}}"! Slechts 1 BI vereist.`);
    }}

    // ==========================================
    // INTERACTIVE COORDINATES EDITING LOGIC
    // ==========================================

    function toggleDragCurrentMarker() {{
      if (!activeMarkerId) return;
      const itemObj = markersMap[activeMarkerId];
      if (!itemObj) return;
      const marker = itemObj.marker;
      const overlay = document.getElementById('detailOverlay');

      isDraggingActive = !isDraggingActive;
      const btn = document.getElementById('btnDragMarker');
      const btnText = document.getElementById('btnDragText');
      const banner = document.getElementById('actionBanner');
      const bannerText = document.getElementById('actionBannerText');
      const saveBtn = document.getElementById('actionBannerSaveBtn');

      if (isDraggingActive) {{
        if (isPickPointActive) disablePickPoint();
        marker.dragging.enable();
        btn.classList.add('active');
        btnText.textContent = 'Verslepen Actief...';
        
        // Sluit het detailkader zodat de gebruiker het volledige scherm heeft om te slepen
        overlay.classList.remove('active');

        banner.classList.add('active');
        if (saveBtn) saveBtn.style.display = 'inline-block';
        bannerText.innerHTML = `📍 <strong>${{itemObj.data.name}}</strong>: Sleep de marker naar de gewenste positie en klik op <strong>'Nu Opslaan'</strong>.`;

        const el = marker.getElement();
        if (el) el.classList.add('is-being-dragged');

        marker.on('drag', onMarkerDrag);
        marker.on('dragend', onMarkerDragEnd);
      }} else {{
        disableDrag();
        overlay.classList.add('active');
        const acc = document.getElementById('adminEditAccordion');
        if (acc) acc.open = true;
      }}
    }}

    function onMarkerDrag(e) {{
      const latlng = e.latlng;
      document.getElementById('editLat').value = latlng.lat.toFixed(6);
      document.getElementById('editLng').value = latlng.lng.toFixed(6);
    }}

    function onMarkerDragEnd(e) {{
      const latlng = e.target.getLatLng();
      document.getElementById('editLat').value = latlng.lat.toFixed(6);
      document.getElementById('editLng').value = latlng.lng.toFixed(6);
    }}

    function disableDrag() {{
      isDraggingActive = false;
      const btn = document.getElementById('btnDragMarker');
      const btnText = document.getElementById('btnDragText');
      if (btn) btn.classList.remove('active');
      if (btnText) btnText.textContent = 'Marker Verslepen';

      if (activeMarkerId && markersMap[activeMarkerId]) {{
        const marker = markersMap[activeMarkerId].marker;
        marker.dragging.disable();
        marker.off('drag', onMarkerDrag);
        marker.off('dragend', onMarkerDragEnd);
        const el = marker.getElement();
        if (el) el.classList.remove('is-being-dragged');
      }}
    }}

    function togglePickPoint() {{
      if (!activeMarkerId) return;
      const overlay = document.getElementById('detailOverlay');
      isPickPointActive = !isPickPointActive;
      const btn = document.getElementById('btnPickPoint');
      const btnText = document.getElementById('btnPickText');
      const banner = document.getElementById('actionBanner');
      const bannerText = document.getElementById('actionBannerText');
      const saveBtn = document.getElementById('actionBannerSaveBtn');

      if (isPickPointActive) {{
        if (isDraggingActive) disableDrag();
        btn.classList.add('active');
        btnText.textContent = 'Prikken Actief...';
        document.getElementById('map').style.cursor = 'crosshair';

        // Sluit het detailkader tijdelijk zodat de gebruiker direct vrij kan prikken op de kaart
        overlay.classList.remove('active');

        const itemObj = markersMap[activeMarkerId];
        banner.classList.add('active');
        if (saveBtn) saveBtn.style.display = 'none';
        bannerText.innerHTML = `📍 <strong>${{itemObj.data.name}}</strong>: Tik op de kaart op het juiste spoor.`;
      }} else {{
        disablePickPoint();
        overlay.classList.add('active');
      }}
    }}

    function disablePickPoint() {{
      isPickPointActive = false;
      const btn = document.getElementById('btnPickPoint');
      const btnText = document.getElementById('btnPickText');
      if (btn) btn.classList.remove('active');
      if (btnText) btnText.textContent = 'Prikken op Kaart';
      document.getElementById('map').style.cursor = '';
    }}

    function cancelInteractiveTool() {{
      disableDrag();
      disablePickPoint();
      document.getElementById('actionBanner').classList.remove('active');
      if (activeMarkerId) {{
        document.getElementById('detailOverlay').classList.add('active');
      }}
    }}

    map.on('click', function(e) {{
      if (isPickPointActive && activeMarkerId) {{
        const newLat = e.latlng.lat;
        const newLng = e.latlng.lng;
        document.getElementById('editLat').value = newLat.toFixed(6);
        document.getElementById('editLng').value = newLng.toFixed(6);

        const itemObj = markersMap[activeMarkerId];
        itemObj.marker.setLatLng([newLat, newLng]);

        disablePickPoint();
        document.getElementById('actionBanner').classList.remove('active');

        // Heropen het detailkader automatisch zodat de nieuwe coördinaten en 'Positie Opslaan' knop zichtbaar zijn
        const overlay = document.getElementById('detailOverlay');
        overlay.classList.add('active');
        const acc = document.getElementById('adminEditAccordion');
        if (acc) acc.open = true;

        showToast('📍 Nieuwe positie gekozen! Klik nu op "Positie Opslaan" om te bevestigen.');
      }}
    }});

    function onManualCoordInputChange() {{
      if (!activeMarkerId) return;
      const newLat = parseFloat(document.getElementById('editLat').value);
      const newLng = parseFloat(document.getElementById('editLng').value);
      if (!isNaN(newLat) && !isNaN(newLng)) {{
        const itemObj = markersMap[activeMarkerId];
        itemObj.marker.setLatLng([newLat, newLng]);
      }}
    }}

    async function saveCurrentCoords() {{
      if (!activeMarkerId) return;
      const newLat = parseFloat(document.getElementById('editLat').value);
      const newLng = parseFloat(document.getElementById('editLng').value);

      if (isNaN(newLat) || isNaN(newLng) || newLat < 49.0 || newLat > 52.0 || newLng < 2.0 || newLng > 7.0) {{
        showToast('Ongeldige GPS coördinaten voor België (Lat: 49-52, Lng: 2-7)', 'warning');
        return;
      }}

      cancelInteractiveTool();
      document.getElementById('detailOverlay').classList.add('active');

      const itemObj = markersMap[activeMarkerId];
      const target = itemObj.data;
      target.lat = newLat;
      target.lng = newLng;
      target.is_custom_coord = true;

      itemObj.marker.setLatLng([newLat, newLng]);
      itemObj.marker.setIcon(createMarkerIcon(target, true));

      const saved = loadPersistedOverrides();
      saved[activeMarkerId] = {{ lat: newLat, lng: newLng }};
      savePersistedOverrides(saved);

      document.getElementById('coordCustomBadge').style.display = 'inline-block';
      document.getElementById('detailNavBtn').href = `https://www.google.com/maps/@?api=1&map_action=map&center=${{newLat}},${{newLng}}&zoom=18&basemap=satellite`;

      handleFilter();

      // Supabase Cloud save (upsert zodat ook nieuwe OVL-locaties direct aangemaakt & bewaard worden)
      if (supabaseConnected && supabaseClient) {{
        try {{
          const {{ error }} = await supabaseClient
            .from('locations')
            .upsert({{
              id: activeMarkerId,
              name: target.name,
              lat: newLat,
              lng: newLng,
              is_bundel: !!target.is_bundel,
              updated_at: new Date().toISOString()
            }}, {{ onConflict: 'id' }});
          if (error) {{
            console.error('Supabase save error:', error);
            showToast(`⚠️ Cloud fout: ${{error.message || 'Onbekend'}}. Wel lokaal bewaard.`, 'warning');
          }} else {{
            showToast(`☁️✓ Positie voor ${{target.name}} realtime opgeslagen in Supabase Cloud!`);
            return;
          }}
        }} catch (e) {{
          console.error('Supabase save error:', e);
          showToast(`⚠️ Cloud fout: ${{e.message}}. Wel lokaal bewaard.`, 'warning');
        }}
      }}

      let serverSaved = false;
      if (serverAvailable) {{
        try {{
          const res = await fetch('http://localhost:8055/api/save', {{
            method: 'POST',
            headers: {{ 'Content-Type': 'application/json' }},
            body: JSON.stringify({{ id: activeMarkerId, lat: newLat, lng: newLng }})
          }});
          if (res.ok) serverSaved = true;
        }} catch (e) {{}}
      }}

      if (serverSaved) {{
        showToast(`✓ Positie voor ${{target.name}} opgeslagen in bestand & browser!`);
      }} else {{
        showToast(`✓ Positie voor ${{target.name}} bewaard in browser (LocalStorage). 💡 Tip: Koppel via '☁️ Cloud Sync' voor serverside opslag.`);
      }}
    }}

    function resetCurrentCoords() {{
      if (!activeMarkerId) return;
      const itemObj = markersMap[activeMarkerId];
      const target = itemObj.data;

      cancelInteractiveTool();

      target.lat = target.original_lat;
      target.lng = target.original_lng;
      target.is_custom_coord = false;

      itemObj.marker.setLatLng([target.lat, target.lng]);
      itemObj.marker.setIcon(createMarkerIcon(target, false));

      document.getElementById('editLat').value = target.lat.toFixed(6);
      document.getElementById('editLng').value = target.lng.toFixed(6);
      document.getElementById('coordCustomBadge').style.display = 'none';

      const saved = loadPersistedOverrides();
      delete saved[activeMarkerId];
      savePersistedOverrides(saved);

      handleFilter();
      showToast(`Positie hersteld naar origineel voor ${{target.name}}`);
    }}

    // ==========================================
    // EXPORT & MODAL LOGIC
    // ==========================================

    function openExportModal() {{
      updateCustomCountBadge();
      document.getElementById('exportModal').classList.add('active');
    }}

    function closeExportModal() {{
      document.getElementById('exportModal').classList.remove('active');
    }}

    function downloadUpdatedJson() {{
      const updatedLocations = allItems.filter(x => !x.is_bundel).map(item => {{
        return {{
          id: item.id,
          name: item.name,
          cluster: item.cluster,
          zone: item.zone,
          zone_name: item.zone_name,
          has_bi: item.has_bi,
          bi_version: item.bi_version,
          type: item.type,
          moederbundel: item.moederbundel,
          sporen: item.sporen,
          adres: item.adres,
          toegang_weg: item.toegang_weg,
          beveiliging: item.beveiliging,
          ppgi_ref: item.ppgi_ref,
          aliases: item.aliases || [],
          lat: item.lat,
          lng: item.lng
        }};
      }});

      const updatedBundels = rawBundels.map((b, idx) => {{
        const item = allItems.find(x => x.id === 'bundel_' + idx);
        return {{
          ...b,
          lat: item ? item.lat : b.lat,
          lng: item ? item.lng : b.lng
        }};
      }});

      const fullJson = {{
        locations: updatedLocations,
        bundels: updatedBundels
      }};

      const blob = new Blob([JSON.stringify(fullJson, null, 2)], {{ type: 'application/json' }});
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'locs_gps.json';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
      showToast('📥 locs_gps.json succesvol gedownload!');
    }}

    function downloadUpdatedHtml() {{
      let html = document.documentElement.outerHTML;
      const blob = new Blob(['<!DOCTYPE html>' + String.fromCharCode(10) + html], {{ type: 'text/html' }});
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'kaart_bedieningen.html';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
      showToast('📄 Bijgewerkte kaart_bedieningen.html gedownload!');
    }}

    function copyModifiedCoordsToClipboard() {{
      const saved = loadPersistedOverrides();
      const keys = Object.keys(saved);
      if (keys.length === 0) {{
        showToast('Er zijn nog geen gewijzigde coördinaten om te kopiëren.', 'warning');
        return;
      }}

      let text = 'BI Generator - Gewijzigde GPS Coördinaten:\\n\\n';
      keys.forEach(k => {{
        const item = allItems.find(x => x.id === k);
        const name = item ? item.name : k;
        text += `${{name}} [${{k}}]: Lat: ${{saved[k].lat.toFixed(6)}}, Lng: ${{saved[k].lng.toFixed(6)}}\\n`;
      }});

      navigator.clipboard.writeText(text).then(() => {{
        showToast('📋 Gewijzigde coördinaten gekopieerd naar klembord!');
      }}).catch(() => {{
        showToast('Kopiëren niet toegestaan door browserbeveiliging.', 'warning');
      }});
    }}

    function resetAllOverrides() {{
      if (confirm('Weet je zeker dat je alle handmatige aanpassingen wilt wissen en terugkeren naar de fabrieksinstellingen?')) {{
        localStorage.removeItem(STORAGE_KEY);
        localStorage.removeItem(STORAGE_ALIASES_KEY);
        allItems.forEach(item => {{
          item.lat = item.original_lat;
          item.lng = item.original_lng;
          item.is_custom_coord = false;
          const m = markersMap[item.id].marker;
          m.setLatLng([item.lat, item.lng]);
          m.setIcon(createMarkerIcon(item, false));
        }});
        updateCustomCountBadge();
        handleFilter();
        closeExportModal();
        if (activeMarkerId) selectLocation(activeMarkerId, false);
        showToast('Alle aanpassingen gewist. Fabrieksinstellingen hersteld.');
      }}
    }}

    // ==========================================
    // PWA & MOBILE RESPONSIVE LOGIC
    // ==========================================
    function toggleMobileMenu() {{
      const drawer = document.getElementById('mobileMenuDrawer');
      const backdrop = document.getElementById('mobileDrawerBackdrop');
      const btn = document.getElementById('hamburgerBtn');
      if (drawer) drawer.classList.toggle('active');
      if (backdrop) backdrop.classList.toggle('active');
      if (btn) btn.classList.toggle('active');
    }}

    function closeMobileMenu() {{
      const drawer = document.getElementById('mobileMenuDrawer');
      const backdrop = document.getElementById('mobileDrawerBackdrop');
      const btn = document.getElementById('hamburgerBtn');
      if (drawer) drawer.classList.remove('active');
      if (backdrop) backdrop.classList.remove('active');
      if (btn) btn.classList.remove('active');
    }}

    document.addEventListener('keydown', (e) => {{
      if (e.key === 'Escape') closeMobileMenu();
    }});

    let mobileView = 'map';
    let deferredPrompt = null;

    function setMobileView(view) {{
      mobileView = view;
      const sidebar = document.querySelector('.sidebar');
      const btnMap = document.getElementById('btnMobMap');
      const btnList = document.getElementById('btnMobList');

      if (view === 'map') {{
        if (sidebar) sidebar.classList.remove('mobile-active');
        if (btnMap) btnMap.classList.add('active');
        if (btnList) btnList.classList.remove('active');
        if (map) {{
          setTimeout(() => map.invalidateSize(), 150);
        }}
      }} else {{
        if (sidebar) sidebar.classList.add('mobile-active');
        if (btnMap) btnMap.classList.remove('active');
        if (btnList) btnList.classList.add('active');
      }}
    }}

    // Auto update mobCount
    function updateMobileCount() {{
      const el = document.getElementById('mobCount');
      if (el) {{
        el.textContent = allItems.filter(x => !x.is_bundel && !x.is_merged).length;
      }}
    }}

    // PWA Service Worker Registration
    if ('serviceWorker' in navigator) {{
      window.addEventListener('load', () => {{
        navigator.serviceWorker.register('./sw.js?v=3')
          .then(reg => {{
            reg.update();
            console.log('PWA ServiceWorker geregistreerd:', reg.scope);
          }})
          .catch(err => console.log('SW fout (genegeerd):', err));
      }});
    }}

    // PWA Install Prompt Capture
    window.addEventListener('beforeinstallprompt', (e) => {{
      e.preventDefault();
      deferredPrompt = e;
      const btn = document.getElementById('btnInstallPwa');
      if (btn) btn.style.display = 'inline-flex';
    }});

    window.addEventListener('appinstalled', (evt) => {{
      showToast('✓ BI Generator is succesvol geïnstalleerd als app!');
      deferredPrompt = null;
    }});

    function installApp() {{
      const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) && !window.MSStream;
      const isStandalone = window.matchMedia('(display-mode: standalone)').matches || window.navigator.standalone === true;
      const modal = document.getElementById('installGuideModal');
      const body = document.getElementById('installModalBody');
      const nativeBtn = document.getElementById('btnTriggerNativeInstall');

      if (deferredPrompt) {{
        deferredPrompt.prompt();
        deferredPrompt.userChoice.then((choiceResult) => {{
          if (choiceResult.outcome === 'accepted') {{
            showToast('✓ BI Generator wordt geïnstalleerd!');
          }}
          deferredPrompt = null;
        }});
        return;
      }}

      let content = '';

      if (isStandalone) {{
        content += `
          <div style="background: rgba(16, 185, 129, 0.15); border: 1px solid #10b981; padding: 12px 14px; border-radius: 8px; margin-bottom: 14px; color: #a7f3d0; font-size: 13px;">
            <strong>✓ Je gebruikt de app momenteel al!</strong><br>
            BI Generator draait reeds als geïnstalleerde webapp in een zelfstandig venster.
          </div>
        `;
      }} else {{
        content += `
          <div style="margin-bottom: 14px; font-size: 13px; color: #cbd5e1;">
            Gebruik <strong>BI Generator</strong> als volwaardige webapp met eigen app-icoon en volledig scherm zonder browserbalken.
          </div>
        `;
      }}

      if (isIOS) {{
        content += `
          <div style="background:#1e293b; padding:12px 14px; border-radius:8px; border:1px solid #334155; font-size:13px; line-height:1.6; margin-bottom: 12px;">
            <strong style="color: #38bdf8;">🍎 Installatie op iPhone / iPad (Safari):</strong>
            <p style="margin-top:6px;">1. Tik onderaan in Safari op het <strong>Deel-icoon</strong> (het vierkantje met pijltje omhoog <span style="font-size:15px;">⎋</span>).</p>
            <p style="margin-top:6px;">2. Scroll omlaag en tik op <strong>"Zet op beginscherm"</strong> (met het plus-icoon <span style="font-size:15px;">➕</span>).</p>
            <p style="margin-top:6px;">3. Tik rechtsboven op <strong>"Voeg toe"</strong>.</p>
          </div>
        `;
      }} else {{
        content += `
          <div style="background:#1e293b; padding:12px 14px; border-radius:8px; border:1px solid #334155; font-size:13px; line-height:1.6; margin-bottom: 12px;">
            <strong style="color: #38bdf8;">📲 Normale Installatie:</strong>
            <p style="margin-top:6px;">• <strong>Android (Chrome):</strong> Tik rechtsboven op de drie puntjes <strong>⋮</strong> en kies <em>"App installeren"</em> of <em>"Toevoegen aan startscherm"</em>.</p>
            <p style="margin-top:6px;">• <strong>PC / Laptop (Edge & Chrome):</strong> Klik rechts in de adresbalk op het installatie-icoon <strong>⊕</strong> of kies via het menu <em>"BI Generator installeren"</em>.</p>
          </div>
        `;
      }}

      // Section specifically for "Zegt je browser 'Al geïnstalleerd'?"
      content += `
        <div style="background: rgba(245, 158, 11, 0.12); border: 1px solid rgba(245, 158, 11, 0.4); padding: 12px 14px; border-radius: 8px; font-size: 12px; line-height: 1.5; margin-bottom: 12px; color: #fde68a;">
          <strong style="color: #fbbf24; font-size: 13px;">⚠️ Zegt de browser dat de app al geïnstalleerd is?</strong>
          <p style="margin-top: 6px; color: #e2e8f0;">Dit gebeurt als Chrome of Edge de app eerder heeft geregistreerd op dit toestel. De browser weigert dan een tweede installatie.</p>
          <div style="margin-top: 8px; padding-left: 4px; color: #cbd5e1;">
            <p style="margin-bottom: 2px;"><strong style="color: #38bdf8;">1. Waar vind je hem op je toestel?</strong></p>
            <p style="margin-bottom: 4px;">• <em>Android:</em> Veeg omhoog naar je <strong>App-lijst (App Drawer)</strong> en zoek naar <strong>BI Generator</strong> (nieuwe apps komen niet altijd automatisch op het beginscherm!). Of tik in Chrome op <strong>⋮</strong> en kies bovenaan <em>"BI Generator openen"</em>.</p>
            <p style="margin-bottom: 8px;">• <em>PC/Laptop:</em> Druk op de <strong>Windows-toets</strong> en typ <strong>BI Generator</strong>. Of typ in Edge <code>edge://apps</code> (of Chrome <code>chrome://apps</code>).</p>
            <p style="margin-bottom: 2px;"><strong style="color: #38bdf8;">2. Wil je hem fris opnieuw installeren?</strong></p>
            <p style="margin-bottom: 4px;">• <em>Android:</em> Zoek het icoon in je app-lijst, houd 2 sec ingedrukt en tik op <strong>Verwijderen</strong>.</p>
            <p>• <em>PC/Laptop:</em> Ga naar <code>edge://apps</code> of <code>chrome://apps</code>, klik op de 3 puntjes naast BI Generator en kies <strong>Verwijderen</strong>.</p>
            <p style="margin-top: 4px; font-style: italic; color: #94a3b8;">Na verwijderen vernieuw je deze pagina en verschijnt de installatieoptie weer direct!</p>
          </div>
        </div>

        <div style="display: flex; gap: 8px; margin-top: 10px;">
          <button class="btn-modal-action" onclick="resetPwaAndCache()" style="background: #334155; font-size: 11px; padding: 8px 12px; border-color: #475569; width: 100%; justify-content: center;">
            🔄 Reset PWA-registratie & Cache
          </button>
        </div>
      `;

      if (nativeBtn) nativeBtn.style.display = 'none';
      body.innerHTML = content;
      modal.classList.add('active');
    }}

    async function resetPwaAndCache() {{
      try {{
        if ('serviceWorker' in navigator) {{
          const registrations = await navigator.serviceWorker.getRegistrations();
          for (let r of registrations) {{
            await r.unregister();
          }}
        }}
        if ('caches' in window) {{
          const keys = await caches.keys();
          for (let k of keys) {{
            await caches.delete(k);
          }}
        }}
        showToast('✓ Registratie & cache gewist. Pagina herlaadt...', 'success');
        setTimeout(() => {{
          window.location.reload(true);
        }}, 1000);
      }} catch (err) {{
        console.error('Reset error:', err);
        window.location.reload(true);
      }}
    }}

    function closeInstallModal() {{
      const modal = document.getElementById('installGuideModal');
      if (modal) modal.classList.remove('active');
    }}

    // When selecting a location on mobile, automatically switch back to map
    const origSelectLocation = selectLocation;
    selectLocation = function(id, zoomIn) {{
      origSelectLocation(id, zoomIn);
      if (window.innerWidth <= 768) {{
        setMobileView('map');
      }}
    }};

    // Initialize
    renderList(allItems);
    updateMobileCount();
    checkServerStatus();

    // __BI_DATA_AND_JAVASCRIPT__

    // Initialize BI tabs & review proposals
    populateBiSelectDropdown();
    renderPpgiProposals();
  </script>
</body>
</html>
'''

    # Post-process HTML replacements
    html = html.replace('<!-- __BI_STYLES__ -->', bvh.get_bi_styles())
    html = html.replace('<!-- __BI_HTML_MARKUP__ -->', bvh.get_bi_html_markup(locations))

    js_data = (
        f"const rawResolvedBIs = {json.dumps(resolved_bis, ensure_ascii=False)};\n"
        f"const rawHierarchicalLevels = {json.dumps(hierarchical_levels, ensure_ascii=False)};\n"
        f"const rawPpgiProposals = {json.dumps(ppgi_proposals, ensure_ascii=False)};\n"
        f"const rawDetailedTerminals = {json.dumps(detailed_terminals, ensure_ascii=False)};\n"
    )
    js_helper = """
    var BUNDEL_TO_TERMINAL_MAP = window.BUNDEL_TO_TERMINAL_MAP || {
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
    };

    function openBiForActiveLocation() {
      if (!activeMarkerId) return;
      let targetId = activeMarkerId;
      const item = (typeof allItems !== 'undefined') ? allItems.find(x => x.id === activeMarkerId) : null;
      if (item && item.is_bundel) {
        targetId = item.target_terminal_id || BUNDEL_TO_TERMINAL_MAP[activeMarkerId] || 'kortrijk_vorming';
      } else if (BUNDEL_TO_TERMINAL_MAP[activeMarkerId]) {
        targetId = BUNDEL_TO_TERMINAL_MAP[activeMarkerId];
      }
      currentSelectedBiTerminalId = targetId;
      switchMainTab('bi');
      const sel = document.getElementById('biTerminalSelect');
      if (sel) {
        sel.value = targetId;
      }
      if (typeof renderBiDocument === 'function') {
        renderBiDocument(targetId);
      }
    }
    """
    bi_js_payload = js_data + "\n" + js_helper + "\n" + bvh.get_bi_javascript()
    html = html.replace('// __BI_DATA_AND_JAVASCRIPT__', bi_js_payload)

    return html

if __name__ == '__main__':
    workspace_dir = r'd:\Users\BKU\BartVercaempst\OneDrive - Deutsche Bahn\Documents\26-AI-Projecten\BI Generator'
    json_path = os.path.join(workspace_dir, 'locs_gps.json')
    if not os.path.exists(json_path):
        json_path = os.path.expandvars('%TEMP%\\locs_gps.json')
    
    with open(json_path, encoding='utf-8') as f:
        data = json.load(f)
    
    html = build_map_html(data['locations'], data.get('bundels', []))
    
    # Save to workspace (both kaart_bedieningen.html and index.html for GitHub Pages)
    ws_html = os.path.join(workspace_dir, 'kaart_bedieningen.html')
    with open(ws_html, 'w', encoding='utf-8') as f:
        f.write(html)

    ws_index = os.path.join(workspace_dir, 'index.html')
    with open(ws_index, 'w', encoding='utf-8') as f:
        f.write(html)
        
    # Save to artifact directory
    artifact_dir = r'C:\Users\bartvercaempst\.gemini\antigravity\brain\ef3e86e7-5525-45fe-83e0-530122591b51'
    art_html = os.path.join(artifact_dir, 'kaart_bedieningen.html')
    with open(art_html, 'w', encoding='utf-8') as f:
        f.write(html)
        
    print(f"Generated successfully: written to {ws_html}, {ws_index} and {art_html}")
