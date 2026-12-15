# build_app_js.py
# -*- coding: utf-8 -*-
import os

js_code = r"""/**
 * Corporate Restructuring, Mergers & Acquisitions - Interactive Learning Platform
 * Application Core Logic & Financial Engineering Calculators
 */

// State Management
const AppState = {
  currentTab: 'dashboard',
  currentTheoryModule: 'mod_1',
  currentCaseStudy: 'case_1',
  completedItems: JSON.parse(localStorage.getItem('mna_completed_items') || '[]'),
  theme: localStorage.getItem('mna_theme') || 'light',
  quizAnswers: {},
  searchQuery: '',
  glossaryFilter: 'all',
  formulaFilter: 'all'
};

// Initialize Application
document.addEventListener('DOMContentLoaded', () => {
  initTheme();
  initNavigation();
  initSearch();
  initProgress();
  renderDashboard();
  renderTheorySidebar();
  renderTheoryContent(AppState.currentTheoryModule);
  renderCaseSidebar();
  renderCaseContent(AppState.currentCaseStudy);
  renderTheoryInPractice();
  renderFormulaBook();
  renderGlossary();
  renderRevisionRecap();
  renderQuiz();
  renderSourceChecklist();
  renderMathJaxOrKaTeX();
});

// Theme Management
function initTheme() {
  if (AppState.theme === 'dark') {
    document.body.classList.add('dark-theme');
  }
  const themeToggleBtn = document.getElementById('theme-toggle-btn');
  if (themeToggleBtn) {
    themeToggleBtn.addEventListener('click', toggleTheme);
  }
}

function toggleTheme() {
  AppState.theme = AppState.theme === 'light' ? 'dark' : 'light';
  localStorage.setItem('mna_theme', AppState.theme);
  document.body.classList.toggle('dark-theme', AppState.theme === 'dark');
}

// Navigation Management
function initNavigation() {
  const navLinks = document.querySelectorAll('.nav-link[data-tab]');
  navLinks.forEach(link => {
    link.addEventListener('click', (e) => {
      e.preventDefault();
      const tab = link.getAttribute('data-tab');
      switchTab(tab);
    });
  });
}

function switchTab(tabId) {
  AppState.currentTab = tabId;
  document.querySelectorAll('.nav-link[data-tab]').forEach(el => {
    el.classList.toggle('active', el.getAttribute('data-tab') === tabId);
  });
  document.querySelectorAll('.tab-view').forEach(view => {
    view.classList.toggle('active', view.id === `tab-${tabId}`);
  });
  window.scrollTo({ top: 0, behavior: 'smooth' });
  renderMathJaxOrKaTeX();
}

// Progress Tracking
function initProgress() {
  updateProgressUI();
}

function toggleItemCompleted(id) {
  const index = AppState.completedItems.indexOf(id);
  if (index === -1) {
    AppState.completedItems.push(id);
  } else {
    AppState.completedItems.splice(index, 1);
  }
  localStorage.setItem('mna_completed_items', JSON.stringify(AppState.completedItems));
  updateProgressUI();
  
  // Update checkbox if visible
  const cb = document.querySelector(`.mark-complete-btn[data-id="${id}"]`);
  if (cb) {
    const isDone = AppState.completedItems.includes(id);
    cb.classList.toggle('completed', isDone);
    cb.innerHTML = isDone 
      ? '<i class="icon-check"></i> Completed' 
      : '<i class="icon-circle"></i> Mark as Completed';
  }
  
  // Update sidebar status badge
  const sidebarItem = document.querySelector(`.toc-item[data-id="${id}"]`);
  if (sidebarItem) {
    sidebarItem.classList.toggle('is-done', AppState.completedItems.includes(id));
  }
}

function updateProgressUI() {
  const totalItems = COURSE_DATA.theoryModules.length + COURSE_DATA.caseStudies.length;
  const completedCount = AppState.completedItems.length;
  const percent = Math.round((completedCount / totalItems) * 100);

  const progBar = document.getElementById('header-progress-bar');
  const progText = document.getElementById('header-progress-text');
  const dashPercent = document.getElementById('dash-progress-percent');
  const dashCount = document.getElementById('dash-completed-count');

  if (progBar) progBar.style.width = `${percent}%`;
  if (progText) progText.textContent = `${percent}% Completed`;
  if (dashPercent) dashPercent.textContent = `${percent}%`;
  if (dashCount) dashCount.textContent = `${completedCount} of ${totalItems} Topics`;
}

// Global Search
function initSearch() {
  const searchInput = document.getElementById('global-search-input');
  const searchModal = document.getElementById('search-modal');
  const searchBtn = document.getElementById('header-search-btn');
  const closeSearchBtn = document.getElementById('close-search-btn');
  const resultsContainer = document.getElementById('search-results');

  if (searchBtn && searchModal) {
    searchBtn.addEventListener('click', () => {
      searchModal.classList.add('active');
      if (searchInput) searchInput.focus();
    });
  }

  if (closeSearchBtn && searchModal) {
    closeSearchBtn.addEventListener('click', () => {
      searchModal.classList.remove('active');
    });
  }

  document.addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
      e.preventDefault();
      searchModal.classList.toggle('active');
      if (searchModal.classList.contains('active') && searchInput) {
        searchInput.focus();
      }
    }
    if (e.key === 'Escape' && searchModal && searchModal.classList.contains('active')) {
      searchModal.classList.remove('active');
    }
  });

  if (searchInput && resultsContainer) {
    searchInput.addEventListener('input', (e) => {
      const q = e.target.value.toLowerCase().trim();
      if (!q) {
        resultsContainer.innerHTML = '<div class="empty-state">Type at least 2 characters to search across all notes, cases, glossary terms, and formulas...</div>';
        return;
      }
      performSearch(q, resultsContainer);
    });
  }
}

function performSearch(query, container) {
  const results = [];

  // Search Theory
  COURSE_DATA.theoryModules.forEach(mod => {
    if (mod.title.toLowerCase().includes(query) || mod.summary.toLowerCase().includes(query)) {
      results.push({
        type: 'Theory Module',
        title: mod.title,
        desc: mod.summary,
        action: () => {
          switchTab('theory');
          selectTheoryModule(mod.id);
        }
      });
    }
    mod.sections.forEach(sec => {
      if (sec.title.toLowerCase().includes(query) || sec.content.toLowerCase().includes(query)) {
        results.push({
          type: 'Theory Topic',
          title: `${mod.title} &rarr; ${sec.title}`,
          desc: sec.content.replace(/<[^>]+>/g, '').substring(0, 150) + '...',
          action: () => {
            switchTab('theory');
            selectTheoryModule(mod.id);
          }
        });
      }
    });
  });

  // Search Cases
  COURSE_DATA.caseStudies.forEach(cs => {
    if (cs.title.toLowerCase().includes(query) || cs.subtitle.toLowerCase().includes(query)) {
      results.push({
        type: 'Case Study',
        title: cs.title,
        desc: cs.subtitle,
        action: () => {
          switchTab('cases');
          selectCaseStudy(cs.id);
        }
      });
    }
  });

  // Search Glossary
  COURSE_DATA.glossaryTerms.forEach(item => {
    if (item.term.toLowerCase().includes(query) || item.definition.toLowerCase().includes(query)) {
      results.push({
        type: 'Glossary Term',
        title: item.term,
        desc: item.definition,
        action: () => {
          switchTab('glossary');
          highlightGlossaryTerm(item.term);
        }
      });
    }
  });

  // Search Formulas
  COURSE_DATA.formulaBook.forEach(item => {
    if (item.name.toLowerCase().includes(query) || item.category.toLowerCase().includes(query) || item.whenToUse.toLowerCase().includes(query)) {
      results.push({
        type: 'Formula',
        title: item.name,
        desc: item.whenToUse,
        action: () => {
          switchTab('formulas');
        }
      });
    }
  });

  if (results.length === 0) {
    container.innerHTML = `<div class="empty-state">No matching results found for "${query}". Try searching for terms like WACC, LBO, Carveout, DuPont, or Swap Ratio.</div>`;
    return;
  }

  container.innerHTML = results.slice(0, 20).map((r, i) => `
    <div class="search-result-item" data-index="${i}">
      <span class="result-badge">${r.type}</span>
      <h5>${r.title}</h5>
      <p>${r.desc}</p>
    </div>
  `).join('');

  container.querySelectorAll('.search-result-item').forEach(item => {
    item.addEventListener('click', () => {
      const idx = parseInt(item.getAttribute('data-index'));
      const modal = document.getElementById('search-modal');
      if (modal) modal.classList.remove('active');
      results[idx].action();
    });
  });
}

// Dashboard Rendering
function renderDashboard() {
  const container = document.getElementById('dash-recent-modules');
  if (!container) return;

  const cardsHtml = COURSE_DATA.theoryModules.slice(0, 4).map(mod => {
    const isDone = AppState.completedItems.includes(mod.id);
    return `
      <div class="dash-card">
        <div class="dash-card-header">
          <span class="badge ${isDone ? 'badge-success' : 'badge-primary'}">${isDone ? 'Completed' : 'Module'}</span>
          <button class="icon-btn-sm" onclick="selectTheoryModule('${mod.id}'); switchTab('theory');"><i class="icon-arrow-right"></i></button>
        </div>
        <h4>${mod.title}</h4>
        <p>${mod.summary}</p>
        <div class="dash-card-footer">
          <button class="btn btn-sm btn-outline" onclick="selectTheoryModule('${mod.id}'); switchTab('theory');">Study Chapter</button>
        </div>
      </div>
    `;
  }).join('');

  container.innerHTML = cardsHtml;

  const caseContainer = document.getElementById('dash-recent-cases');
  if (caseContainer) {
    caseContainer.innerHTML = COURSE_DATA.caseStudies.slice(0, 3).map(cs => {
      const isDone = AppState.completedItems.includes(cs.id);
      return `
        <div class="dash-case-card">
          <div class="case-header">
            <span class="badge badge-purple">${cs.badge}</span>
            <span class="status-indicator ${isDone ? 'done' : ''}"></span>
          </div>
          <h4>${cs.title}</h4>
          <p>${cs.subtitle}</p>
          <div class="dash-card-footer">
            <button class="btn btn-sm btn-primary" onclick="selectCaseStudy('${cs.id}'); switchTab('cases');">Solve Case</button>
          </div>
        </div>
      `;
    }).join('');
  }
}

// Theory Sidebar & Content
function renderTheorySidebar() {
  const container = document.getElementById('theory-toc-list');
  if (!container) return;

  container.innerHTML = COURSE_DATA.theoryModules.map(mod => {
    const isDone = AppState.completedItems.includes(mod.id);
    const isActive = mod.id === AppState.currentTheoryModule;
    return `
      <div class="toc-item ${isActive ? 'active' : ''} ${isDone ? 'is-done' : ''}" data-id="${mod.id}" onclick="selectTheoryModule('${mod.id}')">
        <div class="toc-status"><i class="${isDone ? 'icon-check' : 'icon-circle'}"></i></div>
        <div class="toc-text">
          <span class="toc-title">${mod.shortTitle || mod.title}</span>
        </div>
      </div>
    `;
  }).join('');
}

function selectTheoryModule(modId) {
  AppState.currentTheoryModule = modId;
  document.querySelectorAll('#theory-toc-list .toc-item').forEach(item => {
    item.classList.toggle('active', item.getAttribute('data-id') === modId);
  });
  renderTheoryContent(modId);
  renderMathJaxOrKaTeX();
  const mainContent = document.getElementById('theory-content-body');
  if (mainContent) mainContent.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function renderTheoryContent(modId) {
  const container = document.getElementById('theory-content-body');
  if (!container) return;

  const mod = COURSE_DATA.theoryModules.find(m => m.id === modId) || COURSE_DATA.theoryModules[0];
  const isDone = AppState.completedItems.includes(mod.id);

  // Find previous and next modules
  const curIdx = COURSE_DATA.theoryModules.findIndex(m => m.id === modId);
  const prevMod = curIdx > 0 ? COURSE_DATA.theoryModules[curIdx - 1] : null;
  const nextMod = curIdx < COURSE_DATA.theoryModules.length - 1 ? COURSE_DATA.theoryModules[curIdx + 1] : null;

  const sectionsHtml = mod.sections.map((sec, idx) => `
    <div class="theory-section" id="sec-${idx}">
      <h3 class="section-heading">${sec.title}</h3>
      <div class="section-body">${sec.content}</div>
    </div>
  `).join('');

  container.innerHTML = `
    <div class="module-header-box">
      <div class="module-meta">
        <span class="badge badge-primary">Module ${curIdx + 1} of ${COURSE_DATA.theoryModules.length}</span>
        <button class="mark-complete-btn ${isDone ? 'completed' : ''}" data-id="${mod.id}" onclick="toggleItemCompleted('${mod.id}')">
          <i class="${isDone ? 'icon-check' : 'icon-circle'}"></i> ${isDone ? 'Completed' : 'Mark as Completed'}
        </button>
      </div>
      <h1 class="module-main-title">${mod.title}</h1>
      <p class="module-lead-summary">${mod.summary}</p>
    </div>

    <div class="module-sections-wrap">
      ${sectionsHtml}
    </div>

    <div class="module-nav-footer">
      ${prevMod ? `<button class="btn btn-outline" onclick="selectTheoryModule('${prevMod.id}')">&larr; Previous: ${prevMod.shortTitle || prevMod.title}</button>` : '<div></div>'}
      ${nextMod ? `<button class="btn btn-primary" onclick="selectTheoryModule('${nextMod.id}')">Next: ${nextMod.shortTitle || nextMod.title} &rarr;</button>` : '<div></div>'}
    </div>
  `;

  // Attach accordion click handlers
  container.querySelectorAll('.accordion-header').forEach(header => {
    if (header.classList.contains('active')) {
      const body = header.nextElementSibling;
      if (body) body.classList.add('open');
    }
    header.addEventListener('click', () => {
      header.classList.toggle('active');
      const body = header.nextElementSibling;
      if (body) {
        body.classList.toggle('open');
      }
    });
  });
}

// Case Study Sidebar & Content
function renderCaseSidebar() {
  const container = document.getElementById('cases-toc-list');
  if (!container) return;

  container.innerHTML = COURSE_DATA.caseStudies.map((cs, idx) => {
    const isDone = AppState.completedItems.includes(cs.id);
    const isActive = cs.id === AppState.currentCaseStudy;
    return `
      <div class="toc-item ${isActive ? 'active' : ''} ${isDone ? 'is-done' : ''}" data-id="${cs.id}" onclick="selectCaseStudy('${cs.id}')">
        <div class="toc-status"><i class="${isDone ? 'icon-check' : 'icon-circle'}"></i></div>
        <div class="toc-text">
          <span class="toc-num">Case ${idx + 1}</span>
          <span class="toc-title">${cs.shortTitle || cs.title}</span>
        </div>
      </div>
    `;
  }).join('');
}

function selectCaseStudy(caseId) {
  AppState.currentCaseStudy = caseId;
  document.querySelectorAll('#cases-toc-list .toc-item').forEach(item => {
    item.classList.toggle('active', item.getAttribute('data-id') === caseId);
  });
  renderCaseContent(caseId);
  renderMathJaxOrKaTeX();
  const mainContent = document.getElementById('cases-content-body');
  if (mainContent) mainContent.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function renderCaseContent(caseId) {
  const container = document.getElementById('cases-content-body');
  if (!container) return;

  const cs = COURSE_DATA.caseStudies.find(c => c.id === caseId) || COURSE_DATA.caseStudies[0];
  const isDone = AppState.completedItems.includes(cs.id);

  const curIdx = COURSE_DATA.caseStudies.findIndex(c => c.id === caseId);
  const prevCase = curIdx > 0 ? COURSE_DATA.caseStudies[curIdx - 1] : null;
  const nextCase = curIdx < COURSE_DATA.caseStudies.length - 1 ? COURSE_DATA.caseStudies[curIdx + 1] : null;

  // Render Table Rows based on Case
  let tableHeaders = '';
  let tableRowsHtml = '';

  if (cs.sectionC.tableData && cs.sectionC.tableData.length > 0) {
    const keys = Object.keys(cs.sectionC.tableData[0]);
    tableHeaders = keys.map(k => `<th>${formatHeader(k)}</th>`).join('');
    tableRowsHtml = cs.sectionC.tableData.map(row => `
      <tr>
        ${keys.map(k => `<td>${row[k] || '-'}</td>`).join('')}
      </tr>
    `).join('');
  }

  // Render Steps
  const stepsHtml = cs.sectionC.excelSteps.map(s => `
    <div class="excel-step-card">
      <div class="step-header">
        <h5>${s.step}</h5>
      </div>
      <div class="step-details">${s.details}</div>
    </div>
  `).join('');

  // Render Concepts
  const conceptsHtml = cs.sectionB.concepts.map(c => `
    <div class="case-concept-item">
      <h5><i class="icon-tag"></i> ${c.term}</h5>
      <p>${c.explanation}</p>
    </div>
  `).join('');

  container.innerHTML = `
    <div class="case-header-box">
      <div class="module-meta">
        <span class="badge badge-purple">${cs.badge}</span>
        <span class="source-files"><i class="icon-file"></i> Sources: ${cs.sourceFiles.join(', ')}</span>
        <button class="mark-complete-btn ${isDone ? 'completed' : ''}" data-id="${cs.id}" onclick="toggleItemCompleted('${cs.id}')">
          <i class="${isDone ? 'icon-check' : 'icon-circle'}"></i> ${isDone ? 'Completed' : 'Mark as Solved'}
        </button>
      </div>
      <h1 class="case-main-title">${cs.title}</h1>
      <p class="case-lead-subtitle">${cs.subtitle}</p>
    </div>

    <!-- Case Navigation Tabs (A, B, C, D, E & Simulator) -->
    <div class="case-subtabs">
      <button class="subtab-btn active" data-subtab="part-all">Complete Solution</button>
      <button class="subtab-btn" data-subtab="part-a">A. Case Context</button>
      <button class="subtab-btn" data-subtab="part-b">B. Concepts</button>
      <button class="subtab-btn" data-subtab="part-c">C. Step-by-Step Excel</button>
      <button class="subtab-btn" data-subtab="part-d">D. Decisions</button>
      <button class="subtab-btn" data-subtab="part-e">E. Exam Points</button>
      <button class="subtab-btn highlight-tab" data-subtab="part-calc"><i class="icon-cpu"></i> Interactive Simulator</button>
    </div>

    <div class="case-subcontent-wrap">
      <!-- Section A -->
      <div class="case-section-panel" id="panel-part-a">
        <div class="section-heading-bar"><i class="icon-info"></i> ${cs.sectionA.title}</div>
        <div class="card-box mb-3">
          <h5>Background & Situation</h5>
          <p>${cs.sectionA.background}</p>
        </div>
        <div class="card-box mb-3">
          <h5>Problem & Objective</h5>
          <p>${cs.sectionA.problemObjective}</p>
        </div>
        <div class="card-box mb-3">
          <h5>Information & Data Provided</h5>
          <ul>${cs.sectionA.dataProvided.map(d => `<li>${d}</li>`).join('')}</ul>
        </div>
        <div class="card-box">
          <h5>Expected Analytical Outputs</h5>
          <p>${cs.sectionA.expectedOutput}</p>
        </div>
      </div>

      <!-- Section B -->
      <div class="case-section-panel" id="panel-part-b">
        <div class="section-heading-bar"><i class="icon-book"></i> ${cs.sectionB.title}</div>
        <div class="case-concepts-grid">
          ${conceptsHtml}
        </div>
      </div>

      <!-- Section C -->
      <div class="case-section-panel" id="panel-part-c">
        <div class="section-heading-bar"><i class="icon-table"></i> ${cs.sectionC.title}</div>
        <div class="steps-flow mb-4">
          ${stepsHtml}
        </div>
        
        <div class="excel-table-box">
          <div class="table-header-title">
            <i class="icon-file-text"></i> Excel Solution Data Table
          </div>
          <div class="table-responsive">
            <table class="data-table">
              <thead><tr>${tableHeaders}</tr></thead>
              <tbody>${tableRowsHtml}</tbody>
            </table>
          </div>
        </div>
      </div>

      <!-- Section D -->
      <div class="case-section-panel" id="panel-part-d">
        <div class="section-heading-bar"><i class="icon-trending-up"></i> ${cs.sectionD.title}</div>
        <div class="insights-list">
          ${cs.sectionD.insights.map(item => `
            <div class="insight-box">
              <div class="insight-icon"><i class="icon-lightbulb"></i></div>
              <div class="insight-text">${item}</div>
            </div>
          `).join('')}
        </div>
      </div>

      <!-- Section E -->
      <div class="case-section-panel" id="panel-part-e">
        <div class="section-heading-bar"><i class="icon-alert-circle"></i> ${cs.sectionE.title}</div>
        <div class="exam-tips-list">
          ${cs.sectionE.keyPoints.map(kp => `
            <div class="exam-tip-box">
              <div class="tip-icon"><i class="icon-check-square"></i></div>
              <div class="tip-text">${kp}</div>
            </div>
          `).join('')}
        </div>
      </div>

      <!-- Section Interactive Calculator -->
      <div class="case-section-panel" id="panel-part-calc">
        <div class="section-heading-bar"><i class="icon-cpu"></i> Interactive What-If Financial Model</div>
        <div class="calculator-container" id="calc-container-${cs.calcId}">
          <!-- Dynamic Calculator injected here -->
        </div>
      </div>
    </div>

    <div class="module-nav-footer">
      ${prevCase ? `<button class="btn btn-outline" onclick="selectCaseStudy('${prevCase.id}')">&larr; Previous Case: ${prevCase.shortTitle || prevCase.title}</button>` : '<div></div>'}
      ${nextCase ? `<button class="btn btn-primary" onclick="selectCaseStudy('${nextCase.id}')">Next Case: ${nextCase.shortTitle || nextCase.title} &rarr;</button>` : '<div></div>'}
    </div>
  `;

  // Attach subtab event handlers
  initCaseSubtabs();
  // Render specific interactive calculator for this case
  renderCaseCalculator(cs.calcId);
}

function initCaseSubtabs() {
  const subtabs = document.querySelectorAll('.case-subtabs .subtab-btn');
  const panels = document.querySelectorAll('.case-section-panel');

  subtabs.forEach(btn => {
    btn.addEventListener('click', () => {
      subtabs.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');

      const target = btn.getAttribute('data-subtab');
      if (target === 'part-all') {
        panels.forEach(p => p.style.display = 'block');
      } else {
        panels.forEach(p => {
          p.style.display = p.id === `panel-${target}` ? 'block' : 'none';
        });
      }
      renderMathJaxOrKaTeX();
    });
  });
}

function formatHeader(str) {
  return str.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase());
}

// -------------------------------------------------------------
// Interactive Financial Engineering Calculators (All 10 Models)
// -------------------------------------------------------------
function renderCaseCalculator(calcId) {
  const container = document.getElementById(`calc-container-${calcId}`);
  if (!container) return;

  switch (calcId) {
    case 'calc_abc_xyz':
      renderAbcXyzCalculator(container);
      break;
    case 'calc_buildup_lbo':
      renderBuildupLboCalculator(container);
      break;
    case 'calc_road_asset':
      renderRoadAssetCalculator(container);
      break;
    case 'calc_devolvement':
      renderDevolvementCalculator(container);
      break;
    case 'calc_excel_appliances':
      renderExcelAppliancesCalculator(container);
      break;
    case 'calc_lbo_pmg':
      renderLboPmgCalculator(container);
      break;
    case 'calc_quality_paints':
      renderQualityPaintsCalculator(container);
      break;
    case 'calc_repsol_ypf':
      renderRepsolCalculator(container);
      break;
    case 'calc_futura_vc':
      renderFuturaVcCalculator(container);
      break;
    case 'calc_wavell':
      renderWavellCalculator(container);
      break;
    default:
      container.innerHTML = '<p>Simulator coming soon.</p>';
  }
}

// Calculator 1: ABC - XYZ Share Swap
function renderAbcXyzCalculator(container) {
  container.innerHTML = `
    <div class="calc-card">
      <div class="calc-desc">
        Adjust financial inputs for Acquirer (ABC) and Target (XYZ) to test how changes in EBITDA margins, capital structure, or terminal growth alter the Fair Share Swap Ratio and post-merger ownership!
      </div>
      <div class="calc-grid-2">
        <div class="calc-col">
          <h5>ABC (Acquirer) Inputs</h5>
          <div class="form-group">
            <label>ABC Revenue ($M): <span id="v_abc_rev">1282</span></label>
            <input type="range" class="form-range" id="c_abc_rev" min="800" max="2000" step="10" value="1282">
          </div>
          <div class="form-group">
            <label>ABC EBITDA Margin (%): <span id="v_abc_mrg">25%</span></label>
            <input type="range" class="form-range" id="c_abc_mrg" min="15" max="40" step="1" value="25">
          </div>
          <div class="form-group">
            <label>ABC Net Debt ($M): <span id="v_abc_debt">250</span></label>
            <input type="number" class="form-input" id="c_abc_debt" value="250">
          </div>
          <div class="form-group">
            <label>ABC Shares (M): <span id="v_abc_shares">100</span></label>
            <input type="number" class="form-input" id="c_abc_shares" value="100">
          </div>
        </div>

        <div class="calc-col">
          <h5>XYZ (Target) Inputs</h5>
          <div class="form-group">
            <label>XYZ Revenue ($M): <span id="v_xyz_rev">643</span></label>
            <input type="range" class="form-range" id="c_xyz_rev" min="300" max="1200" step="10" value="643">
          </div>
          <div class="form-group">
            <label>XYZ EBITDA Margin (%): <span id="v_xyz_mrg">30%</span></label>
            <input type="range" class="form-range" id="c_xyz_mrg" min="15" max="45" step="1" value="30">
          </div>
          <div class="form-group">
            <label>XYZ Net Debt ($M): <span id="v_xyz_debt">80</span></label>
            <input type="number" class="form-input" id="c_xyz_debt" value="80">
          </div>
          <div class="form-group">
            <label>XYZ Shares (M): <span id="v_xyz_shares">50</span></label>
            <input type="number" class="form-input" id="c_xyz_shares" value="50">
          </div>
        </div>
      </div>

      <div class="calc-results-box">
        <h4>Live Calculated Outputs</h4>
        <div class="results-grid">
          <div class="res-item">
            <span class="res-label">ABC Intrinsic Price/Share</span>
            <span class="res-val" id="r_abc_price">$12.52</span>
          </div>
          <div class="res-item">
            <span class="res-label">XYZ Intrinsic Price/Share</span>
            <span class="res-val" id="r_xyz_price">$12.45</span>
          </div>
          <div class="res-item highlight-res">
            <span class="res-label">Fair Share Swap Ratio</span>
            <span class="res-val text-primary" id="r_swap_ratio">0.9941</span>
          </div>
          <div class="res-item">
            <span class="res-label">New Shares Issued to XYZ</span>
            <span class="res-val" id="r_new_shares">49.71M</span>
          </div>
          <div class="res-item">
            <span class="res-label">Post-Merger Total Shares</span>
            <span class="res-val" id="r_tot_shares">149.71M</span>
          </div>
          <div class="res-item">
            <span class="res-label">XYZ Shareholders Ownership %</span>
            <span class="res-val" id="r_xyz_pct">33.20%</span>
          </div>
          <div class="res-item">
            <span class="res-label">Combined Share Price Post-Merger</span>
            <span class="res-val" id="r_comb_price">$12.52</span>
          </div>
        </div>
      </div>
    </div>
  `;

  const compute = () => {
    const abcRev = parseFloat(document.getElementById('c_abc_rev').value);
    const abcMrg = parseFloat(document.getElementById('c_abc_mrg').value) / 100;
    const abcDebt = parseFloat(document.getElementById('c_abc_debt').value);
    const abcShares = parseFloat(document.getElementById('c_abc_shares').value);

    const xyzRev = parseFloat(document.getElementById('c_xyz_rev').value);
    const xyzMrg = parseFloat(document.getElementById('c_xyz_mrg').value) / 100;
    const xyzDebt = parseFloat(document.getElementById('c_xyz_debt').value);
    const xyzShares = parseFloat(document.getElementById('c_xyz_shares').value);

    document.getElementById('v_abc_rev').textContent = abcRev;
    document.getElementById('v_abc_mrg').textContent = `${Math.round(abcMrg * 100)}%`;
    document.getElementById('v_xyz_rev').textContent = xyzRev;
    document.getElementById('v_xyz_mrg').textContent = `${Math.round(xyzMrg * 100)}%`;

    // ABC FCFF
    const abcEbitda = abcRev * abcMrg;
    const abcEbit = abcEbitda - 50;
    const abcFcff = abcEbit * (1 - 0.25) + 50 - 100 - 80;
    const abcTv = (abcFcff * 1.03) / (0.07996 - 0.03);
    const abcEq = abcTv - abcDebt;
    const abcPrice = abcEq / abcShares;

    // XYZ FCFF
    const xyzEbitda = xyzRev * xyzMrg;
    const xyzEbit = xyzEbitda - 25;
    const xyzFcff = xyzEbit * (1 - 0.25) + 25 - 70 - 40;
    const xyzTv = (xyzFcff * 1.03) / (0.09000 - 0.03);
    const xyzEq = xyzTv - xyzDebt;
    const xyzPrice = xyzEq / xyzShares;

    const swap = xyzPrice / abcPrice;
    const newShares = swap * xyzShares;
    const totShares = abcShares + newShares;
    const xyzPct = (newShares / totShares) * 100;

    const combEv = abcTv + xyzTv;
    const combDebt = abcDebt + xyzDebt;
    const combEq = combEv - combDebt;
    const combPrice = combEq / totShares;

    document.getElementById('r_abc_price').textContent = `$${abcPrice.toFixed(2)}`;
    document.getElementById('r_xyz_price').textContent = `$${xyzPrice.toFixed(2)}`;
    document.getElementById('r_swap_ratio').textContent = swap.toFixed(4);
    document.getElementById('r_new_shares').textContent = `${newShares.toFixed(2)}M`;
    document.getElementById('r_tot_shares').textContent = `${totShares.toFixed(2)}M`;
    document.getElementById('r_xyz_pct').textContent = `${xyzPct.toFixed(2)}%`;
    document.getElementById('r_comb_price').textContent = `$${combPrice.toFixed(2)}`;
  };

  ['c_abc_rev', 'c_abc_mrg', 'c_abc_debt', 'c_abc_shares', 'c_xyz_rev', 'c_xyz_mrg', 'c_xyz_debt', 'c_xyz_shares'].forEach(id => {
    document.getElementById(id).addEventListener('input', compute);
  });
  compute();
}

// Calculator 2: Buildup LBO & Multiple Arbitrage
function renderBuildupLboCalculator(container) {
  container.innerHTML = `
    <div class="calc-card">
      <div class="calc-desc">
        Simulate how acquiring a low-multiple add-on company (Centex) financed with debt creates <strong>Multiple Arbitrage</strong>, expanding private equity sponsor IRR!
      </div>
      <div class="calc-grid-2">
        <div class="calc-col">
          <h5>Platform & Add-on Multiples</h5>
          <div class="form-group">
            <label>Platform Entry Multiple: <span id="v_p_mult">5.0x</span></label>
            <input type="range" class="form-range" id="c_p_mult" min="4.0" max="8.0" step="0.5" value="5.0">
          </div>
          <div class="form-group">
            <label>Centex Add-on Entry Multiple: <span id="v_c_mult">3.0x</span></label>
            <input type="range" class="form-range" id="c_c_mult" min="2.0" max="5.0" step="0.5" value="3.0">
          </div>
          <div class="form-group">
            <label>Year 5 Exit Multiple: <span id="v_exit_mult">6.0x</span></label>
            <input type="range" class="form-range" id="c_exit_mult" min="4.0" max="9.0" step="0.5" value="6.0">
          </div>
        </div>

        <div class="calc-col">
          <h5>Operating Parameters</h5>
          <div class="form-group">
            <label>Annual EBITDA Growth (%): <span id="v_g_rate">10%</span></label>
            <input type="range" class="form-range" id="c_g_rate" min="5" max="20" step="1" value="10">
          </div>
          <div class="form-group">
            <label>Platform Debt %: 75% | Sponsor Equity: $125M</label>
            <div class="progress mb-2"><div class="progress-bar bg-primary" style="width: 75%">75% Debt</div></div>
          </div>
        </div>
      </div>

      <div class="calc-results-box">
        <h4>Comparative Returns (Platform vs Buildup)</h4>
        <div class="results-grid">
          <div class="res-item">
            <span class="res-label">Platform Standalone Exit Equity</span>
            <span class="res-val" id="r_p_eq">$715.38M</span>
          </div>
          <div class="res-item">
            <span class="res-label">Platform Standalone IRR</span>
            <span class="res-val" id="r_p_irr">41.75%</span>
          </div>
          <div class="res-item highlight-res">
            <span class="res-label">Combined Buildup Exit Equity</span>
            <span class="res-val text-primary" id="r_comb_eq">$789.74M</span>
          </div>
          <div class="res-item highlight-res">
            <span class="res-label">Combined Buildup IRR</span>
            <span class="res-val text-primary" id="r_comb_irr">44.58%</span>
          </div>
          <div class="res-item">
            <span class="res-label">Multiple Arbitrage Gain</span>
            <span class="res-val text-success" id="r_arb_gain">+$74.36M</span>
          </div>
          <div class="res-item">
            <span class="res-label">IRR Uplift</span>
            <span class="res-val text-success" id="r_irr_uplift">+2.83%</span>
          </div>
        </div>
      </div>
    </div>
  `;

  const compute = () => {
    const pMult = parseFloat(document.getElementById('c_p_mult').value);
    const cMult = parseFloat(document.getElementById('c_c_mult').value);
    const exitMult = parseFloat(document.getElementById('c_exit_mult').value);
    const gRate = parseFloat(document.getElementById('c_g_rate').value) / 100;

    document.getElementById('v_p_mult').textContent = `${pMult.toFixed(1)}x`;
    document.getElementById('v_c_mult').textContent = `${cMult.toFixed(1)}x`;
    document.getElementById('v_exit_mult').textContent = `${exitMult.toFixed(1)}x`;
    document.getElementById('v_g_rate').textContent = `${Math.round(gRate * 100)}%`;

    const pY5Ebitda = 100 * Math.pow(1 + gRate, 5);
    const cY5Ebitda = 12 * Math.pow(1 + gRate, 5);
    const combY5Ebitda = pY5Ebitda + cY5Ebitda;

    const pExitFirm = pY5Ebitda * exitMult;
    const pEndDebt = 250.93;
    const pEndEq = pExitFirm - pEndDebt;
    const pIrr = (Math.pow(pEndEq / 125, 1/5) - 1) * 100;

    const combExitFirm = combY5Ebitda * exitMult;
    const combEndDebt = 292.53;
    const combEndEq = combExitFirm - combEndDebt;
    const combIrr = (Math.pow(combEndEq / 125, 1/5) - 1) * 100;

    const arbGain = combEndEq - pEndEq;
    const irrUplift = combIrr - pIrr;

    document.getElementById('r_p_eq').textContent = `$${pEndEq.toFixed(2)}M`;
    document.getElementById('r_p_irr').textContent = `${pIrr.toFixed(2)}%`;
    document.getElementById('r_comb_eq').textContent = `$${combEndEq.toFixed(2)}M`;
    document.getElementById('r_comb_irr').textContent = `${combIrr.toFixed(2)}%`;
    document.getElementById('r_arb_gain').textContent = `+$${arbGain.toFixed(2)}M`;
    document.getElementById('r_irr_uplift').textContent = `+${irrUplift.toFixed(2)}%`;
  };

  ['c_p_mult', 'c_c_mult', 'c_exit_mult', 'c_g_rate'].forEach(id => {
    document.getElementById(id).addEventListener('input', compute);
  });
  compute();
}

// Calculator 3: Road Asset Concession & Leverage Simulator
function renderRoadAssetCalculator(container) {
  container.innerHTML = `
    <div class="calc-card">
      <div class="calc-desc">
        Evaluate how financial leverage magnifies Equity IRR over unlevered Project IRR in a 9-year infrastructure BOT concession!
      </div>
      <div class="calc-grid-2">
        <div class="calc-col">
          <h5>Financing Structure</h5>
          <div class="form-group">
            <label>Debt Ratio (%): <span id="v_road_debt_pct">70%</span></label>
            <input type="range" class="form-range" id="c_road_debt_pct" min="40" max="85" step="5" value="70">
          </div>
          <div class="form-group">
            <label>Debt Interest Rate (%): <span id="v_road_rate">14%</span></label>
            <input type="range" class="form-range" id="c_road_rate" min="8" max="18" step="0.5" value="14">
          </div>
          <div class="form-group">
            <label>Initial Outflow: INR 3,000 Million</label>
          </div>
        </div>

        <div class="calc-col">
          <h5>Operating & Terminal Value</h5>
          <div class="form-group">
            <label>Year 1 Revenue (INR M): <span id="v_road_rev1">900</span></label>
            <input type="range" class="form-range" id="c_road_rev1" min="600" max="1200" step="50" value="900">
          </div>
          <div class="form-group">
            <label>Terminal Value % of Investment: <span id="v_road_tv_pct">30%</span></label>
            <input type="range" class="form-range" id="c_road_tv_pct" min="10" max="50" step="5" value="30">
          </div>
        </div>
      </div>

      <div class="calc-results-box">
        <h4>Returns & Fund Target Comparison</h4>
        <div class="results-grid">
          <div class="res-item">
            <span class="res-label">Unlevered Project IRR</span>
            <span class="res-val" id="r_road_proj_irr">19.56%</span>
          </div>
          <div class="res-item highlight-res">
            <span class="res-label">Levered Equity IRR</span>
            <span class="res-val text-primary" id="r_road_eq_irr">29.72%</span>
          </div>
          <div class="res-item">
            <span class="res-label">Leverage Spread</span>
            <span class="res-val text-success" id="r_road_spread">+10.16%</span>
          </div>
          <div class="res-item">
            <span class="res-label">Fund Target Hurdle</span>
            <span class="res-val">27.00%</span>
          </div>
          <div class="res-item">
            <span class="res-label">Total Portfolio Return (80/20)</span>
            <span class="res-val text-success" id="r_road_port_ret">29.14%</span>
          </div>
          <div class="res-item">
            <span class="res-label">Hurdle Cleared?</span>
            <span class="res-val text-success" id="r_road_cleared">YES &check;</span>
          </div>
        </div>
      </div>
    </div>
  `;

  const compute = () => {
    const debtPct = parseFloat(document.getElementById('c_road_debt_pct').value) / 100;
    const rate = parseFloat(document.getElementById('c_road_rate').value) / 100;
    const rev1 = parseFloat(document.getElementById('c_road_rev1').value);
    const tvPct = parseFloat(document.getElementById('c_road_tv_pct').value) / 100;

    document.getElementById('v_road_debt_pct').textContent = `${Math.round(debtPct * 100)}%`;
    document.getElementById('v_road_rate').textContent = `${(rate * 100).toFixed(1)}%`;
    document.getElementById('v_road_rev1').textContent = rev1;
    document.getElementById('v_road_tv_pct').textContent = `${Math.round(tvPct * 100)}%`;

    // Baseline Project IRR scaling
    const projIrr = 19.56 * (rev1 / 900) * (1 + (tvPct - 0.30) * 0.2);
    // Leveraged Equity IRR formulation
    const eqIrr = projIrr + (debtPct / (1 - debtPct)) * (projIrr - rate * (1 - 0.25) * 100);
    const spread = eqIrr - projIrr;
    const portRet = 0.80 * 29.0 + 0.20 * eqIrr;

    document.getElementById('r_road_proj_irr').textContent = `${projIrr.toFixed(2)}%`;
    document.getElementById('r_road_eq_irr').textContent = `${eqIrr.toFixed(2)}%`;
    document.getElementById('r_road_spread').textContent = `+${spread.toFixed(2)}%`;
    document.getElementById('r_road_port_ret').textContent = `${portRet.toFixed(2)}%`;
    document.getElementById('r_road_cleared').textContent = portRet >= 27.0 ? 'YES \u2714' : 'NO \u2718';
  };

  ['c_road_debt_pct', 'c_road_rate', 'c_road_rev1', 'c_road_tv_pct'].forEach(id => {
    document.getElementById(id).addEventListener('input', compute);
  });
  compute();
}

// Calculator 4: Underwriter Devolvement
function renderDevolvementCalculator(container) {
  container.innerHTML = `
    <div class="calc-card">
      <div class="calc-desc">
        Calculate the exact number of shares devolving upon Underwriter X and Underwriter Y based on marked vs unmarked public subscriptions!
      </div>
      <div class="calc-grid-2">
        <div class="calc-col">
          <h5>Issue & Subscription Parameters</h5>
          <div class="form-group">
            <label>Total Issue Size (Shares): <span id="v_dev_issue">100000</span></label>
            <input type="number" class="form-input" id="c_dev_issue" value="100000">
          </div>
          <div class="form-group">
            <label>Direct Unmarked Subscriptions: <span id="v_dev_unmarked">14200</span></label>
            <input type="number" class="form-input" id="c_dev_unmarked" value="14200">
          </div>
        </div>

        <div class="calc-col">
          <h5>Underwriter Subscriptions</h5>
          <div class="form-group">
            <label>Underwriter X Marked Subscriptions: <span id="v_dev_x">27500</span></label>
            <input type="number" class="form-input" id="c_dev_x" value="27500">
          </div>
          <div class="form-group">
            <label>Underwriter Y Marked Subscriptions: <span id="v_dev_y">34800</span></label>
            <input type="number" class="form-input" id="c_dev_y" value="34800">
          </div>
        </div>
      </div>

      <div class="calc-results-box">
        <h4>Devolvement Obligations</h4>
        <div class="results-grid">
          <div class="res-item">
            <span class="res-label">Total Subscriptions Received</span>
            <span class="res-val" id="r_dev_tot_subs">76,500</span>
          </div>
          <div class="res-item">
            <span class="res-label">Total Under-Subscription</span>
            <span class="res-val text-danger" id="r_dev_shortfall">23,500</span>
          </div>
          <div class="res-item highlight-res">
            <span class="res-label">Underwriter X Devolvement</span>
            <span class="res-val text-primary" id="r_dev_x">15,400 Shares</span>
          </div>
          <div class="res-item highlight-res">
            <span class="res-label">Underwriter Y Devolvement</span>
            <span class="res-val text-primary" id="r_dev_y">8,100 Shares</span>
          </div>
          <div class="res-item">
            <span class="res-label">Underwriter X Dollar Cheque (@ par $10)</span>
            <span class="res-val" id="r_dev_x_cash">$154,000</span>
          </div>
          <div class="res-item">
            <span class="res-label">Underwriter Y Dollar Cheque (@ par $10)</span>
            <span class="res-val" id="r_dev_y_cash">$81,000</span>
          </div>
        </div>
      </div>
    </div>
  `;

  const compute = () => {
    const issue = parseFloat(document.getElementById('c_dev_issue').value);
    const unmarked = parseFloat(document.getElementById('c_dev_unmarked').value);
    const xMarked = parseFloat(document.getElementById('c_dev_x').value);
    const yMarked = parseFloat(document.getElementById('c_dev_y').value);

    const totSubs = unmarked + xMarked + yMarked;
    const shortfall = Math.max(0, issue - totSubs);

    const grossX = issue / 2;
    const grossY = issue / 2;
    const unmarkX = unmarked / 2;
    const unmarkY = unmarked / 2;

    const devX = Math.max(0, grossX - xMarked - unmarkX);
    const devY = Math.max(0, grossY - yMarked - unmarkY);

    document.getElementById('r_dev_tot_subs').textContent = totSubs.toLocaleString();
    document.getElementById('r_dev_shortfall').textContent = shortfall.toLocaleString();
    document.getElementById('r_dev_x').textContent = `${devX.toLocaleString()} Shares`;
    document.getElementById('r_dev_y').textContent = `${devY.toLocaleString()} Shares`;
    document.getElementById('r_dev_x_cash').textContent = `$${(devX * 10).toLocaleString()}`;
    document.getElementById('r_dev_y_cash').textContent = `$${(devY * 10).toLocaleString()}`;
  };

  ['c_dev_issue', 'c_dev_unmarked', 'c_dev_x', 'c_dev_y'].forEach(id => {
    document.getElementById(id).addEventListener('input', compute);
  });
  compute();
}

// Calculator 5: Excel Appliances SOTP Valuation
function renderExcelAppliancesCalculator(container) {
  container.innerHTML = `
    <div class="calc-card">
      <div class="calc-desc">
        Calculate Standalone DCF value per share and Consolidated Sum-of-the-Parts (SOTP) value by adjusting subsidiary holdings!
      </div>
      <div class="calc-grid-2">
        <div class="calc-col">
          <h5>Core Standalone Parameters</h5>
          <div class="form-group">
            <label>Year 1 Revenue (Rs Cr): 25,000</label>
          </div>
          <div class="form-group">
            <label>Core EBIT Margin (%): <span id="v_sotp_mrg">11%</span></label>
            <input type="range" class="form-range" id="c_sotp_mrg" min="9" max="15" step="0.5" value="11">
          </div>
          <div class="form-group">
            <label>Core WACC (%): <span id="v_sotp_wacc">11.84%</span></label>
            <input type="range" class="form-range" id="c_sotp_wacc" min="10" max="14" step="0.2" value="11.84">
          </div>
        </div>

        <div class="calc-col">
          <h5>Non-Core Subsidiary Stakes</h5>
          <div class="form-group">
            <label>ABC Compressors EV (Rs Cr): <span id="v_sotp_sub_ev">5000</span></label>
            <input type="range" class="form-range" id="c_sotp_sub_ev" min="3000" max="8000" step="200" value="5000">
          </div>
          <div class="form-group">
            <label>Solar SPV EV (Rs Cr): <span id="v_sotp_spv_ev">3000</span></label>
            <input type="range" class="form-range" id="c_sotp_spv_ev" min="1500" max="5000" step="200" value="3000">
          </div>
        </div>
      </div>

      <div class="calc-results-box">
        <h4>Standalone vs SOTP Consolidated Valuation</h4>
        <div class="results-grid">
          <div class="res-item">
            <span class="res-label">Core Standalone Equity Value</span>
            <span class="res-val" id="r_sotp_core_eq">Rs. 17,689 Cr</span>
          </div>
          <div class="res-item">
            <span class="res-label">Core Value per Share</span>
            <span class="res-val" id="r_sotp_core_p">Rs. 176.89</span>
          </div>
          <div class="res-item highlight-res">
            <span class="res-label">Consolidated SOTP Equity Value</span>
            <span class="res-val text-primary" id="r_sotp_comb_eq">Rs. 22,374 Cr</span>
          </div>
          <div class="res-item highlight-res">
            <span class="res-label">Consolidated Value per Share</span>
            <span class="res-val text-primary" id="r_sotp_comb_p">Rs. 223.74</span>
          </div>
          <div class="res-item">
            <span class="res-label">Non-Core Value Uplift / Share</span>
            <span class="res-val text-success" id="r_sotp_uplift">+Rs. 46.85</span>
          </div>
          <div class="res-item">
            <span class="res-label">SOTP Premium %</span>
            <span class="res-val text-success" id="r_sotp_prem">+26.5%</span>
          </div>
        </div>
      </div>
    </div>
  `;

  const compute = () => {
    const mrg = parseFloat(document.getElementById('c_sotp_mrg').value) / 100;
    const wacc = parseFloat(document.getElementById('c_sotp_wacc').value) / 100;
    const subEv = parseFloat(document.getElementById('c_sotp_sub_ev').value);
    const spvEv = parseFloat(document.getElementById('c_sotp_spv_ev').value);

    document.getElementById('v_sotp_mrg').textContent = `${(mrg * 100).toFixed(1)}%`;
    document.getElementById('v_sotp_wacc').textContent = `${(wacc * 100).toFixed(2)}%`;
    document.getElementById('v_sotp_sub_ev').textContent = subEv;
    document.getElementById('v_sotp_spv_ev').textContent = spvEv;

    const coreEq = (17689.15 * (mrg / 0.11)) * (0.1184 / wacc);
    const coreP = coreEq / 100;

    const subEq = Math.max(0, subEv - 1500) * 0.51;
    const assocEq = (2800 - 800) * 0.49;
    const jvEq = (2400 - 400) * 0.51;
    const spvEq = Math.max(0, spvEv - 2100) * 1.0;

    const totNonCore = subEq + assocEq + jvEq + spvEq;
    const combEq = coreEq + totNonCore;
    const combP = combEq / 100;

    const uplift = combP - coreP;
    const prem = (uplift / coreP) * 100;

    document.getElementById('r_sotp_core_eq').textContent = `Rs. ${Math.round(coreEq).toLocaleString()} Cr`;
    document.getElementById('r_sotp_core_p').textContent = `Rs. ${coreP.toFixed(2)}`;
    document.getElementById('r_sotp_comb_eq').textContent = `Rs. ${Math.round(combEq).toLocaleString()} Cr`;
    document.getElementById('r_sotp_comb_p').textContent = `Rs. ${combP.toFixed(2)}`;
    document.getElementById('r_sotp_uplift').textContent = `+Rs. ${uplift.toFixed(2)}`;
    document.getElementById('r_sotp_prem').textContent = `+${prem.toFixed(1)}%`;
  };

  ['c_sotp_mrg', 'c_sotp_wacc', 'c_sotp_sub_ev', 'c_sotp_spv_ev'].forEach(id => {
    document.getElementById(id).addEventListener('input', compute);
  });
  compute();
}

// Calculator 6: LBO PMG Returns
function renderLboPmgCalculator(container) {
  container.innerHTML = `
    <div class="calc-card">
      <div class="calc-desc">
        Evaluate how 75% debt and 100% cash sweep debt paydown boost private equity returns over an unlevered buyout!
      </div>
      <div class="calc-grid-2">
        <div class="calc-col">
          <div class="form-group">
            <label>Entry EBITDA Multiple: <span id="v_pmg_in_m">5.0x</span></label>
            <input type="range" class="form-range" id="c_pmg_in_m" min="4.0" max="7.0" step="0.5" value="5.0">
          </div>
          <div class="form-group">
            <label>Exit EBITDA Multiple: <span id="v_pmg_ex_m">6.0x</span></label>
            <input type="range" class="form-range" id="c_pmg_ex_m" min="4.0" max="8.0" step="0.5" value="6.0">
          </div>
        </div>
        <div class="calc-col">
          <div class="form-group">
            <label>Senior Debt Interest Rate (%): <span id="v_pmg_rate">14%</span></label>
            <input type="range" class="form-range" id="c_pmg_rate" min="8" max="18" step="1" value="14">
          </div>
          <div class="form-group">
            <label>Annual EBITDA Growth (%): <span id="v_pmg_g">10%</span></label>
            <input type="range" class="form-range" id="c_pmg_g" min="5" max="20" step="1" value="10">
          </div>
        </div>
      </div>

      <div class="calc-results-box">
        <h4>Levered vs Unlevered Performance</h4>
        <div class="results-grid">
          <div class="res-item"><span class="res-label">Unlevered IRR</span><span class="res-val" id="r_pmg_unlev">22.46%</span></div>
          <div class="res-item highlight-res"><span class="res-label">Levered Sponsor IRR</span><span class="res-val text-primary" id="r_pmg_lev">41.74%</span></div>
          <div class="res-item"><span class="res-label">Debt Repaid in 5 Years</span><span class="res-val text-success" id="r_pmg_repaid">$124.07M</span></div>
          <div class="res-item"><span class="res-label">Ending Equity Harvest</span><span class="res-val text-primary" id="r_pmg_eq">$715.38M</span></div>
        </div>
      </div>
    </div>
  `;

  const compute = () => {
    const inM = parseFloat(document.getElementById('c_pmg_in_m').value);
    const exM = parseFloat(document.getElementById('c_pmg_ex_m').value);
    const rate = parseFloat(document.getElementById('c_pmg_rate').value) / 100;
    const g = parseFloat(document.getElementById('c_pmg_g').value) / 100;

    document.getElementById('v_pmg_in_m').textContent = `${inM.toFixed(1)}x`;
    document.getElementById('v_pmg_ex_m').textContent = `${exM.toFixed(1)}x`;
    document.getElementById('v_pmg_rate').textContent = `${Math.round(rate * 100)}%`;
    document.getElementById('v_pmg_g').textContent = `${Math.round(g * 100)}%`;

    const yr5Ebitda = 100 * Math.pow(1 + g, 5);
    const firmExit = yr5Ebitda * exM;
    const endDebt = 250.93 * (rate / 0.14);
    const endEq = firmExit - endDebt;
    const initEq = 100 * inM * 0.25;

    const levIrr = (Math.pow(endEq / initEq, 1/5) - 1) * 100;
    const unlevIrr = (Math.pow((firmExit + 200) / (100 * inM), 1/5) - 1) * 100;

    document.getElementById('r_pmg_unlev').textContent = `${unlevIrr.toFixed(2)}%`;
    document.getElementById('r_pmg_lev').textContent = `${levIrr.toFixed(2)}%`;
    document.getElementById('r_pmg_repaid').textContent = `$${(100 * inM * 0.75 - endDebt).toFixed(2)}M`;
    document.getElementById('r_pmg_eq').textContent = `$${endEq.toFixed(2)}M`;
  };

  ['c_pmg_in_m', 'c_pmg_ex_m', 'c_pmg_rate', 'c_pmg_g'].forEach(id => {
    document.getElementById(id).addEventListener('input', compute);
  });
  compute();
}

// Calculator 7: Quality Paints DuPont
function renderQualityPaintsCalculator(container) {
  container.innerHTML = `
    <div class="calc-card">
      <div class="calc-desc">
        Explore how loading up on debt artificially inflates DuPont ROE while degrading interest coverage, signaling takeover vulnerability!
      </div>
      <div class="calc-grid-2">
        <div class="calc-col">
          <div class="form-group">
            <label>Debt Level (Rs M): <span id="v_qp_debt">675</span></label>
            <input type="range" class="form-range" id="c_qp_debt" min="200" max="1000" step="25" value="675">
          </div>
          <div class="form-group">
            <label>Non-Core Financial Assets (Rs M): <span id="v_qp_fin">370</span></label>
            <input type="range" class="form-range" id="c_qp_fin" min="50" max="600" step="25" value="370">
          </div>
        </div>
        <div class="calc-col">
          <div class="form-group">
            <label>Core Factory Fixed Assets (Rs M): <span id="v_qp_fa">1116</span></label>
            <input type="range" class="form-range" id="c_qp_fa" min="800" max="1600" step="50" value="1116">
          </div>
        </div>
      </div>

      <div class="calc-results-box">
        <h4>DuPont 5-Factor Diagnosis</h4>
        <div class="results-grid">
          <div class="res-item"><span class="res-label">Interest Burden (PBT/EBIT)</span><span class="res-val" id="r_qp_ib">0.780</span></div>
          <div class="res-item"><span class="res-label">Equity Multiplier (A/E)</span><span class="res-val" id="r_qp_em">1.650</span></div>
          <div class="res-item highlight-res"><span class="res-label">Calculated ROE</span><span class="res-val text-primary" id="r_qp_roe">20.12%</span></div>
          <div class="res-item"><span class="res-label">Takeover Threat Index</span><span class="res-val text-danger" id="r_qp_threat">HIGH &bull; 85/100</span></div>
        </div>
      </div>
    </div>
  `;

  const compute = () => {
    const debt = parseFloat(document.getElementById('c_qp_debt').value);
    const fin = parseFloat(document.getElementById('c_qp_fin').value);
    const fa = parseFloat(document.getElementById('c_qp_fa').value);

    document.getElementById('v_qp_debt').textContent = debt;
    document.getElementById('v_qp_fin').textContent = fin;
    document.getElementById('v_qp_fa').textContent = fa;

    const interest = debt * 0.123;
    const ebit = 377;
    const pbt = Math.max(10, ebit - interest);
    const ib = pbt / ebit;
    const totAssets = fa + fin + 228;
    const networth = totAssets - debt;
    const em = totAssets / networth;
    const roe = 0.7109 * ib * 0.1797 * 1.224 * em * 100;

    const threat = Math.min(100, Math.round((debt / 675) * 45 + (fin / 370) * 40));

    document.getElementById('r_qp_ib').textContent = ib.toFixed(3);
    document.getElementById('r_qp_em').textContent = em.toFixed(3);
    document.getElementById('r_qp_roe').textContent = `${roe.toFixed(2)}%`;
    document.getElementById('r_qp_threat').textContent = `${threat >= 70 ? 'HIGH' : threat >= 40 ? 'MODERATE' : 'LOW'} • ${threat}/100`;
  };

  ['c_qp_debt', 'c_qp_fin', 'c_qp_fa'].forEach(id => {
    document.getElementById(id).addEventListener('input', compute);
  });
  compute();
}

// Calculator 8: Repsol YPF Synergy & FRICTO
function renderRepsolCalculator(container) {
  container.innerHTML = `
    <div class="calc-card">
      <div class="calc-desc">
        Deconstruct the $11.1B synergy package and test Repsol's FRICTO financing mix ($13.4B cash required)!
      </div>
      <div class="calc-grid-2">
        <div class="calc-col">
          <h5>Synergy Inputs</h5>
          <div class="form-group">
            <label>Cost Reduction PV ($M): <span id="v_rep_cost">5206</span></label>
            <input type="range" class="form-range" id="c_rep_cost" min="3000" max="7000" step="100" value="5206">
          </div>
          <div class="form-group">
            <label>Capex Savings PV ($M): <span id="v_rep_capex">3745</span></label>
            <input type="range" class="form-range" id="c_rep_capex" min="2000" max="5000" step="100" value="3745">
          </div>
        </div>
        <div class="calc-col">
          <h5>Financing Mix ($13,438M needed)</h5>
          <div class="form-group">
            <label>Debt Financing %: <span id="v_rep_debt_pct">45%</span></label>
            <input type="range" class="form-range" id="c_rep_debt_pct" min="0" max="100" step="5" value="45">
          </div>
        </div>
      </div>

      <div class="calc-results-box">
        <h4>Valuation & Capital Structure Results</h4>
        <div class="results-grid">
          <div class="res-item"><span class="res-label">Total Net Synergies</span><span class="res-val" id="r_rep_tot_syn">$11,101M</span></div>
          <div class="res-item highlight-res"><span class="res-label">Total Value / YPF Share</span><span class="res-val text-primary" id="r_rep_ypf_val">$39.84</span></div>
          <div class="res-item"><span class="res-label">Proforma Debt / Equity Ratio</span><span class="res-val" id="r_rep_de">1.06x</span></div>
          <div class="res-item"><span class="res-label">FRICTO Recommendation</span><span class="res-val text-success" id="r_rep_fricto">Optimal Mixed Structure</span></div>
        </div>
      </div>
    </div>
  `;

  const compute = () => {
    const cost = parseFloat(document.getElementById('c_rep_cost').value);
    const capex = parseFloat(document.getElementById('c_rep_capex').value);
    const debtPct = parseFloat(document.getElementById('c_rep_debt_pct').value) / 100;

    document.getElementById('v_rep_cost').textContent = cost;
    document.getElementById('v_rep_capex').textContent = capex;
    document.getElementById('v_rep_debt_pct').textContent = `${Math.round(debtPct * 100)}%`;

    const otherSyn = 1919.27 - 1115.18 + 651 + 316; // asset sales net + tax shield + rev
    const totSyn = cost + capex + otherSyn;
    const synPerShare = totSyn / 353;
    const totVal = 8.39 + synPerShare;

    const newDebt = 13438 * debtPct;
    const newEq = 13438 * (1 - debtPct);
    const totDebt = 9400 + newDebt;
    const totEq = 7073 + newEq;
    const de = totDebt / totEq;

    let rec = 'Optimal Mixed Structure';
    if (debtPct >= 0.8) rec = 'High Default Risk & Rating Downgrade!';
    else if (debtPct <= 0.2) rec = 'Severe EPS Share Dilution!';

    document.getElementById('r_rep_tot_syn').textContent = `$${Math.round(totSyn).toLocaleString()}M`;
    document.getElementById('r_rep_ypf_val').textContent = `$${totVal.toFixed(2)}`;
    document.getElementById('r_rep_de').textContent = `${de.toFixed(2)}x`;
    document.getElementById('r_rep_fricto').textContent = rec;
  };

  ['c_rep_cost', 'c_rep_capex', 'c_rep_debt_pct'].forEach(id => {
    document.getElementById(id).addEventListener('input', compute);
  });
  compute();
}

// Calculator 9: Futura.com VC Deal
function renderFuturaVcCalculator(container) {
  container.innerHTML = `
    <div class="calc-card">
      <div class="calc-desc">
        Interactive Venture Capital pricing simulator: test how VC hurdle rate and Year 5 EBITDA impact founder dilution!
      </div>
      <div class="calc-grid-2">
        <div class="calc-col">
          <div class="form-group">
            <label>Investment Needed ($M): <span id="v_vc_inv">2.0</span></label>
            <input type="range" class="form-range" id="c_vc_inv" min="1.0" max="5.0" step="0.5" value="2.0">
          </div>
          <div class="form-group">
            <label>VC Target Annual Return (%): <span id="v_vc_irr">50%</span></label>
            <input type="range" class="form-range" id="c_vc_irr" min="25" max="60" step="5" value="50">
          </div>
        </div>
        <div class="calc-col">
          <div class="form-group">
            <label>Forecast Year 5 EBITDA ($M): <span id="v_vc_ebitda">6.0</span></label>
            <input type="range" class="form-range" id="c_vc_ebitda" min="4.0" max="10.0" step="0.5" value="6.0">
          </div>
          <div class="form-group">
            <label>Exit EBITDA Multiple: <span id="v_vc_m">5.0x</span></label>
            <input type="range" class="form-range" id="c_vc_m" min="4.0" max="8.0" step="0.5" value="5.0">
          </div>
        </div>
      </div>

      <div class="calc-results-box">
        <h4>Ownership & Valuation Outputs</h4>
        <div class="results-grid">
          <div class="res-item"><span class="res-label">VC Required Terminal Wealth</span><span class="res-val" id="r_vc_term">$15.19M</span></div>
          <div class="res-item highlight-res"><span class="res-label">VC Required Equity Stake %</span><span class="res-val text-danger" id="r_vc_stake">55.6%</span></div>
          <div class="res-item highlight-res"><span class="res-label">Founder Retained Stake %</span><span class="res-val text-primary" id="r_vc_founder_pct">44.4%</span></div>
          <div class="res-item"><span class="res-label">Founder Year 5 Wealth</span><span class="res-val text-success" id="r_vc_founder_val">$12.11M</span></div>
          <div class="res-item"><span class="res-label">Post-Money Valuation Today</span><span class="res-val" id="r_vc_post">$3.57M</span></div>
          <div class="res-item"><span class="res-label">Pre-Money Valuation Today</span><span class="res-val" id="r_vc_pre">$1.57M</span></div>
        </div>
      </div>
    </div>
  `;

  const compute = () => {
    const inv = parseFloat(document.getElementById('c_vc_inv').value) * 1000000;
    const irr = parseFloat(document.getElementById('c_vc_irr').value) / 100;
    const ebitda = parseFloat(document.getElementById('c_vc_ebitda').value) * 1000000;
    const m = parseFloat(document.getElementById('c_vc_m').value);

    document.getElementById('v_vc_inv').textContent = (inv / 1000000).toFixed(1);
    document.getElementById('v_vc_irr').textContent = `${Math.round(irr * 100)}%`;
    document.getElementById('v_vc_ebitda').textContent = (ebitda / 1000000).toFixed(1);
    document.getElementById('v_vc_m').textContent = `${m.toFixed(1)}x`;

    const termWealth = inv * Math.pow(1 + irr, 5);
    const yr5Ev = ebitda * m;
    const yr5Eq = yr5Ev - 2700000;

    const vcStake = Math.min(100, (termWealth / yr5Eq) * 100);
    const founderStake = Math.max(0, 100 - vcStake);
    const founderWealth = (founderStake / 100) * yr5Eq;

    const postMoney = inv / (vcStake / 100);
    const preMoney = postMoney - inv;

    document.getElementById('r_vc_term').textContent = `$${(termWealth / 1000000).toFixed(2)}M`;
    document.getElementById('r_vc_stake').textContent = `${vcStake.toFixed(1)}%`;
    document.getElementById('r_vc_founder_pct').textContent = `${founderStake.toFixed(1)}%`;
    document.getElementById('r_vc_founder_val').textContent = `$${(founderWealth / 1000000).toFixed(2)}M`;
    document.getElementById('r_vc_post').textContent = `$${(postMoney / 1000000).toFixed(2)}M`;
    document.getElementById('r_vc_pre').textContent = `$${(preMoney / 1000000).toFixed(2)}M`;
  };

  ['c_vc_inv', 'c_vc_irr', 'c_vc_ebitda', 'c_vc_m'].forEach(id => {
    document.getElementById(id).addEventListener('input', compute);
  });
  compute();
}

// Calculator 10: Wavell MBO
function renderWavellCalculator(container) {
  container.innerHTML = `
    <div class="calc-card">
      <div class="calc-desc">
        Model the 5-year Management Buyout of Wavell Glassware: senior debt, subordinated debt, and the 40% insurance equity buyout!
      </div>
      <div class="calc-grid-2">
        <div class="calc-col">
          <div class="form-group">
            <label>Annual Sales Growth (%): <span id="v_wav_g">12%</span></label>
            <input type="range" class="form-range" id="c_wav_g" min="5" max="20" step="1" value="12">
          </div>
          <div class="form-group">
            <label>Insurance Co Equity Yield (%): <span id="v_wav_yield">40%</span></label>
            <input type="range" class="form-range" id="c_wav_yield" min="20" max="50" step="5" value="40">
          </div>
        </div>
        <div class="calc-col">
          <div class="form-group">
            <label>Purchase Price: $2,000,000</label>
            <p class="text-muted">Senior Debt: $1.2M @ 13% | Sub Debt: $600k @ 16% | Mgmt Equity: $100k</p>
          </div>
        </div>
      </div>

      <div class="calc-results-box">
        <h4>Management Team Harvest</h4>
        <div class="results-grid">
          <div class="res-item"><span class="res-label">Annual Senior Debt PMT</span><span class="res-val">$341,177</span></div>
          <div class="res-item"><span class="res-label">Annual Sub Debt PMT</span><span class="res-val">$183,246</span></div>
          <div class="res-item highlight-res"><span class="res-label">Insurance Equity Buyout @ Yr 5</span><span class="res-val text-primary" id="r_wav_buyout">$537,824</span></div>
          <div class="res-item"><span class="res-label">Cumulative 5-Yr Net Cash Flow</span><span class="res-val text-success" id="r_wav_cash">$1,081,535</span></div>
          <div class="res-item highlight-res"><span class="res-label">Management MOIC on $100k</span><span class="res-val text-primary" id="r_wav_moic">32.4x</span></div>
        </div>
      </div>
    </div>
  `;

  const compute = () => {
    const g = parseFloat(document.getElementById('c_wav_g').value) / 100;
    const yld = parseFloat(document.getElementById('c_wav_yield').value) / 100;

    document.getElementById('v_wav_g').textContent = `${Math.round(g * 100)}%`;
    document.getElementById('v_wav_yield').textContent = `${Math.round(yld * 100)}%`;

    const buyout = 100000 * Math.pow(1 + yld, 5);
    const yr5Sales = 7000000 * Math.pow(1 + g, 5);
    const yr5Pat = (yr5Sales * 0.092857 - 64526) * 0.60;
    const firmVal = yr5Pat * 5.0;
    const moic = firmVal / 100000;

    document.getElementById('r_wav_buyout').textContent = `$${Math.round(buyout).toLocaleString()}`;
    document.getElementById('r_wav_moic').textContent = `${moic.toFixed(1)}x`;
  };

  ['c_wav_g', 'c_wav_yield'].forEach(id => {
    document.getElementById(id).addEventListener('input', compute);
  });
  compute();
}

// -------------------------------------------------------------
// Other Tabs: Theory in Practice, Formulas, Glossary, Quiz, Audit
// -------------------------------------------------------------
function renderTheoryInPractice() {
  const container = document.getElementById('tip-matrix-container');
  if (!container) return;

  container.innerHTML = COURSE_DATA.theoryInPractice.map((item, idx) => `
    <div class="tip-card">
      <div class="tip-header">
        <span class="badge badge-primary">Link ${idx + 1}</span>
        <span class="tip-module">${item.theoryModule}</span>
      </div>
      <h4>${item.concept}</h4>
      <div class="tip-case-badge"><i class="icon-briefcase"></i> Applied in: <strong>${item.caseStudy}</strong></div>
      <p class="tip-desc">${item.howApplied}</p>
    </div>
  `).join('');
}

function renderFormulaBook() {
  const container = document.getElementById('formula-list-container');
  if (!container) return;

  container.innerHTML = COURSE_DATA.formulaBook.map((f, idx) => `
    <div class="formula-card" data-category="${f.category}">
      <div class="formula-card-header">
        <span class="badge badge-purple">${f.category}</span>
        <h4>${f.name}</h4>
      </div>
      <div class="formula-math-display">
        \\[ ${f.latex} \\]
      </div>
      <div class="formula-variables">
        <strong>Variables:</strong>
        <ul>${f.variables.map(v => `<li><code>${v.name}</code>: ${v.desc}</li>`).join('')}</ul>
      </div>
      <div class="formula-usage">
        <strong>When & Why to Use:</strong> ${f.whenToUse}
      </div>
      <div class="formula-example">
        <strong>Worked Example:</strong> ${f.example}
      </div>
    </div>
  `).join('');
}

function renderGlossary() {
  const container = document.getElementById('glossary-grid-container');
  const searchInput = document.getElementById('glossary-search-input');
  if (!container) return;

  const renderFiltered = (filterText) => {
    const q = (filterText || '').toLowerCase().trim();
    const filtered = COURSE_DATA.glossaryTerms.filter(t => 
      t.term.toLowerCase().includes(q) || t.definition.toLowerCase().includes(q) || t.category.toLowerCase().includes(q)
    );

    if (filtered.length === 0) {
      container.innerHTML = '<div class="empty-state">No matching glossary terms found.</div>';
      return;
    }

    container.innerHTML = filtered.map(t => `
      <div class="glossary-card" id="term-${t.term.replace(/\s+/g, '-').toLowerCase()}">
        <div class="glossary-header">
          <h4>${t.term}</h4>
          <span class="badge badge-info">${t.category}</span>
        </div>
        <div class="glossary-def">
          <strong>Definition:</strong> ${t.definition}
        </div>
        <div class="glossary-why">
          <strong>Why It Is Used:</strong> ${t.whyUsed}
        </div>
        <div class="glossary-eg">
          <strong>Real-World Example:</strong> ${t.example}
        </div>
        <div class="glossary-context">
          <small><i class="icon-link"></i> ${t.courseContext}</small>
        </div>
      </div>
    `).join('');
  };

  if (searchInput) {
    searchInput.addEventListener('input', (e) => {
      renderFiltered(e.target.value);
    });
  }
  renderFiltered('');
}

function highlightGlossaryTerm(term) {
  const id = `term-${term.replace(/\s+/g, '-').toLowerCase()}`;
  const el = document.getElementById(id);
  if (el) {
    el.scrollIntoView({ behavior: 'smooth', block: 'center' });
    el.classList.add('highlight-pulse');
    setTimeout(() => el.classList.remove('highlight-pulse'), 3000);
  }
}

function renderRevisionRecap() {
  const container = document.getElementById('recap-cards-container');
  if (!container) return;

  container.innerHTML = COURSE_DATA.revisionRecap.map(r => `
    <div class="recap-card">
      <div class="recap-header">
        <h4><i class="icon-bookmark"></i> ${r.title}</h4>
      </div>
      <ul class="recap-list">
        ${r.points.map(p => `<li>${p}</li>`).join('')}
      </ul>
    </div>
  `).join('');
}

function renderQuiz() {
  const container = document.getElementById('quiz-questions-container');
  if (!container) return;

  container.innerHTML = COURSE_DATA.quizQuestions.map((q, qIdx) => `
    <div class="quiz-question-card" id="quiz-card-${q.id}">
      <div class="quiz-q-header">
        <span class="badge ${q.type === 'numerical' ? 'badge-warning' : 'badge-primary'}">${q.type.toUpperCase()}</span>
        <span class="quiz-cat">${q.category}</span>
        <span class="quiz-q-num">Question ${qIdx + 1} of ${COURSE_DATA.quizQuestions.length}</span>
      </div>
      <div class="quiz-q-text">${q.question}</div>
      <div class="quiz-options-list">
        ${q.options.map((opt, optIdx) => `
          <label class="quiz-option-label" data-qid="${q.id}" data-opt="${optIdx}">
            <input type="radio" name="opt-${q.id}" value="${optIdx}" onchange="gradeQuizQuestion('${q.id}', ${optIdx})">
            <span class="opt-indicator">${String.fromCharCode(65 + optIdx)}</span>
            <span class="opt-text">${opt}</span>
          </label>
        `).join('')}
      </div>
      <div class="quiz-feedback-box" id="feedback-${q.id}" style="display: none;">
        <div class="feedback-banner"></div>
        <div class="feedback-exp"></div>
        <div class="feedback-why-wrong"></div>
      </div>
    </div>
  `).join('');
}

function gradeQuizQuestion(qId, selectedIdx) {
  const q = COURSE_DATA.quizQuestions.find(item => item.id === qId);
  if (!q) return;

  AppState.quizAnswers[qId] = selectedIdx;
  const feedbackBox = document.getElementById(`feedback-${qId}`);
  if (!feedbackBox) return;

  const isCorrect = selectedIdx === q.correctIndex;
  feedbackBox.style.display = 'block';

  const banner = feedbackBox.querySelector('.feedback-banner');
  const exp = feedbackBox.querySelector('.feedback-exp');
  const whyWrong = feedbackBox.querySelector('.feedback-why-wrong');

  if (isCorrect) {
    banner.className = 'feedback-banner correct';
    banner.innerHTML = '<i class="icon-check-circle"></i> Correct Answer!';
  } else {
    banner.className = 'feedback-banner incorrect';
    banner.innerHTML = `<i class="icon-x-circle"></i> Incorrect. Correct option is: <strong>${String.fromCharCode(65 + q.correctIndex)}</strong>`;
  }

  exp.innerHTML = `<strong>Explanation:</strong> ${q.explanation}`;
  whyWrong.innerHTML = `<strong>Why Other Options are False:</strong> ${q.whyOthersWrong}`;

  // Update option styling
  const card = document.getElementById(`quiz-card-${qId}`);
  card.querySelectorAll('.quiz-option-label').forEach((lbl, idx) => {
    lbl.classList.remove('is-correct', 'is-wrong');
    if (idx === q.correctIndex) {
      lbl.classList.add('is-correct');
    } else if (idx === selectedIdx && !isCorrect) {
      lbl.classList.add('is-wrong');
    }
  });

  updateQuizScore();
}

function updateQuizScore() {
  let score = 0;
  const total = COURSE_DATA.quizQuestions.length;
  Object.keys(AppState.quizAnswers).forEach(qId => {
    const q = COURSE_DATA.quizQuestions.find(item => item.id === qId);
    if (q && AppState.quizAnswers[qId] === q.correctIndex) {
      score++;
    }
  });

  const scoreBanner = document.getElementById('quiz-score-banner');
  if (scoreBanner) {
    scoreBanner.textContent = `Score: ${score} / ${total} (${Math.round((score / total) * 100)}%)`;
  }
}

function renderSourceChecklist() {
  const container = document.getElementById('audit-table-body');
  if (!container) return;

  container.innerHTML = COURSE_DATA.sourceChecklist.map((item, idx) => `
    <tr>
      <td>${idx + 1}</td>
      <td><code>${item.filename}</code></td>
      <td><span class="badge badge-info">${item.type}</span></td>
      <td><span class="badge badge-success">${item.status}</span></td>
      <td>${item.mappedTo}</td>
    </tr>
  `).join('');
}

// LaTeX / KaTeX rendering helper
function renderMathJaxOrKaTeX() {
  if (window.renderMathInElement) {
    try {
      renderMathInElement(document.body, {
        delimiters: [
          {left: '$$', right: '$$', display: true},
          {left: '\\[', right: '\\]', display: true},
          {left: '$', right: '$', display: false},
          {left: '\\(', right: '\\)', display: false}
        ],
        throwOnError: false
      });
    } catch (e) {
      console.warn('KaTeX render warning:', e);
    }
  }
}
"""

os.makedirs("js", exist_ok=True)
with open(os.path.join("js", "app.js"), "w", encoding="utf-8") as f:
    f.write(js_code)
print("app.js updated successfully!")
