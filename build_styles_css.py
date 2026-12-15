# build_styles_css.py
# -*- coding: utf-8 -*-
import os

css_code = r"""/* ===================================================================
   Corporate Restructuring, Mergers & Acquisitions Learning Platform
   Executive Academic & Modern UI Design System
   =================================================================== */

:root {
  --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
  --font-heading: 'Outfit', 'Inter', -apple-system, sans-serif;
  --font-mono: 'JetBrains Mono', Consolas, Monaco, monospace;

  /* Color Palette - Light Theme */
  --bg-page: #f8fafc;
  --bg-card: #ffffff;
  --bg-sidebar: #ffffff;
  --bg-subtle: #f1f5f9;
  --bg-hover: #e2e8f0;
  --border-color: #e2e8f0;
  --border-focus: #2563eb;

  --text-main: #0f172a;
  --text-muted: #64748b;
  --text-light: #94a3b8;

  --primary: #1e3a8a;
  --primary-light: #2563eb;
  --primary-subtle: #eff6ff;
  --accent: #d97706;
  --accent-light: #f59e0b;
  --accent-subtle: #fffbeb;

  --success: #059669;
  --success-subtle: #ecfdf5;
  --danger: #dc2626;
  --danger-subtle: #fef2f2;
  --warning: #d97706;
  --warning-subtle: #fffbeb;
  --purple: #7c3aed;
  --purple-subtle: #f5f3ff;
  --info: #0284c7;
  --info-subtle: #f0f9ff;

  --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
  --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.08), 0 2px 4px -1px rgba(0, 0, 0, 0.04);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);

  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 16px;
  --radius-full: 9999px;

  --transition-fast: 0.15s ease;
  --transition-normal: 0.25s ease;

  --header-height: 116px;
}

/* Dark Theme Overrides */
body.dark-theme {
  --bg-page: #0b0f19;
  --bg-card: #151d30;
  --bg-sidebar: #111827;
  --bg-subtle: #1e293b;
  --bg-hover: #273549;
  --border-color: #243046;
  --border-focus: #60a5fa;

  --text-main: #f8fafc;
  --text-muted: #94a3b8;
  --text-light: #64748b;

  --primary: #3b82f6;
  --primary-light: #60a5fa;
  --primary-subtle: rgba(59, 130, 246, 0.15);
  --accent: #f59e0b;
  --accent-light: #fbbf24;
  --accent-subtle: rgba(245, 158, 11, 0.15);

  --success: #10b981;
  --success-subtle: rgba(16, 185, 129, 0.15);
  --danger: #ef4444;
  --danger-subtle: rgba(239, 68, 68, 0.15);
  --warning: #f59e0b;
  --warning-subtle: rgba(245, 158, 11, 0.15);
  --purple: #8b5cf6;
  --purple-subtle: rgba(139, 92, 246, 0.15);
  --info: #38bdf8;
  --info-subtle: rgba(56, 189, 248, 0.15);

  --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.3);
  --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.4);
  --shadow-lg: 0 10px 20px -3px rgba(0, 0, 0, 0.5);
}

/* Base Styles */
* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

html {
  scroll-behavior: smooth;
}

body {
  font-family: var(--font-sans);
  background-color: var(--bg-page);
  color: var(--text-main);
  line-height: 1.65;
  font-size: 15px;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

h1, h2, h3, h4, h5, h6 {
  font-family: var(--font-heading);
  color: var(--text-main);
  font-weight: 700;
  line-height: 1.25;
}

p {
  margin-bottom: 12px;
}

p:last-child {
  margin-bottom: 0;
}

a {
  color: var(--primary-light);
  text-decoration: none;
  transition: color var(--transition-fast);
}

a:hover {
  text-decoration: underline;
}

/* Unicode / Pseudo-Element Icon System */
i[class^="icon-"], i[class*=" icon-"] {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-style: normal;
  line-height: 1;
  font-size: 14px;
  vertical-align: middle;
}

.icon-check::before { content: "✓"; font-weight: 800; }
.icon-circle::before { content: "○"; }
.icon-arrow-right::before { content: "→"; font-weight: 700; }
.icon-chevron::before { content: "▾"; font-size: 16px; }
.icon-info::before { content: "ℹ"; font-weight: 700; }
.icon-tag::before { content: "🏷"; font-size: 13px; }
.icon-book::before { content: "📖"; font-size: 13px; }
.icon-book-open::before { content: "📖"; font-size: 13px; }
.icon-table::before { content: "▦"; font-size: 15px; }
.icon-file::before { content: "📄"; font-size: 13px; }
.icon-file-text::before { content: "📝"; font-size: 13px; }
.icon-trending-up::before { content: "📈"; font-size: 13px; }
.icon-alert-circle::before { content: "⚠"; font-size: 14px; font-weight: 700; }
.icon-alert-triangle::before { content: "⚠"; font-size: 14px; font-weight: 700; }
.icon-lightbulb::before { content: "💡"; font-size: 13px; }
.icon-check-square::before { content: "☑"; font-size: 15px; }
.icon-cpu::before { content: "⚙"; font-size: 14px; }
.icon-link::before { content: "🔗"; font-size: 12px; }
.icon-bookmark::before { content: "🔖"; font-size: 13px; }
.icon-check-circle::before { content: "✔"; font-weight: 800; color: var(--success); }
.icon-x-circle::before { content: "✖"; font-weight: 800; color: var(--danger); }
.icon-briefcase::before { content: "💼"; font-size: 13px; }
.icon-activity::before { content: "⚡"; font-size: 13px; }
.icon-grid::before { content: "⊞"; font-size: 14px; }
.icon-pie-chart::before { content: "◔"; font-size: 15px; }
.icon-layers::before { content: "≡"; font-size: 16px; }
.icon-zap::before { content: "⚡"; font-size: 13px; }

/* App Header */
.app-header {
  position: sticky;
  top: 0;
  z-index: 100;
  background-color: var(--bg-card);
  border-bottom: 1px solid var(--border-color);
  box-shadow: var(--shadow-sm);
  backdrop-filter: blur(8px);
}

.header-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 24px;
  gap: 16px;
  flex-wrap: wrap;
}

.header-brand {
  display: flex;
  align-items: center;
  gap: 12px;
}

.brand-logo {
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, #1e3a8a, #3b82f6);
  color: #ffffff;
  border-radius: var(--radius-md);
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 800;
  font-size: 17px;
  box-shadow: var(--shadow-sm);
  letter-spacing: -0.5px;
}

.brand-text h1 {
  font-size: 18px;
  letter-spacing: -0.3px;
}

.brand-text p {
  font-size: 12px;
  color: var(--text-muted);
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 14px;
  flex-wrap: wrap;
}

.search-trigger-btn {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 7px 14px;
  background-color: var(--bg-subtle);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-full);
  color: var(--text-muted);
  font-size: 13px;
  cursor: pointer;
  transition: all var(--transition-fast);
}

.search-trigger-btn:hover {
  background-color: var(--bg-hover);
  border-color: var(--primary-light);
  color: var(--text-main);
}

.kbd-shortcut {
  background-color: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: 4px;
  padding: 1px 6px;
  font-size: 10.5px;
  font-family: var(--font-mono);
  font-weight: 600;
}

.header-progress-wrap {
  display: flex;
  align-items: center;
  gap: 10px;
}

.progress-bar-outer {
  width: 110px;
  height: 8px;
  background-color: var(--bg-subtle);
  border-radius: var(--radius-full);
  overflow: hidden;
}

.progress-bar-inner {
  height: 100%;
  background: linear-gradient(90deg, var(--primary-light), var(--success));
  width: 0%;
  transition: width 0.4s ease;
}

.progress-text {
  font-size: 12px;
  font-weight: 600;
  color: var(--text-muted);
  white-space: nowrap;
}

.icon-btn, .icon-btn-sm {
  background: none;
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 7px 10px;
  color: var(--text-main);
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  transition: all var(--transition-fast);
}

.icon-btn-sm {
  padding: 4px 8px;
  font-size: 12px;
  border-radius: var(--radius-sm);
}

.icon-btn:hover, .icon-btn-sm:hover {
  background-color: var(--bg-hover);
}

/* Main Navigation Bar */
.header-nav {
  display: flex;
  align-items: center;
  padding: 0 20px;
  overflow-x: auto;
  border-top: 1px solid var(--border-color);
  scrollbar-width: thin;
  scrollbar-color: var(--border-color) transparent;
  gap: 4px;
}

.header-nav::-webkit-scrollbar {
  height: 3px;
}

.header-nav::-webkit-scrollbar-thumb {
  background-color: var(--border-color);
  border-radius: var(--radius-full);
}

.nav-link {
  display: flex;
  align-items: center;
  gap: 7px;
  padding: 11px 15px;
  color: var(--text-muted);
  font-size: 13.5px;
  font-weight: 600;
  white-space: nowrap;
  border-bottom: 2px solid transparent;
  transition: all var(--transition-fast);
}

.nav-link:hover {
  color: var(--primary-light);
  text-decoration: none;
}

.nav-link.active {
  color: var(--primary-light);
  border-bottom-color: var(--primary-light);
  background-color: var(--primary-subtle);
  border-radius: var(--radius-sm) var(--radius-sm) 0 0;
}

/* Application Container */
.app-container {
  max-width: 1540px;
  margin: 0 auto;
  padding: 24px;
}

.tab-view {
  display: none;
  animation: fadeIn 0.2s ease-in-out;
}

.tab-view.active {
  display: block;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(4px); }
  to { opacity: 1; transform: translateY(0); }
}

/* Hero Banner */
.hero-banner {
  background: linear-gradient(135deg, rgba(30, 58, 138, 0.08), rgba(59, 130, 246, 0.04));
  border: 1px solid var(--border-color);
  border-radius: var(--radius-lg);
  padding: 32px;
  margin-bottom: 28px;
  position: relative;
  overflow: hidden;
}

.hero-content h2 {
  font-size: 28px;
  margin: 10px 0 12px 0;
  letter-spacing: -0.4px;
}

.hero-content p {
  font-size: 15px;
  color: var(--text-muted);
  max-width: 860px;
  margin-bottom: 20px;
  line-height: 1.6;
}

.hero-actions {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
}

/* Quick Metrics Grid */
.dash-stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
  gap: 16px;
  margin-bottom: 32px;
}

.stat-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 18px;
  text-align: center;
  box-shadow: var(--shadow-sm);
  transition: transform var(--transition-fast), box-shadow var(--transition-fast);
}

.stat-card:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
}

.stat-val {
  font-size: 30px;
  font-weight: 800;
  color: var(--primary-light);
  font-family: var(--font-heading);
  letter-spacing: -0.5px;
}

.stat-label {
  font-size: 12.5px;
  color: var(--text-muted);
  font-weight: 500;
  margin-top: 4px;
}

.dash-section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 18px;
}

.dash-section-header h3 {
  font-size: 20px;
}

.dash-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: 20px;
  margin-bottom: 36px;
}

.dash-card, .dash-case-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 22px;
  box-shadow: var(--shadow-sm);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  transition: transform var(--transition-fast), box-shadow var(--transition-fast);
}

.dash-card:hover, .dash-case-card:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
  border-color: var(--primary-light);
}

.dash-card-header, .case-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
}

.dash-card h4, .dash-case-card h4 {
  font-size: 17px;
  margin-bottom: 8px;
}

.dash-card p, .dash-case-card p {
  font-size: 13.5px;
  color: var(--text-muted);
  margin-bottom: 18px;
  line-height: 1.55;
}

.dash-card-footer {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  margin-top: auto;
}

.status-indicator {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background-color: var(--border-color);
}

.status-indicator.done {
  background-color: var(--success);
  box-shadow: 0 0 6px rgba(16, 185, 129, 0.4);
}

/* Two-Column Learning Layout (Theory & Cases) */
.learning-layout {
  display: grid;
  grid-template-columns: 310px 1fr;
  gap: 24px;
  align-items: start;
}

.learning-sidebar {
  background-color: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 16px;
  position: sticky;
  top: calc(var(--header-height) + 16px);
  max-height: calc(100vh - var(--header-height) - 32px);
  overflow-y: auto;
  box-shadow: var(--shadow-sm);
  scrollbar-width: thin;
}

.learning-sidebar::-webkit-scrollbar {
  width: 5px;
}

.learning-sidebar::-webkit-scrollbar-thumb {
  background-color: var(--border-color);
  border-radius: var(--radius-full);
}

.sidebar-title {
  font-size: 12.5px;
  font-weight: 700;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.6px;
  margin-bottom: 12px;
  padding-bottom: 8px;
  border-bottom: 1px solid var(--border-color);
}

.toc-list {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.toc-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 9px 12px;
  border-radius: var(--radius-sm);
  cursor: pointer;
  transition: all var(--transition-fast);
  color: var(--text-main);
  font-size: 13px;
  border: 1px solid transparent;
}

.toc-item:hover {
  background-color: var(--bg-hover);
}

.toc-item.active {
  background-color: var(--primary-subtle);
  border-color: rgba(37, 99, 235, 0.2);
  color: var(--primary-light);
  font-weight: 600;
}

.toc-item.is-done .toc-status {
  color: var(--success);
}

.toc-status {
  font-size: 13px;
  color: var(--text-light);
  min-width: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.toc-num {
  display: inline-block;
  font-size: 11px;
  font-weight: 700;
  color: var(--primary-light);
  text-transform: uppercase;
  margin-right: 4px;
}

.toc-text {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.toc-title {
  line-height: 1.35;
}

.learning-main-content {
  background-color: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 32px 36px;
  box-shadow: var(--shadow-sm);
  min-height: 750px;
}

/* Module Header Box */
.module-header-box, .case-header-box {
  border-bottom: 1px solid var(--border-color);
  padding-bottom: 20px;
  margin-bottom: 28px;
}

.module-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
  flex-wrap: wrap;
  gap: 12px;
}

.module-main-title, .case-main-title {
  font-size: 26px;
  margin-bottom: 8px;
  letter-spacing: -0.3px;
}

.module-lead-summary, .case-lead-subtitle {
  font-size: 15px;
  color: var(--text-muted);
  line-height: 1.6;
}

.source-files {
  font-size: 12.5px;
  color: var(--text-muted);
  background: var(--bg-subtle);
  padding: 4px 10px;
  border-radius: var(--radius-full);
}

.mark-complete-btn {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  background-color: var(--bg-subtle);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-full);
  padding: 6px 14px;
  font-size: 12.5px;
  font-weight: 600;
  cursor: pointer;
  color: var(--text-muted);
  transition: all var(--transition-fast);
}

.mark-complete-btn:hover {
  background-color: var(--bg-hover);
  color: var(--text-main);
}

.mark-complete-btn.completed {
  background-color: var(--success-subtle);
  border-color: var(--success);
  color: var(--success);
}

/* Theory Section Details */
.theory-section {
  margin-bottom: 36px;
  padding-bottom: 28px;
  border-bottom: 1px solid var(--border-color);
}

.theory-section:last-child {
  border-bottom: none;
  margin-bottom: 24px;
}

.section-heading {
  font-size: 20px;
  margin-bottom: 14px;
  color: var(--primary-light);
  display: flex;
  align-items: center;
  gap: 8px;
}

.section-body p {
  margin-bottom: 14px;
  font-size: 15px;
  line-height: 1.65;
}

.section-body ul, .section-body ol {
  margin-left: 20px;
  margin-bottom: 16px;
}

.section-body li {
  margin-bottom: 6px;
  line-height: 1.6;
}

/* Callouts / Alerts */
.callout {
  border-left: 4px solid;
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
  padding: 14px 18px;
  margin: 18px 0;
  background-color: var(--bg-subtle);
  font-size: 14.5px;
}

.callout-header {
  font-weight: 700;
  margin-bottom: 6px;
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
}

.callout-note {
  border-color: var(--primary-light);
  background-color: var(--primary-subtle);
}

.callout-important {
  border-color: var(--accent);
  background-color: var(--accent-subtle);
}

.callout-warning {
  border-color: var(--danger);
  background-color: var(--danger-subtle);
}

/* Formula Presentation Box */
.formula-box {
  background: var(--bg-subtle);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 18px 22px;
  margin: 20px 0;
  box-shadow: var(--shadow-sm);
}

.formula-title {
  font-weight: 700;
  font-size: 13px;
  text-transform: uppercase;
  color: var(--primary-light);
  margin-bottom: 10px;
  letter-spacing: 0.5px;
}

.formula-math {
  font-size: 16px;
  overflow-x: auto;
  padding: 8px 0;
  margin-bottom: 10px;
}

.formula-desc {
  font-size: 13.5px;
  color: var(--text-muted);
  margin-top: 8px;
}

/* Taxonomy Grid & Cards (Module 1) */
.taxonomy-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 18px;
  margin: 20px 0;
}

.taxonomy-card {
  background-color: var(--bg-subtle);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 18px;
  display: flex;
  flex-direction: column;
  transition: transform var(--transition-fast), border-color var(--transition-fast);
}

.taxonomy-card:hover {
  transform: translateY(-2px);
  border-color: var(--primary-light);
}

.taxonomy-card h4 {
  font-size: 16px;
  margin: 10px 0 8px 0;
}

.taxonomy-card p {
  font-size: 13.5px;
  color: var(--text-muted);
  margin-bottom: 10px;
}

.taxonomy-card ul {
  margin-left: 18px;
  font-size: 13px;
}

.card-badge {
  display: inline-block;
  align-self: flex-start;
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  padding: 3px 8px;
  border-radius: var(--radius-full);
}

/* Valuation Methodology Cards (Module 3) */
.methodology-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 18px;
  margin: 20px 0;
}

.meth-card {
  background-color: var(--bg-subtle);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 20px;
  transition: transform var(--transition-fast), border-color var(--transition-fast);
}

.meth-card:hover {
  transform: translateY(-2px);
  border-color: var(--primary-light);
}

.meth-icon {
  font-size: 20px;
  color: var(--primary-light);
  margin-bottom: 8px;
}

.meth-card h4 {
  font-size: 16.5px;
  margin-bottom: 8px;
}

.meth-card p {
  font-size: 13.5px;
  color: var(--text-muted);
  margin-bottom: 12px;
}

.pros-cons {
  display: flex;
  flex-direction: column;
  gap: 8px;
  font-size: 13px;
}

.pro {
  background-color: var(--success-subtle);
  border-left: 3px solid var(--success);
  padding: 6px 10px;
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
}

.con {
  background-color: var(--danger-subtle);
  border-left: 3px solid var(--danger);
  padding: 6px 10px;
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
}

/* Accordion Styles (Module 2 Motives) */
.accordion-group {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin: 18px 0;
}

.accordion-item {
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  overflow: hidden;
  background-color: var(--bg-card);
}

.accordion-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 14px 18px;
  background-color: var(--bg-subtle);
  cursor: pointer;
  user-select: none;
  font-weight: 600;
  font-size: 14.5px;
  transition: background-color var(--transition-fast);
}

.accordion-header:hover {
  background-color: var(--bg-hover);
}

.accordion-header.active {
  background-color: var(--primary-subtle);
  color: var(--primary-light);
}

.acc-title {
  display: flex;
  align-items: center;
  gap: 8px;
}

.acc-icon {
  transition: transform var(--transition-fast);
}

.accordion-header.active .acc-icon {
  transform: rotate(180deg);
}

.accordion-body {
  display: none;
  padding: 16px 20px;
  font-size: 14.5px;
  line-height: 1.6;
  border-top: 1px solid var(--border-color);
}

.accordion-body.open {
  display: block;
  animation: fadeIn 0.2s ease;
}

/* Module Nav Footer */
.module-nav-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  margin-top: 36px;
  padding-top: 20px;
  border-top: 1px solid var(--border-color);
  flex-wrap: wrap;
}

/* Case Study Subtabs */
.case-subtabs {
  display: flex;
  gap: 8px;
  overflow-x: auto;
  padding-bottom: 12px;
  margin-bottom: 24px;
  border-bottom: 1px solid var(--border-color);
  scrollbar-width: thin;
}

.subtab-btn {
  padding: 8px 16px;
  background-color: var(--bg-subtle);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-sm);
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  color: var(--text-muted);
  white-space: nowrap;
  transition: all var(--transition-fast);
}

.subtab-btn:hover {
  background-color: var(--bg-hover);
  color: var(--text-main);
}

.subtab-btn.active {
  background-color: var(--primary-light);
  border-color: var(--primary-light);
  color: #ffffff;
}

.subtab-btn.highlight-tab {
  background-color: var(--accent-subtle);
  border-color: var(--accent);
  color: var(--accent);
}

.subtab-btn.highlight-tab.active {
  background-color: var(--accent);
  color: #ffffff;
}

.case-section-panel {
  margin-bottom: 32px;
  animation: fadeIn 0.2s ease;
}

.section-heading-bar {
  font-size: 17px;
  font-weight: 700;
  color: var(--primary-light);
  margin-bottom: 14px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.card-box {
  background-color: var(--bg-subtle);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 18px;
  margin-bottom: 14px;
}

.card-box h5 {
  font-size: 15px;
  margin-bottom: 8px;
  color: var(--text-main);
}

.card-box p, .card-box ul {
  font-size: 14px;
  color: var(--text-muted);
}

.card-box ul {
  margin-left: 20px;
}

/* Case Concepts Grid */
.case-concepts-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 16px;
  margin-bottom: 20px;
}

.case-concept-item {
  background-color: var(--bg-subtle);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 16px;
  transition: border-color var(--transition-fast);
}

.case-concept-item:hover {
  border-color: var(--primary-light);
}

.case-concept-item h5 {
  font-size: 14.5px;
  margin-bottom: 6px;
  color: var(--primary-light);
  display: flex;
  align-items: center;
  gap: 6px;
}

.case-concept-item p {
  font-size: 13.5px;
  color: var(--text-muted);
  line-height: 1.5;
}

/* Excel Steps & Tables */
.steps-flow {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-bottom: 20px;
}

.excel-step-card {
  border-left: 3px solid var(--primary-light);
  background-color: var(--bg-subtle);
  padding: 14px 18px;
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
}

.excel-step-card h5 {
  font-size: 14.5px;
  margin-bottom: 6px;
}

.step-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 6px;
}

.step-details {
  font-size: 13.5px;
  color: var(--text-muted);
  line-height: 1.5;
}

.module-sections-wrap {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.case-subcontent-wrap {
  min-height: 400px;
}

.calculator-container {
  margin-top: 10px;
}

.opt-text {
  font-size: 14px;
  line-height: 1.45;
  color: var(--text-main);
}

.excel-table-box {
  margin: 20px 0;
}

.table-header-title {
  font-size: 14px;
  font-weight: 700;
  margin-bottom: 10px;
  display: flex;
  align-items: center;
  gap: 8px;
  color: var(--text-main);
}

.data-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
  text-align: left;
}

.data-table th {
  background-color: var(--bg-subtle);
  color: var(--text-main);
  padding: 10px 14px;
  border-bottom: 2px solid var(--border-color);
  font-weight: 700;
  white-space: nowrap;
}

.data-table td {
  padding: 9px 14px;
  border-bottom: 1px solid var(--border-color);
}

.data-table tr:hover {
  background-color: var(--bg-hover);
}

.table-responsive {
  overflow-x: auto;
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  margin: 12px 0;
  scrollbar-width: thin;
}

/* Case Decisions & Insights */
.insights-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-bottom: 20px;
}

.insight-box {
  display: flex;
  gap: 14px;
  background-color: var(--bg-subtle);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 16px;
}

.insight-icon {
  font-size: 20px;
  color: var(--accent);
}

.insight-text {
  font-size: 14px;
  line-height: 1.55;
  color: var(--text-main);
}

/* Case Exam Tips */
.exam-tips-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-bottom: 20px;
}

.exam-tip-box {
  display: flex;
  gap: 14px;
  background-color: var(--accent-subtle);
  border: 1px solid rgba(217, 119, 6, 0.25);
  border-radius: var(--radius-md);
  padding: 16px;
}

.tip-icon {
  font-size: 20px;
  color: var(--accent);
}

.tip-text {
  font-size: 14px;
  line-height: 1.55;
  color: var(--text-main);
}

/* Theory in Practice Matrix (Tab 4) */
.tip-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 20px;
  box-shadow: var(--shadow-sm);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  transition: transform var(--transition-fast), border-color var(--transition-fast);
}

.tip-card:hover {
  transform: translateY(-2px);
  border-color: var(--primary-light);
  box-shadow: var(--shadow-md);
}

.tip-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
}

.tip-module {
  font-size: 12px;
  font-weight: 600;
  color: var(--text-muted);
}

.tip-card h4 {
  font-size: 16.5px;
  margin-bottom: 8px;
}

.tip-case-badge {
  font-size: 13px;
  background-color: var(--bg-subtle);
  padding: 6px 10px;
  border-radius: var(--radius-sm);
  margin-bottom: 12px;
  display: flex;
  align-items: center;
  gap: 6px;
}

.tip-desc {
  font-size: 13.5px;
  color: var(--text-muted);
  line-height: 1.55;
}

/* Formula Book Cards (Tab 5) */
.formula-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 22px;
  margin-bottom: 20px;
  box-shadow: var(--shadow-sm);
  transition: border-color var(--transition-fast);
}

.formula-card:hover {
  border-color: var(--primary-light);
}

.formula-card-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 14px;
  flex-wrap: wrap;
}

.formula-card-header h4 {
  font-size: 17px;
}

.formula-math-display {
  background-color: var(--bg-subtle);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-sm);
  padding: 14px 18px;
  margin-bottom: 14px;
  font-size: 16px;
  overflow-x: auto;
}

.formula-variables {
  font-size: 13.5px;
  margin-bottom: 12px;
}

.formula-variables ul {
  margin-left: 20px;
  margin-top: 6px;
}

.formula-usage, .formula-example {
  font-size: 13.5px;
  margin-bottom: 8px;
  line-height: 1.55;
  color: var(--text-muted);
}

/* Glossary Cards (Tab 6) */
.glossary-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 20px;
  box-shadow: var(--shadow-sm);
  display: flex;
  flex-direction: column;
  gap: 8px;
  transition: transform var(--transition-fast), border-color var(--transition-fast);
}

.glossary-card:hover {
  transform: translateY(-2px);
  border-color: var(--primary-light);
  box-shadow: var(--shadow-md);
}

.glossary-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 4px;
}

.glossary-header h4 {
  font-size: 16.5px;
}

.glossary-def, .glossary-why, .glossary-eg {
  font-size: 13.5px;
  line-height: 1.5;
  color: var(--text-main);
}

.glossary-context {
  margin-top: auto;
  padding-top: 8px;
  border-top: 1px solid var(--border-color);
  font-size: 12px;
  color: var(--text-muted);
}

.highlight-pulse {
  animation: pulseHighlight 1s infinite alternate;
}

@keyframes pulseHighlight {
  from { box-shadow: 0 0 0 2px var(--primary-light); }
  to { box-shadow: 0 0 0 6px rgba(37, 99, 235, 0.4); }
}

/* Revision & Recap Cards (Tab 7) */
.recap-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 22px;
  box-shadow: var(--shadow-sm);
}

.recap-header {
  margin-bottom: 14px;
  padding-bottom: 8px;
  border-bottom: 1px solid var(--border-color);
}

.recap-header h4 {
  font-size: 17px;
  display: flex;
  align-items: center;
  gap: 8px;
  color: var(--primary-light);
}

.recap-list {
  margin-left: 20px;
  font-size: 14px;
}

.recap-list li {
  margin-bottom: 10px;
  line-height: 1.55;
}

/* Interactive What-If Calculators */
.calc-card {
  background: var(--bg-subtle);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-lg);
  padding: 24px;
  margin: 16px 0;
  box-shadow: var(--shadow-sm);
}

.calc-desc {
  font-size: 14px;
  color: var(--text-muted);
  margin-bottom: 20px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--border-color);
  line-height: 1.55;
}

.calc-grid-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
  margin-bottom: 24px;
}

.calc-col h5 {
  font-size: 15px;
  margin-bottom: 14px;
  color: var(--primary-light);
}

.form-group {
  margin-bottom: 16px;
}

.form-group label {
  display: flex;
  justify-content: space-between;
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 6px;
}

.form-range {
  width: 100%;
  accent-color: var(--primary-light);
  cursor: pointer;
}

.form-input {
  width: 100%;
  padding: 7px 12px;
  border: 1px solid var(--border-color);
  border-radius: var(--radius-sm);
  background-color: var(--bg-card);
  color: var(--text-main);
  font-family: var(--font-mono);
  font-size: 13.5px;
}

.calc-results-box {
  background-color: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 20px;
}

.calc-results-box h4 {
  font-size: 14.5px;
  margin-bottom: 14px;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.results-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
  gap: 14px;
}

.res-item {
  padding: 12px;
  border-radius: var(--radius-sm);
  background-color: var(--bg-subtle);
  display: flex;
  flex-direction: column;
}

.res-item.highlight-res {
  background-color: var(--primary-subtle);
  border: 1px solid var(--primary-light);
}

.res-label {
  font-size: 11.5px;
  color: var(--text-muted);
  margin-bottom: 4px;
  line-height: 1.35;
}

.res-val {
  font-size: 17px;
  font-weight: 700;
  font-family: var(--font-heading);
  letter-spacing: -0.3px;
}

/* Badges */
.badge {
  display: inline-block;
  padding: 3px 9px;
  border-radius: var(--radius-full);
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.4px;
}

.badge-primary { background-color: var(--primary-subtle); color: var(--primary-light); }
.badge-success { background-color: var(--success-subtle); color: var(--success); }
.badge-danger { background-color: var(--danger-subtle); color: var(--danger); }
.badge-warning { background-color: var(--accent-subtle); color: var(--accent); }
.badge-purple { background-color: var(--purple-subtle); color: var(--purple); }
.badge-info { background-color: var(--info-subtle); color: var(--info); }

/* Progress Component */
.progress {
  width: 100%;
  height: 20px;
  background-color: var(--bg-subtle);
  border-radius: var(--radius-full);
  overflow: hidden;
  border: 1px solid var(--border-color);
}

.progress-bar {
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #ffffff;
  font-size: 11px;
  font-weight: 700;
  background-color: var(--primary-light);
}

/* Buttons */
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 9px 18px;
  border-radius: var(--radius-md);
  font-weight: 600;
  font-size: 13.5px;
  cursor: pointer;
  border: 1px solid transparent;
  transition: all var(--transition-fast);
}

.btn-sm {
  padding: 5px 12px;
  font-size: 12px;
}

.btn-primary {
  background-color: var(--primary-light);
  color: #ffffff;
}

.btn-primary:hover {
  background-color: #1d4ed8;
  text-decoration: none;
}

.btn-outline {
  background-color: transparent;
  border-color: var(--border-color);
  color: var(--text-main);
}

.btn-outline:hover {
  background-color: var(--bg-hover);
  text-decoration: none;
}

/* Quiz Styles */
.quiz-question-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 24px;
  margin-bottom: 20px;
  box-shadow: var(--shadow-sm);
}

.quiz-q-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
  flex-wrap: wrap;
  gap: 8px;
}

.quiz-cat {
  font-size: 12px;
  color: var(--text-muted);
}

.quiz-q-num {
  font-size: 12px;
  font-weight: 600;
  color: var(--text-muted);
}

.quiz-q-text {
  font-size: 15.5px;
  font-weight: 600;
  margin-bottom: 16px;
  line-height: 1.5;
}

.quiz-options-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 16px;
}

.quiz-option-label {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 16px;
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  background-color: var(--bg-subtle);
  cursor: pointer;
  transition: all var(--transition-fast);
  font-size: 14px;
}

.quiz-option-label input {
  display: none;
}

.quiz-option-label:hover {
  background-color: var(--bg-hover);
}

.quiz-option-label.is-correct {
  background-color: var(--success-subtle);
  border-color: var(--success);
}

.quiz-option-label.is-wrong {
  background-color: var(--danger-subtle);
  border-color: var(--danger);
}

.opt-indicator {
  width: 26px;
  height: 26px;
  border-radius: 50%;
  background-color: var(--bg-card);
  border: 1px solid var(--border-color);
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 11.5px;
  flex-shrink: 0;
}

.quiz-feedback-box {
  margin-top: 14px;
  padding-top: 14px;
  border-top: 1px solid var(--border-color);
}

.feedback-banner {
  padding: 8px 14px;
  border-radius: var(--radius-sm);
  font-weight: 700;
  font-size: 13.5px;
  margin-bottom: 10px;
}

.feedback-banner.correct {
  background-color: var(--success-subtle);
  color: var(--success);
}

.feedback-banner.incorrect {
  background-color: var(--danger-subtle);
  color: var(--danger);
}

.feedback-exp, .feedback-why-wrong {
  font-size: 13.5px;
  line-height: 1.5;
  margin-bottom: 6px;
  color: var(--text-main);
}

/* Global Search Modal */
.modal-overlay {
  display: none;
  position: fixed;
  inset: 0;
  background-color: rgba(0, 0, 0, 0.6);
  z-index: 1000;
  align-items: flex-start;
  justify-content: center;
  padding-top: 80px;
}

.modal-overlay.active {
  display: flex;
}

.modal-window {
  background-color: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-lg);
  width: 90%;
  max-width: 680px;
  box-shadow: var(--shadow-lg);
  overflow: hidden;
  animation: modalSlide 0.2s ease;
}

@keyframes modalSlide {
  from { transform: translateY(-10px); opacity: 0; }
  to { transform: translateY(0); opacity: 1; }
}

.modal-header {
  padding: 14px 18px;
  border-bottom: 1px solid var(--border-color);
  display: flex;
  align-items: center;
  gap: 12px;
}

.modal-header input {
  flex: 1;
  background: none;
  border: none;
  color: var(--text-main);
  font-size: 15px;
  outline: none;
}

.modal-results {
  max-height: 440px;
  overflow-y: auto;
  padding: 10px;
}

.search-result-item {
  padding: 10px 14px;
  border-radius: var(--radius-sm);
  cursor: pointer;
  transition: background-color var(--transition-fast);
  margin-bottom: 4px;
}

.search-result-item:hover {
  background-color: var(--bg-hover);
}

.search-result-item h5 {
  font-size: 14.5px;
  margin: 4px 0 2px 0;
}

.search-result-item p {
  font-size: 12.5px;
  color: var(--text-muted);
}

.result-badge {
  display: inline-block;
  font-size: 10.5px;
  font-weight: 700;
  text-transform: uppercase;
  color: var(--primary-light);
  background-color: var(--primary-subtle);
  padding: 2px 6px;
  border-radius: 4px;
}

.empty-state {
  text-align: center;
  padding: 30px 20px;
  color: var(--text-muted);
  font-size: 14px;
}

/* Metrics & Term Grids */
.metrics-grid, .term-grid, .audit-phases {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 16px;
  margin: 18px 0;
}

.metric-card, .term-card {
  background-color: var(--bg-subtle);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 18px;
  transition: border-color var(--transition-fast), transform var(--transition-fast);
}

.metric-card:hover, .term-card:hover {
  border-color: var(--primary-light);
  transform: translateY(-2px);
}

.metric-card h5, .term-card h4 {
  font-size: 15px;
  margin-bottom: 8px;
  color: var(--primary-light);
}

.metric-card p, .term-card p {
  font-size: 13.5px;
  color: var(--text-muted);
  line-height: 1.5;
}

/* HBS Landmark Case Cards */
.hbs-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 22px;
  margin-bottom: 20px;
  box-shadow: var(--shadow-sm);
  transition: border-color var(--transition-fast);
}

.hbs-card:hover {
  border-color: var(--primary-light);
}

.hbs-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 14px;
  flex-wrap: wrap;
  gap: 8px;
}

.hbs-header h4 {
  font-size: 17px;
  letter-spacing: -0.2px;
}

/* Audit Phases (Module 13) */
.phase-box {
  background-color: var(--bg-subtle);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 20px;
  transition: transform var(--transition-fast);
}

.phase-box:hover {
  transform: translateY(-2px);
}

.phase-num {
  display: inline-block;
  font-size: 11px;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  background-color: var(--primary-light);
  color: #ffffff;
  padding: 3px 8px;
  border-radius: var(--radius-full);
  margin-bottom: 10px;
}

.phase-box h4 {
  font-size: 16px;
  margin-bottom: 10px;
}

.phase-box p, .phase-box ul {
  font-size: 13.5px;
  color: var(--text-muted);
  line-height: 1.55;
}

.phase-box ul {
  margin-left: 18px;
}

/* Utilities */
.text-primary { color: var(--primary-light) !important; }
.text-success { color: var(--success) !important; }
.text-danger { color: var(--danger) !important; }
.text-warning { color: var(--warning) !important; }
.text-muted { color: var(--text-muted) !important; }

.bg-primary { background-color: var(--primary-light) !important; }
.bg-warning { background-color: var(--warning) !important; }
.bg-purple { background-color: var(--purple) !important; }

.mb-2 { margin-bottom: 8px !important; }
.mb-3 { margin-bottom: 14px !important; }
.mb-4 { margin-bottom: 20px !important; }

.lead {
  font-size: 16px;
  font-weight: 500;
  color: var(--text-main);
  line-height: 1.6;
  margin-bottom: 16px;
}

/* Responsive Media Queries */
@media (max-width: 1024px) {
  :root {
    --header-height: 120px;
  }
  .learning-layout {
    grid-template-columns: 1fr;
  }
  .learning-sidebar {
    position: static;
    max-height: 240px;
    margin-bottom: 16px;
  }
  .calc-grid-2 {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 768px) {
  :root {
    --header-height: 130px;
  }
  .header-top {
    padding: 10px 14px;
  }
  .brand-text h1 {
    font-size: 16px;
  }
  .app-container {
    padding: 14px;
  }
  .hero-banner {
    padding: 20px 16px;
  }
  .hero-content h2 {
    font-size: 22px;
  }
  .learning-main-content {
    padding: 20px 16px;
  }
  .module-main-title, .case-main-title {
    font-size: 22px;
  }
}
"""

os.makedirs("css", exist_ok=True)
with open(os.path.join("css", "styles.css"), "w", encoding="utf-8") as f:
    f.write(css_code)
print("styles.css updated successfully!")
