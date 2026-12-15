# build_index_html.py
# -*- coding: utf-8 -*-

html_code = r'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Corporate Restructuring, Mergers & Acquisitions | Interactive Learning Platform</title>
  
  <!-- Google Fonts: Inter & Outfit -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&family=Outfit:wght@500;600;700;800&display=swap" rel="stylesheet">
  
  <!-- KaTeX for Beautiful LaTeX Math Typography -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.css">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/contrib/auto-render.min.js"></script>

  <!-- Application Stylesheet -->
  <link rel="stylesheet" href="css/styles.css">
</head>
<body>

  <!-- Application Header -->
  <header class="app-header">
    <div class="header-top">
      <div class="header-brand">
        <div class="brand-logo">M&amp;A</div>
        <div class="brand-text">
          <h1>Corporate Restructuring &amp; M&amp;A</h1>
          <p>Interactive Masterclass &bull; Advanced Corporate Finance</p>
        </div>
      </div>

      <div class="header-actions">
        <!-- Global Search Trigger -->
        <button class="search-trigger-btn" id="header-search-btn">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
          <span>Search topics, formulas, cases...</span>
          <span class="kbd-shortcut">Ctrl K</span>
        </button>

        <!-- Progress Tracker Bar -->
        <div class="header-progress-wrap">
          <div class="progress-bar-outer">
            <div class="progress-bar-inner" id="header-progress-bar"></div>
          </div>
          <span class="progress-text" id="header-progress-text">0% Completed</span>
        </div>

        <!-- Theme Toggle -->
        <button class="icon-btn" id="theme-toggle-btn" title="Toggle Dark/Light Mode">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>
        </button>
      </div>
    </div>

    <!-- Main Navigation Bar -->
    <nav class="header-nav">
      <a href="#dashboard" class="nav-link active" data-tab="dashboard">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7"></rect><rect x="14" y="3" width="7" height="7"></rect><rect x="14" y="14" width="7" height="7"></rect><rect x="3" y="14" width="7" height="7"></rect></svg>
        Dashboard
      </a>
      <a href="#theory" class="nav-link" data-tab="theory">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path></svg>
        Theory &amp; Notes
      </a>
      <a href="#cases" class="nav-link" data-tab="cases">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="7" width="20" height="14" rx="2" ry="2"></rect><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"></path></svg>
        Cases &amp; Excel Solutions
      </a>
      <a href="#tip" class="nav-link" data-tab="tip">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="16 18 22 12 16 6"></polyline><polyline points="8 6 2 12 8 18"></polyline></svg>
        Theory in Practice
      </a>
      <a href="#formulas" class="nav-link" data-tab="formulas">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="20" x2="18" y2="10"></line><line x1="12" y1="20" x2="12" y2="4"></line><line x1="6" y1="20" x2="6" y2="14"></line></svg>
        Formula Book
      </a>
      <a href="#glossary" class="nav-link" data-tab="glossary">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="16" x2="12" y2="12"></line><line x1="12" y1="8" x2="12.01" y2="8"></line></svg>
        Glossary
      </a>
      <a href="#recap" class="nav-link" data-tab="recap">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"></path></svg>
        Revision &amp; Recap
      </a>
      <a href="#quiz" class="nav-link" data-tab="quiz">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 9V5a3 3 0 0 0-3-3l-4 9v11h11.28a2 2 0 0 0 2-1.7l1.38-9a2 2 0 0 0-2-2.3zM7 22H4a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2h3"></path></svg>
        Practice &amp; Quiz
      </a>
      <a href="#audit" class="nav-link" data-tab="audit">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg>
        Source Coverage
      </a>
    </nav>
  </header>

  <!-- Main Content Container -->
  <main class="app-container">

    <!-- ========================================================= -->
    <!-- TAB 1: DASHBOARD -->
    <!-- ========================================================= -->
    <section class="tab-view active" id="tab-dashboard">
      <div class="hero-banner">
        <div class="hero-content">
          <span class="badge badge-primary">Term 5 Comprehensive Curriculum</span>
          <h2>Corporate Restructuring, Mergers &amp; Acquisitions</h2>
          <p>
            Welcome to the interactive learning platform. Every concept from your theoretical notes and every calculation from your Excel cases has been integrated into a structured, step-by-step masterclass designed to take you from fundamentals to mastery.
          </p>
          <div class="hero-actions">
            <button class="btn btn-primary" onclick="switchTab('theory')">Start Theory Modules &rarr;</button>
            <button class="btn btn-outline" onclick="switchTab('cases')">Explore Case Studies &rarr;</button>
          </div>
        </div>
      </div>

      <!-- Quick Metrics Grid -->
      <div class="dash-stats-grid">
        <div class="stat-card">
          <div class="stat-val">13</div>
          <div class="stat-label">Theory Modules</div>
        </div>
        <div class="stat-card">
          <div class="stat-val">10</div>
          <div class="stat-label">Excel Case Studies</div>
        </div>
        <div class="stat-card">
          <div class="stat-val">10</div>
          <div class="stat-label">What-If Simulators</div>
        </div>
        <div class="stat-card">
          <div class="stat-val">19</div>
          <div class="stat-label">Core Formulas</div>
        </div>
        <div class="stat-card">
          <div class="stat-val">35</div>
          <div class="stat-label">Jargon Terms Defined</div>
        </div>
        <div class="stat-card">
          <div class="stat-val" id="dash-progress-percent">0%</div>
          <div class="stat-label" id="dash-completed-count">0 of 23 Topics</div>
        </div>
      </div>

      <!-- Core Modules Overview -->
      <div class="dash-section-header">
        <h3>Foundational Theory Modules</h3>
        <button class="btn btn-sm btn-outline" onclick="switchTab('theory')">View All 13 Modules &rarr;</button>
      </div>
      <div class="dash-grid" id="dash-recent-modules">
        <!-- Dynamically rendered by app.js -->
      </div>

      <!-- Case Studies Overview -->
      <div class="dash-section-header">
        <h3>Practical Case Studies &amp; Excel Solutions</h3>
        <button class="btn btn-sm btn-outline" onclick="switchTab('cases')">View All 10 Cases &rarr;</button>
      </div>
      <div class="dash-grid" id="dash-recent-cases">
        <!-- Dynamically rendered by app.js -->
      </div>
    </section>

    <!-- ========================================================= -->
    <!-- TAB 2: THEORY / COMPLETE NOTES -->
    <!-- ========================================================= -->
    <section class="tab-view" id="tab-theory">
      <div class="learning-layout">
        <!-- Sidebar TOC -->
        <aside class="learning-sidebar">
          <div class="sidebar-title">Theory Modules (13)</div>
          <div class="toc-list" id="theory-toc-list">
            <!-- Dynamically populated by app.js -->
          </div>
        </aside>

        <!-- Main Chapter Content Body -->
        <div class="learning-main-content" id="theory-content-body">
          <!-- Dynamically populated by app.js -->
        </div>
      </div>
    </section>

    <!-- ========================================================= -->
    <!-- TAB 3: CASES / EXCEL SOLUTIONS -->
    <!-- ========================================================= -->
    <section class="tab-view" id="tab-cases">
      <div class="learning-layout">
        <!-- Sidebar Cases List -->
        <aside class="learning-sidebar">
          <div class="sidebar-title">Case Studies &amp; Excel (10)</div>
          <div class="toc-list" id="cases-toc-list">
            <!-- Dynamically populated by app.js -->
          </div>
        </aside>

        <!-- Main Case Content Body -->
        <div class="learning-main-content" id="cases-content-body">
          <!-- Dynamically populated by app.js -->
        </div>
      </div>
    </section>

    <!-- ========================================================= -->
    <!-- TAB 4: THEORY IN PRACTICE -->
    <!-- ========================================================= -->
    <section class="tab-view" id="tab-tip">
      <div class="hero-banner" style="padding: 24px;">
        <h2>Theory in Practice: Connecting Concepts with Cases</h2>
        <p>
          Corporate finance theory comes alive when applied to real-world transactions. This matrix maps every theoretical concept from the notes directly to the practical calculations and strategic dilemmas tested in the case studies.
        </p>
      </div>
      <div class="dash-grid" id="tip-matrix-container">
        <!-- Dynamically populated by app.js -->
      </div>
    </section>

    <!-- ========================================================= -->
    <!-- TAB 5: FORMULA BOOK -->
    <!-- ========================================================= -->
    <section class="tab-view" id="tab-formulas">
      <div class="hero-banner" style="padding: 24px;">
        <h2>M&amp;A &amp; Corporate Finance Formula Book</h2>
        <p>
          All 19 mathematical formulations from the course materials, presented with KaTeX typography, variable breakdowns, when-to-use guidelines, and fully worked numerical examples.
        </p>
      </div>
      <div id="formula-list-container">
        <!-- Dynamically populated by app.js -->
      </div>
    </section>

    <!-- ========================================================= -->
    <!-- TAB 6: GLOSSARY OF TERMS -->
    <!-- ========================================================= -->
    <section class="tab-view" id="tab-glossary">
      <div class="hero-banner" style="padding: 24px;">
        <h2>Financial &amp; Legal Terminology Glossary</h2>
        <p>
          Master the professional jargon of corporate restructuring, leveraged buyouts, project finance, and term sheets. Filter by typing any term or concept below:
        </p>
        <div class="form-group" style="max-width: 500px; margin-top: 14px;">
          <input type="text" class="form-input" id="glossary-search-input" placeholder="Search glossary terms (e.g., CCPS, Devolvement, Carveout, ARPOB)...">
        </div>
      </div>
      <div class="dash-grid" id="glossary-grid-container">
        <!-- Dynamically populated by app.js -->
      </div>
    </section>

    <!-- ========================================================= -->
    <!-- TAB 7: REVISION & RECAP -->
    <!-- ========================================================= -->
    <section class="tab-view" id="tab-recap">
      <div class="hero-banner" style="padding: 24px;">
        <h2>High-Yield Revision &amp; Exam Cheat Sheets</h2>
        <p>
          Core summary takeaways, decision frameworks, and the top 10 most critical mistakes to avoid in corporate finance and M&amp;A examinations.
        </p>
      </div>
      <div class="dash-grid" id="recap-cards-container">
        <!-- Dynamically populated by app.js -->
      </div>
    </section>

    <!-- ========================================================= -->
    <!-- TAB 8: PRACTICE & QUIZ -->
    <!-- ========================================================= -->
    <section class="tab-view" id="tab-quiz">
      <div class="hero-banner" style="padding: 24px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 16px;">
        <div>
          <h2>Self-Assessment &amp; Interactive Quiz</h2>
          <p>Test your conceptual understanding and numerical problem-solving skills across 15 exam-grade questions with instant feedback and detailed explanations.</p>
        </div>
        <div>
          <span class="badge badge-purple" id="quiz-score-banner" style="font-size: 16px; padding: 10px 18px;">Score: 0 / 15 (0%)</span>
        </div>
      </div>
      <div id="quiz-questions-container">
        <!-- Dynamically populated by app.js -->
      </div>
    </section>

    <!-- ========================================================= -->
    <!-- TAB 9: SOURCE COVERAGE CHECKLIST -->
    <!-- ========================================================= -->
    <section class="tab-view" id="tab-audit">
      <div class="hero-banner" style="padding: 24px;">
        <h2>Source Coverage Audit Checklist</h2>
        <p>
          100% Comprehensive Audit: Every single page, presentation slide, document, and Excel worksheet from both the <code>notes/</code> and <code>cases/</code> directories has been verified and incorporated into this platform.
        </p>
      </div>
      <div class="table-responsive">
        <table class="data-table">
          <thead>
            <tr>
              <th>#</th>
              <th>Source File Name</th>
              <th>Document Type</th>
              <th>Coverage Status</th>
              <th>Mapped Platform Location</th>
            </tr>
          </thead>
          <tbody id="audit-table-body">
            <!-- Dynamically populated by app.js -->
          </tbody>
        </table>
      </div>
    </section>

  </main>

  <!-- Global Search Modal Overlay -->
  <div class="modal-overlay" id="search-modal">
    <div class="modal-window">
      <div class="modal-header">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
        <input type="text" id="global-search-input" placeholder="Search across all 13 modules, 10 cases, glossary, and formulas...">
        <button class="icon-btn-sm" id="close-search-btn">&times;</button>
      </div>
      <div class="modal-results" id="search-results">
        <div class="empty-state">Type at least 2 characters to search...</div>
      </div>
    </div>
  </div>

  <!-- Application Scripts -->
  <script src="js/data.js"></script>
  <script src="js/app.js"></script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_code)

print("Successfully written index.html!")

