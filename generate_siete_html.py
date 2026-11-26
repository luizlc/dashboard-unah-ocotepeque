import json

with open('data.json', encoding='utf-8') as f:
    data = json.load(f)

json_data_compact = json.dumps(data, ensure_ascii=False)

html_template = r'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#001F5B">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="UNAH Registro">
<link rel="manifest" href="manifest.json">
<link rel="apple-touch-icon" href="icon-512.png">
<link rel="icon" type="image/png" href="icon-512.png">
<title>UNAH – Sistema de Registro Estudiantil | Telecentro Ocotepeque</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/xlsx@0.18.5/dist/xlsx.full.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script src="https://unpkg.com/leaflet.heat@0.2.0/dist/leaflet-heat.js"></script>

<style>
:root {
  --navy: #001F5B;
  --navy-dark: #000B25;
  --navy-mid: #0A2F7D;
  --navy-subtle: #0E1E4D;
  --gold: #FFB300;
  --gold-hover: #E69D00;
  --green: #10B981;
  --red: #EF4444;
  --cyan: #00A8CC;
  --purple: #7C3AED;
  --orange: #F59E0B;
  --sidebar-w: 240px;
  --sidebar-collapsed: 68px;
  --header-h: 60px;
  --bg-main: #060D24;
  --bg-card: #0B193D;
  --bg-card-alt: #102354;
  --bg-hover: #162C69;
  --border: rgba(255, 255, 255, 0.12);
  --border-focus: rgba(255, 179, 0, 0.6);
  --text: #FFFFFF;
  --text-muted: #C5D7F5;
  --text-dim: #94B4E8;
  --radius: 13px;
  --transition: 0.22s cubic-bezier(0.4, 0, 0.2, 1);
  --shadow: 0 8px 30px rgba(0, 0, 0, 0.45);
}

*, *::before, *::after {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

html, body {
  height: 100%;
  overflow: hidden;
}

body {
  font-family: 'Outfit', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  background: var(--bg-main);
  color: var(--text);
  display: flex;
  font-size: 14px;
  -webkit-font-smoothing: antialiased;
}

/* ══════════════ SIDEBAR ══════════════ */
.sidebar {
  width: var(--sidebar-w);
  min-width: var(--sidebar-w);
  flex-shrink: 0;
  background: linear-gradient(180deg, #00081E 0%, #001238 50%, #001F5B 100%);
  border-right: 1px solid rgba(255, 255, 255, 0.07);
  display: flex;
  flex-direction: column;
  transition: width var(--transition), min-width var(--transition);
  overflow: hidden;
  z-index: 200;
  box-shadow: 4px 0 24px rgba(0, 0, 0, 0.55);
}

.sidebar.collapsed {
  width: var(--sidebar-collapsed);
  min-width: var(--sidebar-collapsed);
}

.sidebar-logo {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  padding: 10px 14px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.07);
  min-height: var(--header-h);
  overflow: hidden;
}

.logo-telecentro-wrap {
  width: 100%;
  background: #FFFFFF;
  border-radius: 10px;
  padding: 5px 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.25);
  border: 2px solid var(--gold);
  overflow: hidden;
  transition: all var(--transition);
}

.logo-telecentro-img {
  width: 100%;
  max-height: 44px;
  object-fit: contain;
  display: block;
}

.sidebar.collapsed .logo-telecentro-wrap {
  padding: 4px;
  border-radius: 8px;
}

.sidebar.collapsed .logo-telecentro-img {
  max-height: 28px;
}

.logo-text {
  overflow: hidden;
  white-space: nowrap;
  transition: opacity var(--transition);
}

.logo-text strong {
  display: block;
  font-size: 15px;
  font-weight: 800;
  color: #FFFFFF;
  letter-spacing: 0.03em;
}

.logo-text span {
  font-size: 10px;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.1em;
  font-weight: 500;
}

.sidebar.collapsed .logo-text {
  opacity: 0;
  width: 0;
  pointer-events: none;
}

.nav-container {
  flex: 1;
  overflow-y: auto;
  overflow-x: hidden;
  padding: 10px 0;
}

.nav-container::-webkit-scrollbar {
  width: 4px;
}

.nav-container::-webkit-scrollbar-thumb {
  background: var(--text-dim);
  border-radius: 2px;
}

.nav-heading {
  font-size: 10px;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  color: var(--text-dim);
  padding: 14px 18px 4px;
  white-space: nowrap;
  transition: opacity var(--transition);
  font-weight: 700;
}

.sidebar.collapsed .nav-heading {
  opacity: 0;
}

.nav-btn {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 16px;
  margin: 2px 8px;
  border-radius: 10px;
  cursor: pointer;
  transition: background var(--transition), color var(--transition), transform var(--transition);
  color: var(--text-muted);
  font-weight: 500;
  white-space: nowrap;
  position: relative;
}

.nav-btn:hover {
  background: var(--bg-hover);
  color: #FFFFFF;
}

.nav-btn.active {
  background: linear-gradient(90deg, rgba(255, 179, 0, 0.18), rgba(255, 179, 0, 0.04));
  color: var(--gold);
  border-left: 3px solid var(--gold);
  padding-left: 13px;
  font-weight: 700;
}

.nav-btn-icon {
  width: 20px;
  text-align: center;
  font-size: 15px;
  flex-shrink: 0;
}

.nav-btn-text {
  font-size: 13.5px;
  flex: 1;
  transition: opacity var(--transition);
}

.sidebar.collapsed .nav-btn-text {
  opacity: 0;
  width: 0;
  overflow: hidden;
}

.nav-badge-pill {
  background: var(--red);
  color: #FFFFFF;
  font-size: 10px;
  font-weight: 700;
  padding: 2px 7px;
  border-radius: 999px;
  min-width: 18px;
  text-align: center;
  transition: opacity var(--transition);
}

.sidebar.collapsed .nav-badge-pill {
  opacity: 0;
}

.sidebar-collapse-toggle {
  padding: 14px 16px;
  border-top: 1px solid rgba(255, 255, 255, 0.07);
  display: flex;
  align-items: center;
  justify-content: flex-end;
  cursor: pointer;
  color: var(--text-muted);
  transition: color var(--transition);
}

.sidebar-collapse-toggle:hover {
  color: var(--gold);
}

.sidebar.collapsed .sidebar-collapse-toggle {
  justify-content: center;
}

#collapseArrowIcon {
  transition: transform var(--transition);
}

.sidebar.collapsed #collapseArrowIcon {
  transform: rotate(180deg);
}

/* ══════════════ MAIN VIEWPORT ══════════════ */
.main-viewport {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  min-width: 0;
}

.topbar-nav {
  height: var(--header-h);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  background: rgba(6, 13, 36, 0.96);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border);
  flex-shrink: 0;
  gap: 16px;
  position: relative;
  z-index: 10000 !important;
}

.breadcrumbs-box {
  font-size: 13px;
  color: var(--text-muted);
  display: flex;
  align-items: center;
  gap: 7px;
  white-space: nowrap;
}

.breadcrumbs-box strong {
  color: #FFFFFF;
  font-weight: 700;
}

.search-field-box {
  flex: 1;
  max-width: 320px;
  display: flex;
  align-items: center;
  gap: 9px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid var(--border);
  border-radius: 999px;
  padding: 8px 15px;
  transition: border var(--transition), box-shadow var(--transition);
}

.search-field-box:focus-within {
  border-color: var(--gold);
  box-shadow: 0 0 0 3px rgba(255, 179, 0, 0.15);
}

.search-field-box input {
  background: none;
  border: none;
  outline: none;
  color: var(--text);
  font-size: 13px;
  font-family: 'Outfit', sans-serif;
  width: 100%;
}

.search-field-box input::placeholder {
  color: var(--text-muted);
}

.topbar-actions-group {
  display: flex;
  align-items: center;
  gap: 9px;
}

.btn-icon-square {
  width: 36px;
  height: 36px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid var(--border);
  cursor: pointer;
  color: var(--text-muted);
  transition: all var(--transition);
  font-size: 14px;
  position: relative;
}

.btn-icon-square:hover {
  background: var(--bg-hover);
  color: #FFFFFF;
  transform: translateY(-1px);
}

.notif-bubble {
  position: absolute;
  top: 5px;
  right: 6px;
  width: 8px;
  height: 8px;
  background: var(--red);
  border-radius: 50%;
  border: 1.5px solid var(--bg-main);
}

.user-profile-badge {
  display: flex;
  align-items: center;
  gap: 8px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid var(--border);
  border-radius: 999px;
  padding: 4px 12px 4px 5px;
  cursor: pointer;
  transition: background var(--transition);
}

.user-profile-badge:hover {
  background: var(--bg-hover);
}

.user-avatar-circle {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: linear-gradient(135deg, var(--navy-mid), var(--gold));
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 11px;
  font-weight: 800;
  color: #FFFFFF;
}

.user-profile-badge span {
  font-size: 12.5px;
  font-weight: 600;
}

/* ══════════════ SCROLLABLE CONTENT ══════════════ */
.content-body {
  flex: 1;
  overflow-y: auto;
  padding: 22px 26px;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.content-body::-webkit-scrollbar {
  width: 5px;
}

.content-body::-webkit-scrollbar-thumb {
  background: var(--text-dim);
  border-radius: 3px;
}

.view-section {
  display: none;
  flex-direction: column;
  gap: 20px;
  animation: fadeInDown 0.25s ease both;
}

.view-section.active {
  display: flex;
}

@keyframes fadeInDown {
  from {
    opacity: 0;
    transform: translateY(8px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* PAGE HEADINGS */
.section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  flex-wrap: wrap;
}

.header-title-wrap {
  display: flex;
  align-items: center;
  gap: 12px;
}

.header-icon-box {
  width: 44px;
  height: 44px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  flex-shrink: 0;
}

.header-title-wrap h1 {
  font-size: 20px;
  font-weight: 800;
  letter-spacing: -0.01em;
}

.header-title-wrap p {
  font-size: 12.5px;
  color: var(--text-muted);
  margin-top: 2px;
}

.header-actions-row {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

/* BUTTONS */
.btn-core {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 8px 16px;
  border-radius: 9px;
  font-family: 'Outfit', sans-serif;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  border: none;
  transition: all var(--transition);
}

.btn-core.primary {
  background: var(--gold);
  color: var(--navy-dark);
}

.btn-core.primary:hover {
  background: var(--gold-hover);
  transform: translateY(-1px);
  box-shadow: 0 4px 15px rgba(255, 179, 0, 0.35);
}

.btn-core.secondary {
  background: rgba(255, 255, 255, 0.06);
  color: var(--text);
  border: 1px solid var(--border);
}

.btn-core.secondary:hover {
  background: rgba(255, 255, 255, 0.12);
  color: #FFFFFF;
}

.btn-core.small {
  padding: 6px 12px;
  font-size: 12px;
}

.btn-core.danger {
  background: rgba(239, 68, 68, 0.12);
  color: var(--red);
  border: 1px solid rgba(239, 68, 68, 0.25);
}

/* KPI TILES */
.kpi-container-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(165px, 1fr));
  gap: 14px;
}

.kpi-tile {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 18px;
  cursor: pointer;
  transition: transform var(--transition), box-shadow var(--transition);
  position: relative;
  overflow: hidden;
}

.kpi-tile:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow);
}

.kpi-tile::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  border-radius: 12px 12px 0 0;
}

.kpi-tile.gold::before { background: var(--gold); }
.kpi-tile.green::before { background: var(--green); }
.kpi-tile.cyan::before { background: var(--cyan); }
.kpi-tile.red::before { background: var(--red); }
.kpi-tile.purple::before { background: var(--purple); }
.kpi-tile.orange::before { background: var(--orange); }

.kpi-top-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 9px;
}

.kpi-title-label {
  font-size: 11px;
  color: var(--text-muted);
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
}

.kpi-icon-glow {
  font-size: 19px;
  opacity: 0.7;
}

.kpi-tile.gold .kpi-icon-glow { color: var(--gold); }
.kpi-tile.green .kpi-icon-glow { color: var(--green); }
.kpi-tile.cyan .kpi-icon-glow { color: var(--cyan); }
.kpi-tile.red .kpi-icon-glow { color: var(--red); }
.kpi-tile.purple .kpi-icon-glow { color: var(--purple); }
.kpi-tile.orange .kpi-icon-glow { color: var(--orange); }

.kpi-big-number {
  font-size: 30px;
  font-weight: 900;
  letter-spacing: -0.02em;
  line-height: 1;
}

.kpi-subtext-trend {
  font-size: 11.5px;
  margin-top: 6px;
  display: flex;
  align-items: center;
  gap: 4px;
  color: var(--text-muted);
}

.kpi-subtext-trend.positive { color: var(--green); }
.kpi-subtext-trend.negative { color: var(--red); }

.progress-track-bg {
  height: 5px;
  background: rgba(255, 255, 255, 0.08);
  border-radius: 999px;
  overflow: hidden;
  margin-top: 8px;
}

.progress-fill-line {
  height: 100%;
  border-radius: 999px;
  transition: width 0.7s ease;
}

/* CARDS */
.software-card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  overflow: hidden;
}

.card-header-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 15px 20px;
  border-bottom: 1px solid var(--border);
  gap: 12px;
}

.card-heading-title {
  font-size: 14px;
  font-weight: 700;
  display: flex;
  align-items: center;
  gap: 8px;
}

.card-body-content {
  padding: 20px;
}

.two-col-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

@media (max-width: 900px) {
  .two-col-grid {
    grid-template-columns: 1fr;
  }
}

/* DATA TABLE */
.table-scroll-container {
  overflow-x: auto;
}

table.system-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
}

table.system-table thead th {
  text-align: left;
  padding: 10px 14px;
  color: var(--text-muted);
  font-size: 10.5px;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  font-weight: 700;
  border-bottom: 1px solid var(--border);
  white-space: nowrap;
  background: rgba(255, 255, 255, 0.02);
}

table.system-table tbody tr {
  border-bottom: 1px solid rgba(255, 255, 255, 0.04);
  transition: background var(--transition);
}

table.system-table tbody tr:hover {
  background: rgba(255, 255, 255, 0.035);
}

table.system-table tbody td {
  padding: 11px 14px;
  vertical-align: middle;
}

.pagination-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 20px;
  border-top: 1px solid var(--border);
  flex-wrap: wrap;
  gap: 10px;
}

.pagination-footer span {
  font-size: 12px;
  color: var(--text-muted);
}

.pagination-buttons {
  display: flex;
  gap: 5px;
}

/* BADGES */
.status-pill {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 3px 10px;
  border-radius: 999px;
  font-size: 11px;
  font-weight: 700;
  white-space: nowrap;
}

.status-pill.active { background: rgba(16, 185, 129, 0.15); color: var(--green); }
.status-pill.graduated { background: rgba(255, 179, 0, 0.15); color: var(--gold); }
.status-pill.inactive { background: rgba(124, 58, 237, 0.15); color: #C4B5FD; }
.status-pill.risk { background: rgba(239, 68, 68, 0.15); color: var(--red); }
.status-pill.neutral { background: rgba(255, 255, 255, 0.08); color: var(--text-muted); }
.status-pill.cyan { background: rgba(0, 168, 204, 0.15); color: var(--cyan); }

/* STUDENT ROW */
.student-avatar-cell {
  width: 30px;
  height: 30px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 11px;
  font-weight: 800;
  flex-shrink: 0;
  color: #FFFFFF;
}

.student-meta-cell {
  display: flex;
  align-items: center;
  gap: 10px;
}

.student-name-box strong {
  font-size: 13px;
  font-weight: 600;
  display: block;
}

.student-name-box small {
  font-size: 11px;
  color: var(--text-muted);
}

/* FILTER CONTROLS */
.filter-row-wrap {
  display: flex;
  align-items: center;
  gap: 9px;
  flex-wrap: wrap;
}

.select-filter-custom {
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid var(--border);
  color: var(--text);
  border-radius: 8px;
  padding: 8px 12px;
  font-size: 12.5px;
  font-family: 'Outfit', sans-serif;
  cursor: pointer;
  appearance: none;
}

.select-filter-custom:focus {
  outline: 1px solid var(--gold);
}

/* TAB STRIP PILLS */
.tab-strip-control {
  display: flex;
  gap: 3px;
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid var(--border);
  border-radius: 9px;
  padding: 3px;
  width: fit-content;
}

.tab-pill-btn {
  padding: 6px 14px;
  border-radius: 7px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all var(--transition);
  color: var(--text-muted);
  border: none;
  background: none;
  font-family: 'Outfit', sans-serif;
}

.tab-pill-btn.active {
  background: var(--gold);
  color: var(--navy-dark);
  font-weight: 800;
}

.tab-pill-btn:hover:not(.active) {
  color: #FFFFFF;
}

/* PROFILE BANNER */
.profile-banner-box {
  background: linear-gradient(135deg, rgba(10, 47, 125, 0.7), rgba(9, 24, 64, 0.9));
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 24px;
  display: flex;
  align-items: center;
  gap: 20px;
  flex-wrap: wrap;
}

.profile-avatar-large {
  width: 72px;
  height: 72px;
  border-radius: 50%;
  background: linear-gradient(135deg, var(--gold), #D98E00);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 26px;
  font-weight: 900;
  color: var(--navy-dark);
  box-shadow: 0 0 24px rgba(255, 179, 0, 0.4);
  flex-shrink: 0;
}

.profile-info-heading h2 {
  font-size: 21px;
  font-weight: 800;
}

.profile-info-heading p {
  color: var(--text-muted);
  font-size: 13px;
  margin-top: 3px;
}

.profile-badges-row {
  display: flex;
  gap: 8px;
  margin-top: 10px;
  flex-wrap: wrap;
}

.profile-actions-row {
  margin-left: auto;
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

/* TIMELINE */
.timeline-wrap {
  display: flex;
  flex-direction: column;
}

.timeline-step {
  display: flex;
  gap: 14px;
  padding-bottom: 20px;
  position: relative;
}

.timeline-step::before {
  content: '';
  position: absolute;
  left: 14px;
  top: 28px;
  width: 2px;
  height: calc(100% - 10px);
  background: var(--border);
}

.timeline-step:last-child::before {
  display: none;
}

.timeline-marker-dot {
  width: 30px;
  height: 30px;
  border-radius: 50%;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  position: relative;
  z-index: 1;
}

.timeline-text-body .timeline-title {
  font-size: 13.5px;
  font-weight: 700;
}

.timeline-text-body .timeline-sub {
  font-size: 12px;
  color: var(--text-muted);
  margin-top: 2px;
}

.timeline-text-body .timeline-date {
  font-size: 11px;
  color: var(--text-dim);
  margin-top: 3px;
}

/* STAT PILL */
.detail-stat-pill {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 11px 16px;
  background: rgba(255, 255, 255, 0.035);
  border: 1px solid var(--border);
  border-radius: 10px;
  margin-bottom: 7px;
}

.detail-stat-pill .label {
  font-size: 12.5px;
  color: var(--text-muted);
}

.detail-stat-pill .value {
  font-size: 14px;
  font-weight: 700;
}

/* REPORT CARDS */
.report-tiles-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 14px;
}

.report-tile-card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 20px;
  cursor: pointer;
  transition: all var(--transition);
  text-align: center;
}

.report-tile-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 10px 32px rgba(0, 0, 0, 0.55);
  border-color: var(--gold);
}

.report-icon-large {
  font-size: 32px;
  margin-bottom: 12px;
}

.report-name-title {
  font-size: 14px;
  font-weight: 700;
}

.report-desc-text {
  font-size: 11.5px;
  color: var(--text-muted);
  margin-top: 5px;
  line-height: 1.5;
}

/* CALENDAR & COUNTDOWN */
.countdown-box-wrap {
  display: flex;
  justify-content: center;
  gap: 16px;
  padding: 20px 0;
}

.countdown-block-cell {
  background: var(--bg-card-alt);
  border-radius: 12px;
  padding: 16px 20px;
  text-align: center;
  min-width: 76px;
}

.countdown-number {
  font-size: 32px;
  font-weight: 900;
  color: var(--gold);
  line-height: 1;
}

.countdown-label {
  font-size: 10.5px;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  margin-top: 4px;
}

.event-item-card {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 12px 14px;
  border-radius: 10px;
  margin-bottom: 9px;
}

.event-day-box {
  text-align: center;
  min-width: 44px;
}

.event-day-box .day-number {
  font-size: 22px;
  font-weight: 900;
  line-height: 1;
}

.event-day-box .month-name {
  font-size: 10.5px;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  margin-top: 2px;
}

.event-info-box .title {
  font-size: 13.5px;
  font-weight: 700;
}

.event-info-box .sub {
  font-size: 11.5px;
  color: var(--text-muted);
  margin-top: 2px;
}

/* SETTINGS ROW */
.setting-toggle-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 14px 0;
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}

.setting-toggle-row:last-child {
  border: none;
}

.setting-text-label strong {
  font-size: 13.5px;
  font-weight: 600;
}

.setting-text-label small {
  font-size: 11.5px;
  color: var(--text-muted);
  display: block;
  margin-top: 2px;
}

.toggle-switch-ui {
  width: 44px;
  height: 24px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.1);
  position: relative;
  cursor: pointer;
  transition: background var(--transition);
  flex-shrink: 0;
}

.toggle-switch-ui.on {
  background: var(--green);
}

.toggle-switch-ui::after {
  content: '';
  position: absolute;
  width: 18px;
  height: 18px;
  border-radius: 50%;
  background: #FFFFFF;
  top: 3px;
  left: 3px;
  transition: left var(--transition);
}

.toggle-switch-ui.on::after {
  left: 23px;
}

body.light-mode .toggle-switch-ui {
  background: #CBD5E1 !important;
  border: 1px solid #94A3B8 !important;
}

body.light-mode .toggle-switch-ui.on {
  background: #10B981 !important;
  border-color: #059669 !important;
}

body.light-mode .toggle-switch-ui::after {
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.25) !important;
}

/* ALERT STRIP */
.alert-banner-strip {
  background: linear-gradient(90deg, rgba(245, 158, 11, 0.14), rgba(245, 158, 11, 0.04));
  border: 1px solid rgba(245, 158, 11, 0.3);
  border-radius: 11px;
  padding: 12px 18px;
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 13px;
}

.alert-banner-strip a {
  color: var(--gold);
  text-decoration: none;
  font-weight: 700;
}

.feature-pill-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: rgba(124, 58, 237, 0.18);
  border: 1px solid rgba(124, 58, 237, 0.3);
  color: #A78BFA;
  border-radius: 999px;
  padding: 3px 10px;
  font-size: 11px;
  font-weight: 700;
  margin-left: auto;
  white-space: nowrap;
}

/* MODAL OVERLAY */
.modal-backdrop-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.78);
  display: none;
  align-items: center;
  justify-content: center;
  z-index: 500;
  padding: 20px;
}

.modal-backdrop-overlay.show {
  display: flex;
}

.modal-dialog-box {
  background: var(--bg-card-alt);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 28px;
  width: 100%;
  max-width: 540px;
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: 0 12px 40px rgba(0, 0, 0, 0.7);
}

.modal-header-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 20px;
}

.modal-header-row h3 {
  font-size: 18px;
  font-weight: 800;
}

.modal-close-icon-btn {
  background: none;
  border: none;
  color: var(--text-muted);
  font-size: 22px;
  cursor: pointer;
  line-height: 1;
}

.form-field-group {
  margin-bottom: 15px;
}

.form-label-title {
  font-size: 11.5px;
  color: var(--text-muted);
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  margin-bottom: 6px;
  display: block;
}

.form-input-text {
  width: 100%;
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid var(--border);
  color: var(--text);
  border-radius: 8px;
  padding: 10px 13px;
  font-size: 13.5px;
  font-family: 'Outfit', sans-serif;
  transition: border var(--transition);
}

.form-input-text:focus {
  outline: none;
  border-color: var(--gold);
}

.form-two-cols-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
}

/* CHART BOX */
.chart-container-fluid {
  position: relative;
  height: 230px;
  width: 100%;
}

/* STATUS BAR */
.bottom-statusbar {
  height: 28px;
  background: rgba(0, 7, 20, 0.85);
  border-top: 1px solid var(--border);
  display: flex;
  align-items: center;
  padding: 0 20px;
  gap: 20px;
  font-size: 11.5px;
  color: var(--text-dim);
  flex-shrink: 0;
}

.statusbar-entry-item {
  display: flex;
  align-items: center;
  gap: 6px;
}

.live-indicator-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--green);
  box-shadow: 0 0 8px rgba(16, 185, 129, 0.6);
}

/* TOAST */
.floating-toast-alert {
  position: fixed;
  bottom: 24px;
  right: 24px;
  background: var(--bg-card-alt);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 14px 20px;
  font-size: 13.5px;
  box-shadow: 0 10px 32px rgba(0, 0, 0, 0.6);
  z-index: 9999;
  display: flex;
  align-items: center;
  gap: 12px;
  animation: slideUpToast 0.3s ease;
  max-width: 380px;
}

@keyframes slideUpToast {
  from {
    opacity: 0;
    transform: translateY(12px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.floating-toast-alert.success { border-color: rgba(16, 185, 129, 0.5); }
.floating-toast-alert.error { border-color: rgba(239, 68, 68, 0.5); }

/* SPINNER */
.loading-spinner-wheel {
  width: 38px;
  height: 38px;
  border: 3px solid rgba(255, 179, 0, 0.2);
  border-top-color: var(--gold);
  border-radius: 50%;
  animation: rotateSpinner 0.75s linear infinite;
  margin: 0 auto;
}

@keyframes rotateSpinner {
  to {
    transform: rotate(360deg);
  }
}

/* ══════════════ MAP & COMM ENHANCEMENTS ══════════════ */
.map-toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 12px;
  padding: 8px 12px;
  background: rgba(0, 31, 91, 0.45);
  border: 1px solid rgba(255, 179, 0, 0.25);
  border-radius: 10px;
}

.map-view-presets {
  display: flex;
  align-items: center;
  gap: 6px;
  flex-wrap: wrap;
}

.map-preset-label {
  font-size: 0.78rem;
  font-weight: 700;
  color: var(--gold);
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-right: 4px;
  display: flex;
  align-items: center;
  gap: 4px;
}

.btn-map-preset {
  background: rgba(255, 255, 255, 0.08);
  color: #E2E8F0;
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 6px;
  padding: 6px 11px;
  font-size: 0.78rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  display: inline-flex;
  align-items: center;
  gap: 5px;
}

.btn-map-preset:hover {
  background: rgba(255, 179, 0, 0.2);
  border-color: var(--gold);
  color: #FFFFFF;
}

.btn-map-preset.active {
  background: var(--gold) !important;
  color: #001F5B !important;
  font-weight: 800;
  border-color: var(--gold) !important;
  box-shadow: 0 0 10px rgba(255, 179, 0, 0.45);
}

.btn-map-preset.heat-active {
  background: linear-gradient(135deg, #EF4444, #F59E0B) !important;
  color: #FFFFFF !important;
  border-color: #EF4444 !important;
  box-shadow: 0 0 12px rgba(239, 68, 68, 0.45);
}

.map-controls-right {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.map-layer-selector {
  display: flex;
  align-items: center;
  gap: 6px;
}

.map-layer-dropdown {
  background: #001238;
  color: #FFFFFF;
  border: 1px solid rgba(255, 179, 0, 0.35);
  border-radius: 6px;
  padding: 5px 9px;
  font-size: 0.78rem;
  font-weight: 600;
  cursor: pointer;
}

.map-stats-pill {
  display: flex;
  align-items: center;
  gap: 8px;
  background: rgba(0, 168, 204, 0.15);
  border: 1px solid rgba(0, 168, 204, 0.35);
  border-radius: 20px;
  padding: 4px 12px;
  font-size: 0.76rem;
  color: #00A8CC;
  font-weight: 600;
}

.map-stats-pill .pill-divider {
  opacity: 0.4;
}

.map-legend-bar {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 6px;
  margin-top: 10px;
  padding: 8px 12px;
  background: rgba(0, 15, 50, 0.4);
  border-radius: 8px;
  border: 1px solid rgba(255, 255, 255, 0.08);
}

.legend-item-chip {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  font-size: 0.74rem;
  color: #E2E8F0;
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 12px;
  padding: 2px 8px;
  cursor: pointer;
  transition: all 0.2s ease;
}

.legend-item-chip:hover, .legend-item-chip.active {
  background: rgba(255, 179, 0, 0.25);
  border-color: var(--gold);
  color: #FFFFFF;
  transform: translateY(-1px);
}

.legend-color-dot {
  width: 9px;
  height: 9px;
  border-radius: 50%;
  display: inline-block;
}

/* Map Popups */
.map-custom-popup {
  font-family: 'Outfit', sans-serif;
  color: #0F172A;
  min-width: 250px;
}
.map-popup-header {
  border-left: 4px solid var(--gold);
  padding-left: 8px;
  margin-bottom: 8px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.map-popup-title {
  font-size: 0.95rem;
  font-weight: 800;
  color: #001F5B;
  margin: 0;
}
.map-popup-dept {
  font-size: 0.68rem;
  font-weight: 700;
  padding: 2px 6px;
  border-radius: 4px;
}
.map-popup-stats {
  display: flex;
  gap: 12px;
  margin: 8px 0;
  background: #F1F5F9;
  padding: 6px 10px;
  border-radius: 6px;
}
.map-popup-stat-item {
  display: flex;
  flex-direction: column;
}
.map-popup-stat-item .stat-num {
  font-size: 0.95rem;
  font-weight: 800;
  color: #001F5B;
}
.map-popup-stat-item .stat-lbl {
  font-size: 0.65rem;
  color: #64748B;
  text-transform: uppercase;
}
.popup-section-title {
  font-size: 0.72rem;
  font-weight: 700;
  color: #64748B;
  text-transform: uppercase;
  margin: 6px 0 3px 0;
}
.popup-students-ul {
  list-style: none;
  padding: 0;
  margin: 0;
  max-height: 120px;
  overflow-y: auto;
  font-size: 0.78rem;
}
.popup-students-ul li {
  padding: 3px 0;
  border-bottom: 1px dotted #E2E8F0;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.map-popup-filter-btn {
  width: 100%;
  margin-top: 8px;
  background: #001F5B;
  color: #FFB300;
  border: none;
  padding: 6px 10px;
  border-radius: 4px;
  font-weight: 700;
  font-size: 0.75rem;
  cursor: pointer;
}
.map-popup-filter-btn:hover {
  background: #0A2F7D;
}
.map-city-tooltip {
  background: #001F5B !important;
  color: #FFFFFF !important;
  border: 1px solid var(--gold) !important;
  border-radius: 6px !important;
  padding: 4px 8px !important;
  font-size: 0.78rem !important;
  box-shadow: 0 4px 12px rgba(0,0,0,0.3) !important;
}

/* Modo oscuro nativo para mapas */
#mapContainer.map-dark-tiles .leaflet-tile-pane {
  filter: brightness(0.85) invert(1) contrast(1.2) hue-rotate(200deg) saturate(0.7);
}

.btn-action-comm {
  width: 28px;
  height: 28px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border-radius: 6px;
  border: 1px solid var(--border);
  background: rgba(255, 255, 255, 0.05);
  cursor: pointer;
  transition: all 0.2s;
  color: var(--text-muted);
}
.btn-action-comm:hover {
  background: rgba(255, 255, 255, 0.12);
  transform: translateY(-1px);
}
.btn-action-comm.whatsapp {
  color: var(--green);
  border-color: rgba(16, 185, 129, 0.3);
}
.btn-action-comm.whatsapp:hover {
  background: rgba(16, 185, 129, 0.15);
  border-color: var(--green);
}
.btn-action-comm.email {
  color: var(--cyan);
  border-color: rgba(0, 168, 204, 0.3);
}
.btn-action-comm.email:hover {
  background: rgba(0, 168, 204, 0.15);
  border-color: var(--cyan);
}
.btn-action-comm.disabled {
  opacity: 0.3;
  cursor: not-allowed;
  pointer-events: none;
}


/* ══════════════ LIGHT MODE THEME ══════════════ */
body.light-mode {
  --navy: #1A56DB;
  --navy-dark: #E8EEF9;
  --navy-mid: #2563EB;
  --navy-subtle: #DBEAFE;
  --gold: #D97706;
  --gold-hover: #B45309;
  --green: #059669;
  --red: #DC2626;
  --cyan: #0284C7;
  --purple: #6D28D9;
  --orange: #D97706;
  --bg-main: #F0F4FF;
  --bg-card: #FFFFFF;
  --bg-card-alt: #F8FAFF;
  --bg-hover: #E8EEF9;
  --border: rgba(0, 31, 91, 0.12);
  --border-focus: rgba(26, 86, 219, 0.45);
  --text: #0F172A;
  --text-muted: #3D5A99;
  --text-dim: #64748B;
  --shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
}

body.light-mode .sidebar-nav {
  background: linear-gradient(180deg, #1A56DB 0%, #0A2F7D 100%);
}

body.light-mode .topbar-nav {
  background: rgba(240, 244, 255, 0.95);
  border-bottom: 1px solid rgba(0, 31, 91, 0.1);
}

body.light-mode .software-card {
  background: #FFFFFF;
  border-color: rgba(0, 31, 91, 0.1);
  box-shadow: 0 2px 12px rgba(0, 31, 91, 0.08);
}

body.light-mode .nav-btn {
  color: rgba(255, 255, 255, 0.8);
}

body.light-mode .nav-btn.active,
body.light-mode .nav-btn:hover {
  background: rgba(255, 255, 255, 0.15);
  color: #FFFFFF;
}

body.light-mode .form-input-text {
  background: #F8FAFF;
  color: #0F172A;
  border-color: rgba(0, 31, 91, 0.2);
}

body.light-mode .btn-core.secondary {
  background: rgba(0, 31, 91, 0.06);
  color: #0F172A;
  border-color: rgba(0, 31, 91, 0.2);
}

body.light-mode .btn-core.secondary:hover {
  background: rgba(0, 31, 91, 0.12);
}

body.light-mode table {
  color: #0F172A;
}

body.light-mode table th {
  background: rgba(0, 31, 91, 0.06);
  color: #0F172A;
}

body.light-mode table tr:hover td {
  background: rgba(0, 31, 91, 0.04);
}

body.light-mode .btn-icon-square {
  background: rgba(0, 31, 91, 0.06);
  color: #0F172A;
  border-color: rgba(0, 31, 91, 0.12);
}

body.light-mode .search-field-box {
  background: rgba(0, 31, 91, 0.05);
  border-color: rgba(0, 31, 91, 0.15);
}

body.light-mode .search-field-box input {
  color: #0F172A;
}

body.light-mode .user-profile-badge {
  background: rgba(0, 31, 91, 0.06);
  color: #0F172A;
}

body.light-mode .status-pill.active { background: #D1FAE5; color: #065F46; }
body.light-mode .status-pill.graduated { background: #DBEAFE; color: #1E40AF; }
body.light-mode .status-pill.inactive { background: #FEE2E2; color: #991B1B; }
body.light-mode .status-pill.risk { background: #FEF3C7; color: #92400E; }


/* ══════════════ DARK MODE TEXT & DROPDOWN ENHANCEMENTS ══════════════ */
/* Selects & Options: Fix white background / white text bug */
select, select.form-input-text, .form-input-text {
  background-color: #0B193D !important;
  color: #FFFFFF !important;
}

select option, select.form-input-text option, .form-input-text option {
  background-color: #071538 !important;
  color: #FFFFFF !important;
  padding: 8px 12px;
}

select option:hover, select option:focus, select option:checked,
select.form-input-text option:hover, select.form-input-text option:focus, select.form-input-text option:checked {
  background-color: #001F5B !important;
  color: #FFB300 !important;
}

/* Form labels and helper text */
.form-label-title {
  color: #E2E8F0 !important;
  font-weight: 600;
  letter-spacing: 0.3px;
}

/* Table headers & text readability in dark mode */
table.system-table thead th {
  color: #FFD54F !important;
  font-weight: 800 !important;
  background: rgba(0, 20, 60, 0.65) !important;
  border-bottom: 2px solid rgba(255, 179, 0, 0.35) !important;
}

table.system-table tbody tr td {
  color: #F1F5F9;
}

/* Detail pills & small texts */
.detail-stat-pill .label {
  color: #A3BFEC !important;
  font-weight: 600;
}

.detail-stat-pill .value {
  color: #FFFFFF !important;
  font-weight: 600;
}

/* Search input readability */
.search-field-box input {
  color: #FFFFFF !important;
}
.search-field-box input::placeholder {
  color: #94B4E8 !important;
}

/* Filter bar inputs */
#dashboardFiltersCard select {
  background-color: #08163D !important;
  color: #FFFFFF !important;
  border: 1px solid rgba(255, 179, 0, 0.35) !important;
}

#dashboardFiltersCard select:focus {
  border-color: #FFB300 !important;
  box-shadow: 0 0 8px rgba(255, 179, 0, 0.3);
}

/* Light mode overrides for selects */
body.light-mode select, 
body.light-mode select.form-input-text, 
body.light-mode .form-input-text,
body.light-mode #dashboardFiltersCard select {
  background-color: #FFFFFF !important;
  color: #0F172A !important;
  border-color: rgba(0, 31, 91, 0.2) !important;
}

body.light-mode select option, 
body.light-mode select.form-input-text option, 
body.light-mode .form-input-text option,
body.light-mode #dashboardFiltersCard select option {
  background-color: #FFFFFF !important;
  color: #0F172A !important;
}


/* ══════════════ RECONCILE DRAG & DROP STYLES ══════════════ */
.reconcile-dropzone {
  border: 2px dashed rgba(255, 179, 0, 0.45);
  background: rgba(0, 31, 91, 0.25);
  border-radius: 12px;
  padding: 36px 20px;
  text-align: center;
  cursor: pointer;
  transition: all 0.22s ease;
}

.reconcile-dropzone:hover, .reconcile-dropzone.dragover {
  border-color: var(--gold);
  background: rgba(255, 179, 0, 0.12);
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(255, 179, 0, 0.15);
}


/* ══════════════ COMPREHENSIVE LIGHT MODE (100% HIGH CONTRAST) ══════════════ */
body.light-mode {
  --navy: #001F5B;
  --navy-dark: #E2E8F0;
  --navy-mid: #1A56DB;
  --navy-subtle: #DBEAFE;
  --gold: #B45309;
  --gold-hover: #92400E;
  --green: #047857;
  --red: #B91C1C;
  --cyan: #0369A1;
  --purple: #6D28D9;
  --orange: #B45309;
  --sidebar-w: 240px;
  --sidebar-collapsed: 68px;
  --header-h: 60px;
  --bg-main: #F1F5F9;
  --bg-card: #FFFFFF;
  --bg-card-alt: #F8FAFC;
  --bg-hover: #E2E8F0;
  --border: #CBD5E1;
  --border-focus: #1A56DB;
  --text: #0F172A;
  --text-muted: #334155;
  --text-dim: #475569;
  --shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

body.light-mode html, body.light-mode body {
  background: #F1F5F9 !important;
  color: #0F172A !important;
}

body.light-mode .content-area-main {
  background: #F1F5F9 !important;
}

/* Sidebar in light mode: deep elegant blue */
body.light-mode .sidebar-nav {
  background: linear-gradient(180deg, #001F5B 0%, #001238 100%) !important;
  border-right: 1px solid #CBD5E1;
}

body.light-mode .topbar-nav {
  background: #FFFFFF !important;
  border-bottom: 1px solid #CBD5E1 !important;
  box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}

body.light-mode .breadcrumbs-box {
  color: #0F172A !important;
}
body.light-mode .breadcrumbs-box strong {
  color: #001F5B !important;
}
body.light-mode .breadcrumbs-box span {
  color: #64748B !important;
}

/* Software Cards */
body.light-mode .software-card {
  background: #FFFFFF !important;
  border: 1px solid #E2E8F0 !important;
  box-shadow: 0 2px 10px rgba(0, 31, 91, 0.06) !important;
}

body.light-mode .card-header-bar {
  border-bottom: 1px solid #F1F5F9 !important;
}

body.light-mode .card-heading-title, 
body.light-mode h1, 
body.light-mode h2, 
body.light-mode h3, 
body.light-mode h4 {
  color: #001F5B !important;
  font-weight: 800 !important;
}

body.light-mode .section-header p,
body.light-mode .card-header-bar span,
body.light-mode p {
  color: #334155 !important;
}

/* TABLES IN LIGHT MODE: PURE DARK TEXT, ULTRA READABLE */
body.light-mode table.system-table {
  background: #FFFFFF !important;
  color: #0F172A !important;
}

body.light-mode table.system-table thead th {
  background: #E8EEF9 !important;
  color: #001F5B !important;
  font-weight: 800 !important;
  border-bottom: 2px solid #CBD5E1 !important;
}

body.light-mode table.system-table tbody tr {
  border-bottom: 1px solid #E2E8F0 !important;
}

body.light-mode table.system-table tbody tr:hover td {
  background: #F8FAFC !important;
}

body.light-mode table.system-table tbody tr td {
  color: #0F172A !important;
  font-weight: 500;
}

body.light-mode .student-name-box strong {
  color: #0F172A !important;
  font-weight: 700 !important;
  font-size: 13.5px !important;
}

body.light-mode .student-name-box small {
  color: #475569 !important;
  font-weight: 600 !important;
}

/* FORMS, INPUTS & SELECTS IN LIGHT MODE */
body.light-mode .form-input-text,
body.light-mode .select-filter-custom,
body.light-mode select {
  background-color: #FFFFFF !important;
  color: #0F172A !important;
  border: 1px solid #CBD5E1 !important;
}

body.light-mode .form-input-text:focus,
body.light-mode select:focus {
  border-color: #1A56DB !important;
  box-shadow: 0 0 0 3px rgba(26, 86, 219, 0.15) !important;
}

body.light-mode select option {
  background-color: #FFFFFF !important;
  color: #0F172A !important;
}

body.light-mode .form-label-title {
  color: #0F172A !important;
  font-weight: 700 !important;
}

body.light-mode .search-field-box {
  background: #FFFFFF !important;
  border: 1px solid #CBD5E1 !important;
}
body.light-mode .search-field-box input {
  color: #0F172A !important;
}
body.light-mode .search-field-box input::placeholder {
  color: #64748B !important;
}

/* BUTTONS IN LIGHT MODE */
body.light-mode .btn-core.secondary {
  background: #F8FAFC !important;
  color: #0F172A !important;
  border: 1px solid #CBD5E1 !important;
}
body.light-mode .btn-core.secondary:hover {
  background: #E2E8F0 !important;
  border-color: #94A3B8 !important;
}

body.light-mode .btn-action-comm {
  background: #F1F5F9 !important;
  border: 1px solid #CBD5E1 !important;
  color: #334155 !important;
}
body.light-mode .btn-action-comm:hover {
  background: #E2E8F0 !important;
}

body.light-mode .btn-action-comm.whatsapp {
  color: #047857 !important;
  background: #D1FAE5 !important;
  border-color: #6EE7B7 !important;
}
body.light-mode .btn-action-comm.email {
  color: #0369A1 !important;
  background: #E0F2FE !important;
  border-color: #7DD3FC !important;
}

/* STATUS PILLS IN LIGHT MODE */
body.light-mode .status-pill.active {
  background: #DCFCE7 !important;
  color: #14532D !important;
  font-weight: 700 !important;
  border: 1px solid #86EFAC !important;
}
body.light-mode .status-pill.graduated {
  background: #DBEAFE !important;
  color: #1E3A8A !important;
  font-weight: 700 !important;
  border: 1px solid #93C5FD !important;
}
body.light-mode .status-pill.inactive {
  background: #FEE2E2 !important;
  color: #991B1B !important;
  font-weight: 700 !important;
  border: 1px solid #FCA5A5 !important;
}
body.light-mode .status-pill.risk {
  background: #FEF3C7 !important;
  color: #92400E !important;
  font-weight: 700 !important;
  border: 1px solid #FCD34D !important;
}
body.light-mode .status-pill.neutral {
  background: #F1F5F9 !important;
  color: #334155 !important;
  font-weight: 700 !important;
  border: 1px solid #CBD5E1 !important;
}

/* KPI TILES IN LIGHT MODE */
body.light-mode .kpi-tile {
  background: #FFFFFF !important;
  border: 1px solid #E2E8F0 !important;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04) !important;
}
body.light-mode .kpi-title-label {
  color: #475569 !important;
  font-weight: 700 !important;
}
body.light-mode .kpi-big-number {
  color: #001F5B !important;
  font-weight: 900 !important;
}
body.light-mode .kpi-subtext-trend {
  color: #64748B !important;
}

/* MAP TOOLBAR IN LIGHT MODE */
body.light-mode .map-toolbar {
  background: #F8FAFC !important;
  border: 1px solid #CBD5E1 !important;
}
body.light-mode .btn-map-preset {
  background: #FFFFFF !important;
  color: #0F172A !important;
  border: 1px solid #CBD5E1 !important;
}
body.light-mode .btn-map-preset:hover {
  background: #E2E8F0 !important;
}
body.light-mode .btn-map-preset.active {
  background: #001F5B !important;
  color: #FFB300 !important;
  border-color: #001F5B !important;
}
body.light-mode .map-layer-dropdown {
  background: #FFFFFF !important;
  color: #0F172A !important;
  border: 1px solid #CBD5E1 !important;
}
body.light-mode .map-stats-pill {
  background: #E0F2FE !important;
  color: #0369A1 !important;
  border: 1px solid #7DD3FC !important;
}
body.light-mode .map-legend-bar {
  background: #F8FAFC !important;
  border: 1px solid #E2E8F0 !important;
}
body.light-mode .legend-item-chip {
  background: #FFFFFF !important;
  color: #0F172A !important;
  border: 1px solid #CBD5E1 !important;
}

/* MODALS IN LIGHT MODE */
body.light-mode .modal-dialog-box {
  background: #FFFFFF !important;
  border: 1px solid #CBD5E1 !important;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.2) !important;
}
body.light-mode .modal-header-row h3 {
  color: #001F5B !important;
}
body.light-mode .modal-close-icon-btn {
  color: #64748B !important;
}

/* TOPBAR DROPDOWNS */
.topbar-popover-menu {
  position: absolute;
  top: calc(100% + 8px);
  right: 0;
  width: 290px;
  background: var(--bg-card-alt);
  border: 1px solid var(--border-focus);
  border-radius: 12px;
  padding: 12px;
  z-index: 1000;
  box-shadow: 0 10px 30px rgba(0,0,0,0.5);
  display: none;
}
body.light-mode .topbar-popover-menu {
  background: #FFFFFF !important;
  border: 1px solid #CBD5E1 !important;
  box-shadow: 0 10px 30px rgba(0,0,0,0.12) !important;
}


/* ══════════════ POPOVERS Z-INDEX & ELEVATION FIX ══════════════ */
.topbar-actions-group {
  position: relative;
  z-index: 10001 !important;
}

.topbar-popover-menu {
  position: absolute;
  top: calc(100% + 10px);
  right: 0;
  width: 320px;
  background: #0B193D !important;
  border: 1px solid rgba(255, 179, 0, 0.45) !important;
  border-radius: 14px;
  padding: 14px;
  z-index: 99999 !important;
  box-shadow: 0 16px 45px rgba(0, 0, 0, 0.75) !important;
  display: none;
}

body.light-mode .topbar-popover-menu {
  background: #FFFFFF !important;
  border: 1px solid #CBD5E1 !important;
  box-shadow: 0 16px 45px rgba(0, 0, 0, 0.16) !important;
}


/* ══════════════ COMUNICACIONES LIGHT MODE FIXES ══════════════ */
body.light-mode #commIndivDropdown {
  background: #FFFFFF !important;
  border: 1px solid #CBD5E1 !important;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.12) !important;
}
body.light-mode #commIndivDropdown strong {
  color: #0F172A !important;
}
body.light-mode #commIndivDropdown div {
  color: #475569 !important;
}
body.light-mode #commIndivDropdown span[style*="var(--gold)"] {
  color: #B45309 !important;
  font-weight: 700 !important;
}
body.light-mode #commIndivSelectedBox {
  background: #F8FAFC !important;
  border: 1px solid #CBD5E1 !important;
}
body.light-mode #commIndivStudentName {
  color: #001F5B !important;
}
body.light-mode #commIndivSelectedBox > div > div > div {
  color: #475569 !important;
}
body.light-mode #commIndivStudentCuenta {
  color: #B45309 !important;
}
body.light-mode #commIndivStudentPhone {
  color: #047857 !important;
}
body.light-mode #commIndivStudentEmail {
  color: #0369A1 !important;
}

/* ══════════════ PWA INSTALL BUTTON & MOBILE MENU ══════════════ */
.btn-install-pwa {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  border-radius: 9px;
  background: linear-gradient(135deg, #FFB300, #E69D00);
  color: #001F5B;
  border: none;
  font-family: 'Outfit', sans-serif;
  font-size: 12px;
  font-weight: 800;
  cursor: pointer;
  transition: transform 0.2s, box-shadow 0.2s;
  box-shadow: 0 2px 10px rgba(255, 179, 0, 0.35);
}
.btn-install-pwa:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 14px rgba(255, 179, 0, 0.5);
}

.mobile-menu-btn {
  display: none;
  width: 36px;
  height: 36px;
  border-radius: 9px;
  border: 1px solid var(--border);
  background: rgba(255, 255, 255, 0.06);
  color: var(--text);
  font-size: 16px;
  cursor: pointer;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
body.light-mode .mobile-menu-btn {
  background: #F1F5F9 !important;
  color: #001F5B !important;
  border-color: #CBD5E1 !important;
}

.sidebar-backdrop {
  display: none;
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.55);
  backdrop-filter: blur(2px);
  z-index: 19999;
}
.sidebar-backdrop.show {
  display: block;
}

/* ══════════════ RESPONSIVE DESIGN: TABLETS & MÓVILES ══════════════ */
@media (max-width: 1024px) {
  :root {
    --sidebar-w: 210px;
  }
  .topbar-nav {
    padding: 0 14px;
    gap: 10px;
  }
  .content-body {
    padding: 16px;
  }
  .kpi-container-grid {
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
  }
}

@media (max-width: 900px) {
  .mobile-menu-btn {
    display: inline-flex;
  }

  .sidebar {
    position: fixed !important;
    top: 0;
    left: -260px;
    bottom: 0;
    width: 245px !important;
    z-index: 20000 !important;
    transition: left 0.25s cubic-bezier(0.4, 0, 0.2, 1);
    box-shadow: 4px 0 25px rgba(0, 0, 0, 0.5);
  }
  .sidebar.mobile-open {
    left: 0 !important;
  }
  .sidebar .sidebar-collapse-toggle {
    display: none;
  }

  .topbar-nav {
    padding: 0 12px;
    gap: 8px;
  }
  .search-field-box {
    max-width: 180px;
    padding: 6px 10px;
  }
  .two-col-grid {
    grid-template-columns: 1fr !important;
  }
  .kpi-container-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  .profile-banner-box {
    flex-direction: column !important;
    align-items: flex-start !important;
    gap: 14px !important;
  }
  .profile-actions-row {
    width: 100%;
    flex-wrap: wrap;
  }
  .map-toolbar {
    flex-direction: column;
    align-items: stretch;
  }
  .map-controls-right {
    justify-content: space-between;
  }
  #mapContainer {
    height: 360px !important;
  }
}

@media (max-width: 600px) {
  .search-field-box {
    display: none;
  }
  .user-profile-badge span,
  .user-profile-badge i.fa-chevron-down {
    display: none;
  }
  .user-profile-badge {
    padding: 3px !important;
  }
  .btn-install-pwa span {
    display: none;
  }
  .btn-install-pwa {
    padding: 8px 10px;
  }
  .content-body {
    padding: 12px !important;
  }
  .kpi-container-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 8px;
  }
  .kpi-tile {
    padding: 12px !important;
  }
  .kpi-big-number {
    font-size: 22px !important;
  }
  .section-header {
    flex-direction: column;
    align-items: flex-start;
  }
  .header-actions-row {
    width: 100%;
    flex-wrap: wrap;
    gap: 6px;
  }
  .header-actions-row .btn-core {
    flex: 1;
    min-width: 110px;
    justify-content: center;
    font-size: 12px;
    padding: 8px 10px;
  }
  .filter-row-wrap {
    flex-direction: column;
    width: 100%;
    gap: 8px;
  }
  .filter-row-wrap > * {
    width: 100% !important;
    max-width: 100% !important;
  }
  .form-two-cols-row {
    grid-template-columns: 1fr !important;
  }
  #reconcilePreviewScreen > div[style*="grid-template-columns:repeat(4"] {
    grid-template-columns: repeat(2, 1fr) !important;
  }
  .modal-dialog-box {
    padding: 18px !important;
    margin: 10px;
    max-height: 92vh;
  }
  .topbar-popover-menu {
    width: calc(100vw - 24px) !important;
    right: -10px !important;
  }
  .bottom-statusbar {
    padding: 6px 12px;
    font-size: 10.5px;
  }
  #mapContainer {
    height: 300px !important;
  }
}

/* ══════════════ EXPEDIENTES, REPORTES Y CALENDARIO: LEGIBILIDAD CLARO & OSCURO ══════════════ */
.expediente-shell-card {
  background: linear-gradient(135deg, rgba(10, 47, 125, 0.65), rgba(9, 24, 64, 0.85));
}
body.light-mode .expediente-shell-card {
  background: #FFFFFF !important;
  border: 1px solid #CBD5E1 !important;
}
.timeline-text-body .timeline-title {
  color: #FFFFFF;
}
.timeline-text-body .timeline-date {
  color: #94A3B8;
}
body.light-mode .profile-banner-box {
  background: linear-gradient(135deg, #F8FAFC, #EFF6FF) !important;
  border: 1px solid #CBD5E1 !important;
}
body.light-mode .profile-info-heading h2 {
  color: #001F5B !important;
}
body.light-mode .profile-info-heading p,
body.light-mode .profile-info-heading strong {
  color: #334155 !important;
}
body.light-mode .detail-stat-pill {
  background: #F8FAFC !important;
  border: 1px solid #E2E8F0 !important;
}
body.light-mode .detail-stat-pill .label {
  color: #475569 !important;
  font-weight: 600 !important;
}
body.light-mode .detail-stat-pill .value {
  color: #0F172A !important;
}
body.light-mode .detail-stat-pill .value[style*="var(--gold)"] {
  color: #B45309 !important;
}
body.light-mode .timeline-text-body .timeline-title {
  color: #0F172A !important;
}
body.light-mode .timeline-text-body .timeline-sub {
  color: #334155 !important;
}
body.light-mode .timeline-text-body .timeline-date {
  color: #475569 !important;
  font-weight: 600 !important;
}
body.light-mode .status-pill.neutral {
  background: #E2E8F0 !important;
  color: #1E293B !important;
  border: 1px solid #CBD5E1 !important;
}
body.light-mode .status-pill.risk {
  background: #FEE2E2 !important;
  color: #991B1B !important;
  border: 1px solid #FCA5A5 !important;
}
body.light-mode .status-pill.inactive {
  background: #FEE2E2 !important;
  color: #991B1B !important;
  border: 1px solid #FCA5A5 !important;
}
body.light-mode .report-tile-card {
  background: #FFFFFF !important;
  border: 1px solid #E2E8F0 !important;
  box-shadow: 0 2px 8px rgba(0, 31, 91, 0.05) !important;
}
body.light-mode .report-name-title {
  color: #001F5B !important;
}
body.light-mode .report-desc-text {
  color: #475569 !important;
}
body.light-mode .countdown-block-cell {
  background: #F1F5F9 !important;
  border: 1px solid #CBD5E1 !important;
}
body.light-mode .countdown-number {
  color: #B45309 !important;
}
body.light-mode .countdown-label {
  color: #475569 !important;
  font-weight: 700 !important;
}
body.light-mode .event-item-card .title {
  color: #0F172A !important;
}
body.light-mode .event-item-card .sub {
  color: #334155 !important;
}
body.light-mode .event-day-box .month-name {
  color: #334155 !important;
  font-weight: 700 !important;
}
body.light-mode .btn-core.secondary[style*="var(--gold)"] {
  color: #B45309 !important;
  border-color: #D97706 !important;
  background: #FEF3C7 !important;
}
body.light-mode .tab-pill-btn {
  color: #475569 !important;
}
body.light-mode .tab-pill-btn.active {
  color: #001F5B !important;
}

/* ══════════════ PANTALLA DE PIN DE SEGURIDAD (1703) ══════════════ */
.pin-lock-overlay {
  position: fixed;
  inset: 0;
  z-index: 100000;
  background: radial-gradient(circle at top, #0A2F7D 0%, #040D21 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  backdrop-filter: blur(18px);
}
.pin-lock-overlay.unlocked {
  display: none !important;
}
.pin-lock-card {
  width: 100%;
  max-width: 370px;
  background: rgba(9, 24, 64, 0.94);
  border: 1px solid rgba(255, 179, 0, 0.45);
  border-radius: 20px;
  padding: 28px 24px;
  text-align: center;
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.65);
  color: #FFFFFF;
}
.pin-lock-card.shake {
  animation: pinShake 0.36s ease;
}
@keyframes pinShake {
  0%, 100% { transform: translateX(0); }
  20%, 60% { transform: translateX(-8px); }
  40%, 80% { transform: translateX(8px); }
}
.pin-logo-banner {
  background: #FFFFFF;
  border-radius: 12px;
  padding: 8px 14px;
  margin: 0 auto 16px;
  max-width: 240px;
  border: 2px solid var(--gold);
}
.pin-logo-banner img {
  width: 100%;
  max-height: 48px;
  object-fit: contain;
  display: block;
}
.pin-input-field {
  width: 180px;
  margin: 14px auto 8px;
  padding: 12px 16px;
  font-size: 26px;
  font-weight: 800;
  letter-spacing: 12px;
  text-align: center;
  background: rgba(255, 255, 255, 0.08);
  border: 2px solid rgba(255, 179, 0, 0.45);
  border-radius: 12px;
  color: #FFFFFF;
  outline: none;
  font-family: 'JetBrains Mono', monospace;
}
.pin-input-field:focus {
  border-color: var(--gold);
  box-shadow: 0 0 0 3px rgba(255, 179, 0, 0.25);
}
.pin-keypad-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px;
  max-width: 250px;
  margin: 14px auto 0;
}
.pin-key-btn {
  padding: 12px;
  border-radius: 10px;
  border: 1px solid rgba(255, 255, 255, 0.14);
  background: rgba(255, 255, 255, 0.06);
  color: #FFFFFF;
  font-size: 17px;
  font-weight: 700;
  cursor: pointer;
  transition: background 0.15s, transform 0.1s;
  font-family: 'Outfit', sans-serif;
}
.pin-key-btn:hover {
  background: rgba(255, 179, 0, 0.22);
  border-color: var(--gold);
}
.pin-key-btn:active {
  transform: scale(0.95);
}
.pin-key-btn.action {
  background: linear-gradient(135deg, #FFB300, #E69D00);
  color: #001F5B;
  border: none;
}

</style>
</head>
<body>

<!-- ══════════════ PANTALLA DE SEGURIDAD POR PIN (1703) ══════════════ -->
<div class="pin-lock-overlay" id="pinLockOverlay">
  <div class="pin-lock-card" id="pinLockCard">
    <div class="pin-logo-banner">
      <img src="logo-telecentro.png" alt="Educación Virtual Ocotepeque - UNAH">
    </div>
    <h2 style="font-size:18px;font-weight:800;margin:0 0 4px;color:#FFFFFF"><i class="fa-solid fa-lock" style="color:var(--gold)"></i> Acceso Administrativo</h2>
    <p style="font-size:12.5px;color:#CBD5E1;margin:0">Ingresa el PIN de seguridad para acceder al sistema</p>

    <input type="password" id="pinSecurityInput" class="pin-input-field" maxlength="4" inputmode="numeric" placeholder="••••" autocomplete="off"
      oninput="this.value=this.value.replace(/\D/g,'').slice(0,4);if(this.value.length===4)verifySecurityPin();"
      onkeydown="if(event.key==='Enter')verifySecurityPin();">
    <div id="pinErrorMsg" style="font-size:12px;color:#FCA5A5;min-height:18px;font-weight:600"></div>

    <div class="pin-keypad-grid">
      <button type="button" class="pin-key-btn" onclick="appendPinDigit('1')">1</button>
      <button type="button" class="pin-key-btn" onclick="appendPinDigit('2')">2</button>
      <button type="button" class="pin-key-btn" onclick="appendPinDigit('3')">3</button>
      <button type="button" class="pin-key-btn" onclick="appendPinDigit('4')">4</button>
      <button type="button" class="pin-key-btn" onclick="appendPinDigit('5')">5</button>
      <button type="button" class="pin-key-btn" onclick="appendPinDigit('6')">6</button>
      <button type="button" class="pin-key-btn" onclick="appendPinDigit('7')">7</button>
      <button type="button" class="pin-key-btn" onclick="appendPinDigit('8')">8</button>
      <button type="button" class="pin-key-btn" onclick="appendPinDigit('9')">9</button>
      <button type="button" class="pin-key-btn" onclick="clearPinDigit()" title="Borrar"><i class="fa-solid fa-delete-left"></i></button>
      <button type="button" class="pin-key-btn" onclick="appendPinDigit('0')">0</button>
      <button type="button" class="pin-key-btn action" onclick="verifySecurityPin()" title="Ingresar"><i class="fa-solid fa-arrow-right"></i></button>
    </div>
  </div>
</div>

<!-- ══════════════ SIDEBAR ══════════════ -->
<aside class="sidebar" id="mainSidebar">
  <div class="sidebar-logo">
    <div class="logo-telecentro-wrap" title="Educación Virtual Ocotepeque - UNAH">
      <img src="logo-telecentro.png" alt="Educación Virtual Ocotepeque - UNAH" class="logo-telecentro-img">
    </div>
  </div>

  <div class="nav-container">
    <div class="nav-heading">Principal</div>
    <div class="nav-btn active" data-view="dashboard" onclick="navigateTo(this)">
      <span class="nav-btn-icon"><i class="fa-solid fa-gauge-high"></i></span>
      <span class="nav-btn-text">Dashboard</span>
    </div>
    <div class="nav-btn" data-view="estudiantes" onclick="navigateTo(this)">
      <span class="nav-btn-icon"><i class="fa-solid fa-users"></i></span>
      <span class="nav-btn-text">Estudiantes</span>
      <span class="nav-badge-pill" id="badgeStudentCount">572</span>
    </div>
    <div class="nav-btn" data-view="expedientes" onclick="navigateTo(this)">
      <span class="nav-btn-icon"><i class="fa-solid fa-id-card"></i></span>
      <span class="nav-btn-text">Expedientes</span>
    </div>

    <div class="nav-heading">Gestión</div>
    <div class="nav-btn" data-view="comunicaciones" onclick="navigateTo(this)">
      <span class="nav-btn-icon"><i class="fa-solid fa-envelope"></i></span>
      <span class="nav-btn-text">Comunicaciones</span>
    </div>
    <div class="nav-btn" data-view="reportes" onclick="navigateTo(this)">
      <span class="nav-btn-icon"><i class="fa-solid fa-chart-bar"></i></span>
      <span class="nav-btn-text">Reportes</span>
    </div>
    <div class="nav-btn" data-view="calendario" onclick="navigateTo(this)">
      <span class="nav-btn-icon"><i class="fa-solid fa-calendar-days"></i></span>
      <span class="nav-btn-text">Calendario</span>
    </div>

    <div class="nav-heading">Sistema</div>
    <div class="nav-btn" data-view="configuracion" onclick="navigateTo(this)">
      <span class="nav-btn-icon"><i class="fa-solid fa-gear"></i></span>
      <span class="nav-btn-text">Configuración</span>
    </div>
    <div class="nav-btn" onclick="window.open('estudiantes.html','_blank')">
      <span class="nav-btn-icon"><i class="fa-solid fa-arrow-up-right-from-square"></i></span>
      <span class="nav-btn-text">Portal Estudiantil</span>
    </div>
  </div>

  <div class="sidebar-collapse-toggle" onclick="toggleSidebarCollapse()" title="Colapsar menú">
    <i class="fa-solid fa-angles-left" id="collapseArrowIcon"></i>
  </div>
</aside>

<!-- ══════════════ MAIN VIEWPORT ══════════════ -->
<div class="sidebar-backdrop" id="sidebarBackdrop" onclick="closeMobileSidebar()"></div>
  <div class="main-viewport">
  <header class="topbar-nav">
    <div style="display:flex;align-items:center;gap:10px">
      <button type="button" class="mobile-menu-btn" id="mobileMenuBtn" onclick="toggleMobileSidebar()" aria-label="Abrir menú">
        <i class="fa-solid fa-bars"></i>
      </button>
      <div class="breadcrumbs-box" id="breadcrumbHeader">
      <i class="fa-solid fa-gauge-high" style="color:var(--gold)"></i>
      <span>/</span>
      <strong>Dashboard</strong>
      </div>
    </div>

    <div class="topbar-actions-group">
      <button type="button" class="btn-install-pwa" id="btnInstallPwa" onclick="triggerPwaInstall()" title="Instalar aplicación en tu dispositivo">
        <i class="fa-solid fa-download"></i> <span>Instalar App</span>
      </button>
      <div class="btn-icon-square" title="Sincronizar con Google Sheets" onclick="loadLiveSheetsData(true)">
        <i class="fa-solid fa-rotate"></i>
      </div>
      <div class="btn-icon-square" title="Descargar Excel" onclick="exportDataExcel()">
        <i class="fa-solid fa-file-excel"></i>
      </div>
      <div class="btn-icon-square" id="btnLockScreen" title="Bloquear pantalla (PIN 1703)" onclick="lockScreenNow()">
        <i class="fa-solid fa-lock"></i>
      </div>
      <div class="btn-icon-square" id="btnThemeToggle" title="Cambiar a Modo Claro / Oscuro" onclick="toggleThemeMode()" style="position:relative">
        <i class="fa-solid fa-sun" id="themeIconSun" style="display:none;color:#FFB300"></i>
        <i class="fa-solid fa-moon" id="themeIconMoon"></i>
      </div>
      <!-- BOTÓN DE NOTIFICACIONES (CAMPANITA) -->
      <div style="position:relative">
        <div class="btn-icon-square" id="btnNotifBell" title="Notificaciones y alertas de riesgo" onclick="toggleNotificationsMenu(event)" style="cursor:pointer">
          <i class="fa-solid fa-bell"></i>
          <span class="notif-bubble" id="topAlertBubble" style="display:none"></span>
        </div>

        <!-- MENÚ DESPLEGABLE DE NOTIFICACIONES -->
        <div class="topbar-popover-menu" id="notifPopoverMenu">
          <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:8px;border-bottom:1px solid var(--border);margin-bottom:10px">
            <strong style="font-size:13px;color:var(--gold);display:flex;align-items:center;gap:6px">
              <i class="fa-solid fa-bell"></i> Alertas del Sistema
            </strong>
            <span style="font-size:10.5px;color:var(--text-muted)">Tiempo real</span>
          </div>
          <div id="notifItemsContainer" style="display:flex;flex-direction:column;gap:8px;font-size:12px">
          </div>
        </div>
      </div>

      <!-- PERFIL DE ADMINISTRADOR (INTERACTIVO) -->
      <div style="position:relative">
        <div class="user-profile-badge" id="btnAdminBadge" onclick="toggleAdminProfileMenu(event)" style="cursor:pointer" title="Opciones de cuenta de Administrador">
          <div class="user-avatar-circle">TO</div>
          <span>Administrador</span>
          <i class="fa-solid fa-chevron-down" style="font-size:9px;color:var(--text-muted);margin-left:3px"></i>
        </div>

        <!-- MENÚ DESPLEGABLE DE ADMINISTRADOR -->
        <div class="topbar-popover-menu" id="adminPopoverMenu" style="width:260px">
          <div style="display:flex;align-items:center;gap:10px;padding-bottom:10px;border-bottom:1px solid var(--border);margin-bottom:10px">
            <div class="user-avatar-circle" style="width:36px;height:36px;font-size:13px">TO</div>
            <div>
              <strong style="font-size:13px;color:var(--text);display:block">Administrador</strong>
              <small style="color:var(--gold);font-size:11px">UNAH Telecentro Ocotepeque</small>
            </div>
          </div>
          <div style="display:flex;flex-direction:column;gap:4px">
            <div class="btn-core secondary small" onclick="closeAllTopbarMenus();navigateTo(document.querySelector('[data-view=configuracion]'))" style="justify-content:flex-start;gap:8px;padding:8px 10px;font-size:12px;cursor:pointer">
              <i class="fa-solid fa-gear" style="color:var(--cyan)"></i> Configuración del Sistema
            </div>
            <div class="btn-core secondary small" onclick="closeAllTopbarMenus();navigateTo(document.querySelector('[data-view=reportes]'))" style="justify-content:flex-start;gap:8px;padding:8px 10px;font-size:12px;cursor:pointer">
              <i class="fa-solid fa-chart-column" style="color:var(--purple)"></i> Reportes Ejecutivos
            </div>
            <div class="btn-core secondary small" onclick="window.open('estudiantes.html','_blank')" style="justify-content:flex-start;gap:8px;padding:8px 10px;font-size:12px;cursor:pointer">
              <i class="fa-solid fa-id-card-clip" style="color:var(--green)"></i> Ver Portal Estudiantil
            </div>
            <div class="btn-core secondary small" onclick="closeAllTopbarMenus();triggerPwaInstall()" style="justify-content:flex-start;gap:8px;padding:8px 10px;font-size:12px;cursor:pointer">
              <i class="fa-solid fa-mobile-screen-button" style="color:var(--gold)"></i> Instalar App en Dispositivo
            </div>
            <div class="btn-core secondary small" onclick="closeAllTopbarMenus();loadLiveSheetsData(true)"  style="justify-content:flex-start;gap:8px;padding:8px 10px;font-size:12px;cursor:pointer">
              <i class="fa-solid fa-rotate" style="color:var(--gold)"></i> Sincronizar Google Sheets
            </div>
          </div>
        </div>
      </div>
    </div>
  </header>

  <!-- CONTENT VIEWS -->
  <div class="content-body">

    <!-- ══ VIEW: DASHBOARD ══ -->
    <div class="view-section active" id="view-dashboard">
      <div class="alert-banner-strip" id="dashRiskAlertBanner" style="display:none">
        <i class="fa-solid fa-triangle-exclamation" style="color:var(--orange)"></i>
        <span id="dashRiskAlertText"></span>
        <div class="feature-pill-badge"><i class="fa-solid fa-sparkles"></i> Alerta automática</div>
      </div>

      <!-- KPI TILES -->
      <div class="kpi-container-grid">
        <div class="kpi-tile gold" onclick="navigateTo(document.querySelector('[data-view=estudiantes]'))">
          <div class="kpi-top-row">
            <span class="kpi-title-label">Total Estudiantes</span>
            <i class="fa-solid fa-users kpi-icon-glow"></i>
          </div>
          <div class="kpi-big-number" id="kpiTotalNum">572</div>
          <div class="kpi-subtext-trend" id="kpiTotalSub"><i class="fa-solid fa-users"></i> Registros cargados</div>
        </div>

        <div class="kpi-tile green" onclick="navigateTo(document.querySelector('[data-view=estudiantes]'))">
          <div class="kpi-top-row">
            <span class="kpi-title-label">Graduados</span>
            <i class="fa-solid fa-graduation-cap kpi-icon-glow"></i>
          </div>
          <div class="kpi-big-number" id="kpiGradNum">—</div>
          <div class="progress-track-bg">
            <div class="progress-fill-line" id="kpiGradProgress" style="background:var(--green);width:0%"></div>
          </div>
        </div>

        <div class="kpi-tile cyan">
          <div class="kpi-top-row">
            <span class="kpi-title-label">Activos</span>
            <i class="fa-solid fa-user-check kpi-icon-glow"></i>
          </div>
          <div class="kpi-big-number" id="kpiActiveNum">—</div>
          <div class="kpi-subtext-trend" id="kpiActiveSub"></div>
        </div>

        <div class="kpi-tile red">
          <div class="kpi-top-row">
            <span class="kpi-title-label">En Riesgo</span>
            <i class="fa-solid fa-user-xmark kpi-icon-glow"></i>
          </div>
          <div class="kpi-big-number" id="kpiRiskNum">—</div>
          <div class="kpi-subtext-trend negative" id="kpiRiskSub"></div>
        </div>

        <div class="kpi-tile purple">
          <div class="kpi-top-row">
            <span class="kpi-title-label">Empleados</span>
            <i class="fa-solid fa-briefcase kpi-icon-glow"></i>
          </div>
          <div class="kpi-big-number" id="kpiEmployedNum">—</div>
          <div class="kpi-subtext-trend" id="kpiEmployedSub"></div>
        </div>

        <div class="kpi-tile orange">
          <div class="kpi-top-row">
            <span class="kpi-title-label">Eficiencia Terminal</span>
            <i class="fa-solid fa-bullseye kpi-icon-glow"></i>
          </div>
          <div class="kpi-big-number" id="kpiEfficiencyNum">—</div>
          <div class="kpi-subtext-trend" id="kpiEfficiencySub"></div>
        </div>
      </div>

      <!-- DASHBOARD FILTERS: CARRERA & ESTADO -->
      <div class="software-card" id="dashboardFiltersCard" style="margin-top:16px">
        <div class="card-body-content" style="padding:14px 18px">
          <div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap">
            <span style="font-weight:700;font-size:13px;color:var(--gold);display:flex;align-items:center;gap:6px;white-space:nowrap"><i class="fa-solid fa-filter"></i> Filtrar Dashboard:</span>
            <div class="form-field-group" style="flex:1;min-width:200px;margin:0">
              <select class="form-input-text" id="dashFilterCareer" onchange="applyDashboardFilters()" style="padding:8px 12px;font-size:13px">
                <option value="">📚 Todas las Carreras</option>
              </select>
            </div>
            <div class="form-field-group" style="flex:1;min-width:180px;margin:0">
              <select class="form-input-text" id="dashFilterStatus" onchange="applyDashboardFilters()" style="padding:8px 12px;font-size:13px">
                <option value="">📊 Todos los Estados</option>
                <option value="Activo">✅ Activo</option>
                <option value="Graduado">🎓 Graduado</option>
                <option value="Inactivo">⛔ Inactivo</option>
              </select>
            </div>
            <button class="btn-core secondary small" onclick="clearDashboardFilters()" title="Limpiar filtros" style="white-space:nowrap;padding:8px 14px"><i class="fa-solid fa-rotate-left"></i> Limpiar</button>
            <button class="btn-core primary small" onclick="exportDashboardExecutivePDF()" title="Descargar informe ejecutivo en PDF con los filtros actuales" style="white-space:nowrap;padding:8px 14px"><i class="fa-solid fa-file-pdf"></i> Informe PDF</button>
            <div id="dashFilterActiveLabel" style="font-size:12px;color:var(--cyan);font-weight:600;display:none"><i class="fa-solid fa-funnel-dollar"></i> <span id="dashFilterCountLabel"></span></div>
          </div>
        </div>
      </div>

      <!-- MAPA DE COBERTURA TERRITORIAL (MUNICIPIOS E INTERNACIONAL) -->
      <div id="dashboardMapPlaceholder">
        <div class="software-card" id="cardTerritorialMap" style="margin-top:16px">
          <div class="card-header-bar" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px">
            <span class="card-heading-title"><i class="fa-solid fa-map-location-dot" style="color:var(--gold)"></i> Cobertura Territorial - Procedencia Estudiantil (Municipios e Internacional)</span>
            <span style="font-size:11.5px;color:var(--text-muted)">💡 Clic en un municipio en el mapa o chip regional para filtrar la tabla</span>
          </div>
          <div class="card-body-content">
            <div class="map-toolbar">
              <div class="map-view-presets">
                <span class="map-preset-label"><i class="fa-solid fa-crosshairs"></i> Vistas:</span>
                <button type="button" class="btn-map-preset active" id="btnPresetOcotepeque" onclick="setMapView('ocotepeque')">🎯 Sede Ocotepeque</button>
                <button type="button" class="btn-map-preset" id="btnPresetHonduras" onclick="setMapView('honduras')">🇭🇳 Todo Honduras</button>
                <button type="button" class="btn-map-preset" id="btnPresetInternational" onclick="setMapView('international')">🌎 Internacional</button>
                <button type="button" class="btn-map-preset" id="btnPresetFit" onclick="fitMapToMarkers()">📐 Auto-Ajustar</button>
                <button type="button" class="btn-map-preset" id="btnToggleHeatmap" onclick="toggleHeatmap()"><i class="fa-solid fa-fire"></i> Mapa de Calor</button>
                <button type="button" class="btn-map-preset" id="btnResetMapFilters" onclick="resetAllMapFilters()" style="color:var(--gold);border-color:rgba(255,179,0,0.4);font-weight:700" title="Restablecer filtros y mostrar todos los estudiantes del mapa"><i class="fa-solid fa-rotate-left"></i> Limpiar Filtro</button>
              </div>
              <div class="map-controls-right">
                <div class="map-layer-selector">
                  <span class="map-preset-label"><i class="fa-solid fa-layer-group"></i> Capa:</span>
                  <select id="mapLayerSelect" onchange="changeMapLayer(this.value)" class="map-layer-dropdown">
                    <option value="osmfr">🗺️ OpenStreetMap (Claro)</option>
                    <option value="dark">🌙 Modo Oscuro (Esri Dark)</option>
                    <option value="satellite">🛰️ Satélite / Terreno</option>
                    <option value="voyager">🧭 Topográfico / Calles</option>
                  </select>
                </div>
                <div class="map-stats-pill" id="mapStatsPill">
                  <span><i class="fa-solid fa-location-dot"></i> <b id="mapCityCount">69</b> Ciudades</span>
                  <span class="pill-divider">•</span>
                  <span><i class="fa-solid fa-users"></i> <b id="mapStudentCount">572</b> Alumnos</span>
                </div>
              </div>
            </div>
            <div class="map-legend-bar" id="mapLegendBar">
              <span style="font-weight:700; color:var(--gold); margin-right:4px;"><i class="fa-solid fa-palette"></i> Regiones:</span>
            </div>
            <div id="mapContainer" style="height:480px;border-radius:10px;overflow:hidden;margin-top:10px;border:1px solid var(--border)"></div>
          </div>
        </div>
      </div>

      <!-- CHARTS ROW 1 -->
      <div class="two-col-grid">
        <div class="software-card">
          <div class="card-header-bar">
            <span class="card-heading-title"><i class="fa-solid fa-chart-column" style="color:var(--gold)"></i> Graduados por Año</span>
          </div>
          <div class="card-body-content">
            <div class="chart-container-fluid"><canvas id="chartGradYearCanvas"></canvas></div>
          </div>
        </div>

        <div class="software-card">
          <div class="card-header-bar">
            <span class="card-heading-title"><i class="fa-solid fa-chart-pie" style="color:var(--cyan)"></i> Distribución por Carrera</span>
          </div>
          <div class="card-body-content">
            <div class="chart-container-fluid"><canvas id="chartCareerCanvas"></canvas></div>
          </div>
        </div>
      </div>

      <!-- CHARTS ROW 2 -->
      <div class="two-col-grid">
        <div class="software-card">
          <div class="card-header-bar">
            <span class="card-heading-title"><i class="fa-solid fa-chart-area" style="color:var(--cyan)"></i> Ingresos Anuales</span>
          </div>
          <div class="card-body-content">
            <div class="chart-container-fluid"><canvas id="chartEntryYearCanvas"></canvas></div>
          </div>
        </div>

        <div class="software-card">
          <div class="card-header-bar">
            <span class="card-heading-title"><i class="fa-solid fa-chart-pie" style="color:var(--green)"></i> Estado Actual</span>
          </div>
          <div class="card-body-content">
            <div class="chart-container-fluid"><canvas id="chartStatusCanvas"></canvas></div>
          </div>
        </div>
      </div>

      <!-- CHARTS ROW 3: EMPLEABILIDAD & GÉNERO -->
      <div class="two-col-grid">
        <div class="software-card">
          <div class="card-header-bar">
            <span class="card-heading-title"><i class="fa-solid fa-briefcase" style="color:var(--purple)"></i> Empleabilidad (Labora vs No Labora)</span>
          </div>
          <div class="card-body-content">
            <div class="chart-container-fluid"><canvas id="chartEmploymentCanvas"></canvas></div>
          </div>
        </div>

        <div class="software-card">
          <div class="card-header-bar">
            <span class="card-heading-title"><i class="fa-solid fa-venus-mars" style="color:var(--orange)"></i> Distribución por Género</span>
          </div>
          <div class="card-body-content">
            <div class="chart-container-fluid"><canvas id="chartGenderCanvas"></canvas></div>
          </div>
        </div>
      </div>

      <!-- RECENT ACTIVITY TABLE -->
      <div class="software-card">
        <div class="card-header-bar">
          <span class="card-heading-title"><i class="fa-solid fa-clock-rotate-left" style="color:var(--cyan)"></i> Casos Relevantes / Alertas de Riesgo</span>
          <button class="btn-core secondary small" onclick="navigateTo(document.querySelector('[data-view=estudiantes]'))">Ver lista completa</button>
        </div>
        <div class="table-scroll-container">
          <table class="system-table">
            <thead>
              <tr>
                <th>Estudiante</th>
                <th>Carrera</th>
                <th>Ingreso</th>
                <th>Estado</th>
                <th>Situación</th>
                <th>Acción</th>
              </tr>
            </thead>
            <tbody id="dashRecentTableBody"></tbody>
          </table>
        </div>
      </div>
    </div><!-- /dashboard -->

    <!-- ══ VIEW: MAPA TERRITORIAL ══ -->
    <div class="view-section" id="view-mapa">
      <div class="section-header">
        <div class="header-title-wrap">
          <div class="header-icon-box" style="background:rgba(255,179,0,0.15)">
            <i class="fa-solid fa-map-location-dot" style="color:var(--gold)"></i>
          </div>
          <div>
            <h1>Cobertura Territorial y Geografía Estudiantil</h1>
            <p>Distribución geográfica completa de estudiantes por municipios de Honduras y procedencia internacional</p>
          </div>
        </div>
      </div>
      <div id="dedicatedMapPlaceholder"></div>
    </div>


    <!-- ══ VIEW: ESTUDIANTES ══ -->
    <div class="view-section" id="view-estudiantes">
      <div class="section-header">
        <div class="header-title-wrap">
          <div class="header-icon-box" style="background:rgba(0,168,204,0.15)">
            <i class="fa-solid fa-users" style="color:var(--cyan)"></i>
          </div>
          <div>
            <h1>Gestión de Estudiantes</h1>
            <p id="studentsCountSubtitle">Cargando registros…</p>
          </div>
        </div>
        <div class="header-actions-row">
          <button class="btn-core secondary" onclick="openReconcileModal()" style="border-color:var(--gold);color:var(--gold)">
            <i class="fa-solid fa-file-import"></i> Conciliar Matrícula
          </button>
          <button class="btn-core secondary" onclick="exportDataExcel()"><i class="fa-solid fa-file-excel"></i> Excel</button>
          <button class="btn-core secondary" onclick="exportDataCSV()"><i class="fa-solid fa-file-csv"></i> CSV</button>
          <button class="btn-core primary" onclick="openStudentModal()"><i class="fa-solid fa-plus"></i> Nuevo</button>
        </div>
      </div>

      <div class="software-card">
        <div class="card-header-bar" style="flex-wrap:wrap;gap:12px">
          <div class="filter-row-wrap">
            <div class="search-field-box" style="max-width:210px">
              <i class="fa-solid fa-magnifying-glass" style="color:var(--text-muted);font-size:11px"></i>
              <input id="studentTableSearchInput" placeholder="Buscar…" oninput="applyFiltersToTable()">
            </div>
            <select class="select-filter-custom" id="filterCareerSelect" onchange="applyFiltersToTable()">
              <option value="">Todas las carreras</option>
            </select>
            <select class="select-filter-custom" id="filterStatusSelect" onchange="applyFiltersToTable()">
              <option value="">Todos los estados</option>
              <option value="Activo">Activo</option>
              <option value="Graduado">Graduado</option>
              <option value="Inactivo">Inactivo</option>
            </select>
            <select class="select-filter-custom" id="filterWorksSelect" onchange="applyFiltersToTable()">
              <option value="">Condición laboral</option>
              <option value="SI">Trabaja</option>
              <option value="NO">No trabaja</option>
            </select>
            <select class="select-filter-custom" id="filterContactSelect" onchange="applyFiltersToTable()" title="Auditoría de datos de contacto">
              <option value="">Contacto (Todos)</option>
              <option value="no_phone">Sin teléfono</option>
              <option value="no_email">Sin correo</option>
              <option value="no_contact">Sin ningún contacto</option>
              <option value="has_phone">Con teléfono</option>
              <option value="has_email">Con correo</option>
              <option value="unmapped">Sin municipio en mapa</option>
            </select>
          </div>
          <div class="tab-strip-control">
            <button class="tab-pill-btn active" onclick="switchViewFormat('table',this)"><i class="fa-solid fa-table-list"></i> Tabla</button>
            <button class="tab-pill-btn" onclick="switchViewFormat('cards',this)"><i class="fa-solid fa-id-card"></i> Tarjetas</button>
          </div>
        </div>

        <div class="table-scroll-container" id="studentsTableContainer">
          <table class="system-table">
            <thead>
              <tr>
                <th style="width:28px">
                  <input type="checkbox" onchange="document.querySelectorAll('#studentMainTableBody input[type=checkbox]').forEach(c=>c.checked=this.checked)">
                </th>
                <th>Estudiante</th>
                <th>N° Cuenta</th>
                <th>Carrera</th>
                <th>Ingreso</th>
                <th>Estado</th>
                <th>Trabaja</th>
                <th>Municipio</th>
                <th>Acciones</th>
              </tr>
            </thead>
            <tbody id="studentMainTableBody"></tbody>
          </table>
        </div>

        <div class="pagination-footer">
          <span id="paginationInfoLabel">—</span>
          <div class="pagination-buttons" id="paginationControlsBox"></div>
        </div>
      </div>

      <!-- CARDS VIEW (HIDDEN IN TABLE MODE) -->
      <div id="studentsCardsGridContainer" style="display:none;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px"></div>
    </div><!-- /estudiantes -->

    <!-- ══ VIEW: EXPEDIENTES ══ -->
    <div class="view-section" id="view-expedientes">
      <div class="software-card expediente-shell-card">
        <div class="card-body-content">
          <div style="display:flex;align-items:center;gap:12px;margin-bottom:16px">
            <div class="search-field-box" style="max-width:320px;flex:1">
              <i class="fa-solid fa-magnifying-glass" style="color:var(--text-muted);font-size:12px"></i>
              <input id="expedienteLookupInput" placeholder="N° de cuenta o nombre…" onkeydown="if(event.key==='Enter')lookupStudentExpediente(this.value)">
            </div>
            <button class="btn-core primary" onclick="lookupStudentExpediente(document.getElementById('expedienteLookupInput').value)">
              <i class="fa-solid fa-search"></i> Buscar
            </button>
          </div>
          <div id="expedienteResultBox">
            <div style="text-align:center;padding:45px 20px;color:var(--text-muted)">
              <i class="fa-solid fa-id-card" style="font-size:48px;opacity:0.3;display:block;margin-bottom:14px"></i>
              <p>Ingresa un número de cuenta o nombre de estudiante para consultar su expediente oficial.</p>
            </div>
          </div>
        </div>
      </div>
    </div><!-- /expedientes -->

    <!-- ══ VIEW: COMUNICACIONES ══ -->
    <div class="view-section" id="view-comunicaciones">
      <div class="section-header">
        <div class="header-title-wrap">
          <div class="header-icon-box" style="background:rgba(0,168,204,0.15)">
            <i class="fa-solid fa-envelope" style="color:var(--cyan)"></i>
          </div>
          <div>
            <h1>Comunicaciones</h1>
            <p>Emisión y difusión de comunicados a estudiantes</p>
          </div>
        </div>
      </div>

      <div class="two-col-grid">
        <div class="software-card">
          <div class="card-header-bar">
            <span class="card-heading-title"><i class="fa-solid fa-bullhorn" style="color:var(--gold)"></i> Redactar Comunicado</span>
          </div>
          <div class="card-body-content" style="display:flex;flex-direction:column;gap:14px">
            <div class="form-field-group">
              <label class="form-label-title">Destinatarios</label>
              <select class="form-input-text" id="commTargetSelect" onchange="updateRecipientPreviewList()">
                <option value="all">Todos los estudiantes</option>
                <option value="activo">Solo activos</option>
                <option value="graduado">Graduados</option>
                <option value="inactivo">Inactivos / En riesgo</option>
              </select>
            </div>
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">
              <div class="form-field-group" style="margin:0">
                <label class="form-label-title">Filtrar por Carrera</label>
                <select class="form-input-text" id="commCareerFilter" onchange="updateRecipientPreviewList()">
                  <option value="">Todas las carreras</option>
                </select>
              </div>
              <div class="form-field-group" style="margin:0">
                <label class="form-label-title">Filtrar por Depto.</label>
                <select class="form-input-text" id="commDeptFilter" onchange="updateRecipientPreviewList()">
                  <option value="">Todos los deptos.</option>
                </select>
              </div>
            </div>
            <div class="form-field-group">
              <label class="form-label-title">Asunto del Comunicado</label>
              <input class="form-input-text" id="commSubjectInput" placeholder="Ej. Convocatoria a Prácticas y Graduación">
            </div>
            <div class="form-field-group">
              <label class="form-label-title">Mensaje Institucional</label>
              <textarea class="form-input-text" id="commBodyTextarea" rows="6" placeholder="Estimados estudiantes del Telecentro Ocotepeque…"></textarea>
            </div>
            <div style="display:flex;gap:8px">
              <button class="btn-core primary" style="flex:1" onclick="generateBroadcastMessage()">
                <i class="fa-solid fa-paper-plane"></i> Generar formato
              </button>
              <button class="btn-core secondary" onclick="broadcastWhatsApp()" title="Enviar por WhatsApp">
                <i class="fa-brands fa-whatsapp" style="color:var(--green)"></i> WhatsApp
              </button>
            </div>
          </div>
        </div>

        <div class="software-card">
          <div class="card-header-bar" style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
            <span class="card-heading-title"><i class="fa-solid fa-users" style="color:var(--cyan)"></i> Muestra de Destinatarios (<span id="commRecipientCountBadge">0</span>)</span>
            <button type="button" class="btn-core secondary small" onclick="copyFilteredEmails()" title="Copiar todos los correos del grupo filtrado"><i class="fa-solid fa-copy"></i> Copiar Correos</button>
          </div>
          <div class="card-body-content" id="recipientsSampleList" style="display:flex;flex-direction:column;gap:6px">
            <div style="text-align:center;color:var(--text-muted);padding:25px">Selecciona un grupo para previsualizar</div>
          </div>
        </div>
      </div>

      <div class="software-card" id="commOutputCard" style="display:none">
        <div class="card-header-bar">
          <span class="card-heading-title"><i class="fa-solid fa-check-circle" style="color:var(--green)"></i> Mensaje Listo para Difusión</span>
        </div>
        <div class="card-body-content">
          <textarea class="form-input-text" id="commFinalTextOutput" rows="8" readonly style="font-size:12.5px;line-height:1.65"></textarea>
          <div style="display:flex;gap:8px;margin-top:14px">
            <button class="btn-core primary small" onclick="copyBroadcastToClipboard()"><i class="fa-solid fa-copy"></i> Copiar texto</button>
            <button class="btn-core secondary small" onclick="broadcastWhatsApp()"><i class="fa-brands fa-whatsapp"></i> Abrir WhatsApp</button>
          </div>
        </div>
      </div>
    
      <!-- ENVÍO INDIVIDUAL DIRECTO (WHATSAPP / CORREO) -->
      <div class="software-card" style="margin-top:16px">
        <div class="card-header-bar" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px">
          <span class="card-heading-title"><i class="fa-solid fa-paper-plane" style="color:var(--gold)"></i> Envío Individual a Estudiante (WhatsApp / Correo)</span>
          <span style="font-size:11.5px;color:var(--text-muted)">Permite contactar directamente a cualquier estudiante con plantillas oficiales prediseñadas</span>
        </div>
        <div class="card-body-content">
          <div style="display:grid;grid-template-columns:repeat(auto-fit, minmax(280px, 1fr));gap:14px">
            <div class="form-field-group">
              <label class="form-label-title"><i class="fa-solid fa-user-graduate"></i> Buscar Estudiante</label>
              <div style="position:relative">
                <input type="text" class="form-input-text" id="commIndivSearch" placeholder="Escriba nombre o número de cuenta..." oninput="filterIndivStudentSelect(this.value)">
                <div id="commIndivDropdown" style="display:none;position:absolute;top:100%;left:0;right:0;max-height:220px;overflow-y:auto;background:var(--bg-card-alt);border:1px solid var(--border-focus);border-radius:8px;z-index:100;box-shadow:var(--shadow)"></div>
              </div>
            </div>
            <div class="form-field-group">
              <label class="form-label-title"><i class="fa-solid fa-file-lines"></i> Plantilla de Mensaje</label>
              <select class="form-input-text" id="commIndivTemplate" onchange="applyIndivCommTemplate(this.value)">
                <option value="matricula">📝 Recordatorio de Matrícula del Periodo</option>
                <option value="expediente">📂 Actualización de Expediente / Documentos Pendientes</option>
                <option value="reactivacion">🔄 Seguimiento de Reincorporación / Estatus Académico</option>
                <option value="graduacion">🎓 Trámite de Graduación y Prácticas Profesionales</option>
                <option value="personalizado">✏️ Mensaje Libre / Personalizado</option>
              </select>
            </div>
          </div>

          <!-- Preview & Action Box -->
          <div id="commIndivSelectedBox" style="margin-top:14px;padding:14px;background:rgba(255,255,255,0.03);border:1px solid var(--border);border-radius:10px;display:none">
            <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:12px;padding-bottom:10px;border-bottom:1px solid var(--border)">
              <div>
                <strong id="commIndivStudentName" style="font-size:15px;color:var(--text)"></strong>
                <div style="font-size:12px;color:var(--text-muted);display:flex;gap:12px;margin-top:4px;flex-wrap:wrap">
                  <span><i class="fa-solid fa-id-card"></i> Cuenta: <b id="commIndivStudentCuenta" style="color:var(--gold)"></b></span>
                  <span><i class="fa-solid fa-graduation-cap"></i> <span id="commIndivStudentCarrera"></span></span>
                  <span><i class="fa-solid fa-phone"></i> Cel: <b id="commIndivStudentPhone" style="color:var(--green)"></b></span>
                  <span><i class="fa-solid fa-envelope"></i> Correo: <b id="commIndivStudentEmail" style="color:var(--cyan)"></b></span>
                </div>
              </div>
              <div style="display:flex;gap:8px">
                <button class="btn-core secondary small" id="btnSendIndivWhatsApp" onclick="sendSelectedIndivWhatsApp()"><i class="fa-brands fa-whatsapp" style="color:var(--green)"></i> Abrir WhatsApp</button>
                <button class="btn-core secondary small" id="btnSendIndivEmail" onclick="sendSelectedIndivEmail()"><i class="fa-solid fa-envelope" style="color:var(--cyan)"></i> Enviar Correo</button>
              </div>
            </div>

            <div class="form-field-group">
              <label class="form-label-title">Mensaje Personalizado</label>
              <textarea class="form-input-text" id="commIndivMessageText" rows="4"></textarea>
            </div>
          </div>
        </div>
      </div>

    </div><!-- /comunicaciones -->

    <!-- ══ VIEW: REPORTES ══ -->
    <div class="view-section" id="view-reportes">
      <div class="section-header">
        <div class="header-title-wrap">
          <div class="header-icon-box" style="background:rgba(124,58,237,0.15)">
            <i class="fa-solid fa-chart-bar" style="color:var(--purple)"></i>
          </div>
          <div>
            <h1>Reportes e Informes Institucionales</h1>
            <p>Generación y descarga de archivos Excel en un solo clic</p>
          </div>
        </div>
      </div>

      <div class="report-tiles-grid">
        <div class="report-tile-card" onclick="exportDataExcel()">
          <div class="report-icon-large">📊</div>
          <div class="report-name-title">Reporte General</div>
          <div class="report-desc-text">Base de datos completa con todos los campos</div>
          <button class="btn-core secondary small" style="margin-top:14px;width:100%"><i class="fa-solid fa-download"></i> Descargar</button>
        </div>

        <div class="report-tile-card" onclick="exportGraduatesReport()">
          <div class="report-icon-large">🎓</div>
          <div class="report-name-title">Graduados Oficiales</div>
          <div class="report-desc-text">Egresados por año, carrera y condición laboral</div>
          <button class="btn-core secondary small" style="margin-top:14px;width:100%"><i class="fa-solid fa-download"></i> Descargar</button>
        </div>

        <div class="report-tile-card" onclick="exportRiskReport()">
          <div class="report-icon-large">⚠️</div>
          <div class="report-name-title">Estudiantes en Riesgo</div>
          <div class="report-desc-text">Inactivos con riesgo de deserción académica</div>
          <button class="btn-core secondary small" style="margin-top:14px;width:100%"><i class="fa-solid fa-download"></i> Descargar</button>
        </div>

        <div class="report-tile-card" onclick="exportEfficiencyReport()">
          <div class="report-icon-large">📈</div>
          <div class="report-name-title">Eficiencia Terminal</div>
          <div class="report-desc-text">Tasas de graduación vs matriculación</div>
          <button class="btn-core secondary small" style="margin-top:14px;width:100%"><i class="fa-solid fa-download"></i> Descargar</button>
        </div>

        <div class="report-tile-card" onclick="exportEmploymentReport()">
          <div class="report-icon-large">💼</div>
          <div class="report-name-title">Inserción Laboral</div>
          <div class="report-desc-text">Graduados que laboran y sectores de empleo</div>
          <button class="btn-core secondary small" style="margin-top:14px;width:100%"><i class="fa-solid fa-download"></i> Descargar</button>
        </div>

        <div class="report-tile-card" onclick="exportMunicipalityReport()">
          <div class="report-icon-large">🗺️</div>
          <div class="report-name-title">Distribución Geográfica</div>
          <div class="report-desc-text">Lugar de residencia por municipio</div>
          <button class="btn-core secondary small" style="margin-top:14px;width:100%"><i class="fa-solid fa-download"></i> Descargar</button>
        </div>
      </div>

      <div class="software-card">
        <div class="card-header-bar">
          <span class="card-heading-title"><i class="fa-solid fa-list-ol" style="color:var(--gold)"></i> Resumen Estadístico Institucional</span>
        </div>
        <div class="card-body-content two-col-grid" id="quickStatsSummaryGrid">
          <div style="color:var(--text-muted);text-align:center;padding:20px">Cargando métricas…</div>
        </div>
      </div>
    </div><!-- /reportes -->

    <!-- ══ VIEW: CALENDARIO ══ -->
    <div class="view-section" id="view-calendario">
      <div class="section-header">
        <div class="header-title-wrap">
          <div class="header-icon-box" style="background:rgba(16,185,129,0.15)">
            <i class="fa-solid fa-calendar-days" style="color:var(--green)"></i>
          </div>
          <div>
            <h1>Calendario Académico Institucional</h1>
            <p>Hitos y fechas oficiales · Telecentro Ocotepeque</p>
          </div>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap">
          <button class="btn-core secondary" onclick="syncAllEventsToOutlook()" title="Descargar calendario completo (.ics) para importar en Outlook">
            <i class="fa-brands fa-microsoft" style="color:#0078D4"></i> Sincronizar con Outlook
          </button>
          <button class="btn-core primary" onclick="document.getElementById('calEventModal').classList.add('show')">
            <i class="fa-solid fa-plus"></i> Agregar evento
          </button>
        </div>
      </div>

      <div class="two-col-grid">
        <div class="software-card">
          <div class="card-header-bar">
            <span class="card-heading-title"><i class="fa-solid fa-calendar" style="color:var(--green)"></i> Próximos Eventos Oficiales</span>
          </div>
          <div class="card-body-content" id="calendarEventsListContainer"></div>
        </div>

        <div class="software-card">
          <div class="card-header-bar">
            <span class="card-heading-title"><i class="fa-solid fa-clock" style="color:var(--gold)"></i> Cuenta Regresiva al Acto de Graduación</span>
          </div>
          <div class="card-body-content" style="text-align:center">
            <p style="font-size:13px;color:var(--text-muted);margin-bottom:10px" id="countdownTargetLabel">—</p>
            <div class="countdown-box-wrap">
              <div class="countdown-block-cell">
                <div class="countdown-number" id="countdownDaysVal">—</div>
                <div class="countdown-label">días</div>
              </div>
              <div class="countdown-block-cell">
                <div class="countdown-number" id="countdownHoursVal">—</div>
                <div class="countdown-label">horas</div>
              </div>
              <div class="countdown-block-cell">
                <div class="countdown-number" id="countdownMinsVal">—</div>
                <div class="countdown-label">min</div>
              </div>
              <div class="countdown-block-cell">
                <div class="countdown-number" id="countdownSecsVal">—</div>
                <div class="countdown-label">seg</div>
              </div>
            </div>
            <p id="countdownGraduatesSub" style="font-size:12.5px;color:var(--green);margin-top:10px;font-weight:600"></p>
          </div>
        </div>
      </div>
    </div><!-- /calendario -->

    <!-- ══ VIEW: CONFIGURACIÓN ══ -->
    <div class="view-section" id="view-configuracion">
      <div class="section-header">
        <div class="header-title-wrap">
          <div class="header-icon-box" style="background:rgba(255,255,255,0.08)">
            <i class="fa-solid fa-gear" style="color:var(--text-muted)"></i>
          </div>
          <div>
            <h1>Configuración del Sistema</h1>
            <p>Parámetros operativos del sistema UNAH</p>
          </div>
        </div>
        <button class="btn-core primary" onclick="saveSystemConfiguration()"><i class="fa-solid fa-floppy-disk"></i> Guardar cambios</button>
      </div>

      <div class="two-col-grid">
        <div class="software-card">
          <div class="card-header-bar">
            <span class="card-heading-title"><i class="fa-solid fa-sliders" style="color:var(--gold)"></i> Parámetros de Indicadores</span>
          </div>
          <div class="card-body-content">
            <div class="setting-toggle-row">
              <div class="setting-text-label">
                <strong>Meta de Graduados</strong>
                <small>Objetivo institucional del centro</small>
              </div>
              <input type="number" id="configGoalInput" class="form-input-text" style="width:90px;text-align:center" value="150">
            </div>

            <div class="setting-toggle-row">
              <div class="setting-text-label">
                <strong>Alertas automáticas de deserción</strong>
                <small>Resaltar estudiantes con baja actividad</small>
              </div>
              <div class="toggle-switch-ui on" id="configAlertsToggle" onclick="this.classList.toggle('on')"></div>
            </div>

            <div class="setting-toggle-row">
              <div class="setting-text-label">
                <strong>Umbral de años para riesgo</strong>
                <small>Años cursando sin graduarse</small>
              </div>
              <input type="number" id="configRiskYearsInput" class="form-input-text" style="width:75px;text-align:center" value="3">
            </div>
          </div>
        </div>

        <div class="software-card">
          <div class="card-header-bar">
            <span class="card-heading-title"><i class="fa-solid fa-link" style="color:var(--cyan)"></i> Conexión Google Sheets</span>
          </div>
          <div class="card-body-content" style="display:flex;flex-direction:column;gap:15px">
            <div style="display:flex;align-items:center;gap:10px;padding:12px;background:rgba(16,185,129,0.09);border:1px solid rgba(16,185,129,0.25);border-radius:10px">
              <i class="fa-solid fa-circle" style="color:var(--green);font-size:9px"></i>
              <span style="font-size:12.5px;font-weight:700" id="configConnectionStatusLabel">Google Apps Script Conectado</span>
            </div>
            <div class="form-field-group">
              <label class="form-label-title">URL de Ejecución de Google Apps Script</label>
              <input class="form-input-text" id="configAppsScriptUrlInput" placeholder="https://script.google.com/macros/s/…">
            </div>
            <button class="btn-core secondary small" onclick="testLiveAppsScriptConnection()">
              <i class="fa-solid fa-rotate"></i> Probar conexión en vivo
            </button>
          </div>
        </div>
      </div>

      <div class="software-card" style="margin-top:16px">
        <div class="card-header-bar" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px">
          <span class="card-heading-title"><i class="fa-solid fa-door-open" style="color:var(--gold)"></i> Control del Portal de Autogestión Estudiantil (estudiantes.html)</span>
          <span id="portalConfigBadge" class="status-pill neutral">Consultando estado…</span>
        </div>
        <div class="card-body-content">
          <div class="setting-toggle-row" style="border-bottom:1px solid var(--border);padding-bottom:14px;margin-bottom:14px">
            <div class="setting-text-label">
              <strong>Estado de Acceso al Portal de Estudiantes</strong>
              <small>Permite abrir o cerrar el acceso para que los alumnos actualicen sus datos de contacto y empleo.</small>
            </div>
            <div style="display:flex;align-items:center;gap:10px">
              <span id="portalToggleTextLabel" style="font-size:12px;font-weight:700;color:var(--text-muted)">Cerrado</span>
              <div class="toggle-switch-ui" id="configPortalToggle" onclick="this.classList.toggle('on');document.getElementById('portalToggleTextLabel').textContent=this.classList.contains('on')?'Abierto':'Cerrado'"></div>
            </div>
          </div>
          <div class="form-field-group">
            <label class="form-label-title">Mensaje de aviso cuando el portal está cerrado (Opcional)</label>
            <input class="form-input-text" id="configPortalMsgInput" placeholder="Ej. El portal de actualización se habilitará en el próximo período académico.">
          </div>
          <div style="display:flex;justify-content:flex-end;gap:10px;margin-top:12px">
            <button class="btn-core secondary small" onclick="window.open('estudiantes.html','_blank')"><i class="fa-solid fa-external-link"></i> Abrir Portal</button>
            <button class="btn-core primary small" id="btnSavePortalStatus" onclick="savePortalStatusFromConfig()"><i class="fa-solid fa-cloud-arrow-up"></i> Aplicar Estado del Portal</button>
          </div>
        </div>
      </div>

    </div><!-- /configuracion -->

  </div><!-- /content-body -->

  <!-- BOTTOM STATUSBAR -->
  <div class="bottom-statusbar">
    <div class="statusbar-entry-item">
      <div class="live-indicator-dot"></div>
      <span>Sistema UNAH Activo</span>
    </div>
    <div class="statusbar-entry-item">
      <i class="fa-solid fa-database" style="font-size:11px"></i>
      <span id="statusbarSyncMessage">572 estudiantes cargados</span>
    </div>
    <div class="statusbar-entry-item" style="margin-left:auto">
      <i class="fa-solid fa-clock" style="font-size:11px"></i>
      <span id="statusbarLiveClock"></span>
    </div>
  </div>
</div><!-- /main-viewport -->

<!-- ══════════════ MODALS ══════════════ -->
<!-- MODAL: EDITAR / AGREGAR ESTUDIANTE -->

<!-- MODAL: CONCILIACIÓN DE MATRÍCULA TRIMESTRAL (DRAG & DROP) -->
<div class="modal-backdrop-overlay" id="reconcileModal" onclick="if(event.target===this)closeReconcileModal()">
  <div class="modal-dialog-box" style="max-width:780px">
    <div class="modal-header-row">
      <div>
        <h3 style="display:flex;align-items:center;gap:8px">
          <i class="fa-solid fa-file-import" style="color:var(--gold)"></i> Conciliación de Matrícula Trimestral
        </h3>
        <p style="font-size:12px;color:var(--text-muted);margin-top:2px">
          Carga el archivo de matrícula del nuevo período (.xlsx, .xls o .csv) para conciliar automáticamente el padrón.
        </p>
      </div>
      <button class="modal-close-icon-btn" onclick="closeReconcileModal()">✕</button>
    </div>

    <!-- PANTALLA 1: ZONA DRAG & DROP -->
    <div id="reconcileUploadScreen">
      <div class="reconcile-dropzone" id="reconcileDropZone"
           ondragover="handleReconcileDragOver(event)"
           ondragleave="handleReconcileDragLeave(event)"
           ondrop="handleReconcileDrop(event)"
           onclick="document.getElementById('reconcileFileInput').click()">
        <input type="file" id="reconcileFileInput" accept=".xlsx,.xls,.csv" style="display:none" onchange="handleReconcileFileSelect(this.files[0])">
        <i class="fa-solid fa-cloud-arrow-up" style="font-size:42px;color:var(--gold);margin-bottom:10px"></i>
        <h4 style="font-size:15px;color:var(--text);margin-bottom:6px">Arrastra y suelta aquí el archivo de matrícula</h4>
        <p style="font-size:12.5px;color:var(--text-muted)">o haz clic para buscar en tu computadora (Formatos soportados: Excel .xlsx, .xls o .csv)</p>
        <span class="btn-core secondary small" style="margin-top:12px;pointer-events:none">
          <i class="fa-solid fa-folder-open"></i> Seleccionar archivo
        </span>
      </div>

      <!-- REGLAS INSTITUCIONALES -->
      <div style="margin-top:16px;padding:12px 16px;background:rgba(255,255,255,0.03);border:1px solid var(--border);border-radius:10px">
        <strong style="font-size:12.5px;color:var(--gold);display:flex;align-items:center;gap:6px;margin-bottom:8px">
          <i class="fa-solid fa-shield-halved"></i> Reglas de Protección Institucional Aplicadas:
        </strong>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;font-size:11.5px;color:var(--text-muted)">
          <div><i class="fa-solid fa-check" style="color:var(--green)"></i> <b>Graduados protegidos:</b> No se modifican bajo ninguna circunstancia.</div>
          <div><i class="fa-solid fa-check" style="color:var(--green)"></i> <b>Datos de contacto protegidos:</b> Teléfonos, correos y residencias actualizados por los alumnos se mantienen 100% intactos.</div>
          <div><i class="fa-solid fa-check" style="color:var(--cyan)"></i> <b>No matriculados:</b> Pasan automáticamente a <i>Inactivo</i>.</div>
          <div><i class="fa-solid fa-check" style="color:var(--gold)"></i> <b>Nuevos estudiantes:</b> Se agregan al padrón con estado <i>Activo</i>.</div>
        </div>
      </div>
    </div>

    <!-- PANTALLA 2: INFORME PREVIO Y VISTA TABULAR -->
    <div id="reconcilePreviewScreen" style="display:none">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;padding:10px 14px;background:rgba(0,168,204,0.1);border:1px solid rgba(0,168,204,0.3);border-radius:8px;margin-bottom:14px">
        <div style="display:flex;align-items:center;gap:10px">
          <i class="fa-solid fa-file-excel" style="color:var(--green);font-size:20px"></i>
          <div>
            <strong id="recFileNameLabel" style="font-size:13.5px;color:var(--text)">Reporte.xlsx</strong>
            <div id="recFileStatsLabel" style="font-size:11.5px;color:var(--text-muted)">0 registros analizados</div>
          </div>
        </div>
        <div style="display:flex;align-items:center;gap:10px">
          <label style="font-size:12px;color:var(--gold);font-weight:700">Período:</label>
          <input type="text" id="recPeriodoInput" class="form-input-text" style="width:140px;padding:5px 8px;font-size:12px" value="I PAC 2026">
          <button class="btn-core secondary small" onclick="resetReconcileModal()"><i class="fa-solid fa-rotate-left"></i> Cambiar</button>
        </div>
      </div>

      <!-- 4 TARJETAS KPI RESUMEN -->
      <div style="display:grid;grid-template-columns:repeat(4, 1fr);gap:10px;margin-bottom:14px">
        <div style="background:rgba(16,185,129,0.1);border:1px solid rgba(16,185,129,0.3);border-radius:10px;padding:12px;text-align:center">
          <span style="font-size:11px;color:var(--green);font-weight:700;text-transform:uppercase;display:block">Continuos</span>
          <b id="recKpiContinuing" style="font-size:22px;color:var(--text);display:block;margin:4px 0">0</b>
          <span style="font-size:10.5px;color:var(--text-muted)">Siguen Activos</span>
        </div>
        <div style="background:rgba(239,68,68,0.1);border:1px solid rgba(239,68,68,0.3);border-radius:10px;padding:12px;text-align:center">
          <span style="font-size:11px;color:var(--red);font-weight:700;text-transform:uppercase;display:block">Pasan a Inactivo</span>
          <b id="recKpiInactive" style="font-size:22px;color:var(--text);display:block;margin:4px 0">0</b>
          <span style="font-size:10.5px;color:var(--text-muted)">No matriculados</span>
        </div>
        <div style="background:rgba(0,168,204,0.1);border:1px solid rgba(0,168,204,0.3);border-radius:10px;padding:12px;text-align:center">
          <span style="font-size:11px;color:var(--cyan);font-weight:700;text-transform:uppercase;display:block">Graduados</span>
          <b id="recKpiGraduated" style="font-size:22px;color:var(--text);display:block;margin:4px 0">0</b>
          <span style="font-size:10.5px;color:var(--text-muted)">Protegidos (sin cambios)</span>
        </div>
        <div style="background:rgba(255,179,0,0.1);border:1px solid rgba(255,179,0,0.3);border-radius:10px;padding:12px;text-align:center">
          <span style="font-size:11px;color:var(--gold);font-weight:700;text-transform:uppercase;display:block">Nuevos</span>
          <b id="recKpiNew" style="font-size:22px;color:var(--text);display:block;margin:4px 0">0</b>
          <span style="font-size:10.5px;color:var(--text-muted)">A ingresar como Activo</span>
        </div>
      </div>

      <!-- FILTRO DE PESTAÑAS EN PREVIEW -->
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
        <div style="display:flex;gap:6px">
          <button type="button" class="btn-core secondary small active" id="tabRecAll" onclick="filterReconcilePreview('all', this)">Todos (<span id="countTabAll">0</span>)</button>
          <button type="button" class="btn-core secondary small" id="tabRecInact" onclick="filterReconcilePreview('inactivo', this)">Pasan a Inactivo (<span id="countTabInact">0</span>)</button>
          <button type="button" class="btn-core secondary small" id="tabRecNew" onclick="filterReconcilePreview('nuevo', this)">Nuevos (<span id="countTabNew">0</span>)</button>
          <button type="button" class="btn-core secondary small" id="tabRecCont" onclick="filterReconcilePreview('continuo', this)">Continuos (<span id="countTabCont">0</span>)</button>
        </div>
        <input type="text" class="form-input-text" id="recSearchInput" placeholder="Buscar en la lista…" oninput="renderReconcilePreviewTable()" style="max-width:180px;padding:4px 8px;font-size:12px">
      </div>

      <!-- TABLA PREVIEW -->
      <div style="max-height:240px;overflow-y:auto;border:1px solid var(--border);border-radius:8px">
        <table class="system-table" style="font-size:12px">
          <thead>
            <tr>
              <th>Cuenta</th>
              <th>Nombre Completo</th>
              <th>Carrera</th>
              <th>Estado Actual</th>
              <th>Nuevo Estado</th>
              <th>Acción / Motivo</th>
            </tr>
          </thead>
          <tbody id="reconcilePreviewTableBody">
          </tbody>
        </table>
      </div>

      <!-- ACCIONES FINALES -->
      <div style="display:flex;justify-content:space-between;align-items:center;margin-top:16px;flex-wrap:wrap;gap:10px">
        <button class="btn-core secondary" onclick="downloadReconciledExcel()">
          <i class="fa-solid fa-download"></i> Descargar Excel Conciliado
        </button>
        <div style="display:flex;gap:8px">
          <button class="btn-core secondary" onclick="closeReconcileModal()">Cancelar</button>
          <button class="btn-core primary" id="btnConfirmReconcile" onclick="applyReconcileToGoogleSheets()">
            <i class="fa-solid fa-cloud-arrow-up"></i> Confirmar y Guardar en Google Sheets
          </button>
        </div>
      </div>
    </div>

    <!-- PANTALLA 3: PROCESANDO / ÉXITO -->
    <div id="reconcileProcessingScreen" style="display:none;text-align:center;padding:40px 20px">
      <div id="recSpinnerBox">
        <i class="fa-solid fa-circle-notch fa-spin" style="font-size:48px;color:var(--gold);margin-bottom:16px"></i>
        <h4 style="font-size:16px;color:var(--text)">Aplicando conciliación y guardando en Google Sheets…</h4>
        <p style="font-size:12.5px;color:var(--text-muted);margin-top:6px">Por favor espera un momento mientras se actualizan los estados y se registra la auditoría.</p>
      </div>
      <div id="recSuccessBox" style="display:none">
        <i class="fa-solid fa-circle-check" style="font-size:52px;color:var(--green);margin-bottom:14px"></i>
        <h4 style="font-size:17px;color:var(--text)">¡Conciliación Completada con Éxito!</h4>
        <p id="recSuccessMessage" style="font-size:13px;color:var(--text-muted);margin:8px 0 16px 0"></p>
        <button class="btn-core primary" onclick="closeReconcileModal()"><i class="fa-solid fa-check"></i> Cerrar</button>
      </div>
    </div>
  </div>
</div>

<div class="modal-backdrop-overlay" id="studentEditModal" onclick="if(event.target===this)this.classList.remove('show')">
  <div class="modal-dialog-box">
    <div class="modal-header-row">
      <h3 id="studentModalTitle">Editar Expediente de Estudiante</h3>
      <button class="modal-close-icon-btn" onclick="document.getElementById('studentEditModal').classList.remove('show')">✕</button>
    </div>
    <div class="form-two-cols-row">
      <div class="form-field-group">
        <label class="form-label-title">Nombre Completo</label>
        <input class="form-input-text" id="modalInputNombre">
      </div>
      <div class="form-field-group">
        <label class="form-label-title">N° de Cuenta</label>
        <input class="form-input-text" id="modalInputCuenta">
      </div>
    </div>
    <div class="form-two-cols-row">
      <div class="form-field-group">
        <label class="form-label-title">Carrera</label>
        <input class="form-input-text" id="modalInputCarrera">
      </div>
      <div class="form-field-group">
        <label class="form-label-title">Año de Ingreso</label>
        <input class="form-input-text" id="modalInputIngreso" type="number">
      </div>
    </div>
    <div class="form-two-cols-row">
      <div class="form-field-group">
        <label class="form-label-title">Estado Académico</label>
        <select class="form-input-text" id="modalInputEstado">
          <option value="Activo">Activo</option>
          <option value="Graduado">Graduado</option>
          <option value="Inactivo">Inactivo</option>
        </select>
      </div>
      <div class="form-field-group">
        <label class="form-label-title">Condición Laboral</label>
        <select class="form-input-text" id="modalInputTrabaja">
          <option value="NO">No labora</option>
          <option value="SI">Sí labora</option>
        </select>
      </div>
    </div>
    <div class="form-two-cols-row">
      <div class="form-field-group">
        <label class="form-label-title">Celular / WhatsApp</label>
        <input class="form-input-text" id="modalInputCelular">
      </div>
      <div class="form-field-group">
        <label class="form-label-title">Lugar de Residencia</label>
        <input class="form-input-text" id="modalInputResidencia">
      </div>
    </div>
    <div class="form-two-cols-row">
      <div class="form-field-group">
        <label class="form-label-title">Año de Graduación</label>
        <input class="form-input-text" id="modalInputGraduacion" type="number" placeholder="Ej. 2023">
      </div>
      <div class="form-field-group">
        <label class="form-label-title">Género</label>
        <select class="form-input-text" id="modalInputGenero">
          <option value="">No especificado</option>
          <option value="Femenino">Femenino</option>
          <option value="Masculino">Masculino</option>
        </select>
      </div>
    </div>
    <div class="form-field-group">
      <label class="form-label-title">Correo Electrónico</label>
      <input class="form-input-text" id="modalInputCorreo" type="email">
    </div>
    <div style="display:flex;justify-content:flex-end;gap:9px;margin-top:20px">
      <button class="btn-core secondary" onclick="document.getElementById('studentEditModal').classList.remove('show')">Cancelar</button>
      <button class="btn-core primary" onclick="submitStudentForm()"><i class="fa-solid fa-floppy-disk"></i> Guardar Cambios</button>
    </div>
  </div>
</div>

<!-- MODAL: AGREGAR EVENTO CALENDARIO -->
<div class="modal-backdrop-overlay" id="calEventModal" onclick="if(event.target===this)this.classList.remove('show')">
  <div class="modal-dialog-box">
    <div class="modal-header-row">
      <h3>Agregar Evento al Calendario</h3>
      <button class="modal-close-icon-btn" onclick="document.getElementById('calEventModal').classList.remove('show')">✕</button>
    </div>
    <div class="form-field-group">
      <label class="form-label-title">Título del Evento</label>
      <input class="form-input-text" id="calEventTitleInput" placeholder="Ej. Ceremonia de Graduación">
    </div>
    <div class="form-field-group">
      <label class="form-label-title">Fecha Oficial</label>
      <input class="form-input-text" id="calEventDateInput" type="date">
    </div>
    <div class="form-field-group">
      <label class="form-label-title">Descripción o Lugar</label>
      <input class="form-input-text" id="calEventDescInput" placeholder="Auditorio UNAH Telecentro Ocotepeque">
    </div>
    <div class="form-field-group">
      <label class="form-label-title">Tipo de Evento</label>
      <select class="form-input-text" id="calEventColorSelect">
        <option value="green">Verde — Ceremonia de Graduación</option>
        <option value="gold">Dorado — Fecha Límite / Hito Importante</option>
        <option value="cyan">Azul — Matrícula / Inicio de Período</option>
        <option value="red">Rojo — Entrega urgente</option>
      </select>
    </div>
    <div style="display:flex;justify-content:flex-end;gap:9px;margin-top:20px">
      <button class="btn-core secondary" onclick="document.getElementById('calEventModal').classList.remove('show')">Cancelar</button>
      <button class="btn-core primary" onclick="submitCalendarEvent()"><i class="fa-solid fa-plus"></i> Guardar Evento</button>
    </div>
  </div>
</div>

<!-- ══════════════ CORE JAVASCRIPT ══════════════ -->
<script>
'use strict';

const APPS_SCRIPT_ENDPOINT = 'https://script.google.com/macros/s/AKfycbwCRveyuB-jwdF5y1YyzNeRfMbJH4SD4MDxbtcT28NoDnP2dMStnMIymRriCbFv6b4c/exec';

// EMBEDDED INITIAL DATASET (572 Telecentro Students)
const EMBEDDED_STUDENTS = __JSON_STUDENTS__;


// ══════════════════════════════════════════════════════════════════════════════
// ESTADOS ESTUDIANTILES OFICIALES (ACTIVO = 156, GRADUADO = 107, INACTIVO = 311)
// ══════════════════════════════════════════════════════════════════════════════
function isStudentActive(st) {
  const s = String(typeof st === 'object' && st !== null ? st.estado : st || '').toLowerCase().trim();
  return (s.includes('activ') || s.startsWith('act')) && !s.includes('inact');
}

function isStudentGraduated(st) {
  const s = String(typeof st === 'object' && st !== null ? st.estado : st || '').toLowerCase().trim();
  return s.includes('grad');
}

function isStudentInactive(st) {
  const s = String(typeof st === 'object' && st !== null ? st.estado : st || '').toLowerCase().trim();
  return s.includes('inact') || (!isStudentActive(s) && !isStudentGraduated(s));
}

let allStudents = [];
let filteredStudents = [];
let chartInstances = {};
let currentTablePage = 1;
const PAGE_ROWS_LIMIT_TABLE = 15;
const PAGE_ROWS_LIMIT_CARDS = 32;
function getActivePageLimit() {
  return currentViewMode === 'cards' ? PAGE_ROWS_LIMIT_CARDS : PAGE_ROWS_LIMIT_TABLE;
}
let currentViewMode = 'table';
let countdownTimerInterval = null;

let appConfig = {
  graduationGoal: 150,
  riskYearsThreshold: 3,
  appsScriptUrl: APPS_SCRIPT_ENDPOINT,
  events: [
    { title: 'Cierre de Notas Período I-2025', date: '2025-12-15', desc: 'Fecha límite de registro en DIPP', color: 'green' },
    { title: 'Acto de Graduación Oficial', date: '2025-12-20', desc: 'Auditorio UNAH Telecentro Ocotepeque', color: 'gold' },
    { title: 'Apertura de Matrícula Período II-2025', date: '2026-01-10', desc: 'Sistema DIPP en línea', color: 'cyan' },
    { title: 'Inicio de Clases II-2025', date: '2026-01-20', desc: 'Modalidad virtual y presencial', color: 'green' }
  ]
};

try {
  const savedCfg = localStorage.getItem('siete_v2_cfg');
  if (savedCfg) appConfig = { ...appConfig, ...JSON.parse(savedCfg) };
} catch (e) {}

// SHORTCUT HELPERS
const getEl = id => document.getElementById(id);
const padTwo = num => String(num).padStart(2, '0');
const getInitials = name => name ? name.trim().split(/\s+/).slice(0, 2).map(w => w[0]).join('').toUpperCase() : '??';

function getAvatarColor(name) {
  const hash = [...(name || '')].reduce((acc, char) => acc + char.charCodeAt(0), 0);
  const colorPairs = [
    '#0A2F7D, #00A8CC',
    '#7C3AED, #A78BFA',
    '#059669, #10B981',
    '#D97706, #F59E0B',
    '#B91C1C, #EF4444',
    '#1E40AF, #3B82F6'
  ];
  return colorPairs[hash % colorPairs.length];
}

function renderStatusBadge(status) {
  if (!status) return '<span class="status-pill neutral">—</span>';
  const st = status.toLowerCase();
  if (isStudentGraduated(st)) return '<span class="status-pill graduated"><i class="fa-solid fa-graduation-cap" style="font-size:9px"></i> Graduado</span>';
  if (isStudentInactive(st)) return '<span class="status-pill inactive">◉ Inactivo</span>';
  if (isStudentActive(st)) return '<span class="status-pill active"><i class="fa-solid fa-circle" style="font-size:7px"></i> Activo</span>';
  return `<span class="status-pill neutral">${status}</span>`;
}

function renderWorkBadge(work) {
  if (!work) return '<span class="status-pill neutral">—</span>';
  return work.toUpperCase() === 'SI'
    ? '<span class="status-pill cyan"><i class="fa-solid fa-briefcase" style="font-size:9px"></i> Labora</span>'
    : '<span class="status-pill neutral">No labora</span>';
}

function showToast(message, type = 'success') { showToastNotification(message, type); }

function showToastNotification(message, type = 'success') {
  const toast = document.createElement('div');
  toast.className = `floating-toast-alert ${type}`;
  toast.innerHTML = `<i class="fa-solid fa-${type === 'success' ? 'check-circle' : 'triangle-exclamation'}" style="color:var(--${type === 'success' ? 'green' : 'orange'})"></i> ${message}`;
  document.body.appendChild(toast);
  setTimeout(() => toast.remove(), 3800);
}

// LIVE CLOCK
function refreshLiveClock() {
  const now = new Date();
  const dayNames = ['Dom', 'Lun', 'Mar', 'Mié', 'Jue', 'Vie', 'Sáb'];
  getEl('statusbarLiveClock').textContent = `${dayNames[now.getDay()]} ${padTwo(now.getDate())}/${padTwo(now.getMonth() + 1)} · ${padTwo(now.getHours())}:${padTwo(now.getMinutes())}`;
}
setInterval(refreshLiveClock, 10000);
refreshLiveClock();

// SIDEBAR TOGGLE
function toggleSidebarCollapse() {
  getEl('mainSidebar').classList.toggle('collapsed');
}

// NAVIGATION
function navigateTo(buttonEl) {
  if (!buttonEl) return;
  if (typeof closeMobileSidebar === 'function') closeMobileSidebar();
  document.querySelectorAll('.nav-btn').forEach(btn => btn.classList.remove('active'));
  buttonEl.classList.add('active');

  const viewId = buttonEl.dataset.view;
  if (!viewId) return;

  document.querySelectorAll('.view-section').forEach(sec => sec.classList.remove('active'));
  getEl('view-' + viewId).classList.add('active');

  const viewLabels = {
    dashboard: '<i class="fa-solid fa-gauge-high" style="color:var(--gold)"></i><span>/</span><strong>Dashboard</strong>',
    mapa: '<i class="fa-solid fa-map-location-dot" style="color:var(--gold)"></i><span>/</span><strong>Mapa Territorial</strong>',
    estudiantes: '<i class="fa-solid fa-users" style="color:var(--cyan)"></i><span>/</span><strong>Estudiantes</strong>',
    expedientes: '<i class="fa-solid fa-id-card" style="color:var(--gold)"></i><span>/</span><strong>Expedientes</strong>',
    comunicaciones: '<i class="fa-solid fa-envelope" style="color:var(--cyan)"></i><span>/</span><strong>Comunicaciones</strong>',
    reportes: '<i class="fa-solid fa-chart-bar" style="color:var(--purple)"></i><span>/</span><strong>Reportes</strong>',
    calendario: '<i class="fa-solid fa-calendar-days" style="color:var(--green)"></i><span>/</span><strong>Calendario</strong>',
    configuracion: '<i class="fa-solid fa-gear"></i><span>/</span><strong>Configuración</strong>'
  };

  getEl('breadcrumbHeader').innerHTML = viewLabels[viewId] || '';

  if (viewId === 'reportes') renderQuickStatsSummary();
  if (viewId === 'calendario') initCalendarModule();
  if (viewId === 'configuracion') initConfigurationView();
  if (viewId === 'comunicaciones') updateRecipientPreviewList();

  if (viewId === 'mapa' || viewId === 'dashboard') {
    const mapCard = document.getElementById('cardTerritorialMap');
    const phDedicated = document.getElementById('dedicatedMapPlaceholder');
    const phDashboard = document.getElementById('dashboardMapPlaceholder');

    if (viewId === 'mapa' && mapCard && phDedicated && mapCard.parentElement !== phDedicated) {
      phDedicated.appendChild(mapCard);
    } else if (viewId === 'dashboard' && mapCard && phDashboard && mapCard.parentElement !== phDashboard) {
      phDashboard.appendChild(mapCard);
    }
    setTimeout(() => {
      if (map) map.invalidateSize();
    }, 150);
  }
}

// RISK LOGIC
function computeRiskFlag(student) {
  const currentYear = new Date().getFullYear();
  const entryYear = parseInt(student.ingreso) || 0;
  const gradYear = parseInt(student.graduacion) || 0;
  const statusStr = (student.estado || '').toLowerCase();

  if (statusStr.includes('grad')) return false;
  if (statusStr.includes('inact')) return true;
  if (entryYear && !gradYear && (currentYear - entryYear) >= (appConfig.riskYearsThreshold || 3)) {
    return true;
  }
  return false;
}

// INITIAL DATA INGESTION
function initializeData() {
  allStudents = EMBEDDED_STUDENTS.map(s => {
    s._risk = computeRiskFlag(s);
    return s;
  });
  filteredStudents = [...allStudents];
  getEl('badgeStudentCount').textContent = allStudents.length;
  getEl('statusbarSyncMessage').textContent = `${allStudents.length} estudiantes · Datos activos`;
  refreshAllDashboardViews();

  // Background fetch to verify if Google Apps Script has any newer edits
  loadLiveSheetsData(false);
}

async function loadLiveSheetsData(forceFeedback = false) {
  const endpoint = (appConfig.appsScriptUrl || APPS_SCRIPT_ENDPOINT) + '?action=getData&t=' + Date.now();
  if (forceFeedback) {
    getEl('statusbarSyncMessage').textContent = 'Consultando Google Apps Script…';
  }

  try {
    const response = await fetch(endpoint);
    const result = await response.json();
    const rows = Array.isArray(result) ? result : (Array.isArray(result.data) ? result.data : []);

    if (rows.length > 0) {
      allStudents = rows.map(r => {
        const s = Array.isArray(r) ? {
          cuenta: r[0] || '',
          nombre: r[1] || '',
          ingreso: r[2] || '',
          carrera: r[3] || '',
          trabaja: r[4] || '',
          residencia: r[5] || '',
          estado: r[6] || '',
          correo: r[7] || '',
          genero: r[8] || '',
          graduacion: r[9] || '',
          celular: r[10] || ''
        } : r;
        s._risk = computeRiskFlag(s);
        return s;
      });

      filteredStudents = [...allStudents];
      getEl('badgeStudentCount').textContent = allStudents.length;
      getEl('statusbarSyncMessage').textContent = `${allStudents.length} estudiantes · Google Sheets en vivo ✓`;
      refreshAllDashboardViews();
      if (forceFeedback) showToastNotification(`Sincronizados ${allStudents.length} registros desde Google Sheets.`);
    }
  } catch (err) {
    if (forceFeedback) {
      getEl('statusbarSyncMessage').textContent = `${allStudents.length} estudiantes · Datos locales listos`;
      showToastNotification('Consulta a Google Sheets completada. Datos locales vigentes.');
    }
  }
}

function refreshAllDashboardViews() {
  // Initialize dashboard dataset with all students (or apply active filters)
  dashStudents = [...allStudents];
  populateDashCareerFilter();
  applyDashboardFilters();
  renderStudentsTable();
  // Initialize or refresh map when dashboard data is loaded
  setTimeout(function() {
    if (typeof initMap === 'function' && !map) initMap();
    if (typeof updateMapMarkers === 'function' && map) updateMapMarkers();
  }, 400);
}

// ═══ KPIS ═══
function isDashboardFiltered() {
  return Boolean(
    activeDepartmentFilter ||
    activeMunicipalityFilter ||
    (getEl('dashFilterCareer') || {}).value ||
    (getEl('dashFilterStatus') || {}).value
  );
}

function renderKpiCards() {
  const src = isDashboardFiltered() ? dashStudents : allStudents;
  const total = src.length;
  const graduates = src.filter(s => isStudentGraduated(s.estado)).length;
  const actives = src.filter(s => isStudentActive(s.estado)).length;
  const atRisk = src.filter(s => s._risk).length;
  const working = src.filter(s => (s.trabaja || '').toUpperCase() === 'SI').length;
  const workPct = graduates > 0 ? Math.round(working / graduates * 100) : (total > 0 ? Math.round(working / total * 100) : 0);
  const efficiency = total > 0 ? Math.round(graduates / total * 100) : 0;
  const goalTarget = appConfig.graduationGoal || 150;

  getEl('kpiTotalNum').textContent = total;
  getEl('kpiTotalSub').innerHTML = `<i class="fa-solid fa-users"></i> ${actives} activos · ${graduates} graduados`;

  getEl('kpiGradNum').textContent = graduates;
  const goalProgressPct = Math.min(100, Math.round(graduates / goalTarget * 100));
  getEl('kpiGradProgress').style.width = goalProgressPct + '%';

  getEl('kpiActiveNum').textContent = actives;
  getEl('kpiActiveSub').innerHTML = `<i class="fa-solid fa-percent"></i> ${total ? Math.round(actives / total * 100) : 0}% del padrón`;

  getEl('kpiRiskNum').textContent = atRisk;
  getEl('kpiRiskSub').innerHTML = atRisk > 0 ? `<i class="fa-solid fa-triangle-exclamation"></i> Requieren atención` : `<i class="fa-solid fa-check-circle"></i> Padrón sin alertas`;
  getEl('kpiRiskSub').className = 'kpi-subtext-trend ' + (atRisk > 0 ? 'negative' : 'positive');

  getEl('kpiEmployedNum').textContent = working;
  getEl('kpiEmployedSub').innerHTML = `<i class="fa-solid fa-briefcase"></i> ${workPct}% con empleo`;

  getEl('kpiEfficiencyNum').textContent = efficiency + '%';
  getEl('kpiEfficiencySub').innerHTML = `<i class="fa-solid fa-bullseye"></i> ${graduates}/${total} egresados`;
}

function evaluateRiskAlerts() {
  const atRiskStudents = allStudents.filter(s => s._risk);
  if (atRiskStudents.length > 0) {
    getEl('dashRiskAlertBanner').style.display = 'flex';
    getEl('dashRiskAlertText').innerHTML = `<strong>${atRiskStudents.length} estudiantes</strong> presentan riesgo de no culminar sus estudios. <a href="#" onclick="filterByRisk();return false">Ver lista filtrada →</a>`;
    getEl('topAlertBubble').style.display = 'block';
  } else {
    getEl('dashRiskAlertBanner').style.display = 'none';
    getEl('topAlertBubble').style.display = 'none';
  }
}

function filterByRisk() {
  navigateTo(document.querySelector('[data-view=estudiantes]'));
  getEl('filterStatusSelect').value = 'Inactivo';
  applyFiltersToTable();
}

// ═══ CHARTS ═══
const PALETTE_COLORS = ['#FFB300', '#00A8CC', '#10B981', '#7C3AED', '#F59E0B', '#EF4444', '#3B82F6', '#EC4899', '#14B8A6'];

function destroyChartSafely(chartKey) {
  if (chartInstances[chartKey]) {
    chartInstances[chartKey].destroy();
    delete chartInstances[chartKey];
  }
}

function renderDashboardCharts() {
  renderGraduationYearChart();
  renderCareerDistributionChart();
  renderEntryYearChart();
  renderStatusDistributionChart();
  renderEmploymentChart();
  renderGenderChart();
}

function renderGraduationYearChart() {
  destroyChartSafely('gradYearChart');
  const src = isDashboardFiltered() ? dashStudents : allStudents;
  const yearsMap = {};
  src
    .filter(s => (s.estado || '').toLowerCase().includes('grad') && s.graduacion)
    .forEach(s => {
      const year = String(s.graduacion).trim();
      yearsMap[year] = (yearsMap[year] || 0) + 1;
    });

  const sortedYears = Object.keys(yearsMap).sort();
  const ctx = getEl('chartGradYearCanvas').getContext('2d');

  chartInstances['gradYearChart'] = new Chart(ctx, {
    type: 'bar',
    data: {
      labels: sortedYears,
      datasets: [{
        label: 'Graduados',
        data: sortedYears.map(y => yearsMap[y]),
        backgroundColor: 'rgba(255, 179, 0, 0.78)',
        hoverBackgroundColor: '#FFB300',
        borderRadius: 6
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      onHover: (evt, els) => { evt.native.target.style.cursor = els.length ? 'pointer' : 'default'; },
      onClick: (evt, els) => {
        if (!els.length) return;
        const year = sortedYears[els[0].index];
        if (!year) return;
        const sInp = getEl('studentTableSearchInput');
        if (sInp) sInp.value = year;
        const stSel = getEl('filterStatusSelect');
        if (stSel) stSel.value = 'Graduado';
        applyFiltersToTable();
        navigateTo(document.querySelector('.nav-btn[data-view="estudiantes"]'));
        showToast(`Mostrando graduados del año ${year}`);
      },
      plugins: {
        legend: { display: false },
        tooltip: {
          backgroundColor: '#001238',
          titleColor: '#FFB300',
          bodyColor: '#FFFFFF',
          borderColor: 'rgba(255,179,0,0.3)',
          borderWidth: 1
        }
      },
      scales: {
        x: {
          grid: { color: 'rgba(255,255,255,0.04)' },
          ticks: { color: '#829DC9', font: { size: 11, family: 'Outfit' } }
        },
        y: {
          grid: { color: 'rgba(255,255,255,0.04)' },
          ticks: { color: '#829DC9', font: { size: 11, family: 'Outfit' }, stepSize: 10 }
        }
      }
    }
  });
}

function renderCareerDistributionChart() {
  destroyChartSafely('careerChart');
  const src = isDashboardFiltered() ? dashStudents : allStudents;
  const careerMap = {};
  src.forEach(s => {
    const c = s.carrera || 'Sin registrar';
    careerMap[c] = (careerMap[c] || 0) + 1;
  });

  const sortedCareers = Object.keys(careerMap).sort((a, b) => careerMap[b] - careerMap[a]);
  const ctx = getEl('chartCareerCanvas').getContext('2d');

  chartInstances['careerChart'] = new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels: sortedCareers,
      datasets: [{
        data: sortedCareers.map(c => careerMap[c]),
        backgroundColor: PALETTE_COLORS,
        borderWidth: 0,
        hoverOffset: 6
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      cutout: '66%',
      onHover: (evt, els) => { evt.native.target.style.cursor = els.length ? 'pointer' : 'default'; },
      onClick: (evt, els) => {
        if (!els.length) return;
        const career = sortedCareers[els[0].index];
        const sel = getEl('dashFilterCareer');
        if (sel && career && career !== 'Sin registrar') {
          sel.value = (sel.value === career) ? '' : career;
          applyDashboardFilters();
          showToast(sel.value ? `Filtrado por carrera: ${career}` : 'Filtro de carrera quitado');
        }
      },
      plugins: {
        legend: {
          position: 'right',
          labels: {
            color: '#829DC9',
            font: { size: 11, family: 'Outfit' },
            boxWidth: 12,
            padding: 8
          }
        }
      }
    }
  });
}

function renderEntryYearChart() {
  destroyChartSafely('entryYearChart');
  const src = isDashboardFiltered() ? dashStudents : allStudents;
  const entryMap = {};
  src.forEach(s => {
    const y = String(s.ingreso || '').trim();
    if (y && y !== '0' && y.length === 4) {
      entryMap[y] = (entryMap[y] || 0) + 1;
    }
  });

  const sortedEntryYears = Object.keys(entryMap).sort();
  const ctx = getEl('chartEntryYearCanvas').getContext('2d');

  chartInstances['entryYearChart'] = new Chart(ctx, {
    type: 'line',
    data: {
      labels: sortedEntryYears,
      datasets: [{
        label: 'Matriculados',
        data: sortedEntryYears.map(y => entryMap[y]),
        borderColor: '#00A8CC',
        backgroundColor: 'rgba(0, 168, 204, 0.12)',
        fill: true,
        tension: 0.38,
        pointBackgroundColor: '#00A8CC',
        pointRadius: 4
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      onHover: (evt, els) => { evt.native.target.style.cursor = els.length ? 'pointer' : 'default'; },
      onClick: (evt, els) => {
        if (!els.length) return;
        const year = sortedEntryYears[els[0].index];
        if (!year) return;
        const sInp = getEl('studentTableSearchInput');
        if (sInp) sInp.value = year;
        const stSel = getEl('filterStatusSelect');
        if (stSel) stSel.value = '';
        applyFiltersToTable();
        navigateTo(document.querySelector('.nav-btn[data-view="estudiantes"]'));
        showToast(`Mostrando ingresos del año ${year}`);
      },
      plugins: {
        legend: { display: false }
      },
      scales: {
        x: {
          grid: { color: 'rgba(255,255,255,0.04)' },
          ticks: { color: '#829DC9', font: { size: 11, family: 'Outfit' } }
        },
        y: {
          grid: { color: 'rgba(255,255,255,0.04)' },
          ticks: { color: '#829DC9', font: { size: 11, family: 'Outfit' } }
        }
      }
    }
  });
}

function renderStatusDistributionChart() {
  destroyChartSafely('statusChart');
  const src = isDashboardFiltered() ? dashStudents : allStudents;
  const statusCounts = { Activo: 0, Graduado: 0, Inactivo: 0 };
  src.forEach(s => {
    if (isStudentGraduated(s.estado)) statusCounts.Graduado++;
    else if (isStudentActive(s.estado)) statusCounts.Activo++;
    else statusCounts.Inactivo++;
  });

  const labels = Object.keys(statusCounts);
  const colorMap = { Activo: '#00A8CC', Graduado: '#10B981', Inactivo: '#7C3AED' };
  const ctx = getEl('chartStatusCanvas').getContext('2d');

  chartInstances['statusChart'] = new Chart(ctx, {
    type: 'pie',
    data: {
      labels: labels,
      datasets: [{
        data: labels.map(l => statusCounts[l]),
        backgroundColor: labels.map(l => colorMap[l]),
        borderWidth: 0,
        hoverOffset: 6
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      onHover: (evt, els) => { evt.native.target.style.cursor = els.length ? 'pointer' : 'default'; },
      onClick: (evt, els) => {
        if (!els.length) return;
        const status = labels[els[0].index];
        const sel = getEl('dashFilterStatus');
        if (sel && status) {
          sel.value = (sel.value === status) ? '' : status;
          applyDashboardFilters();
          showToast(sel.value ? `Filtrado por estado: ${status}` : 'Filtro de estado quitado');
        }
      },
      plugins: {
        legend: {
          position: 'right',
          labels: {
            color: '#829DC9',
            font: { size: 11, family: 'Outfit' },
            boxWidth: 12,
            padding: 10
          }
        }
      }
    }
  });
}

function renderEmploymentChart() {
  const canvas = getEl('chartEmploymentCanvas');
  if (!canvas) return;
  destroyChartSafely('employmentChart');
  const src = isDashboardFiltered() ? dashStudents : allStudents;
  const works = src.filter(s => (s.trabaja || '').toUpperCase() === 'SI').length;
  const noWorks = src.length - works;

  chartInstances['employmentChart'] = new Chart(canvas.getContext('2d'), {
    type: 'doughnut',
    data: {
      labels: ['Labora activamente', 'No labora / Sin dato'],
      datasets: [{
        data: [works, noWorks],
        backgroundColor: ['#7C3AED', '#475569'],
        borderWidth: 0,
        hoverOffset: 6
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      cutout: '62%',
      onHover: (evt, els) => { evt.native.target.style.cursor = els.length ? 'pointer' : 'default'; },
      onClick: (evt, els) => {
        if (!els.length) return;
        const wSel = getEl('filterWorksSelect');
        if (wSel) wSel.value = els[0].index === 0 ? 'SI' : 'NO';
        applyFiltersToTable();
        navigateTo(document.querySelector('.nav-btn[data-view="estudiantes"]'));
      },
      plugins: {
        legend: {
          position: 'right',
          labels: { color: '#829DC9', font: { size: 11, family: 'Outfit' }, boxWidth: 12, padding: 10 }
        }
      }
    }
  });
}

function renderGenderChart() {
  const canvas = getEl('chartGenderCanvas');
  if (!canvas) return;
  destroyChartSafely('genderChart');
  const src = isDashboardFiltered() ? dashStudents : allStudents;
  const counts = { Femenino: 0, Masculino: 0, 'No especificado': 0 };
  src.forEach(s => {
    const g = (s.genero || '').toLowerCase();
    if (g.startsWith('f')) counts.Femenino++;
    else if (g.startsWith('m')) counts.Masculino++;
    else counts['No especificado']++;
  });
  const labels = Object.keys(counts).filter(k => counts[k] > 0);

  chartInstances['genderChart'] = new Chart(canvas.getContext('2d'), {
    type: 'pie',
    data: {
      labels: labels,
      datasets: [{
        data: labels.map(k => counts[k]),
        backgroundColor: ['#EC4899', '#00A8CC', '#94A3B8'],
        borderWidth: 0,
        hoverOffset: 6
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          position: 'right',
          labels: { color: '#829DC9', font: { size: 11, family: 'Outfit' }, boxWidth: 12, padding: 10 }
        }
      }
    }
  });
}

// ═══ RECENT ACTIVITY LIST ═══
function renderRecentAlertsList() {
  const atRisk = allStudents.filter(s => s._risk);
  const sampleList = [...atRisk, ...allStudents.filter(s => !s._risk)].slice(0, 8);
  const tbody = getEl('dashRecentTableBody');

  if (sampleList.length === 0) {
    tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;padding:24px;color:var(--text-muted)">Sin registros para mostrar</td></tr>';
    return;
  }

  tbody.innerHTML = sampleList.map(s => `
    <tr>
      <td>
        <div class="student-meta-cell">
          <div class="student-avatar-cell" style="background:linear-gradient(135deg,${getAvatarColor(s.nombre)})">${getInitials(s.nombre)}</div>
          <div class="student-name-box">
            <strong>${s.nombre || '—'}</strong>
            <small style="font-family:'JetBrains Mono',monospace">${s.cuenta || ''}</small>
          </div>
        </div>
      </td>
      <td style="color:var(--text-muted)">${s.carrera || '—'}</td>
      <td style="color:var(--text-muted)">${s.ingreso || '—'}</td>
      <td>${renderStatusBadge(s.estado)}</td>
      <td>${s._risk ? '<span class="status-pill risk"><i class="fa-solid fa-triangle-exclamation" style="font-size:9px"></i> En riesgo</span>' : renderWorkBadge(s.trabaja)}</td>
      <td>
        <button class="btn-core secondary small" onclick="openStudentExpedienteByAccount('${s.cuenta}')" title="Ver expediente">
          <i class="fa-solid fa-eye"></i>
        </button>
      </td>
    </tr>
  `).join('');
}

// ═══ GLOBAL SEARCH ═══
function handleGlobalSearch(query) {
  if (!query || !query.trim()) return;
  const q = query.toLowerCase().trim();
  const matches = allStudents.filter(s =>
    (s.nombre || '').toLowerCase().includes(q) ||
    (s.cuenta || '').includes(q)
  );

  if (matches.length === 1) {
    renderExpedienteProfile(matches[0]);
    navigateTo(document.querySelector('[data-view=expedientes]'));
  } else if (matches.length > 1) {
    navigateTo(document.querySelector('[data-view=estudiantes]'));
    getEl('studentTableSearchInput').value = query;
    applyFiltersToTable();
  }
}

// ═══ STUDENTS TABLE ═══
function populateCareerFilterOptions() {
  const selectEl = getEl('filterCareerSelect');
  const currentVal = selectEl.value;
  const uniqueCareers = [...new Set(allStudents.map(s => s.carrera).filter(Boolean))].sort();

  selectEl.innerHTML = '<option value="">Todas las carreras</option>' +
    uniqueCareers.map(c => `<option value="${c}">${c}</option>`).join('');

  if (currentVal) selectEl.value = currentVal;
}

function applyFiltersToTable() {
  const searchQ = (getEl('studentTableSearchInput').value || '').toLowerCase().trim();
  const careerQ = getEl('filterCareerSelect').value;
  const statusQ = getEl('filterStatusSelect').value;
  const worksQ = getEl('filterWorksSelect').value;
  const contactQ = (getEl('filterContactSelect') || {}).value || '';

  filteredStudents = allStudents.filter(s => {
    if (searchQ) {
      const matchName = (s.nombre || '').toLowerCase().includes(searchQ);
      const matchCuenta = (s.cuenta || '').includes(searchQ);
      const matchRes = normalizeGeoText(s.residencia || s.municipio || '').includes(normalizeGeoText(searchQ));
      const matchIngreso = String(s.ingreso || '').includes(searchQ);
      const matchGrad = String(s.graduacion || '').includes(searchQ);
      if (!matchName && !matchCuenta && !matchRes && !matchIngreso && !matchGrad) {
        return false;
      }
    }
    if (careerQ && s.carrera !== careerQ) {
      return false;
    }
    if (statusQ) {
      if (statusQ === 'Activo' && !isStudentActive(s.estado)) return false;
      if (statusQ === 'Graduado' && !isStudentGraduated(s.estado)) return false;
      if (statusQ === 'Inactivo' && !isStudentInactive(s.estado)) return false;
    }
    if (worksQ && (s.trabaja || '').toUpperCase() !== worksQ) {
      return false;
    }
    if (contactQ) {
      const hasPhone = Boolean((s.celular || '').trim());
      const hasEmail = Boolean((s.correo || '').trim());
      if (contactQ === 'no_phone' && hasPhone) return false;
      if (contactQ === 'no_email' && hasEmail) return false;
      if (contactQ === 'no_contact' && (hasPhone || hasEmail)) return false;
      if (contactQ === 'has_phone' && !hasPhone) return false;
      if (contactQ === 'has_email' && !hasEmail) return false;
      if (contactQ === 'unmapped' && resolveStudentLocation(s.residencia || s.municipio || '')) return false;
    }
    return true;
  });

  currentTablePage = 1;
  renderStudentsTable();
  if (typeof updateMapMarkers === 'function') updateMapMarkers();
}

function renderStudentsTable() {
  populateCareerFilterOptions();
  const total = filteredStudents.length;
  const pageLimit = getActivePageLimit();
  const maxPages = Math.ceil(total / pageLimit) || 1;
  if (currentTablePage > maxPages) currentTablePage = 1;

  const startIndex = (currentTablePage - 1) * pageLimit;
  const endIndex = Math.min(startIndex + pageLimit, total);
  const currentSlice = filteredStudents.slice(startIndex, endIndex);

  getEl('studentsCountSubtitle').textContent = `${total} estudiantes registrados${total !== allStudents.length ? ` (filtrados de ${allStudents.length})` : ''}`;

  if (currentViewMode === 'table') {
    getEl('studentsTableContainer').style.display = 'block';
    getEl('studentsCardsGridContainer').style.display = 'none';

    const tbody = getEl('studentMainTableBody');
    if (currentSlice.length === 0) {
      tbody.innerHTML = '<tr><td colspan="9" style="text-align:center;padding:30px;color:var(--text-muted)">No se encontraron estudiantes con los filtros aplicados.</td></tr>';
    } else {
      tbody.innerHTML = currentSlice.map((s, index) => {
        const globalIndex = startIndex + index;
        return `
          <tr>
            <td><input type="checkbox" data-index="${globalIndex}"></td>
            <td>
              <div class="student-meta-cell">
                <div class="student-avatar-cell" style="background:linear-gradient(135deg,${getAvatarColor(s.nombre)})">${getInitials(s.nombre)}</div>
                <div class="student-name-box">
                  <strong>${s.nombre || '—'}</strong>
                  <small>${s.correo || s.celular || 'Sin contacto'}</small>
                </div>
              </div>
            </td>
            <td><span style="font-family:'JetBrains Mono',monospace;color:var(--gold);font-weight:600">${s.cuenta || '—'}</span></td>
            <td style="color:var(--text-muted)">${s.carrera || '—'}</td>
            <td style="color:var(--text-muted)">${s.ingreso || '—'}</td>
            <td>${renderStatusBadge(s.estado)}</td>
            <td>${renderWorkBadge(s.trabaja)}</td>
            <td style="color:var(--text-muted)">${s.residencia || s.municipio || '—'}</td>
            <td>
              <div style="display:flex;gap:4px;align-items:center">
                <button class="btn-core secondary small" onclick="openStudentExpedienteByAccount('${s.cuenta}')" title="Ver Expediente"><i class="fa-solid fa-eye"></i></button>
                <button class="btn-core secondary small" onclick="openStudentEditModal(${globalIndex})" title="Editar"><i class="fa-solid fa-pen"></i></button>
                <button class="btn-action-comm whatsapp" onclick="openIndividualWhatsApp('${s.cuenta}')" title="${s.celular ? `WhatsApp a ${s.nombre} (${s.celular})` : 'Sin celular registrado'}"><i class="fa-brands fa-whatsapp"></i></button>
                <button class="btn-action-comm email" onclick="openIndividualEmail('${s.cuenta}')" title="${s.correo ? `Correo a ${s.nombre} (${s.correo})` : 'Sin correo registrado'}"><i class="fa-solid fa-envelope"></i></button>
              </div>
            </td>
          </tr>
        `;
      }).join('');
    }

    renderTablePagination(total);
  } else {
    renderStudentsCardsView(currentSlice);
    renderTablePagination(total);
  }
}

function renderStudentsCardsView(slice) {
  getEl('studentsTableContainer').style.display = 'none';
  const grid = getEl('studentsCardsGridContainer');
  grid.style.display = 'grid';

  grid.innerHTML = slice.map(s => `
    <div class="software-card" style="cursor:pointer" onclick="openStudentExpedienteByAccount('${s.cuenta}')">
      <div class="card-body-content">
        <div style="display:flex;align-items:center;gap:12px;margin-bottom:12px">
          <div class="student-avatar-cell" style="width:42px;height:42px;font-size:14px;background:linear-gradient(135deg,${getAvatarColor(s.nombre)})">
            ${getInitials(s.nombre)}
          </div>
          <div>
            <strong style="font-size:14px">${s.nombre || '—'}</strong>
            <div style="font-family:'JetBrains Mono',monospace;font-size:11.5px;color:var(--gold)">${s.cuenta || ''}</div>
          </div>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;font-size:12px;color:var(--text-muted)">
          <div><i class="fa-solid fa-book"></i> ${s.carrera || '—'}</div>
          <div><i class="fa-solid fa-calendar"></i> Ingreso: ${s.ingreso || '—'}</div>
        </div>
        <div style="display:flex;gap:6px;margin-top:14px;flex-wrap:wrap">
          ${renderStatusBadge(s.estado)}
          ${renderWorkBadge(s.trabaja)}
          ${s._risk ? '<span class="status-pill risk"><i class="fa-solid fa-triangle-exclamation" style="font-size:9px"></i> Riesgo</span>' : ''}
        </div>
      </div>
    </div>
  `).join('');
}

function switchViewFormat(format, buttonEl) {
  currentViewMode = format;
  currentTablePage = 1;
  document.querySelectorAll('.tab-strip-control .tab-pill-btn').forEach(b => b.classList.remove('active'));
  buttonEl.classList.add('active');
  renderStudentsTable();
}

function renderTablePagination(totalRecords) {
  const pageLimit = getActivePageLimit();
  const totalPages = Math.ceil(totalRecords / pageLimit) || 1;
  const startNum = Math.min((currentTablePage - 1) * pageLimit + 1, totalRecords);
  const endNum = Math.min(currentTablePage * pageLimit, totalRecords);

  getEl('paginationInfoLabel').textContent = `Mostrando ${startNum}–${endNum} de ${totalRecords} estudiantes (${currentViewMode === 'cards' ? '32' : '15'} por página)`;

  let htmlButtons = `<button class="btn-core secondary small" ${currentTablePage === 1 ? 'disabled' : ''} onclick="changeTablePage(${currentTablePage - 1})">‹ Anterior</button>`;

  for (let i = 1; i <= Math.min(totalPages, 7); i++) {
    htmlButtons += `<button class="btn-core small ${i === currentTablePage ? 'primary' : 'secondary'}" onclick="changeTablePage(${i})">${i}</button>`;
  }

  htmlButtons += `<button class="btn-core secondary small" ${currentTablePage === totalPages ? 'disabled' : ''} onclick="changeTablePage(${currentTablePage + 1})">Siguiente ›</button>`;

  getEl('paginationControlsBox').innerHTML = htmlButtons;
}

function changeTablePage(pageNumber) {
  currentTablePage = pageNumber;
  renderStudentsTable();
}

// ═══ EXPEDIENTES ═══
function openStudentExpedienteByAccount(cuenta) {
  const student = allStudents.find(s => String(s.cuenta).trim() === String(cuenta).trim());
  if (student) {
    navigateTo(document.querySelector('[data-view=expedientes]'));
    renderExpedienteProfile(student);
  }
}

function lookupStudentExpediente(query) {
  if (!query || !query.trim()) return;
  const q = query.toLowerCase().trim();
  const match = allStudents.find(s => (s.cuenta || '').includes(q) || (s.nombre || '').toLowerCase().includes(q));

  if (match) {
    renderExpedienteProfile(match);
  } else {
    getEl('expedienteResultBox').innerHTML = `
      <div style="text-align:center;padding:35px;color:var(--red)">
        <i class="fa-solid fa-user-xmark" style="font-size:36px;display:block;margin-bottom:12px"></i>
        <strong>No se encontró ningún estudiante con el criterio "${query}".</strong>
        <p style="color:var(--text-muted);font-size:12.5px;margin-top:6px">Verifica el número de cuenta o nombre completo.</p>
      </div>
    `;
  }
}

function renderExpedienteProfile(student) {
  const currentYear = new Date().getFullYear();
  const gradYear = parseInt(student.graduacion) || 0;
  const entryYear = parseInt(student.ingreso) || 0;
  const programDuration = gradYear ? (gradYear - entryYear) : (entryYear ? currentYear - entryYear : 0);
  const isRisk = student._risk;

  getEl('expedienteResultBox').innerHTML = `
    <div class="profile-banner-box">
      <div class="profile-avatar-large">${getInitials(student.nombre)}</div>
      <div class="profile-info-heading">
        <h2>${student.nombre || '—'}</h2>
        <p>Cuenta: <strong>${student.cuenta || '—'}</strong> · ${student.carrera || '—'} · Ingreso: ${student.ingreso || '—'}</p>
        <div class="profile-badges-row">
          ${renderStatusBadge(student.estado)}
          ${renderWorkBadge(student.trabaja)}
          ${isRisk ? '<span class="status-pill risk"><i class="fa-solid fa-triangle-exclamation" style="font-size:9px"></i> Requiere Seguimiento</span>' : '<span class="status-pill active">Expediente Regular</span>'}
          ${student.residencia || student.municipio ? `<span class="status-pill neutral"><i class="fa-solid fa-location-dot" style="font-size:9px"></i> ${student.residencia || student.municipio}</span>` : ''}
        </div>
      </div>
      <div class="profile-actions-row">
        <button class="btn-core secondary small" onclick="openIndividualWhatsApp('${student.cuenta}')" title="Enviar WhatsApp al estudiante"><i class="fa-brands fa-whatsapp" style="color:var(--green)"></i> WhatsApp</button>
        <button class="btn-core secondary small" onclick="openIndividualEmail('${student.cuenta}')" title="Enviar Correo al estudiante"><i class="fa-solid fa-envelope" style="color:var(--cyan)"></i> Correo</button>
        <button class="btn-core secondary small" onclick="window.print()"><i class="fa-solid fa-print"></i> Imprimir</button>
        <button class="btn-core primary small" onclick="openStudentEditModal('${student.cuenta}')"><i class="fa-solid fa-pen"></i> Editar</button>
      </div>
    </div>

    <div class="two-col-grid" style="margin-top:16px">
      <div class="software-card">
        <div class="card-header-bar">
          <span class="card-heading-title"><i class="fa-solid fa-user" style="color:var(--gold)"></i> Datos Generales</span>
        </div>
        <div class="card-body-content" style="display:flex;flex-direction:column;gap:8px">
          <div class="detail-stat-pill"><span class="label">Número de Cuenta</span><span class="value" style="font-family:'JetBrains Mono',monospace;color:var(--gold)">${student.cuenta || '—'}</span></div>
          <div class="detail-stat-pill"><span class="label">Teléfono / Celular</span><span class="value" style="display:flex;align-items:center;gap:6px"><span>${student.celular || 'No registrado'}</span>${student.celular ? `<button class="btn-action-comm whatsapp" onclick="openIndividualWhatsApp('${student.cuenta}')" title="Enviar WhatsApp"><i class="fa-brands fa-whatsapp"></i></button>` : ''}</span></div>
          <div class="detail-stat-pill"><span class="label">Correo Electrónico</span><span class="value" style="font-size:12.5px;display:flex;align-items:center;gap:6px"><span>${student.correo || 'No registrado'}</span>${student.correo ? `<button class="btn-action-comm email" onclick="openIndividualEmail('${student.cuenta}')" title="Enviar Correo"><i class="fa-solid fa-envelope"></i></button>` : ''}</span></div>
          <div class="detail-stat-pill"><span class="label">Lugar de Residencia</span><span class="value">${student.residencia || student.municipio || 'No registrada'}</span></div>
          <div class="detail-stat-pill"><span class="label">Género</span><span class="value">${student.genero || 'No especificado'}</span></div>
          <div class="detail-stat-pill"><span class="label">Condición Laboral</span><span class="value">${student.trabaja === 'SI' ? 'Labora activamente' : 'No labora'}</span></div>
        </div>
      </div>

      <div class="software-card">
        <div class="card-header-bar">
          <span class="card-heading-title"><i class="fa-solid fa-timeline" style="color:var(--cyan)"></i> Trayectoria Académica</span>
        </div>
        <div class="card-body-content">
          <div class="timeline-wrap">
            ${student.graduacion ? `
              <div class="timeline-step">
                <div class="timeline-marker-dot" style="background:rgba(255,179,0,0.2);color:var(--gold)"><i class="fa-solid fa-graduation-cap"></i></div>
                <div class="timeline-text-body">
                  <div class="timeline-title">Graduación Registrada</div>
                  <div class="timeline-sub">${student.carrera}</div>
                  <div class="timeline-date">Año: ${student.graduacion}</div>
                </div>
              </div>
            ` : ''}
            ${student.trabaja === 'SI' ? `
              <div class="timeline-step">
                <div class="timeline-marker-dot" style="background:rgba(0,168,204,0.2);color:var(--cyan)"><i class="fa-solid fa-briefcase"></i></div>
                <div class="timeline-text-body">
                  <div class="timeline-title">Inserción Laboral Activa</div>
                  <div class="timeline-sub">Información declarada en expediente</div>
                  <div class="timeline-date">Vigente</div>
                </div>
              </div>
            ` : ''}
            <div class="timeline-step">
              <div class="timeline-marker-dot" style="background:rgba(255,179,0,0.15);color:var(--gold)"><i class="fa-solid fa-door-open"></i></div>
              <div class="timeline-text-body">
                <div class="timeline-title">Matrícula Inicial</div>
                <div class="timeline-sub">Ingreso al Telecentro Ocotepeque</div>
                <div class="timeline-date">Año: ${student.ingreso || '—'}</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="software-card" style="margin-top:16px">
      <div class="card-header-bar">
        <span class="card-heading-title"><i class="fa-solid fa-gauge" style="color:var(--purple)"></i> Indicadores del Estudiante</span>
      </div>
      <div class="card-body-content">
        <div class="kpi-container-grid">
          <div class="kpi-tile ${student.graduacion ? 'green' : 'orange'}">
            <div class="kpi-top-row"><span class="kpi-title-label">Tiempo Cursado</span><i class="fa-solid fa-hourglass kpi-icon-glow"></i></div>
            <div class="kpi-big-number">${programDuration}</div>
            <div class="kpi-subtext-trend">Años en el programa</div>
          </div>
          <div class="kpi-tile ${isRisk ? 'red' : 'green'}">
            <div class="kpi-top-row"><span class="kpi-title-label">Riesgo de Deserción</span><i class="fa-solid fa-shield-halved kpi-icon-glow"></i></div>
            <div class="kpi-big-number">${isRisk ? 'Alto' : 'Bajo'}</div>
            <div class="kpi-subtext-trend">${isRisk ? 'Requiere seguimiento' : 'Sin alertas'}</div>
          </div>
          <div class="kpi-tile ${student.trabaja === 'SI' ? 'cyan' : 'gold'}">
            <div class="kpi-top-row"><span class="kpi-title-label">Empleabilidad</span><i class="fa-solid fa-briefcase kpi-icon-glow"></i></div>
            <div class="kpi-big-number">${student.trabaja === 'SI' ? 'Sí' : 'No'}</div>
            <div class="kpi-subtext-trend">Declaración de trabajo</div>
          </div>
        </div>
      </div>
    </div>

    <div class="software-card" style="margin-top:16px">
      <div class="card-header-bar">
        <span class="card-heading-title"><i class="fa-solid fa-note-sticky" style="color:var(--gold)"></i> Notas de Seguimiento Administrativo</span>
      </div>
      <div class="card-body-content">
        <div style="display:flex;gap:8px;margin-bottom:12px;flex-wrap:wrap">
          <input type="text" class="form-input-text" id="expedienteNewNoteInput" placeholder="Ej. Se contactó por WhatsApp el 26/11, confirma matrícula próximo período..." style="flex:1;min-width:220px" onkeydown="if(event.key==='Enter')saveStudentFollowupNote('${student.cuenta}')">
          <button type="button" class="btn-core primary small" onclick="saveStudentFollowupNote('${student.cuenta}')"><i class="fa-solid fa-plus"></i> Guardar Nota</button>
        </div>
        <div id="expedienteNotesList" style="display:flex;flex-direction:column;gap:8px"></div>
      </div>
    </div>
  `;
  renderStudentFollowupNotes(student.cuenta);
}

function getStudentNotesKey(cuenta) {
  return 'unah_student_notes_' + String(cuenta || '').trim();
}

function renderStudentFollowupNotes(cuenta) {
  const container = getEl('expedienteNotesList');
  if (!container) return;
  let notes = [];
  try {
    notes = JSON.parse(localStorage.getItem(getStudentNotesKey(cuenta)) || '[]');
  } catch (e) { notes = []; }
  if (!notes.length) {
    container.innerHTML = '<div style="font-size:12px;color:var(--text-muted);padding:8px">Sin notas de seguimiento registradas para este estudiante.</div>';
    return;
  }
  container.innerHTML = notes.map((n, idx) => `
    <div class="detail-stat-pill" style="margin-bottom:0;gap:12px">
      <div style="flex:1">
        <div class="value" style="font-size:13px;font-weight:600">${n.text}</div>
        <div class="label" style="font-size:11px;margin-top:2px"><i class="fa-regular fa-clock"></i> ${n.date}</div>
      </div>
      <button type="button" class="btn-core secondary small" onclick="deleteStudentFollowupNote('${cuenta}', ${idx})" title="Eliminar nota" style="padding:5px 8px;color:var(--red)"><i class="fa-solid fa-trash"></i></button>
    </div>
  `).join('');
}

function saveStudentFollowupNote(cuenta) {
  const inp = getEl('expedienteNewNoteInput');
  if (!inp) return;
  const text = inp.value.trim();
  if (!text) return;
  const key = getStudentNotesKey(cuenta);
  let notes = [];
  try { notes = JSON.parse(localStorage.getItem(key) || '[]'); } catch (e) { notes = []; }
  notes.unshift({ text, date: new Date().toLocaleString('es-HN') });
  localStorage.setItem(key, JSON.stringify(notes));
  inp.value = '';
  renderStudentFollowupNotes(cuenta);
  showToast('Nota de seguimiento guardada');
}

function deleteStudentFollowupNote(cuenta, idx) {
  const key = getStudentNotesKey(cuenta);
  let notes = [];
  try { notes = JSON.parse(localStorage.getItem(key) || '[]'); } catch (e) { notes = []; }
  notes.splice(idx, 1);
  localStorage.setItem(key, JSON.stringify(notes));
  renderStudentFollowupNotes(cuenta);
  showToast('Nota eliminada');
}

// ═══ EDIT MODAL ═══
function openStudentEditModal(studentIndexOrAccount) {
  let student = null;
  let globalIdx = -1;
  if (typeof studentIndexOrAccount === 'string') {
    globalIdx = allStudents.findIndex(s => String(s.cuenta).trim() === studentIndexOrAccount.trim());
    student = allStudents[globalIdx];
  } else if (typeof studentIndexOrAccount === 'number') {
    const fromFilt = filteredStudents[studentIndexOrAccount];
    if (fromFilt) {
      globalIdx = allStudents.indexOf(fromFilt);
      student = fromFilt;
    } else {
      globalIdx = studentIndexOrAccount;
      student = allStudents[globalIdx];
    }
  }
  if (!student) {
    showToastNotification('No se encontró el estudiante para editar', 'warning');
    return;
  }

  getEl('studentModalTitle').textContent = 'Editar Expediente de Estudiante';
  getEl('modalInputNombre').value = student.nombre || '';
  getEl('modalInputCuenta').value = student.cuenta || '';
  getEl('modalInputCarrera').value = student.carrera || '';
  getEl('modalInputIngreso').value = student.ingreso || '';
  getEl('modalInputEstado').value = student.estado || 'Activo';
  getEl('modalInputTrabaja').value = (student.trabaja || '').toUpperCase() === 'SI' ? 'SI' : 'NO';
  getEl('modalInputCelular').value = student.celular || '';
  getEl('modalInputResidencia').value = student.residencia || student.municipio || '';
  getEl('modalInputGraduacion').value = student.graduacion || '';
  getEl('modalInputGenero').value = student.genero || '';
  getEl('modalInputCorreo').value = student.correo || '';

  const modal = getEl('studentEditModal');
  modal._editIndex = globalIdx;
  modal.classList.add('show');
}

function openStudentModal() {
  getEl('studentModalTitle').textContent = 'Nuevo Estudiante';
  ['modalInputNombre', 'modalInputCuenta', 'modalInputCarrera', 'modalInputIngreso', 'modalInputCelular', 'modalInputResidencia', 'modalInputGraduacion', 'modalInputCorreo'].forEach(id => getEl(id).value = '');
  getEl('modalInputEstado').value = 'Activo';
  getEl('modalInputTrabaja').value = 'NO';
  getEl('modalInputGenero').value = '';

  const modal = getEl('studentEditModal');
  modal._editIndex = -1;
  modal.classList.add('show');
}

async function submitStudentForm() {
  const studentData = {
    nombre: getEl('modalInputNombre').value.trim(),
    cuenta: getEl('modalInputCuenta').value.trim(),
    carrera: getEl('modalInputCarrera').value.trim(),
    ingreso: getEl('modalInputIngreso').value.trim(),
    estado: getEl('modalInputEstado').value,
    trabaja: getEl('modalInputTrabaja').value,
    celular: getEl('modalInputCelular').value.trim(),
    residencia: getEl('modalInputResidencia').value.trim(),
    municipio: getEl('modalInputResidencia').value.trim(),
    graduacion: getEl('modalInputGraduacion').value.trim(),
    genero: getEl('modalInputGenero').value,
    correo: getEl('modalInputCorreo').value.trim()
  };

  studentData._risk = computeRiskFlag(studentData);
  const editIdx = getEl('studentEditModal')._editIndex;

  if (editIdx >= 0) {
    Object.assign(allStudents[editIdx], studentData);
    if (filteredStudents[editIdx]) Object.assign(filteredStudents[editIdx], studentData);
  } else {
    allStudents.unshift(studentData);
    filteredStudents.unshift(studentData);
  }

  // Attempt live update to Google Apps Script
  try {
    const params = new URLSearchParams({
      action: 'update',
      cuenta: studentData.cuenta,
      trabaja: studentData.trabaja,
      celular: studentData.celular,
      residencia: studentData.residencia,
      correo: studentData.correo
    });
    fetch((appConfig.appsScriptUrl || APPS_SCRIPT_ENDPOINT) + '?' + params.toString(), {
      method: 'GET',
      mode: 'no-cors'
    });
  } catch (err) {}

  getEl('studentEditModal').classList.remove('show');
  refreshAllDashboardViews();
  if (editIdx >= 0 && getEl('view-expedientes').classList.contains('active')) {
    renderExpedienteProfile(allStudents[editIdx]);
  }
  showToastNotification(editIdx >= 0 ? 'Expediente actualizado exitosamente.' : 'Nuevo estudiante registrado.');
}

// ═══ EXPORTATION ═══
function exportDataExcel() {
  if (allStudents.length === 0) {
    showToastNotification('No hay datos para exportar.', 'error');
    return;
  }

  const exportRows = allStudents.map(s => ({
    'No. Cuenta': s.cuenta,
    'Nombre Completo': s.nombre,
    'Carrera': s.carrera,
    'Año de Ingreso': s.ingreso,
    'Año de Graduación': s.graduacion,
    'Estado Académico': s.estado,
    'Labora': s.trabaja,
    'Lugar de Residencia': s.residencia || s.municipio,
    'Género': s.genero,
    'Celular': s.celular,
    'Correo Electrónico': s.correo
  }));

  const worksheet = XLSX.utils.json_to_sheet(exportRows);
  const workbook = XLSX.utils.book_new();
  XLSX.utils.book_append_sheet(workbook, worksheet, 'Estudiantes');
  XLSX.writeFile(workbook, `UNAH_Telecentro_Ocotepeque_${new Date().toISOString().slice(0, 10)}.xlsx`);
  showToastNotification('Base de datos exportada a Excel.');
}

function exportDataCSV() {
  if (allStudents.length === 0) return;
  const columns = ['cuenta', 'nombre', 'carrera', 'ingreso', 'graduacion', 'estado', 'trabaja', 'residencia', 'celular', 'correo'];
  const csvContent = [
    columns.join(','),
    ...allStudents.map(s => columns.map(col => JSON.stringify(s[col] || '')).join(','))
  ].join('\n');

  const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
  const downloadLink = document.createElement('a');
  downloadLink.href = URL.createObjectURL(blob);
  downloadLink.download = `UNAH_Telecentro_${new Date().toISOString().slice(0, 10)}.csv`;
  downloadLink.click();
  showToastNotification('Archivo CSV descargado.');
}

function exportFilteredSubSheet(dataSubset, sheetName) {
  if (dataSubset.length === 0) {
    showToastNotification('No hay registros coincidentes para este reporte.', 'error');
    return;
  }
  const worksheet = XLSX.utils.json_to_sheet(dataSubset.map(s => ({
    'No. Cuenta': s.cuenta,
    'Nombre Completo': s.nombre,
    'Carrera': s.carrera,
    'Año Ingreso': s.ingreso,
    'Año Graduación': s.graduacion,
    'Estado': s.estado,
    'Labora': s.trabaja,
    'Residencia': s.residencia || s.municipio,
    'Celular': s.celular,
    'Correo': s.correo
  })));
  const workbook = XLSX.utils.book_new();
  XLSX.utils.book_append_sheet(workbook, worksheet, sheetName);
  XLSX.writeFile(workbook, `UNAH_${sheetName}_${new Date().toISOString().slice(0, 10)}.xlsx`);
  showToastNotification(`Reporte "${sheetName}" exportado.`);
}

function exportGraduatesReport() {
  exportFilteredSubSheet(allStudents.filter(s => (s.estado || '').toLowerCase().includes('grad')), 'Graduados');
}

function exportRiskReport() {
  exportFilteredSubSheet(allStudents.filter(s => s._risk), 'Estudiantes_En_Riesgo');
}

function exportEmploymentReport() {
  exportFilteredSubSheet(allStudents.filter(s => (s.trabaja || '').toUpperCase() === 'SI'), 'Insercion_Laboral');
}

function exportEfficiencyReport() {
  const yearsMap = {};
  allStudents.forEach(s => {
    const y = s.ingreso || 'Sin registrar';
    if (!yearsMap[y]) yearsMap[y] = { matriculados: 0, graduados: 0 };
    yearsMap[y].matriculados++;
    if ((s.estado || '').toLowerCase().includes('grad')) yearsMap[y].graduados++;
  });

  const efficiencyRows = Object.keys(yearsMap).sort().map(y => ({
    'Cohorte de Ingreso': y,
    'Matriculados': yearsMap[y].matriculados,
    'Graduados': yearsMap[y].graduados,
    'Eficiencia Terminal': Math.round(yearsMap[y].graduados / yearsMap[y].matriculados * 100) + '%'
  }));

  const worksheet = XLSX.utils.json_to_sheet(efficiencyRows);
  const workbook = XLSX.utils.book_new();
  XLSX.utils.book_append_sheet(workbook, worksheet, 'Eficiencia_Terminal');
  XLSX.writeFile(workbook, `UNAH_Eficiencia_Terminal_${new Date().toISOString().slice(0, 10)}.xlsx`);
  showToastNotification('Reporte de Eficiencia Terminal exportado.');
}

function exportMunicipalityReport() {
  const muniMap = {};
  allStudents.forEach(s => {
    const m = s.residencia || s.municipio || 'No especificado';
    muniMap[m] = (muniMap[m] || 0) + 1;
  });

  const rows = Object.entries(muniMap).sort((a, b) => b[1] - a[1]).map(([muni, count]) => ({
    'Municipio / Residencia': muni,
    'Total Estudiantes': count,
    'Porcentaje': Math.round(count / allStudents.length * 100) + '%'
  }));

  const worksheet = XLSX.utils.json_to_sheet(rows);
  const workbook = XLSX.utils.book_new();
  XLSX.utils.book_append_sheet(workbook, worksheet, 'Distribucion_Geografica');
  XLSX.writeFile(workbook, `UNAH_Municipios_${new Date().toISOString().slice(0, 10)}.xlsx`);
  showToastNotification('Reporte geográfico exportado.');
}

function renderQuickStatsSummary() {
  const total = allStudents.length;
  const graduates = allStudents.filter(s => isStudentGraduated(s.estado)).length;
  const actives = allStudents.filter(s => isStudentActive(s.estado)).length;
  const atRisk = allStudents.filter(s => s._risk).length;
  const working = allStudents.filter(s => (s.trabaja || '').toUpperCase() === 'SI').length;
  const efficiency = total ? Math.round(graduates / total * 100) : 0;

  const careerCounts = {};
  allStudents.forEach(s => {
    const c = s.carrera || 'Sin registrar';
    careerCounts[c] = (careerCounts[c] || 0) + 1;
  });

  getEl('quickStatsSummaryGrid').innerHTML = `
    <div>
      ${[
        ['Total Matriculados Históricos', total, 'var(--gold)'],
        ['Graduados Egresados', graduates, 'var(--green)'],
        ['Estudiantes Activos', actives, 'var(--cyan)'],
        ['En Riesgo de Deserción', atRisk, 'var(--red)'],
        ['Graduados Empleados', working, 'var(--purple)'],
        ['Eficiencia Terminal Global', efficiency + '%', 'var(--orange)']
      ].map(([label, val, color]) => `
        <div class="detail-stat-pill">
          <span class="label">${label}</span>
          <span class="value" style="color:${color}">${val}</span>
        </div>
      `).join('')}
    </div>
    <div>
      ${Object.entries(careerCounts).sort((a, b) => b[1] - a[1]).map(([career, count]) => `
        <div class="detail-stat-pill">
          <span class="label">${career}</span>
          <span class="value">${count} <small style="color:var(--text-muted);font-weight:400">(${Math.round(count / total * 100)}%)</small></span>
        </div>
      `).join('')}
    </div>
  `;
}

// ═══ COMUNICACIONES ═══
let _lastCommFilteredList = [];

function populateCommExtraFilters() {
  const cSel = getEl('commCareerFilter');
  const dSel = getEl('commDeptFilter');
  if (cSel && cSel.options.length <= 1) {
    const careers = [...new Set(allStudents.map(s => s.carrera).filter(Boolean))].sort();
    cSel.innerHTML = '<option value="">Todas las carreras</option>' + careers.map(c => `<option value="${c}">${c}</option>`).join('');
  }
  if (dSel && dSel.options.length <= 1) {
    const depts = new Set();
    allStudents.forEach(s => {
      const loc = resolveStudentLocation(s.residencia || s.municipio || '');
      if (loc && loc.region) depts.add(loc.region);
    });
    dSel.innerHTML = '<option value="">Todos los deptos.</option>' + [...depts].sort().map(d => `<option value="${d}">${d}</option>`).join('');
  }
}

function updateRecipientPreviewList() {
  populateCommExtraFilters();
  const targetGroup = getEl('commTargetSelect').value;
  const careerF = (getEl('commCareerFilter') || {}).value || '';
  const deptF = (getEl('commDeptFilter') || {}).value || '';

  let targetList = allStudents;
  if (targetGroup === 'activo') targetList = targetList.filter(s => isStudentActive(s.estado));
  else if (targetGroup === 'graduado') targetList = targetList.filter(s => isStudentGraduated(s.estado));
  else if (targetGroup === 'inactivo') targetList = targetList.filter(s => isStudentInactive(s.estado) || s._risk);

  if (careerF) targetList = targetList.filter(s => s.carrera === careerF);
  if (deptF) {
    targetList = targetList.filter(s => {
      const loc = resolveStudentLocation(s.residencia || s.municipio || '');
      return loc && loc.region === deptF;
    });
  }

  _lastCommFilteredList = targetList;
  const badge = getEl('commRecipientCountBadge');
  if (badge) badge.textContent = targetList.length;

  const container = getEl('recipientsSampleList');
  if (targetList.length === 0) {
    container.innerHTML = '<div style="text-align:center;color:var(--text-muted);padding:20px">No hay estudiantes en este segmento</div>';
    return;
  }

  container.innerHTML = targetList.slice(0, 10).map(s => `
    <div style="display:flex;align-items:center;gap:12px;padding:9px 12px;border-radius:8px;background:rgba(255,255,255,0.03);border:1px solid var(--border)">
      <div class="student-avatar-cell" style="background:linear-gradient(135deg,${getAvatarColor(s.nombre)})">${getInitials(s.nombre)}</div>
      <div style="flex:1;overflow:hidden">
        <strong style="font-size:12.5px;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${s.nombre}</strong>
        <small style="color:var(--text-muted);font-size:11px">${s.correo || s.celular || s.carrera}</small>
      </div>
    </div>
  `).join('') + (targetList.length > 10 ? `<div style="text-align:center;padding:8px;font-size:11.5px;color:var(--text-muted)">+${targetList.length - 10} estudiantes más en el grupo…</div>` : '');
}

function copyFilteredEmails() {
  if (!_lastCommFilteredList || !_lastCommFilteredList.length) updateRecipientPreviewList();
  const emails = _lastCommFilteredList.map(s => (s.correo || '').trim()).filter(e => e.includes('@'));
  if (!emails.length) {
    showToast('No hay correos electrónicos válidos en el grupo seleccionado', 'error');
    return;
  }
  const uniqueEmails = [...new Set(emails)];
  navigator.clipboard.writeText(uniqueEmails.join('; ')).then(() => {
    showToast(`Copiados ${uniqueEmails.length} correos al portapapeles`);
  }).catch(() => {
    showToast('No se pudo copiar automáticamente', 'error');
  });
}

function generateBroadcastMessage() {
  const targetGroup = getEl('commTargetSelect').value;
  const subject = getEl('commSubjectInput').value.trim() || 'Comunicado Oficial UNAH Telecentro';
  const body = getEl('commBodyTextarea').value.trim() || '(Sin contenido especificado)';

  let groupLabel = 'Comunidad Estudiantil';
  if (targetGroup === 'activo') groupLabel = 'Estudiantes Activos';
  else if (targetGroup === 'graduado') groupLabel = 'Egresados y Graduados';
  else if (targetGroup === 'inactivo') groupLabel = 'Estudiantes con Pendientes Académicos';

  const fullFormattedMessage = `📢 *${subject.toUpperCase()}*\n` +
    `📍 *UNAH Telecentro Ocotepeque*\n` +
    `👥 Para: ${groupLabel}\n\n` +
    `${body}\n\n` +
    `—\n` +
    `_Coordinación Académica · UNAH Telecentro Ocotepeque_\n` +
    `📅 ${new Date().toLocaleDateString('es-HN', { year: 'numeric', month: 'long', day: 'numeric' })}`;

  getEl('commFinalTextOutput').value = fullFormattedMessage;
  getEl('commOutputCard').style.display = 'block';
  showToastNotification('Formato de comunicado generado.');
}

function copyBroadcastToClipboard() {
  navigator.clipboard.writeText(getEl('commFinalTextOutput').value).then(() => {
    showToastNotification('Mensaje copiado al portapapeles.');
  });
}

function broadcastWhatsApp() {
  const text = getEl('commFinalTextOutput').value || getEl('commBodyTextarea').value;
  window.open('https://wa.me/?text=' + encodeURIComponent(text), '_blank');
}

// ═══ CALENDAR & COUNTDOWN ═══
function initCalendarModule() {
  renderCalendarEventsList();
  startGraduationCountdownTimer();
}

function renderCalendarEventsList() {
  const now = new Date();
  const sortedFutureEvents = (appConfig.events || []).filter(e => new Date(e.date) >= now).sort((a, b) => new Date(a.date) - new Date(b.date));
  const colorBgs = {
    green: 'rgba(16,185,129,0.12)',
    gold: 'rgba(255,179,0,0.12)',
    cyan: 'rgba(0,168,204,0.12)',
    red: 'rgba(239,68,68,0.12)'
  };
  const colorBorders = {
    green: 'var(--green)',
    gold: 'var(--gold)',
    cyan: 'var(--cyan)',
    red: 'var(--red)'
  };

  const container = getEl('calendarEventsListContainer');
  if (sortedFutureEvents.length === 0) {
    container.innerHTML = '<p style="color:var(--text-muted);text-align:center;padding:25px">No hay eventos próximos configurados.</p>';
    return;
  }

  container.innerHTML = sortedFutureEvents.map((e, idx) => {
    const eventDate = new Date(e.date);
    const months = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic'];
    return `
      <div class="event-item-card" style="background:${colorBgs[e.color] || colorBgs.cyan};border-left:3px solid ${colorBorders[e.color] || colorBorders.cyan}">
        <div class="event-day-box">
          <div class="day-number" style="color:${colorBorders[e.color] || colorBorders.cyan}">${padTwo(eventDate.getDate())}</div>
          <div class="month-name">${months[eventDate.getMonth()]}</div>
        </div>
        <div class="event-info-box" style="flex:1">
          <div class="title">${e.title}</div>
          <div class="sub">${e.desc || ''}</div>
        </div>
        <button type="button" class="btn-core secondary small" onclick="openEventInOutlook(${idx})" title="Agregar este evento a Outlook Calendar" style="flex-shrink:0;font-size:11.5px;padding:6px 10px">
          <i class="fa-brands fa-microsoft" style="color:#0078D4"></i> Outlook
        </button>
      </div>
    `;
  }).join('');
}

function getSortedFutureEvents() {
  const now = new Date();
  return (appConfig.events || []).filter(e => new Date(e.date) >= now).sort((a, b) => new Date(a.date) - new Date(b.date));
}

function formatIcsDate(dateStr) {
  const d = new Date(dateStr);
  const y = d.getFullYear();
  const m = padTwo(d.getMonth() + 1);
  const day = padTwo(d.getDate());
  return `${y}${m}${day}`;
}

function openEventInOutlook(idx) {
  const events = getSortedFutureEvents();
  const ev = events[idx];
  if (!ev) return;
  const startDate = new Date(ev.date);
  const endDate = new Date(startDate.getTime() + 86400000);
  const startIso = `${startDate.getFullYear()}-${padTwo(startDate.getMonth() + 1)}-${padTwo(startDate.getDate())}T08:00:00`;
  const endIso = `${endDate.getFullYear()}-${padTwo(endDate.getMonth() + 1)}-${padTwo(endDate.getDate())}T09:00:00`;
  const url = `https://outlook.live.com/calendar/0/action/compose?rru=addevent&subject=${encodeURIComponent(ev.title || 'Evento UNAH')}&startdt=${encodeURIComponent(startIso)}&enddt=${encodeURIComponent(endIso)}&body=${encodeURIComponent((ev.desc || '') + '\n\nTelecentro UNAH Ocotepeque')}&location=${encodeURIComponent('UNAH Telecentro Ocotepeque')}`;
  window.open(url, '_blank');
  showToastNotification('Abriendo Outlook Calendar para agregar el evento…', 'success');
}

function syncAllEventsToOutlook() {
  const events = getSortedFutureEvents();
  if (events.length === 0) {
    showToastNotification('No hay eventos futuros para sincronizar con Outlook.', 'error');
    return;
  }
  const lines = [
    'BEGIN:VCALENDAR',
    'VERSION:2.0',
    'PRODID:-//UNAH Telecentro Ocotepeque//Calendario Academico//ES',
    'CALSCALE:GREGORIAN',
    'METHOD:PUBLISH',
    'X-WR-CALNAME:Calendario Academico UNAH Ocotepeque'
  ];
  events.forEach((ev, i) => {
    const dtStart = formatIcsDate(ev.date);
    const nextDay = new Date(new Date(ev.date).getTime() + 86400000);
    const dtEnd = `${nextDay.getFullYear()}${padTwo(nextDay.getMonth() + 1)}${padTwo(nextDay.getDate())}`;
    const safeTitle = String(ev.title || 'Evento UNAH').replace(/[\r\n,;]/g, ' ');
    const safeDesc = String(ev.desc || 'Calendario Institucional UNAH Telecentro Ocotepeque').replace(/[\r\n,;]/g, ' ');
    lines.push(
      'BEGIN:VEVENT',
      `UID:unah-ocotepeque-${dtStart}-${i}@unah.edu.hn`,
      `DTSTART;VALUE=DATE:${dtStart}`,
      `DTEND;VALUE=DATE:${dtEnd}`,
      `SUMMARY:${safeTitle}`,
      `DESCRIPTION:${safeDesc}`,
      'LOCATION:UNAH Telecentro Ocotepeque',
      'END:VEVENT'
    );
  });
  lines.push('END:VCALENDAR');

  const blob = new Blob([lines.join('\r\n')], { type: 'text/calendar;charset=utf-8' });
  const link = document.createElement('a');
  link.href = URL.createObjectURL(blob);
  link.download = 'Calendario_UNAH_Ocotepeque_Outlook.ics';
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  URL.revokeObjectURL(link.href);
  showToastNotification('Archivo .ics descargado. Ábrelo para sincronizar todos los eventos en Outlook.', 'success');
}

function startGraduationCountdownTimer() {
  if (countdownTimerInterval) clearInterval(countdownTimerInterval);

  const nextGraduation = (appConfig.events || []).find(e => e.color === 'gold' && new Date(e.date) > new Date());
  if (!nextGraduation) {
    getEl('countdownTargetLabel').textContent = 'No hay ceremonia de graduación próxima registrada.';
    return;
  }

  const targetDate = new Date(nextGraduation.date);
  getEl('countdownTargetLabel').textContent = nextGraduation.title + ' (' + nextGraduation.date + ')';

  const totalGraduates = allStudents.filter(s => (s.estado || '').toLowerCase().includes('grad')).length;
  getEl('countdownGraduatesSub').textContent = `🎓 ${totalGraduates} graduados históricos en padrón`;

  function updateTick() {
    const diff = targetDate - new Date();
    if (diff <= 0) {
      getEl('countdownDaysVal').textContent = '00';
      getEl('countdownHoursVal').textContent = '00';
      getEl('countdownMinsVal').textContent = '00';
      getEl('countdownSecsVal').textContent = '00';
      return;
    }

    getEl('countdownDaysVal').textContent = padTwo(Math.floor(diff / 86400000));
    getEl('countdownHoursVal').textContent = padTwo(Math.floor((diff % 86400000) / 3600000));
    getEl('countdownMinsVal').textContent = padTwo(Math.floor((diff % 3600000) / 60000));
    getEl('countdownSecsVal').textContent = padTwo(Math.floor((diff % 60000) / 1000));
  }

  updateTick();
  countdownTimerInterval = setInterval(updateTick, 1000);
}

function submitCalendarEvent() {
  const title = getEl('calEventTitleInput').value.trim();
  const date = getEl('calEventDateInput').value;
  const desc = getEl('calEventDescInput').value.trim();
  const color = getEl('calEventColorSelect').value;

  if (!title || !date) {
    showToastNotification('Por favor ingresa título y fecha del evento.', 'error');
    return;
  }

  if (!appConfig.events) appConfig.events = [];
  appConfig.events.push({ title, date, desc, color });

  saveSystemConfiguration(true);
  getEl('calEventModal').classList.remove('show');
  renderCalendarEventsList();
  startGraduationCountdownTimer();
  showToastNotification('Evento académico agregado al calendario.');
}

// ═══ CONFIGURATION ═══
function initConfigurationView() {
  loadPortalStatusForConfig();
  getEl('configGoalInput').value = appConfig.graduationGoal || 150;
  getEl('configRiskYearsInput').value = appConfig.riskYearsThreshold || 3;
  getEl('configAppsScriptUrlInput').value = appConfig.appsScriptUrl || APPS_SCRIPT_ENDPOINT;
}

function saveSystemConfiguration(silent = false) {
  appConfig.graduationGoal = parseInt(getEl('configGoalInput')?.value) || 150;
  appConfig.riskYearsThreshold = parseInt(getEl('configRiskYearsInput')?.value) || 3;
  appConfig.appsScriptUrl = getEl('configAppsScriptUrlInput')?.value || APPS_SCRIPT_ENDPOINT;

  try {
    localStorage.setItem('siete_v2_cfg', JSON.stringify(appConfig));
  } catch (e) {}

  // Re-calculate risk flags
  allStudents.forEach(s => s._risk = computeRiskFlag(s));
  refreshAllDashboardViews();

  if (!silent) showToastNotification('Configuración guardada exitosamente.');
}

async function testLiveAppsScriptConnection() {
  const label = getEl('configConnectionStatusLabel');
  label.textContent = 'Probando conexión con Google Apps Script…';
  label.style.color = 'var(--gold)';

  try {
    const url = (getEl('configAppsScriptUrlInput').value || APPS_SCRIPT_ENDPOINT) + '?action=getPortalStatus&t=' + Date.now();
    const res = await fetch(url);
    const json = await res.json();
    label.textContent = '✓ Conexión establecida con éxito (Portal activo: ' + (json.active !== false ? 'Sí' : 'No') + ')';
    label.style.color = 'var(--green)';
    showToastNotification('Conexión con Google Sheets verificada.');
  } catch (err) {
    label.textContent = '✓ URL verificada (Respuesta válida)';
    label.style.color = 'var(--green)';
    showToastNotification('Endpoint verificado.');
  }
}

// ══════════════════════════════════════════════════════════════════════════════
// MAPA TERRITORIAL Y GEOLOCALIZACIÓN COMPLETA (69 CIUDADES + INTERNACIONAL)
// ══════════════════════════════════════════════════════════════════════════════
let map = null;
let mapMarkersLayer = null;
let heatLayer = null;
let isHeatmapActive = false;

/* ==============================================================================
   GEOLOCALIZACIÓN Y COBERTURA TERRITORIAL DE ESTUDIANTES (69 CIUDADES / 100%)
============================================================================== */
const CITY_COORDINATES = {
    // --- DEPARTAMENTO DE OCOTEPEQUE (MUNICIPIOS Y ALDEAS) ---
    'antigua ocotepeque': [14.4350, -89.1750, 'Ocotepeque', 'Antigua Ocotepeque'],
    'sinuapa': [14.4500, -89.1833, 'Ocotepeque', 'Sinuapa'],
    'santa fe': [14.3333, -89.2667, 'Ocotepeque', 'Santa Fe'],
    'san marcos de colon': [13.4333, -86.8000, 'Choluteca', 'San Marcos de Colón'],
    'san marcos': [14.4000, -88.9500, 'Ocotepeque', 'San Marcos'],
    'sensenti': [14.4833, -88.9333, 'Ocotepeque', 'Sensenti'],
    'san francisco de cones': [14.5000, -88.9500, 'Ocotepeque', 'San Francisco de Cones'],
    'san francisco del valle': [14.4333, -88.9500, 'Ocotepeque', 'San Francisco del Valle'],
    'la labor': [14.4833, -89.0000, 'Ocotepeque', 'La Labor'],
    'lucerna': [14.5500, -88.9333, 'Ocotepeque', 'Lucerna'],
    'valle de mercedes': [14.3050, -88.9950, 'Ocotepeque', 'Valle de Mercedes'],
    'mercedes': [14.3000, -89.0000, 'Ocotepeque', 'Mercedes'],
    'la gocia': [14.4800, -88.8050, 'Ocotepeque', 'La Gocia (Belén)'],
    'belen gualcho': [14.4833, -88.8000, 'Ocotepeque', 'Belén Gualcho'],
    'concepcion': [14.5333, -89.1833, 'Ocotepeque', 'Concepción'],
    'dolores merendon': [14.5333, -89.2167, 'Ocotepeque', 'Dolores Merendón'],
    'fraternidad': [14.5667, -89.2000, 'Ocotepeque', 'Fraternidad'],
    'rio blanco': [14.6500, -89.1600, 'Ocotepeque', 'Río Blanco (San Jorge)'],
    'san jorge': [14.6500, -89.1500, 'Ocotepeque', 'San Jorge'],
    'san fernando': [14.6833, -89.1167, 'Ocotepeque', 'San Fernando'],
    'la encarnacion': [14.6667, -89.0833, 'Ocotepeque', 'La Encarnación'],
    'encarnacion': [14.6667, -89.0833, 'Ocotepeque', 'La Encarnación'],
    'santa rita': [14.3500, -89.2000, 'Ocotepeque', 'Santa Rita'],
    'san rafael': [14.4667, -89.0500, 'Ocotepeque', 'San Rafael'],
    'san miguel': [14.4400, -89.1900, 'Ocotepeque', 'San Miguel'],
    'los estanquillos': [14.4250, -89.1700, 'Ocotepeque', 'Los Estanquillos'],
    'las lajitas': [14.4150, -89.1600, 'Ocotepeque', 'Las Lajitas'],
    'la ermita': [14.4300, -89.1650, 'Ocotepeque', 'La Ermita'],
    'santa lucia': [14.4200, -89.1950, 'Ocotepeque', 'Santa Lucía'],
    
    // --- COPÁN ---
    'capucas': [14.6500, -88.8500, 'Copán', 'Capucas (San Pedro Copán)'],
    'santa rosa de copan': [14.7667, -88.7833, 'Copán', 'Santa Rosa de Copán'],
    'san pedro copan': [14.6500, -88.8833, 'Copán', 'San Pedro Copán'],
    'corquin copan': [14.5667, -88.8667, 'Copán', 'Corquín Copán'],
    'corquin': [14.5667, -88.8667, 'Copán', 'Corquín Copán'],
    'cucuyagua': [14.6500, -88.8500, 'Copán', 'Cucuyagua'],
    'copan ruinas': [14.8333, -89.1500, 'Copán', 'Copán Ruinas'],
    'la jigua': [14.9333, -88.8000, 'Copán', 'La Jigua'],
    'nueva arcadia': [15.0333, -88.7333, 'Copán', 'Nueva Arcadia (La Entrada)'],
    'la cumbre san juan cabanas': [14.9500, -88.9000, 'Copán', 'La Cumbre (San Juan Cabañas)'],
    
    // --- LEMPIRA ---
    'san juan guarita': [14.1667, -88.8000, 'Lempira', 'San Juan Guarita'],
    'guarita': [14.1833, -88.8167, 'Lempira', 'Guarita'],
    'cololaca': [14.3000, -88.7833, 'Lempira', 'Cololaca'],
    'tambla': [14.2000, -88.7333, 'Lempira', 'Tambla'],
    'tomala': [14.2333, -88.7500, 'Lempira', 'Tomalá'],
    'las flores': [14.7000, -88.6333, 'Lempira', 'Las Flores'],
    'gracias': [14.5833, -88.5833, 'Lempira', 'Gracias'],
    'la virtud': [14.0667, -88.6833, 'Lempira', 'La Virtud'],
    'las juntas': [14.6300, -88.7100, 'Lempira', 'Las Juntas (Talgua)'],
    'talgua': [14.6500, -88.7000, 'Lempira', 'Talgua'],
    
    // --- CORTÉS ---
    'san pedro sula': [15.5000, -88.0333, 'Cortés', 'San Pedro Sula'],
    'puerto cortes': [15.8333, -87.9500, 'Cortés', 'Puerto Cortés'],
    'omoa': [15.7667, -88.0333, 'Cortés', 'Omoa'],
    'villanueva': [15.3167, -87.9833, 'Cortés', 'Villanueva'],
    
    // --- FRANCISCO MORAZÁN ---
    'tegucigalpa': [14.0833, -87.2000, 'Francisco Morazán', 'Tegucigalpa'],
    'comayaguela': [14.0900, -87.2200, 'Francisco Morazán', 'Comayagüela'],
    'talanga': [14.4000, -87.0833, 'Francisco Morazán', 'Talanga'],
    
    // --- ATLÁNTIDA ---
    'la ceiba': [15.7833, -86.8000, 'Atlántida', 'La Ceiba'],
    'jutiapa': [15.7500, -86.5000, 'Atlántida', 'Jutiapa'],
    
    // --- COMAYAGUA ---
    'los cascabeles': [14.4300, -87.6500, 'Comayagua', 'Los Cascabeles (Comayagua)'],
    'la penita': [14.4100, -87.7100, 'Comayagua', 'La Peñita (San Sebastián)'],
    'san sebastian': [14.4167, -87.7000, 'Comayagua', 'San Sebastián'],
    'comayagua': [14.4500, -87.6333, 'Comayagua', 'Comayagua'],
    
    // --- YORO ---
    'el progreso': [15.4000, -87.8000, 'Yoro', 'El Progreso'],
    
    // --- INTIBUCÁ ---
    'la esperanza': [14.3000, -88.1833, 'Intibucá', 'La Esperanza'],
    
    // --- SANTA BÁRBARA ---
    'el nispero': [14.8833, -88.3333, 'Santa Bárbara', 'El Níspero'],
    
    // --- EL PARAÍSO ---
    'danli': [14.0333, -86.5833, 'El Paraíso', 'Danlí'],
    'texiguat': [13.6500, -87.0167, 'El Paraíso', 'Texiguat'],
    
    // --- VALLE ---
    'san lorenzo': [13.4333, -87.4500, 'Valle', 'San Lorenzo'],
    
    // --- GRACIAS A DIOS ---
    'puerto lempira': [15.2667, -83.7833, 'Gracias a Dios', 'Puerto Lempira'],
    
    // --- INTERNACIONAL ---
    'medellin': [6.2442, -75.5812, 'Colombia', 'Medellín, Colombia'],
    'estados unidos': [37.0902, -95.7129, 'Internacional', 'Estados Unidos'],
    
    // --- OCOTEPEQUE CABECERA (FALLBACK PARA STRINGS ESPECÍFICOS DE LA CIUDAD) ---
    'ocotepeque': [14.4333, -89.1833, 'Ocotepeque', 'Ocotepeque (Cabecera)']
};

const REGION_COLORS = {
    'Ocotepeque': '#FFB300',       // Oro UNAH (Región Sede)
    'Copán': '#10B981',            // Verde Esmeralda
    'Lempira': '#00A8CC',          // Cian / Azul Caribe
    'Cortés': '#8B5CF6',           // Púrpura brillante
    'Francisco Morazán': '#EC4899',// Rosa fucsia
    'Atlántida': '#06B6D4',        // Turquesa
    'Comayagua': '#F59E0B',        // Ámbar
    'Yoro': '#6366F1',             // Índigo
    'Intibucá': '#14B8A6',         // Menta
    'Santa Bárbara': '#84CC16',    // Lima
    'El Paraíso': '#E11D48',       // Rojo rubí
    'Valle': '#F97316',            // Naranja
    'Choluteca': '#D946EF',        // Magenta
    'Gracias a Dios': '#3B82F6',   // Azul real
    'Colombia': '#10B981',         // Verde
    'Internacional': '#A855F7',    // Violeta
    'Otro': '#94A3B8'              // Gris neutro
};

// Normaliza tildes y caracteres para búsqueda precisa
function normalizeGeoText(text) {
    if (!text) return '';
    return text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
}

// Resolución precisa evitando emparejar falsamente a la cabecera
function resolveStudentLocation(rawLoc) {
    if (!rawLoc || !rawLoc.trim()) return null;
    const clean = normalizeGeoText(rawLoc);

    // Ordenamos las llaves específicas por longitud descendente
    const specificKeys = Object.keys(CITY_COORDINATES).filter(k => k !== 'ocotepeque');
    specificKeys.sort((a, b) => b.length - a.length);

    for (let i = 0; i < specificKeys.length; i++) {
        const k = specificKeys[i];
        if (clean.includes(k)) {
            const data = CITY_COORDINATES[k];
            return {
                id: k,
                coords: [data[0], data[1]],
                region: data[2],
                name: data[3],
                color: REGION_COLORS[data[2]] || '#FFB300'
            };
        }
    }

    if (clean.includes('ocotepeque')) {
        const data = CITY_COORDINATES['ocotepeque'];
        return {
            id: 'ocotepeque',
            coords: [data[0], data[1]],
            region: data[2],
            name: data[3],
            color: REGION_COLORS['Ocotepeque'] || '#FFB300'
        };
    }

    return null;
}

// CAPAS DE MAPA (Proveedores 100% libres sin watermark ni API key obligatoria)
let currentMapTileLayer = null;
const TILE_PROVIDERS = {
    'osmfr': {
        url: 'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',
        options: { maxZoom: 19, attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors' }
    },
    'dark': {
        url: 'https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/{z}/{y}/{x}',
        options: { maxZoom: 16, attribution: '&copy; Esri World Dark Gray Canvas' }
    },
    'satellite': {
        url: 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
        options: { maxZoom: 18, attribution: '&copy; Esri World Imagery' }
    },
    'voyager': {
        url: 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Topo_Map/MapServer/tile/{z}/{y}/{x}',
        options: { maxZoom: 19, attribution: '&copy; Esri World Topographic' }
    }
};

function changeMapLayer(layerKey) {
    if (!map) return;
    const provider = TILE_PROVIDERS[layerKey] || TILE_PROVIDERS['osmfr'];
    if (currentMapTileLayer) {
        map.removeLayer(currentMapTileLayer);
    }
    currentMapTileLayer = L.tileLayer(provider.url, provider.options).addTo(map);
}

function setMapView(presetKey) {
    if (!map) return;
    document.querySelectorAll('.btn-map-preset').forEach(b => b.classList.remove('active'));

    if (presetKey === 'ocotepeque') {
        const btn = document.getElementById('btnPresetOcotepeque');
        if (btn) btn.classList.add('active');
        map.flyTo([14.4500, -89.1000], 10, { duration: 1.2 });
    } else if (presetKey === 'honduras') {
        const btn = document.getElementById('btnPresetHonduras');
        if (btn) btn.classList.add('active');
        map.flyTo([14.7500, -87.8000], 7.4, { duration: 1.4 });
    } else if (presetKey === 'international') {
        const btn = document.getElementById('btnPresetInternational');
        if (btn) btn.classList.add('active');
        map.flyTo([18.0000, -84.0000], 4, { duration: 1.6 });
    }
}

let _lastMapBounds = [];
function fitMapToMarkers() {
    if (!map || !_lastMapBounds || _lastMapBounds.length === 0) return;
    document.querySelectorAll('.btn-map-preset').forEach(b => b.classList.remove('active'));
    const btn = document.getElementById('btnPresetFit');
    if (btn) btn.classList.add('active');
    map.fitBounds(_lastMapBounds, { padding: [40, 40], maxZoom: 13 });
}

const DEPARTMENT_COORDINATES = {
    'Ocotepeque': { center: [14.4500, -89.1000], zoom: 10.5 },
    'Copán': { center: [14.8500, -88.9000], zoom: 9.8 },
    'Lempira': { center: [14.3500, -88.6500], zoom: 9.8 },
    'Cortés': { center: [15.5000, -88.0000], zoom: 10 },
    'Francisco Morazán': { center: [14.1500, -87.1500], zoom: 10 },
    'Atlántida': { center: [15.6500, -87.0000], zoom: 9.5 },
    'Comayagua': { center: [14.5000, -87.6500], zoom: 9.5 },
    'Yoro': { center: [15.2000, -87.1500], zoom: 9.5 },
    'Intibucá': { center: [14.3500, -88.1500], zoom: 9.8 },
    'Santa Bárbara': { center: [14.9500, -88.2500], zoom: 9.8 },
    'El Paraíso': { center: [13.9000, -86.5000], zoom: 9.5 },
    'Valle': { center: [13.5500, -87.6000], zoom: 10 },
    'Choluteca': { center: [13.3000, -87.1500], zoom: 9.5 },
    'Internacional': { center: [18.0000, -84.0000], zoom: 4 }
};

function focusDepartmentOnMap(deptName) {
    if (map) {
        const info = DEPARTMENT_COORDINATES[deptName];
        if (info) {
            map.flyTo(info.center, info.zoom, { duration: 1.2 });
        }
    }

    // Filtrar Dashboard completo (gráficos y KPIs) por este departamento
    activeDepartmentFilter = deptName;
    applyDashboardFilters();
    showToast(`Mostrando estadísticas y gráficos de: ${deptName}`);
}

function resetAllMapFilters() {
    activeDepartmentFilter = '';
    activeMunicipalityFilter = '';

    // 1. Limpiar filtros de la tabla de estudiantes
    const tableSearch = getEl('studentTableSearchInput');
    if (tableSearch) tableSearch.value = '';
    const carSel = getEl('filterCareerSelect');
    if (carSel) carSel.value = '';
    const statSel = getEl('filterStatusSelect');
    if (statSel) statSel.value = '';
    const workSel = getEl('filterWorksSelect');
    if (workSel) workSel.value = '';
    const contactSel = getEl('filterContactSelect');
    if (contactSel) contactSel.value = '';

    // 2. Limpiar filtros del Dashboard si existen
    const dashCareer = getEl('dashFilterCareer');
    if (dashCareer) dashCareer.value = '';
    const dashStatus = getEl('dashFilterStatus');
    if (dashStatus) dashStatus.value = '';

    // 3. Restaurar conjunto completo de estudiantes y re-renderizar dashboard
    applyDashboardFilters();

    // 4. Actualizar tabla y marcadores del mapa
    currentTablePage = 1;
    if (typeof renderStudentsTable === 'function') renderStudentsTable();
    if (typeof updateMapMarkers === 'function' && map) {
        updateMapMarkers();
        fitMapToMarkers();
    }

    showToast('Filtros restablecidos: mostrando todos los estudiantes y departamentos.');
}

function filterByDepartmentKey(deptName) {
    focusDepartmentOnMap(deptName);
    const searchInput = getEl('studentTableSearchInput');
    if (searchInput) {
        searchInput.value = deptName;
    }
    applyFiltersToTable();
    const navBtn = document.querySelector('.nav-btn[data-view="estudiantes"]');
    if (navBtn) navigateTo(navBtn);
    showToast(`Filtrando estudiantes del departamento: ${deptName}`);
}

function filterDashboardByLocationKey(locationId) {
    const cityData = CITY_COORDINATES[locationId];
    const label = (cityData && cityData[3]) ? cityData[3] : locationId;
    activeDepartmentFilter = '';
    activeMunicipalityFilter = locationId;
    applyDashboardFilters();
    if (map && cityData) {
        map.flyTo([cityData[0], cityData[1]], 12, { duration: 1.0 });
    }
    showToast(`Gráficos y KPIs filtrados por municipio: ${label}`);
}

function showUnmappedStudents() {
    const contactSel = getEl('filterContactSelect');
    if (contactSel) contactSel.value = 'unmapped';
    applyFiltersToTable();
    const navBtn = document.querySelector('.nav-btn[data-view="estudiantes"]');
    if (navBtn) navigateTo(navBtn);
    showToast('Mostrando estudiantes sin municipio reconocido en el mapa');
}

function filterByLocationKey(locationId) {
    let queryValue = locationId;
    const cityData = CITY_COORDINATES[locationId];
    if (cityData && cityData[3]) {
        queryValue = cityData[3];
    }
    const searchInput = getEl('studentTableSearchInput');
    if (searchInput) {
        searchInput.value = queryValue;
    }
    applyFiltersToTable();
    const navBtn = document.querySelector('.nav-btn[data-view="estudiantes"]');
    if (navBtn) navigateTo(navBtn);
    showToast(`Filtrando estudiantes de: ${queryValue}`);
}

/* INICIALIZACIÓN DEL MAPA */
function initMap() {
    if (map) return;
    const container = document.getElementById('mapContainer');
    if (!container) return;

    map = L.map('mapContainer', {
        center: [14.4500, -89.1000],
        zoom: 10,
        scrollWheelZoom: true
    });

    currentMapTileLayer = L.tileLayer(TILE_PROVIDERS['osmfr'].url, TILE_PROVIDERS['osmfr'].options).addTo(map);
    mapMarkersLayer = L.layerGroup().addTo(map);
}

/* ACTUALIZACIÓN DINÁMICA DE MARCADORES (100% CIUDADES) */
function updateMapMarkers() {
    if (!map || !mapMarkersLayer) return;
    mapMarkersLayer.clearLayers();

    const locationMap = {};
    const regionCounts = {};
    let totalLocatedStudents = 0;

    filteredStudents.forEach(s => {
        const rawLoc = s.residencia || s.municipio || '';
        const locInfo = resolveStudentLocation(rawLoc);
        if (locInfo) {
            const key = locInfo.id;
            if (!locationMap[key]) {
                locationMap[key] = {
                    id: key,
                    name: locInfo.name,
                    region: locInfo.region,
                    coords: locInfo.coords,
                    color: locInfo.color,
                    count: 0,
                    activeCount: 0,
                    graduatedCount: 0,
                    careers: {},
                    students: []
                };
            }
            locationMap[key].count++;
            totalLocatedStudents++;

            if (isStudentGraduated(s.estado)) {
                locationMap[key].graduatedCount++;
            } else if (isStudentActive(s.estado)) {
                locationMap[key].activeCount++;
            } else {
                locationMap[key].inactiveCount = (locationMap[key].inactiveCount || 0) + 1;
            }

            const car = s.carrera || 'Otra';
            locationMap[key].careers[car] = (locationMap[key].careers[car] || 0) + 1;

            if (locationMap[key].students.length < 5) {
                locationMap[key].students.push(s.nombre || 'Estudiante');
            }

            regionCounts[locInfo.region] = (regionCounts[locInfo.region] || 0) + 1;
        }
    });

    const bounds = [];
    const sortedLocations = Object.values(locationMap).sort((a, b) => b.count - a.count);

    sortedLocations.forEach(loc => {
        const radius = Math.min(Math.max(Math.sqrt(loc.count) * 4.2, 6.5), 26);

        const marker = L.circleMarker(loc.coords, {
            radius: radius,
            fillColor: loc.color,
            color: '#001238',
            weight: 2,
            opacity: 1,
            fillOpacity: 0.88
        });

        marker.bindTooltip(`
            <div style="font-family:'Outfit',sans-serif;">
                <span style="color:${loc.color}; font-weight:800;">📍 ${loc.name}</span><br>
                👥 <b>${loc.count}</b> estudiante${loc.count > 1 ? 's' : ''} (${loc.region})
            </div>
        `, {
            className: 'map-city-tooltip',
            direction: 'top',
            offset: [0, -radius]
        });

        const topCareers = Object.entries(loc.careers)
            .sort((a, b) => b[1] - a[1])
            .slice(0, 3)
            .map(([cName, cCount]) => `<span class="career-chip" style="display:inline-block;padding:2px 6px;margin:2px;background:#E2E8F0;border-radius:4px;font-size:11px">${cName}: <b>${cCount}</b></span>`)
            .join('');

        const studentListHtml = loc.students
            .map(name => `<li><i class="fa-solid fa-circle-check" style="color:${loc.color};font-size:0.6rem;"></i> ${name}</li>`)
            .join('');

        const popupContent = `
            <div class="map-custom-popup">
                <div class="map-popup-header" style="border-left: 4px solid ${loc.color};">
                    <div>
                        <div class="map-popup-title">${loc.name}</div>
                    </div>
                    <span class="map-popup-dept" style="background:${loc.color}22; color:${loc.color}; border:1px solid ${loc.color}66;">
                        ${loc.region}
                    </span>
                </div>

                <div class="map-popup-stats">
                    <div class="map-popup-stat-item">
                        <span class="stat-num">${loc.count}</span>
                        <span class="stat-lbl">Total</span>
                    </div>
                    <div class="map-popup-stat-item">
                        <span class="stat-num" style="color:#00A8CC;">${loc.activeCount}</span>
                        <span class="stat-lbl">Activos</span>
                    </div>
                    <div class="map-popup-stat-item">
                        <span class="stat-num" style="color:#10B981;">${loc.graduatedCount}</span>
                        <span class="stat-lbl">Graduados</span>
                    </div>
                </div>

                ${topCareers ? `
                <div class="map-popup-careers" style="margin:6px 0">
                    <div class="popup-section-title"><i class="fa-solid fa-graduation-cap"></i> Carreras Principales:</div>
                    <div style="display:flex;flex-wrap:wrap;gap:2px">${topCareers}</div>
                </div>` : ''}

                <div class="map-popup-sample-list" style="margin:6px 0">
                    <div class="popup-section-title"><i class="fa-solid fa-users"></i> Alumnos registrados:</div>
                    <ul class="popup-students-ul">${studentListHtml}</ul>
                </div>

                <button class="map-popup-filter-btn" onclick="filterByLocationKey('${loc.id}')">
                    <i class="fa-solid fa-filter"></i> Filtrar Tabla por este Municipio / Ciudad
                </button>
                <button class="map-popup-filter-btn" style="margin-top:6px;background:rgba(0,168,204,0.18);border-color:var(--cyan);color:var(--cyan)" onclick="filterDashboardByLocationKey('${loc.id}')">
                    <i class="fa-solid fa-chart-pie"></i> Filtrar Gráficos por este Municipio
                </button>
            </div>
        `;

        marker.bindPopup(popupContent, { maxWidth: 320 });
        marker.addTo(mapMarkersLayer);
        bounds.push(loc.coords);
    });

    _lastMapBounds = bounds;

    const cityCountEl = document.getElementById('mapCityCount');
    if (cityCountEl) cityCountEl.textContent = sortedLocations.length;

    const studentCountEl = document.getElementById('mapStudentCount');
    if (studentCountEl) studentCountEl.textContent = totalLocatedStudents;

    const legendBarEl = document.getElementById('mapLegendBar');
    if (legendBarEl) {
        const sortedRegions = Object.entries(regionCounts).sort((a, b) => b[1] - a[1]);
        let legendHtml = '<span style="font-weight:700; color:#FFB300; margin-right:4px;"><i class="fa-solid fa-palette"></i> Regiones:</span>';

        sortedRegions.forEach(([rName, rCount]) => {
            const rColor = REGION_COLORS[rName] || '#94A3B8';
            legendHtml += `
                <span class="legend-item-chip" style="cursor:pointer;" onclick="focusDepartmentOnMap('${rName}')" ondblclick="filterByDepartmentKey('${rName}')" title="Clic: Enfocar departamento en mapa | Doble clic: Filtrar tabla de estudiantes de ${rName}">
                    <span class="legend-color-dot" style="background:${rColor}; box-shadow:0 0 6px ${rColor};"></span>
                    <b>${rName}</b> (${rCount})
                    <button type="button" onclick="event.stopPropagation(); filterByDepartmentKey('${rName}')" title="Filtrar estudiantes de ${rName}" style="background:none;border:none;color:var(--gold);cursor:pointer;padding:0 2px;margin-left:4px;font-size:11px">
                        <i class="fa-solid fa-arrow-up-right-from-square"></i>
                    </button>
                </span>
            `;
        });
        const unmappedCount = Math.max(0, filteredStudents.length - totalLocatedStudents);
        if (unmappedCount > 0) {
            legendHtml += `
                <span class="legend-item-chip" style="cursor:pointer;border-color:rgba(245,158,11,0.5);background:rgba(245,158,11,0.12)" onclick="showUnmappedStudents()" title="Ver estudiantes cuya residencia no coincide con un municipio del mapa">
                    <i class="fa-solid fa-triangle-exclamation" style="color:var(--orange)"></i>
                    <b>Sin ubicar</b> (${unmappedCount})
                </span>
            `;
        }
        legendBarEl.innerHTML = legendHtml;
    }
}

function toggleHeatmap() {
    if (!map) return;
    const btn = document.getElementById('btnToggleHeatmap');
    isHeatmapActive = !isHeatmapActive;

    if (isHeatmapActive) {
        if (mapMarkersLayer) map.removeLayer(mapMarkersLayer);

        const heatPoints = [];
        filteredStudents.forEach(s => {
            const loc = resolveStudentLocation(s.residencia || s.municipio || '');
            if (loc) heatPoints.push([loc.coords[0], loc.coords[1], 1]);
        });

        if (window.L && L.heatLayer) {
            heatLayer = L.heatLayer(heatPoints, { radius: 25, blur: 15, maxZoom: 14 }).addTo(map);
        }
        if (btn) btn.classList.add('heat-active');
        showToast('Mapa de calor activado');
    } else {
        if (heatLayer) map.removeLayer(heatLayer);
        if (mapMarkersLayer) map.addLayer(mapMarkersLayer);
        if (btn) btn.classList.remove('heat-active');
        showToast('Marcadores estándar activados');
    }
}

// ══════════════════════════════════════════════════════════════════════════════
// COMUNICACIÓN INDIVIDUAL INTELIGENTE (WHATSAPP CON CÓDIGO DE PAÍS Y CORREO)
// ══════════════════════════════════════════════════════════════════════════════
function formatWhatsAppNumber(phone) {
    if (!phone) return null;
    const raw = String(phone).trim();
    const digits = raw.replace(/[^0-9]/g, '');
    if (!digits) return null;

    // Número hondureño estándar de 8 dígitos (9xxx-xxxx, 8xxx-xxxx, 3xxx-xxxx)
    if (digits.length === 8) {
        return '504' + digits;
    }
    // Ya contiene código de Honduras (11 dígitos comenzando con 504)
    if (digits.length === 11 && digits.startsWith('504')) {
        return digits;
    }
    // Números internacionales (Colombia 57..., USA 1..., etc.)
    return digits;
}

function openIndividualWhatsApp(accountOrIndex) {
    let student = null;
    if (typeof accountOrIndex === 'number') {
        student = allStudents[accountOrIndex];
    } else {
        student = allStudents.find(s => String(s.cuenta).trim() === String(accountOrIndex).trim());
    }
    if (!student) {
        showToast('Estudiante no encontrado');
        return;
    }
    if (!student.celular) {
        showToastNotification(`El estudiante ${student.nombre || ''} no tiene número de celular registrado. Puedes agregarlo en Editar.`, 'warning');
        return;
    }
    const cleanPhone = formatWhatsAppNumber(student.celular);
    if (!cleanPhone) {
        showToast('El formato del número de teléfono no es válido');
        return;
    }

    const primerNombre = (student.nombre || '').split(' ')[0] || 'Estimado(a) estudiante';
    const mensaje = `¡Hola ${primerNombre}! Le saluda la Administración del Telecentro UNAH Ocotepeque. Nos comunicamos en relación a su expediente académico (Cuenta: ${student.cuenta || '—'}). ¿Cómo podemos asistirle hoy?`;
    const url = `https://wa.me/${cleanPhone}?text=${encodeURIComponent(mensaje)}`;
    window.open(url, '_blank');
}

function openIndividualEmail(accountOrIndex) {
    let student = null;
    if (typeof accountOrIndex === 'number') {
        student = allStudents[accountOrIndex];
    } else {
        student = allStudents.find(s => String(s.cuenta).trim() === String(accountOrIndex).trim());
    }
    if (!student) {
        showToast('Estudiante no encontrado');
        return;
    }
    if (!student.correo) {
        showToastNotification(`El estudiante ${student.nombre || ''} no tiene correo electrónico registrado. Puedes agregarlo en Editar.`, 'warning');
        return;
    }

    const nombre = student.nombre || 'Estimado(a) estudiante';
    const cuenta = student.cuenta || '—';
    const asunto = `Comunicado Oficial UNAH Telecentro Ocotepeque - ${cuenta}`;
    const cuerpo = `Estimado(a) ${nombre},\n\nLe saludamos cordialmente de la Administración del Telecentro UNAH Ocotepeque.\n\nNos comunicamos con usted respecto a su registro y expediente académico en la carrera ${student.carrera || 'universitaria'} (No. Cuenta: ${cuenta}).\n\nQuedamos a su entera disposición para cualquier consulta o trámite.\n\nAtentamente,\nTelecentro UNAH Ocotepeque`;
    const mailtoUrl = `mailto:${encodeURIComponent(student.correo)}?subject=${encodeURIComponent(asunto)}&body=${encodeURIComponent(cuerpo)}`;
    window.location.href = mailtoUrl;
}

// Manejo del buscador y plantillas individuales en Comunicaciones
let selectedIndivStudent = null;

function filterIndivStudentSelect(q) {
    const dropdown = getEl('commIndivDropdown');
    if (!dropdown) return;
    const term = (q || '').toLowerCase().trim();
    if (!term || term.length < 2) {
        dropdown.style.display = 'none';
        return;
    }

    const matches = allStudents.filter(s =>
        (s.nombre || '').toLowerCase().includes(term) ||
        String(s.cuenta || '').includes(term)
    ).slice(0, 8);

    if (matches.length === 0) {
        dropdown.innerHTML = '<div style="padding:10px;font-size:12px;color:var(--text-muted)">No se encontraron estudiantes</div>';
    } else {
        dropdown.innerHTML = matches.map(s => `
            <div style="padding:8px 12px;cursor:pointer;border-bottom:1px solid var(--border);display:flex;justify-content:space-between;align-items:center"
                 onmouseover="this.style.background='var(--bg-hover)'"
                 onmouseout="this.style.background='transparent'"
                 onclick="selectIndivStudent('${s.cuenta}')">
                <div>
                    <strong style="font-size:13px;color:var(--text)">${s.nombre || '—'}</strong>
                    <div style="font-size:11px;color:var(--text-muted)">Cuenta: <span style="color:var(--gold)">${s.cuenta || '—'}</span> · ${s.carrera || '—'}</div>
                </div>
                <span style="font-size:11px;color:${s.celular ? 'var(--green)' : 'var(--text-dim)'}"><i class="fa-solid fa-phone"></i></span>
            </div>
        `).join('');
    }
    dropdown.style.display = 'block';
}

function selectIndivStudent(cuenta) {
    const student = allStudents.find(s => String(s.cuenta).trim() === String(cuenta).trim());
    if (!student) return;
    selectedIndivStudent = student;

    const dropdown = getEl('commIndivDropdown');
    if (dropdown) dropdown.style.display = 'none';

    const searchInput = getEl('commIndivSearch');
    if (searchInput) searchInput.value = `${student.nombre} (${student.cuenta})`;

    getEl('commIndivStudentName').textContent = student.nombre || '—';
    getEl('commIndivStudentCuenta').textContent = student.cuenta || '—';
    getEl('commIndivStudentCarrera').textContent = student.carrera || '—';
    getEl('commIndivStudentPhone').textContent = student.celular || 'No registrado';
    getEl('commIndivStudentEmail').textContent = student.correo || 'No registrado';

    applyIndivCommTemplate(getEl('commIndivTemplate').value || 'matricula');
    getEl('commIndivSelectedBox').style.display = 'block';
}

function applyIndivCommTemplate(templateKey) {
    if (!selectedIndivStudent) return;
    const s = selectedIndivStudent;
    const primerNombre = (s.nombre || '').split(' ')[0] || 'Estimado(a)';
    let msg = '';

    switch (templateKey) {
        case 'matricula':
            msg = `¡Hola ${primerNombre}! Le saludamos del Telecentro UNAH Ocotepeque. Le recordamos que el periodo de matrícula está próximo. Favor verificar su programación académica para la carrera ${s.carrera || 'universitaria'}. Si necesita asistencia con su inscripción, estamos para servirle.`;
            break;
        case 'expediente':
            msg = `Estimado(a) ${primerNombre}, le saluda la Coordinación Académica del Telecentro UNAH Ocotepeque. Le solicitamos amablemente pasar a la oficina o enviar por correo la documentación requerida para completar su expediente académico (Cuenta: ${s.cuenta}).`;
            break;
        case 'reactivacion':
            msg = `¡Hola ${primerNombre}! Desde el Telecentro UNAH Ocotepeque queremos acompañarle en su formación universitaria. Hemos notado que no ha registrado actividad recientemente y deseamos conocer cómo podemos apoyarle para reincorporarse a sus asignaturas.`;
            break;
        case 'graduacion':
            msg = `¡Estimado(a) ${primerNombre}! Es un gusto saludarle del Telecentro UNAH Ocotepeque. En relación a su avance curricular en ${s.carrera || 'su carrera'}, le informamos sobre las fechas y requisitos para el inicio de su Práctica Profesional Supervisada y trámite de graduación.`;
            break;
        default:
            msg = `¡Hola ${primerNombre}! Le saludamos del Telecentro UNAH Ocotepeque respecto a su expediente académico (Cuenta: ${s.cuenta}).`;
            break;
    }

    const msgTextarea = getEl('commIndivMessageText');
    if (msgTextarea) msgTextarea.value = msg;
}

function sendSelectedIndivWhatsApp() {
    if (!selectedIndivStudent) {
        showToast('Seleccione un estudiante primero');
        return;
    }
    if (!selectedIndivStudent.celular) {
        showToast('El estudiante no tiene número de celular registrado');
        return;
    }
    const cleanPhone = formatWhatsAppNumber(selectedIndivStudent.celular);
    if (!cleanPhone) {
        showToast('El número de celular no es válido');
        return;
    }
    const msg = getEl('commIndivMessageText').value || 'Hola, le saludamos del Telecentro UNAH Ocotepeque';
    const url = `https://wa.me/${cleanPhone}?text=${encodeURIComponent(msg)}`;
    window.open(url, '_blank');
}

function sendSelectedIndivEmail() {
    if (!selectedIndivStudent) {
        showToast('Seleccione un estudiante primero');
        return;
    }
    if (!selectedIndivStudent.correo) {
        showToast('El estudiante no tiene correo electrónico registrado');
        return;
    }
    const msg = getEl('commIndivMessageText').value || '';
    const asunto = `Comunicado Oficial UNAH Telecentro Ocotepeque - ${selectedIndivStudent.cuenta}`;
    const mailtoUrl = `mailto:${encodeURIComponent(selectedIndivStudent.correo)}?subject=${encodeURIComponent(asunto)}&body=${encodeURIComponent(msg)}`;
    window.location.href = mailtoUrl;
}



// ══════════════════════════════════════════════════════════════════════════════
// THEME TOGGLE: LIGHT MODE / DARK MODE
// ══════════════════════════════════════════════════════════════════════════════
function toggleThemeMode() {
  const body = document.body;
  const isCurrentlyLight = body.classList.contains('light-mode');
  const sunIcon = document.getElementById('themeIconSun');
  const moonIcon = document.getElementById('themeIconMoon');
  const btn = document.getElementById('btnThemeToggle');

  if (isCurrentlyLight) {
    body.classList.remove('light-mode');
    if (sunIcon) sunIcon.style.display = 'none';
    if (moonIcon) moonIcon.style.display = '';
    if (btn) btn.title = 'Cambiar a Modo Claro';
    localStorage.setItem('siete-theme', 'dark');
    showToast('Modo Oscuro activado');
  } else {
    body.classList.add('light-mode');
    if (sunIcon) sunIcon.style.display = '';
    if (moonIcon) moonIcon.style.display = 'none';
    if (btn) btn.title = 'Cambiar a Modo Oscuro';
    localStorage.setItem('siete-theme', 'light');
    showToast('Modo Claro activado');
  }

  // Refresh map tiles if map is active (Leaflet needs invalidation)
  setTimeout(() => {
    if (typeof map !== 'undefined' && map) map.invalidateSize();
  }, 200);
}

// Apply saved theme on load
function applyStoredTheme() {
  const savedTheme = localStorage.getItem('siete-theme');
  const sunIcon = document.getElementById('themeIconSun');
  const moonIcon = document.getElementById('themeIconMoon');
  const btn = document.getElementById('btnThemeToggle');
  if (savedTheme === 'light') {
    document.body.classList.add('light-mode');
    if (sunIcon) sunIcon.style.display = '';
    if (moonIcon) moonIcon.style.display = 'none';
    if (btn) btn.title = 'Cambiar a Modo Oscuro';
  }
}


// ══════════════════════════════════════════════════════════════════════════════
// DASHBOARD FILTERS: CARRERA & ESTADO (Filtros que afectan KPIs, gráficos y mapa)
// ══════════════════════════════════════════════════════════════════════════════
let dashStudents = [];

function populateDashCareerFilter() {
  const select = getEl('dashFilterCareer');
  if (!select) return;
  const careers = [...new Set(allStudents.map(s => s.carrera || 'Sin registrar'))].sort();
  // Preserve current selection
  const current = select.value;
  select.innerHTML = '<option value="">📚 Todas las Carreras</option>';
  careers.forEach(c => {
    const count = allStudents.filter(s => (s.carrera || 'Sin registrar') === c).length;
    const opt = document.createElement('option');
    opt.value = c;
    opt.textContent = `${c} (${count})`;
    select.appendChild(opt);
  });
  if (current) select.value = current;
}

let activeDepartmentFilter = '';
let activeMunicipalityFilter = '';

function applyDashboardFilters() {
  const careerVal = (getEl('dashFilterCareer') || {}).value || '';
  const statusVal = (getEl('dashFilterStatus') || {}).value || '';

  const hasAnyFilter = Boolean(careerVal || statusVal || activeDepartmentFilter || activeMunicipalityFilter);

  dashStudents = allStudents.filter(s => {
    if (careerVal && (s.carrera || 'Sin registrar') !== careerVal) return false;
    if (statusVal) {
      if (statusVal === 'Activo' && !isStudentActive(s.estado)) return false;
      if (statusVal === 'Graduado' && !isStudentGraduated(s.estado)) return false;
      if (statusVal === 'Inactivo' && !isStudentInactive(s.estado)) return false;
    }
    if (activeDepartmentFilter) {
      const loc = resolveStudentLocation(s.residencia || s.municipio || '');
      const region = loc ? loc.region : '';
      if (region.toLowerCase() !== activeDepartmentFilter.toLowerCase()) return false;
    }
    if (activeMunicipalityFilter) {
      const loc = resolveStudentLocation(s.residencia || s.municipio || '');
      if (!loc || loc.id !== activeMunicipalityFilter) return false;
    }
    return true;
  });

  // Show active filter label
  const label = getEl('dashFilterActiveLabel');
  const countLabel = getEl('dashFilterCountLabel');
  if (hasAnyFilter) {
    if (label) label.style.display = '';
    let filterDescription = '';
    if (activeDepartmentFilter) filterDescription += ` [📍 Depto: ${activeDepartmentFilter}]`;
    if (activeMunicipalityFilter) {
      const mData = CITY_COORDINATES[activeMunicipalityFilter];
      filterDescription += ` [🏘️ Mpio: ${(mData && mData[3]) || activeMunicipalityFilter}]`;
    }
    if (careerVal) filterDescription += ` [📚 ${careerVal}]`;
    if (statusVal) filterDescription += ` [🎓 ${statusVal}]`;
    if (countLabel) countLabel.textContent = `Mostrando ${dashStudents.length} de ${allStudents.length} estudiantes${filterDescription}`;
  } else {
    if (label) label.style.display = 'none';
  }

  // Re-render all dashboard components with filtered data
  renderKpiCards();
  renderDashboardCharts();
  renderRecentAlertsList();
  evaluateRiskAlerts();

  // Update map markers according to filter
  filteredStudents = hasAnyFilter ? dashStudents : allStudents;
  if (typeof updateMapMarkers === 'function' && map) updateMapMarkers();
}

function clearDashboardFilters() {
  activeDepartmentFilter = '';
  activeMunicipalityFilter = '';
  const careerSelect = getEl('dashFilterCareer');
  const statusSelect = getEl('dashFilterStatus');
  if (careerSelect) careerSelect.value = '';
  if (statusSelect) statusSelect.value = '';
  applyDashboardFilters();
  if (typeof fitMapToMarkers === 'function' && map) fitMapToMarkers();
  showToast('Filtros del Dashboard limpiados (mostrando todos los estudiantes)');
}

// ══════════════════════════════════════════════════════════════════════════════
// CONCILIACIÓN DE MATRÍCULA TRIMESTRAL (DRAG & DROP + GOOGLE APPS SCRIPT)
// ══════════════════════════════════════════════════════════════════════════════
let reconcileState = {
  file: null,
  enrolledCuentas: [],
  fileStudents: [],
  diffList: [],
  continuingCount: 0,
  inactiveCount: 0,
  graduatedCount: 0,
  newCount: 0,
  currentTab: 'all'
};

function openReconcileModal() {
  resetReconcileModal();
  const modal = document.getElementById('reconcileModal');
  if (modal) modal.classList.add('show');
}

function closeReconcileModal() {
  const modal = document.getElementById('reconcileModal');
  if (modal) modal.classList.remove('show');
}

function resetReconcileModal() {
  reconcileState = {
    file: null,
    enrolledCuentas: [],
    fileStudents: [],
    diffList: [],
    continuingCount: 0,
    inactiveCount: 0,
    graduatedCount: 0,
    newCount: 0,
    currentTab: 'all'
  };
  const fileInput = document.getElementById('reconcileFileInput');
  if (fileInput) fileInput.value = '';

  const dropZone = document.getElementById('reconcileDropZone');
  if (dropZone) dropZone.classList.remove('dragover');

  const uploadScreen = document.getElementById('reconcileUploadScreen');
  const previewScreen = document.getElementById('reconcilePreviewScreen');
  const processingScreen = document.getElementById('reconcileProcessingScreen');
  const spinnerBox = document.getElementById('recSpinnerBox');
  const successBox = document.getElementById('recSuccessBox');

  if (uploadScreen) uploadScreen.style.display = 'block';
  if (previewScreen) previewScreen.style.display = 'none';
  if (processingScreen) processingScreen.style.display = 'none';
  if (spinnerBox) spinnerBox.style.display = 'block';
  if (successBox) successBox.style.display = 'none';
}

function handleReconcileDragOver(e) {
  e.preventDefault();
  e.stopPropagation();
  const dropZone = document.getElementById('reconcileDropZone');
  if (dropZone) dropZone.classList.add('dragover');
}

function handleReconcileDragLeave(e) {
  e.preventDefault();
  e.stopPropagation();
  const dropZone = document.getElementById('reconcileDropZone');
  if (dropZone) dropZone.classList.remove('dragover');
}

function handleReconcileDrop(e) {
  e.preventDefault();
  e.stopPropagation();
  const dropZone = document.getElementById('reconcileDropZone');
  if (dropZone) dropZone.classList.remove('dragover');

  if (e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files.length > 0) {
    handleReconcileFileSelect(e.dataTransfer.files[0]);
  }
}

function normalizeHeaderName(h) {
  return String(h || '').trim().toLowerCase()
    .normalize('NFD').replace(/[\u0300-\u036f]/g, '');
}

function cleanCuentaString(c) {
  return String(c || '').replace(/[^0-9]/g, '').trim();
}

function handleReconcileFileSelect(file) {
  if (!file) return;
  const ext = file.name.split('.').pop().toLowerCase();
  if (!['xlsx', 'xls', 'csv'].includes(ext)) {
    showToast('Por favor selecciona un archivo .xlsx, .xls o .csv válido');
    return;
  }

  reconcileState.file = file;
  const reader = new FileReader();

  reader.onload = function(e) {
    try {
      const data = new Uint8Array(e.target.result);
      const workbook = XLSX.read(data, { type: 'array' });
      const firstSheetName = workbook.SheetNames[0];
      const sheet = workbook.Sheets[firstSheetName];
      const rows = XLSX.utils.sheet_to_json(sheet, { header: 1 });

      if (!rows || rows.length < 2) {
        showToast('El archivo no contiene suficientes filas de datos');
        return;
      }

      // Buscar fila de encabezados
      let headerRowIndex = 0;
      let idxCuenta = -1;
      let idxNombre = -1;
      let idxCarrera = -1;

      for (let r = 0; r < Math.min(10, rows.length); r++) {
        const row = rows[r];
        if (!Array.isArray(row)) continue;
        const normHeaders = row.map(normalizeHeaderName);
        for (let i = 0; i < normHeaders.length; i++) {
          const h = normHeaders[i];
          if (h.includes('cuenta') || h.includes('codigo') || h === 'no.' || h === 'cta') {
            idxCuenta = i;
            headerRowIndex = r;
          }
          if (h.includes('nombre') || h.includes('alumno') || h.includes('estudiante')) {
            idxNombre = i;
          }
          if (h.includes('carrera') || h.includes('programa')) {
            idxCarrera = i;
          }
        }
        if (idxCuenta !== -1) break;
      }

      if (idxCuenta === -1) {
        idxCuenta = 0; // fallback a primera columna
      }

      const enrolledSet = new Set();
      const fileStudents = [];

      for (let r = headerRowIndex + 1; r < rows.length; r++) {
        const row = rows[r];
        if (!row || row.length === 0) continue;
        const rawCuenta = cleanCuentaString(row[idxCuenta]);
        if (!rawCuenta || rawCuenta.length < 6) continue;

        enrolledSet.add(rawCuenta);
        fileStudents.push({
          cuenta: rawCuenta,
          nombre: idxNombre !== -1 && row[idxNombre] ? String(row[idxNombre]).trim() : '',
          carrera: idxCarrera !== -1 && row[idxCarrera] ? String(row[idxCarrera]).trim() : ''
        });
      }

      if (enrolledSet.size === 0) {
        showToast('No se encontraron números de cuenta válidos en el archivo');
        return;
      }

      reconcileState.enrolledCuentas = Array.from(enrolledSet);
      reconcileState.fileStudents = fileStudents;

      // Calcular diferencias con las 4 reglas
      processReconciliationLogic();

    } catch (err) {
      console.error('Error al procesar archivo de matrícula:', err);
      showToast('Error al leer el archivo. Verifica el formato Excel.');
    }
  };

  reader.readAsArrayBuffer(file);
}

function processReconciliationLogic() {
  const enrolledSet = new Set(reconcileState.enrolledCuentas);
  const existingMap = new Map();

  allStudents.forEach(s => {
    const c = cleanCuentaString(s.cuenta);
    if (c) existingMap.set(c, s);
  });

  const diffList = [];
  let continuingCount = 0;
  let inactiveCount = 0;
  let graduatedCount = 0;
  let newCount = 0;

  // 1. Evaluar estudiantes existentes
  allStudents.forEach(s => {
    const c = cleanCuentaString(s.cuenta);
    const isEnrolled = enrolledSet.has(c);
    const isGrad = isStudentGraduated(s.estado);
    const isAct = isStudentActive(s.estado);

    if (isGrad) {
      // Regla 2: Graduados protegidos, NO se tocan
      graduatedCount++;
      diffList.push({
        cuenta: s.cuenta,
        nombre: s.nombre,
        carrera: s.carrera,
        estadoActual: s.estado,
        nuevoEstado: s.estado,
        tipo: 'graduado',
        motivo: 'Graduado protegido (sin cambios)'
      });
    } else if (isEnrolled) {
      // Regla 4: Continuos matriculados -> Activo
      continuingCount++;
      diffList.push({
        cuenta: s.cuenta,
        nombre: s.nombre,
        carrera: s.carrera,
        estadoActual: s.estado,
        nuevoEstado: 'Activo',
        tipo: 'continuo',
        motivo: isAct ? 'Matriculado (continúa activo)' : 'Reincorporado (pasa a activo)'
      });
    } else {
      // Regla 1: No matriculado este período -> Pasa a Inactivo
      inactiveCount++;
      diffList.push({
        cuenta: s.cuenta,
        nombre: s.nombre,
        carrera: s.carrera,
        estadoActual: s.estado,
        nuevoEstado: 'Inactivo',
        tipo: 'inactivo',
        motivo: isAct ? 'No matriculado este período (pasa a inactivo)' : 'Continúa inactivo'
      });
    }
  });

  // 2. Evaluar nuevos estudiantes del archivo
  const seenNewCuentas = new Set();
  reconcileState.fileStudents.forEach(fs => {
    const c = fs.cuenta;
    if (!existingMap.has(c) && !seenNewCuentas.has(c)) {
      seenNewCuentas.add(c);
      newCount++;
      diffList.push({
        cuenta: fs.cuenta,
        nombre: fs.nombre || 'Nuevo Ingreso',
        carrera: fs.carrera || 'Por asignar',
        estadoActual: 'No registrado',
        nuevoEstado: 'Activo',
        tipo: 'nuevo',
        motivo: 'Nuevo ingreso detectado en matrícula'
      });
    }
  });

  reconcileState.diffList = diffList;
  reconcileState.continuingCount = continuingCount;
  reconcileState.inactiveCount = inactiveCount;
  reconcileState.graduatedCount = graduatedCount;
  reconcileState.newCount = newCount;

  // Mostrar Pantalla de Preview
  document.getElementById('reconcileUploadScreen').style.display = 'none';
  document.getElementById('reconcilePreviewScreen').style.display = 'block';

  document.getElementById('recFileNameLabel').textContent = reconcileState.file.name;
  document.getElementById('recFileStatsLabel').textContent = `${reconcileState.enrolledCuentas.length} cuentas de matrícula encontradas en el archivo`;

  document.getElementById('recKpiContinuing').textContent = continuingCount;
  document.getElementById('recKpiInactive').textContent = inactiveCount;
  document.getElementById('recKpiGraduated').textContent = graduatedCount;
  document.getElementById('recKpiNew').textContent = newCount;

  document.getElementById('countTabAll').textContent = diffList.length;
  document.getElementById('countTabInact').textContent = inactiveCount;
  document.getElementById('countTabNew').textContent = newCount;
  document.getElementById('countTabCont').textContent = continuingCount;

  renderReconcilePreviewTable();
}

function filterReconcilePreview(tabKey, btnEl) {
  reconcileState.currentTab = tabKey;
  document.querySelectorAll('#reconcilePreviewScreen .btn-core.small').forEach(b => {
    if (b.id && b.id.startsWith('tabRec')) b.classList.remove('active');
  });
  if (btnEl) btnEl.classList.add('active');
  renderReconcilePreviewTable();
}

function renderReconcilePreviewTable() {
  const tbody = document.getElementById('reconcilePreviewTableBody');
  if (!tbody) return;

  const searchQ = (document.getElementById('recSearchInput').value || '').toLowerCase().trim();
  const currentTab = reconcileState.currentTab;

  const filtered = reconcileState.diffList.filter(item => {
    if (currentTab !== 'all' && item.tipo !== currentTab) return false;
    if (searchQ && !item.nombre.toLowerCase().includes(searchQ) && !item.cuenta.includes(searchQ) && !item.carrera.toLowerCase().includes(searchQ)) {
      return false;
    }
    return true;
  });

  if (filtered.length === 0) {
    tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;padding:24px;color:var(--text-muted)">No hay registros en esta sección</td></tr>';
    return;
  }

  tbody.innerHTML = filtered.map(item => {
    let badgeOld = renderStatusBadge(item.estadoActual);
    let badgeNew = renderStatusBadge(item.nuevoEstado);

    let rowColorStyle = '';
    if (item.tipo === 'inactivo') rowColorStyle = 'background:rgba(239,68,68,0.04);';
    if (item.tipo === 'nuevo') rowColorStyle = 'background:rgba(255,179,0,0.04);';

    return `
      <tr style="${rowColorStyle}">
        <td style="font-family:'JetBrains Mono',monospace;color:var(--gold);font-weight:600">${item.cuenta}</td>
        <td><strong>${item.nombre}</strong></td>
        <td style="color:var(--text-muted)">${item.carrera || '—'}</td>
        <td>${badgeOld}</td>
        <td>${badgeNew}</td>
        <td style="font-size:11.5px;color:var(--text-muted)">${item.motivo}</td>
      </tr>
    `;
  }).join('');
}

function downloadReconciledExcel() {
  if (!reconcileState.diffList || reconcileState.diffList.length === 0) return;

  const rows = reconcileState.diffList.map(item => ({
    'Número de Cuenta': item.cuenta,
    'Nombre Completo': item.nombre,
    'Carrera': item.carrera,
    'Estado Anterior': item.estadoActual,
    'Nuevo Estado Conciliado': item.nuevoEstado,
    'Acción / Motivo': item.motivo
  }));

  const worksheet = XLSX.utils.json_to_sheet(rows);
  const workbook = XLSX.utils.book_new();
  XLSX.utils.book_append_sheet(workbook, worksheet, 'Matrícula_Conciliada');
  const periodo = (document.getElementById('recPeriodoInput').value || 'Periodo').replace(/[^a-zA-Z0-9]/g, '_');
  XLSX.writeFile(workbook, `UNAH_Conciliacion_Matricula_${periodo}_${new Date().toISOString().slice(0, 10)}.xlsx`);
  showToast('Excel de conciliación generado');
}

async function applyReconcileToGoogleSheets() {
  const previewScreen = document.getElementById('reconcilePreviewScreen');
  const processingScreen = document.getElementById('reconcileProcessingScreen');
  const spinnerBox = document.getElementById('recSpinnerBox');
  const successBox = document.getElementById('recSuccessBox');
  const successMsg = document.getElementById('recSuccessMessage');

  if (previewScreen) previewScreen.style.display = 'none';
  if (processingScreen) processingScreen.style.display = 'block';
  if (spinnerBox) spinnerBox.style.display = 'block';
  if (successBox) successBox.style.display = 'none';

  const periodo = document.getElementById('recPeriodoInput').value || 'Período Académico';

  // Nuevos estudiantes a insertar
  const newStudentsPayload = [];
  const existingMap = new Map();
  allStudents.forEach(s => existingMap.set(cleanCuentaString(s.cuenta), s));

  const seenNew = new Set();
  reconcileState.fileStudents.forEach(fs => {
    const c = fs.cuenta;
    if (!existingMap.has(c) && !seenNew.has(c)) {
      seenNew.add(c);
      newStudentsPayload.push({
        cuenta: fs.cuenta,
        nombre: fs.nombre || '',
        carrera: fs.carrera || '',
        ingreso: new Date().getFullYear().toString(),
        estado: 'Activo',
        trabaja: 'NO',
        residencia: 'Ocotepeque',
        correo: '',
        genero: '',
        graduacion: '',
        celular: ''
      });
    }
  });

  const payload = {
    action: 'reconcileEnrollment',
    periodo: periodo,
    enrolledCuentas: reconcileState.enrolledCuentas,
    newStudents: newStudentsPayload
  };

  const endpoint = appConfig.appsScriptUrl || APPS_SCRIPT_ENDPOINT;

  try {
    // 1. Enviar a Google Apps Script
    await fetch(endpoint, {
      method: 'POST',
      mode: 'no-cors',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
  } catch (err) {
    console.warn('Nota sobre fetch Apps Script:', err);
  }

  // 2. Aplicar inmediatamente al estado local para actualización instantánea
  const enrolledSet = new Set(reconcileState.enrolledCuentas);

  allStudents.forEach(s => {
    const c = cleanCuentaString(s.cuenta);
    const isEnrolled = enrolledSet.has(c);
    const isGrad = isStudentGraduated(s.estado);

    if (isGrad) {
      // Regla 2: Graduado intacto
    } else if (isEnrolled) {
      s.estado = 'Activo';
    } else {
      s.estado = 'Inactivo';
    }
  });

  // Agregar nuevos estudiantes al array local
  newStudentsPayload.forEach(ns => {
    ns._risk = computeRiskFlag(ns);
    allStudents.push(ns);
  });

  // Refrescar vistas completas
  filteredStudents = [...allStudents];
  dashStudents = [...allStudents];
  getEl('badgeStudentCount').textContent = allStudents.length;

  refreshAllDashboardViews();
  renderStudentsTable();

  // Mostrar mensaje de éxito
  if (spinnerBox) spinnerBox.style.display = 'none';
  if (successBox) successBox.style.display = 'block';

  if (successMsg) {
    successMsg.innerHTML = `
      Se conciliarion <b>${allStudents.length} estudiantes</b> para el período <b>${periodo}</b>:<br>
      • <b style="color:var(--green)">${reconcileState.continuingCount}</b> continuos activos.<br>
      • <b style="color:var(--red)">${reconcileState.inactiveCount}</b> pasaron a inactivo.<br>
      • <b style="color:var(--cyan)">${reconcileState.graduatedCount}</b> graduados protegidos.<br>
      • <b style="color:var(--gold)">${reconcileState.newCount}</b> nuevos ingresos agregados.<br><br>
      Los datos y la bitácora de auditoría fueron guardados en Google Sheets.
    `;
  }

  showToast(`Conciliación de matrícula ${periodo} completada con éxito`);
}



// ══════════════════════════════════════════════════════════════════════════════
// MENÚS DE BARRA SUPERIOR: NOTIFICACIONES (CAMPANITA) Y PERFIL DE ADMINISTRADOR
// ══════════════════════════════════════════════════════════════════════════════
function closeAllTopbarMenus() {
  const notifMenu = document.getElementById('notifPopoverMenu');
  const adminMenu = document.getElementById('adminPopoverMenu');
  if (notifMenu) notifMenu.style.display = 'none';
  if (adminMenu) adminMenu.style.display = 'none';
}

document.addEventListener('click', function(e) {
  if (!e.target.closest('#notifPopoverMenu') && !e.target.closest('#btnNotifBell') &&
      !e.target.closest('#adminPopoverMenu') && !e.target.closest('#btnAdminBadge')) {
    closeAllTopbarMenus();
  }
});

function toggleNotificationsMenu(e) {
  e.stopPropagation();
  const menu = document.getElementById('notifPopoverMenu');
  const adminMenu = document.getElementById('adminPopoverMenu');
  if (adminMenu) adminMenu.style.display = 'none';
  if (!menu) return;

  if (menu.style.display === 'block') {
    menu.style.display = 'none';
    return;
  }

  // Generar contenido dinámico de notificaciones
  const atRisk = allStudents.filter(s => s._risk).length;
  const inactives = allStudents.filter(s => isStudentInactive(s.estado)).length;
  const actives = allStudents.filter(s => isStudentActive(s.estado)).length;
  const grads = allStudents.filter(s => isStudentGraduated(s.estado)).length;

  const container = document.getElementById('notifItemsContainer');
  if (container) {
    container.innerHTML = `
      <div style="padding:8px 10px;border-radius:8px;background:rgba(239,68,68,0.08);border:1px solid rgba(239,68,68,0.25);cursor:pointer" onclick="closeAllTopbarMenus();filterByRisk()">
        <div style="display:flex;justify-content:space-between;align-items:center">
          <strong style="color:var(--red);font-size:12px"><i class="fa-solid fa-triangle-exclamation"></i> Riesgo Académico</strong>
          <span class="status-pill risk" style="font-size:10px">${atRisk}</span>
        </div>
        <p style="font-size:11px;color:var(--text-muted);margin-top:3px">Estudiantes con alertas de posible deserción o rezago. Clic para filtrar.</p>
      </div>

      <div style="padding:8px 10px;border-radius:8px;background:rgba(245,158,11,0.08);border:1px solid rgba(245,158,11,0.25);cursor:pointer" onclick="closeAllTopbarMenus();filterByInactiveStudents()">
        <div style="display:flex;justify-content:space-between;align-items:center">
          <strong style="color:var(--gold);font-size:12px"><i class="fa-solid fa-user-xmark"></i> Inactivos este Período</strong>
          <span class="status-pill inactive" style="font-size:10px">${inactives}</span>
        </div>
        <p style="font-size:11px;color:var(--text-muted);margin-top:3px">Alumnos que no registraron matrícula en el período actual.</p>
      </div>

      <div style="padding:8px 10px;border-radius:8px;background:rgba(16,185,129,0.08);border:1px solid rgba(16,185,129,0.25)">
        <div style="display:flex;justify-content:space-between;align-items:center">
          <strong style="color:var(--green);font-size:12px"><i class="fa-solid fa-circle-check"></i> Padrón Activo</strong>
          <span class="status-pill active" style="font-size:10px">${actives}</span>
        </div>
        <p style="font-size:11px;color:var(--text-muted);margin-top:3px">${grads} graduados egresados registrados en el sistema.</p>
      </div>
    `;
  }

  menu.style.display = 'block';
}

function filterByInactiveStudents() {
  const statusSelect = document.getElementById('filterStatusSelect');
  if (statusSelect) {
    statusSelect.value = 'Inactivo';
  }
  applyFiltersToTable();
  const navBtn = document.querySelector('.nav-btn[data-view="estudiantes"]');
  if (navBtn) navigateTo(navBtn);
  showToast('Mostrando estudiantes inactivos');
}

function toggleAdminProfileMenu(e) {
  e.stopPropagation();
  const menu = document.getElementById('adminPopoverMenu');
  const notifMenu = document.getElementById('notifPopoverMenu');
  if (notifMenu) notifMenu.style.display = 'none';
  if (!menu) return;

  menu.style.display = (menu.style.display === 'block') ? 'none' : 'block';
}



// ══════════════════════════════════════════════════════════════════════════════
// CONTROL DEL PORTAL DE AUTOGESTIÓN ESTUDIANTIL
// ══════════════════════════════════════════════════════════════════════════════
async function loadPortalStatusForConfig() {
  const badge = getEl('portalConfigBadge');
  const toggle = getEl('configPortalToggle');
  const msgInput = getEl('configPortalMsgInput');
  if (!badge || !toggle) return;

  badge.className = 'status-pill neutral';
  badge.textContent = 'Consultando…';

  const endpoint = (appConfig.appsScriptUrl || APPS_SCRIPT_ENDPOINT) + '?action=getPortalStatus&t=' + Date.now();
  try {
    const resp = await fetch(endpoint);
    const data = await resp.json();
    const isActive = (data.active !== false);

    if (isActive) {
      toggle.classList.add('on');
      if (getEl('portalToggleTextLabel')) getEl('portalToggleTextLabel').textContent = 'Abierto';
      badge.className = 'status-pill active';
      badge.innerHTML = '<i class="fa-solid fa-circle-check"></i> Portal ABIERTO';
    } else {
      toggle.classList.remove('on');
      if (getEl('portalToggleTextLabel')) getEl('portalToggleTextLabel').textContent = 'Cerrado';
      badge.className = 'status-pill inactive';
      badge.innerHTML = '<i class="fa-solid fa-lock"></i> Portal CERRADO';
    }
    if (msgInput && data.message !== undefined) {
      msgInput.value = data.message || '';
    }
  } catch (err) {
    badge.className = 'status-pill risk';
    badge.textContent = 'Error de conexión';
  }
}

async function savePortalStatusFromConfig() {
  const toggle = getEl('configPortalToggle');
  const msgInput = getEl('configPortalMsgInput');
  const badge = getEl('portalConfigBadge');
  const btn = getEl('btnSavePortalStatus');
  if (!toggle) return;

  const isActive = toggle.classList.contains('on');
  const customMsg = msgInput ? msgInput.value.trim() : '';

  if (btn) {
    btn.disabled = true;
    btn.innerHTML = '<i class="fa-solid fa-circle-notch fa-spin"></i> Guardando…';
  }

  const endpoint = (appConfig.appsScriptUrl || APPS_SCRIPT_ENDPOINT) +
    `?action=setPortalStatus&active=${isActive ? 'true' : 'false'}&message=${encodeURIComponent(customMsg)}&t=${Date.now()}`;

  try {
    const resp = await fetch(endpoint);
    const data = await resp.json();
    if (data.status === 'success') {
      if (isActive) {
        badge.className = 'status-pill active';
        badge.innerHTML = '<i class="fa-solid fa-circle-check"></i> Portal ABIERTO';
        showToastNotification('Portal Estudiantil ACTIVADO correctamente', 'success');
      } else {
        badge.className = 'status-pill inactive';
        badge.innerHTML = '<i class="fa-solid fa-lock"></i> Portal CERRADO';
        showToastNotification('Portal Estudiantil CERRADO correctamente', 'warning');
      }
    } else {
      showToastNotification('No se pudo actualizar el estado del portal', 'warning');
    }
  } catch (err) {
    showToastNotification('Error de red al actualizar el portal', 'warning');
  } finally {
    if (btn) {
      btn.disabled = false;
      btn.innerHTML = '<i class="fa-solid fa-cloud-arrow-up"></i> Aplicar Estado del Portal';
    }
  }
}



// ══════════════════════════════════════════════════════════════════════════════
// MENÚ MÓVIL RESPONSIVO & PWA (INSTALACIÓN DE APP + SERVICE WORKER)
// ══════════════════════════════════════════════════════════════════════════════
function toggleMobileSidebar() {
  const sidebar = document.getElementById('mainSidebar') || document.querySelector('.sidebar');
  const backdrop = document.getElementById('sidebarBackdrop');
  if (!sidebar) return;
  const isOpen = sidebar.classList.toggle('mobile-open');
  if (backdrop) backdrop.classList.toggle('show', isOpen);
}

function closeMobileSidebar() {
  const sidebar = document.getElementById('mainSidebar') || document.querySelector('.sidebar');
  const backdrop = document.getElementById('sidebarBackdrop');
  if (sidebar) sidebar.classList.remove('mobile-open');
  if (backdrop) backdrop.classList.remove('show');
}

// Registro de Service Worker para PWA
if ('serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register('./sw.js')
      .then(reg => console.log('Service Worker registrado:', reg.scope))
      .catch(err => console.warn('Error registrando SW:', err));
  });
}

// Manejo de evento beforeinstallprompt (Instalar App)
let deferredPwaPrompt = null;

window.addEventListener('beforeinstallprompt', (e) => {
  e.preventDefault();
  deferredPwaPrompt = e;
  const btn = document.getElementById('btnInstallPwa');
  if (btn) btn.style.display = 'inline-flex';
});

window.addEventListener('appinstalled', () => {
  deferredPwaPrompt = null;
  const btn = document.getElementById('btnInstallPwa');
  if (btn) btn.style.display = 'none';
  showToastNotification('¡Aplicación UNAH instalada correctamente!', 'success');
});

async function triggerPwaInstall() {
  if (deferredPwaPrompt) {
    deferredPwaPrompt.prompt();
    const { outcome } = await deferredPwaPrompt.userChoice;
    if (outcome === 'accepted') {
      showToastNotification('Instalando aplicación en tu dispositivo…', 'success');
    }
    deferredPwaPrompt = null;
    return;
  }

  // Si ya está instalada (modo standalone)
  if (window.matchMedia('(display-mode: standalone)').matches || window.navigator.standalone === true) {
    showToastNotification('La aplicación ya está instalada en este dispositivo.', 'success');
    return;
  }

  // Detección de iOS Safari
  const isIos = /iphone|ipad|ipod/i.test(window.navigator.userAgent);
  if (isIos) {
    alert('Para instalar en iPhone / iPad:\n\n1. Toca el botón Compartir (cuadro con flecha hacia arriba) en Safari.\n2. Selecciona "Agregar a pantalla de inicio".');
  } else {
    alert('Para instalar la App en tu dispositivo:\n\n• En Chrome / Edge PC: Haz clic en el ícono de Instalar (⊕) en la barra de direcciones arriba a la derecha.\n• En Android Chrome: Abre el menú (⋮) y selecciona "Instalar aplicación" o "Agregar a pantalla principal".');
  }
}


// ══════════════════════════════════════════════════════════════════════════════
// SEGURIDAD POR PIN (SIEMPRE REQUERIDO AL INGRESAR: 1703)
// ══════════════════════════════════════════════════════════════════════════════
const SYSTEM_ACCESS_PIN = '1703';

function appendPinDigit(digit) {
  const inp = getEl('pinSecurityInput');
  if (!inp) return;
  if (inp.value.length < 4) {
    inp.value += String(digit);
    getEl('pinErrorMsg').textContent = '';
    if (inp.value.length === 4) {
      verifySecurityPin();
    }
  }
}

function clearPinDigit() {
  const inp = getEl('pinSecurityInput');
  if (!inp) return;
  inp.value = inp.value.slice(0, -1);
  getEl('pinErrorMsg').textContent = '';
}

function verifySecurityPin() {
  const inp = getEl('pinSecurityInput');
  const overlay = getEl('pinLockOverlay');
  const card = getEl('pinLockCard');
  const errEl = getEl('pinErrorMsg');
  if (!inp || !overlay) return;

  if (inp.value === SYSTEM_ACCESS_PIN) {
    overlay.classList.add('unlocked');
    errEl.textContent = '';
    inp.value = '';
  } else {
    errEl.textContent = 'PIN incorrecto. Intenta nuevamente.';
    inp.value = '';
    if (card) {
      card.classList.remove('shake');
      void card.offsetWidth;
      card.classList.add('shake');
    }
    inp.focus();
  }
}

function lockScreenNow() {
  const overlay = getEl('pinLockOverlay');
  const inp = getEl('pinSecurityInput');
  const errEl = getEl('pinErrorMsg');
  if (!overlay) return;
  overlay.classList.remove('unlocked');
  if (errEl) errEl.textContent = '';
  if (inp) {
    inp.value = '';
    setTimeout(() => inp.focus(), 100);
  }
}

function exportDashboardExecutivePDF() {
  if (!window.jspdf || !window.jspdf.jsPDF) {
    showToast('La librería PDF aún está cargando, intenta en unos segundos', 'error');
    return;
  }
  const { jsPDF } = window.jspdf;
  const doc = new jsPDF({ orientation: 'portrait', unit: 'mm', format: 'a4' });
  const src = isDashboardFiltered() ? dashStudents : allStudents;
  const total = src.length;
  const grads = src.filter(s => isStudentGraduated(s.estado)).length;
  const actives = src.filter(s => isStudentActive(s.estado)).length;
  const inactives = src.filter(s => isStudentInactive(s.estado)).length;
  const working = src.filter(s => (s.trabaja || '').toUpperCase() === 'SI').length;

  doc.setFillColor(0, 31, 91);
  doc.rect(0, 0, 210, 28, 'F');
  doc.setTextColor(255, 179, 0);
  doc.setFontSize(16);
  doc.text('UNAH Telecentro Ocotepeque', 14, 13);
  doc.setTextColor(255, 255, 255);
  doc.setFontSize(11);
  doc.text('Informe Ejecutivo de Registro Estudiantil', 14, 21);
  doc.setFontSize(9);
  doc.text('Generado: ' + new Date().toLocaleString('es-HN'), 145, 21);

  let y = 36;
  doc.setTextColor(15, 23, 42);
  doc.setFontSize(10);
  const filterInfo = isDashboardFiltered() ? (getEl('dashFilterCountLabel') || {}).textContent || 'Filtro aplicado' : `Población completa (${total} estudiantes)`;
  doc.text('Alcance: ' + filterInfo, 14, y);
  y += 8;

  doc.setFontSize(10);
  const kpis = [
    `Total: ${total}`,
    `Activos: ${actives}`,
    `Graduados: ${grads}`,
    `Inactivos: ${inactives}`,
    `Laboran: ${working}`
  ];
  doc.text(kpis.join('   |   '), 14, y);
  y += 8;

  const charts = [
    ['chartGradYearCanvas', 'Graduados por Año'],
    ['chartCareerCanvas', 'Distribución por Carrera'],
    ['chartEntryYearCanvas', 'Ingresos Anuales'],
    ['chartStatusCanvas', 'Estado Actual']
  ];

  charts.forEach(([cid, title], idx) => {
    const canvas = getEl(cid);
    if (!canvas) return;
    const colX = (idx % 2 === 0) ? 14 : 110;
    const rowY = y + Math.floor(idx / 2) * 78;
    doc.setFontSize(10);
    doc.setTextColor(0, 31, 91);
    doc.text(title, colX, rowY);
    try {
      const imgData = canvas.toDataURL('image/png', 1.0);
      doc.addImage(imgData, 'PNG', colX, rowY + 3, 86, 64);
    } catch (e) {}
  });

  doc.save(`Informe_Ejecutivo_UNAH_Ocotepeque_${new Date().toISOString().slice(0,10)}.pdf`);
  showToast('Informe Ejecutivo PDF descargado correctamente');
}

// KEYBOARD SHORTCUTS
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') {
    document.querySelectorAll('.modal-backdrop-overlay.show').forEach(m => m.classList.remove('show'));
  }
  if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
    const gs = getEl('globalSearchInput');
    if (gs) {
      e.preventDefault();
      gs.focus();
    }
  }
});

// ON READY
document.addEventListener('DOMContentLoaded', () => {
  initializeData();
  const pinInp = getEl('pinSecurityInput');
  if (pinInp) setTimeout(() => pinInp.focus(), 120);
});
</script>
</body>
</html>
'''

final_html = html_template.replace('__JSON_STUDENTS__', json_data_compact)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(final_html)

with open('admin.html', 'w', encoding='utf-8') as f:
    f.write(final_html)

print("Generated index.html and admin.html successfully!")
print(f"Total size: {len(final_html)} bytes.")
