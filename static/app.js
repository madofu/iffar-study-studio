import { applyHighlightsToArticle, extractSelectionContext } from "./highlighter.js";
import { escapeHtml, renderMarkdown } from "./markdown.js";
import { dataClient, setUnauthorizedHandler } from "./storage.js";

/* ==========================================================================
   IFFar Study Studio — Vibrant Block Dashboard & Full-Width Reader App
   ========================================================================== */

const ICONS = {
  play: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polygon points="6 3 20 12 6 21 6 3"/></svg>`,
  pause: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="4" width="4" height="16"/><rect x="14" y="4" width="4" height="16"/></svg>`,
  check: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="20 6 9 17 4 12"/></svg>`,
  reset: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/></svg>`,
  plus: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>`,
  alert: `<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>`,
  star: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>`,
  starFilled: `<svg viewBox="0 0 24 24" fill="currentColor" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>`,
  strike: `<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 4H9a3 3 0 0 0-2.83 4"/><path d="M14 12a4 4 0 0 1 0 8H6"/><line x1="4" y1="12" x2="20" y2="12"/></svg>`,
  download: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>`,
  upload: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>`,
  trash: `<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="3 6 5 6 21 6"/><path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"/><path d="M10 11v6M14 11v6"/></svg>`,
  flag: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><line x1="4" y1="22" x2="4" y2="15"/></svg>`,
  timer: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2 2"/><path d="M9 2h6"/></svg>`,
  book: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>`,
  arrowRight: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>`,
  arrowLeft: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5"/><path d="m12 19-7-7 7-7"/></svg>`,
  sun: `<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>`,
  moon: `<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>`,
  chevronRight: `<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg>`,
  lightbulb: `<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/></svg>`,
  highlighter: `<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 11-6 6v3h9l3-3"/><path d="m22 12-4.6 4.6a2 2 0 0 1-2.8 0l-5.2-5.2a2 2 0 0 1 0-2.8L14 4"/></svg>`,
  sparkles: `<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2L12 3z"/></svg>`,
  globe: `<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>`,
};

const VIEW_TITLES = {
  dashboard: "Painel Inicial",
  apostilas: "Apostilas do Edital",
  questoes: "Banco de Questões FUNDATEC",
  simulado: "Simulado Oficial IFFar",
  plano: "Plano de 6 Semanas e Histórico",
};

const DISC_LABELS = {
  ti: "TI / Python",
  legislacao: "Legislação",
  portugues: "Português",
};

const STATUS_LABELS = {
  pending: "Não iniciado",
  in_progress: "Em estudo",
  completed: "Concluído",
  reviewed: "Revisado",
};

const state = {
  user: null,
  view: "dashboard",
  bootstrap: null,
  accountTab: "users",
  adminUsers: [],
  pendingHighlight: null,
  editingHighlightId: null,
  timer: {
    mode: "livre",
    running: false,
    elapsedSeconds: 0,
    discipline: "ti",
    moduleId: "",
    intervalId: null,
  },
  reader: {
    mode: "catalog", // "catalog" (blocos visuais) | "article" (leitura largura total)
    filterDiscipline: "all",
    searchQuery: "",
    selectedModuleId: null,
    moduleDetail: null,
    loading: false,
  },
  qbank: {
    discipline: "all",
    moduleId: "all",
    difficulty: "all",
    status: "all",
    searchQuery: "",
    items: [],
    currentIndex: 0,
    selectedOption: null,
    feedback: null,
    eliminated: new Set(),
    loading: false,
  },
  simulado: {
    active: false,
    kind: "completo",
    questions: [],
    currentIndex: 0,
    answers: {},
    flagged: new Set(),
    eliminatedByQ: {},
    durationLimit: 210 * 60,
    elapsedSeconds: 0,
    intervalId: null,
    lastResult: null,
    reviewFilter: "all",
  },
};

/* -------------------- Utilities -------------------- */

function formatHMS(totalSeconds) {
  const s = Math.max(0, Math.floor(totalSeconds));
  const hrs = Math.floor(s / 3600);
  const mins = Math.floor((s % 3600) / 60);
  const secs = s % 60;
  return [hrs, mins, secs].map((n) => String(n).padStart(2, "0")).join(":");
}

function formatMinutesHuman(mins) {
  const m = Math.round(mins || 0);
  if (m < 60) return `${m} min`;
  const h = Math.floor(m / 60);
  const rem = m % 60;
  return rem ? `${h}h ${rem}min` : `${h}h`;
}

function showToast(msg) {
  const stack = document.getElementById("toastStack");
  const el = document.createElement("div");
  el.className = "toast";
  el.textContent = msg;
  stack.appendChild(el);
  setTimeout(() => el.remove(), 3400);
}

function applyTheme(theme) {
  const isDark = theme === "dark";
  document.documentElement.setAttribute("data-theme", isDark ? "dark" : "light");
  const label = document.getElementById("themeLabel");
  const icon = document.getElementById("themeIcon");
  if (label) label.textContent = isDark ? "Modo claro" : "Modo escuro";
  if (icon) icon.innerHTML = isDark ? ICONS.sun : ICONS.moon;
  const loginLabel = document.getElementById("loginThemeLabel");
  const loginIcon = document.getElementById("loginThemeIcon");
  if (loginLabel) loginLabel.textContent = isDark ? "Modo claro" : "Modo escuro";
  if (loginIcon) loginIcon.innerHTML = isDark ? ICONS.sun : ICONS.moon;
}

function getInitials(name) {
  const parts = String(name || "US").trim().split(/\s+/).filter(Boolean);
  if (parts.length >= 2) return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase();
  return String(name || "US").slice(0, 2).toUpperCase();
}

function syncUserBadge() {
  const u = state.user;
  if (!u) return;
  const av = document.getElementById("sidebarUserAvatar");
  const nm = document.getElementById("sidebarUserName");
  const rl = document.getElementById("sidebarUserRole");
  const accLbl = document.getElementById("btnAccountLabel");
  if (av) av.textContent = getInitials(u.display_name || u.username);
  if (nm) nm.textContent = u.display_name || u.username;
  if (rl) rl.textContent = u.role === "admin" ? "Administrador" : "Estudante";
  if (accLbl) accLbl.textContent = u.role === "admin" ? "Usuários" : "Minha senha";
}

function showLoginScreen() {
  cleanupSectionObserver();
  hideHighlightBars();
  pauseStudyTimer();
  state.user = null;
  state.bootstrap = null;
  document.getElementById("appShell").classList.add("hidden");
  document.getElementById("loginScreen").classList.remove("hidden");
  const err = document.getElementById("loginError");
  if (err) {
    err.classList.add("hidden");
    err.textContent = "";
  }
  const passEl = document.getElementById("loginPassword");
  if (passEl) passEl.value = "";
  document.getElementById("loginUsername")?.focus();
}

function showAppShell() {
  document.getElementById("loginScreen").classList.add("hidden");
  document.getElementById("appShell").classList.remove("hidden");
  syncUserBadge();
}

function applyReaderFontSize(px) {
  document.documentElement.style.setProperty("--reader-font-size", `${px}px`);
}

function persistTimerDraft() {
  try {
    sessionStorage.setItem(
      "iffar_timer_draft",
      JSON.stringify({
        mode: state.timer.mode,
        elapsedSeconds: state.timer.elapsedSeconds,
        discipline: state.timer.discipline,
        moduleId: state.timer.moduleId,
      })
    );
  } catch (_) {}
}

function restoreTimerDraft() {
  try {
    const raw = sessionStorage.getItem("iffar_timer_draft");
    if (!raw) return;
    const data = JSON.parse(raw);
    if (data && typeof data.elapsedSeconds === "number" && data.elapsedSeconds > 0) {
      state.timer.mode = data.mode || "livre";
      state.timer.elapsedSeconds = data.elapsedSeconds;
      state.timer.discipline = data.discipline || "ti";
      state.timer.moduleId = data.moduleId || "";
    }
  } catch (_) {}
}

function getTimerDisplaySeconds() {
  if (state.timer.mode === "pomodoro50") return Math.max(0, 50 * 60 - state.timer.elapsedSeconds);
  if (state.timer.mode === "pomodoro25") return Math.max(0, 25 * 60 - state.timer.elapsedSeconds);
  return state.timer.elapsedSeconds;
}

/* -------------------- Chrome & Timer -------------------- */

function syncChrome() {
  if (!state.bootstrap) return;
  const an = state.bootstrap.analytics;

  document.getElementById("sidebarCountdown").textContent = `${an.days_remaining} dias`;
  document.getElementById("navBadgeModules").textContent = `${an.modules.completed}/${an.modules.total}`;
  document.getElementById("navBadgeQuestions").textContent = String(an.questions.total);
  document.getElementById("topbarDailyText").textContent =
    `${Math.round(an.today_minutes)} / ${an.daily_goal_minutes} min`;

  const title =
    state.view === "apostilas" && state.reader.mode === "article" && state.reader.moduleDetail
      ? state.reader.moduleDetail.title
      : VIEW_TITLES[state.view] || "IFFar Study Studio";
  document.getElementById("topbarTitle").textContent = title;

  document.querySelectorAll(".nav-btn").forEach((btn) => {
    const active = btn.dataset.view === state.view;
    btn.classList.toggle("active", active);
    if (active) btn.setAttribute("aria-current", "page");
    else btn.removeAttribute("aria-current");
  });

  syncMiniTimer();
}

function syncMiniTimer() {
  const mini = document.getElementById("miniTimer");
  const showMini = (state.timer.running || state.timer.elapsedSeconds > 0) && state.view !== "dashboard";
  mini.classList.toggle("hidden", !showMini);
  if (!showMini) return;

  document.getElementById("miniTimerTime").textContent = formatHMS(getTimerDisplaySeconds());
  document.getElementById("miniTimerDot").classList.toggle("pulsing", state.timer.running);
  document.getElementById("miniTimerToggle").textContent = state.timer.running ? "Pausar" : "Retomar";
}

function tickStudyTimer() {
  state.timer.elapsedSeconds += 1;
  persistTimerDraft();

  const targetSec =
    state.timer.mode === "pomodoro50" ? 50 * 60 : state.timer.mode === "pomodoro25" ? 25 * 60 : 0;

  if (targetSec > 0 && state.timer.elapsedSeconds === targetSec) {
    pauseStudyTimer();
    showToast("Bloco concluído. Salve sua sessão e faça uma pausa curta.");
  }

  const clockEl = document.getElementById("dashTimerClock");
  if (clockEl) clockEl.textContent = formatHMS(getTimerDisplaySeconds());
  syncMiniTimer();
}

function startStudyTimer() {
  if (state.timer.running) return;
  state.timer.running = true;
  state.timer.intervalId = setInterval(tickStudyTimer, 1000);
  syncMiniTimer();
  if (state.view === "dashboard") renderView();
}

function pauseStudyTimer() {
  if (!state.timer.running) return;
  state.timer.running = false;
  clearInterval(state.timer.intervalId);
  state.timer.intervalId = null;
  persistTimerDraft();
  syncMiniTimer();
  if (state.view === "dashboard") renderView();
}

function resetStudyTimer() {
  pauseStudyTimer();
  state.timer.elapsedSeconds = 0;
  persistTimerDraft();
  syncMiniTimer();
  if (state.view === "dashboard") renderView();
}

async function saveStudyTimerSession() {
  const secs = state.timer.elapsedSeconds;
  if (secs < 10) {
    showToast("Registre pelo menos 10 segundos no cronômetro antes de salvar.");
    return;
  }
  pauseStudyTimer();
  try {
    const res = await dataClient.createSession({
      discipline: state.timer.discipline,
      module_id: state.timer.moduleId || "",
      duration_seconds: secs,
      mode: state.timer.mode,
      notes: "",
    });
    state.timer.elapsedSeconds = 0;
    persistTimerDraft();
    state.bootstrap.analytics = res.analytics;
    state.bootstrap.recent_sessions.unshift(res.session);
    syncChrome();
    showToast(`Sessão salva (+${Math.max(1, Math.round(secs / 60))} min em ${DISC_LABELS[state.timer.discipline]}).`);
    renderView();
  } catch (err) {
    showToast(`Não foi possível salvar a sessão: ${err.message}`);
  }
}

/* -------------------- Bootstrap & Navigation -------------------- */

async function loadBootstrap() {
  try {
    const data = await dataClient.getBootstrap();
    state.bootstrap = data;
    if (data.user) state.user = data.user;
    showAppShell();
    applyTheme(data.analytics.settings.theme);
    applyReaderFontSize(data.analytics.settings.reader_font_size || 16.5);
    syncChrome();
    renderView();
  } catch (err) {
    if (err.status === 401) {
      showLoginScreen();
      return;
    }
    const main = document.getElementById("mainContent");
    main.innerHTML = `
      <div class="error-banner" role="alert">
        <div>
          <strong>Falha ao conectar ao servidor.</strong>
          <div style="margin-top:4px;font-size:0.88rem;">${escapeHtml(err.message)}</div>
        </div>
        <button type="button" id="btnRetryBootstrap" class="btn btn-sm">Tentar novamente</button>
      </div>
    `;
    document.getElementById("btnRetryBootstrap")?.addEventListener("click", loadBootstrap);
  }
}

async function initAuthAndBoot() {
  applyTheme(localStorage.getItem("iffar_login_theme") || "dark");
  try {
    const me = await dataClient.getAuthMe();
    if (!me || !me.authenticated || !me.user) {
      showLoginScreen();
      return;
    }
    state.user = me.user;
    showAppShell();
    await loadBootstrap();
  } catch (_) {
    showLoginScreen();
  }
}

let _sectionObserver = null;
let _activitySaveTimer = null;

function cleanupSectionObserver() {
  if (_sectionObserver) {
    _sectionObserver.disconnect();
    _sectionObserver = null;
  }
  if (_activitySaveTimer) {
    clearTimeout(_activitySaveTimer);
    _activitySaveTimer = null;
  }
}

function saveLastActivity(activity, { debounceMs = 0 } = {}) {
  if (!activity || !state.bootstrap) return;
  const payload = {
    ...activity,
    updated_at: new Date().toISOString().slice(0, 19),
  };
  state.bootstrap.analytics.settings.last_activity = payload;

  const commit = () => {
    dataClient.patchSettings({ last_activity: payload }).catch(() => {});
  };

  if (debounceMs > 0) {
    clearTimeout(_activitySaveTimer);
    _activitySaveTimer = setTimeout(commit, debounceMs);
  } else {
    clearTimeout(_activitySaveTimer);
    commit();
  }
}

function resolveResumeTarget(lastActivity, modules) {
  if (lastActivity && lastActivity.type === "module" && lastActivity.module_id) {
    const mod = modules.find((m) => m.id === lastActivity.module_id);
    if (mod) {
      const secPart = lastActivity.section_heading ? ` · ${lastActivity.section_heading}` : "";
      return {
        hasHistory: true,
        summary: `Último ponto: ${mod.title}${secPart}`,
        run: () => openApostilaFullPage(mod.id, lastActivity.section_id || null),
      };
    }
  }

  if (lastActivity && lastActivity.type === "questions") {
    const discLabel = DISC_LABELS[lastActivity.discipline] || "Todas as disciplinas";
    const topicPart = lastActivity.topic ? ` (${lastActivity.topic})` : "";
    return {
      hasHistory: true,
      summary: `Último ponto: Questões — ${discLabel}${topicPart}`,
      run: async () => {
        state.qbank.discipline = lastActivity.discipline || "all";
        state.qbank.moduleId = lastActivity.module_id || "all";
        state.qbank.status = "all";
        state.qbank.difficulty = "all";
        state.qbank.searchQuery = "";
        state.qbank.items = [];
        await navigateTo("questoes");
        if (lastActivity.question_id && state.qbank.items.length > 0) {
          const idx = state.qbank.items.findIndex((item) => item.id === lastActivity.question_id);
          if (idx >= 0) {
            const nextIdx = idx + 1 < state.qbank.items.length ? idx + 1 : idx;
            state.qbank.currentIndex = nextIdx;
            renderView();
          }
        }
      },
    };
  }

  if (lastActivity && lastActivity.type === "simulado") {
    return {
      hasHistory: true,
      summary: "Último ponto: Simulado Oficial FUNDATEC",
      run: () => navigateTo("simulado"),
    };
  }

  const fallbackMod =
    modules.find((m) => m.status === "in_progress") ||
    modules.find((m) => m.status === "pending") ||
    modules[0];

  return {
    hasHistory: false,
    summary: fallbackMod
      ? `Próximo passo recomendado: ${fallbackMod.title}`
      : "Comece sua preparação pelas apostilas do edital",
    run: () => {
      if (fallbackMod) openApostilaFullPage(fallbackMod.id);
      else navigateTo("apostilas");
    },
  };
}

async function navigateTo(view, opts = {}) {
  cleanupSectionObserver();
  state.view = view;
  closeMobileDrawer();
  if (view === "apostilas" && !opts.keepReaderMode) {
    state.reader.mode = "catalog";
  }
  syncChrome();
  window.scrollTo({ top: 0, behavior: "instant" });

  if (view === "questoes" && state.qbank.items.length === 0) {
    await fetchQuestions();
    return;
  }
  renderView();
  document.getElementById("mainContent")?.focus({ preventScroll: true });
}

async function openApostilaFullPage(moduleId, targetSectionId = null) {
  cleanupSectionObserver();
  state.view = "apostilas";
  state.reader.mode = "article";
  state.reader.selectedModuleId = moduleId;
  state.reader.loading = true;
  closeMobileDrawer();
  syncChrome();
  window.scrollTo({ top: 0, behavior: "instant" });
  renderView();

  try {
    state.reader.moduleDetail = await dataClient.getModuleDetail(moduleId);
  } catch (err) {
    showToast(`Erro ao carregar apostila: ${err.message}`);
  } finally {
    state.reader.loading = false;
    syncChrome();
    renderView();

    const detail = state.reader.moduleDetail;
    if (detail) {
      const targetSec =
        (targetSectionId && detail.sections.find((s) => s.id === targetSectionId)) ||
        detail.sections[0] ||
        null;

      saveLastActivity({
        type: "module",
        module_id: detail.id,
        module_title: detail.title,
        discipline: detail.discipline,
        section_id: targetSec ? targetSec.id : "",
        section_heading: targetSec ? targetSec.heading : "",
      });

      if (targetSectionId) {
        requestAnimationFrame(() => {
          const secEl = document.getElementById(`sec-${targetSectionId}`);
          if (secEl) {
            secEl.scrollIntoView({ behavior: "smooth", block: "start" });
            secEl.classList.add("section-resumed");
            setTimeout(() => secEl.classList.remove("section-resumed"), 1800);
          } else {
            window.scrollTo({ top: 0, behavior: "instant" });
          }
        });
      } else {
        window.scrollTo({ top: 0, behavior: "instant" });
      }
    }
  }
}

function renderView() {
  if (!state.bootstrap) return;
  const main = document.getElementById("mainContent");
  if (state.view === "dashboard") renderDashboard(main);
  else if (state.view === "apostilas") renderApostilas(main);
  else if (state.view === "questoes") renderQuestoes(main);
  else if (state.view === "simulado") renderSimulado(main);
  else if (state.view === "plano") renderPlano(main);
}

/* ==========================================================================
   VIEW 1: DASHBOARD EM BLOCOS COLORIDOS + MAPA COMPLETO DE APOSTILAS
   ========================================================================== */

function build14DayChartSvg(days, goalMinutes) {
  const maxVal = Math.max(goalMinutes * 1.15, ...days.map((d) => d.minutes), 60);
  const w = 640;
  const h = 210;
  const padL = 44;
  const padR = 14;
  const padT = 18;
  const padB = 32;
  const plotW = w - padL - padR;
  const plotH = h - padT - padB;
  const step = plotW / days.length;
  const barW = Math.min(28, step * 0.6);

  const yFor = (val) => padT + plotH - (val / maxVal) * plotH;
  const goalY = yFor(goalMinutes);

  const yTicks = [0, Math.round(goalMinutes / 2), goalMinutes];
  if (maxVal > goalMinutes * 1.25) yTicks.push(Math.round(maxVal));

  let gridLines = "";
  yTicks.forEach((v) => {
    const y = yFor(v);
    gridLines += `<line x1="${padL}" y1="${y}" x2="${w - padR}" y2="${y}" stroke="var(--border)" stroke-width="1" />`;
    gridLines += `<text x="${padL - 8}" y="${y + 4}" text-anchor="end" fill="var(--text-muted)" font-size="11" font-weight="600" font-family="var(--font-mono)">${v}m</text>`;
  });

  let bars = "";
  days.forEach((d, idx) => {
    const x = padL + idx * step + (step - barW) / 2;
    const bh = Math.max(d.minutes > 0 ? 5 : 0, (d.minutes / maxVal) * plotH);
    const y = padT + plotH - bh;
    const fill = d.goal_met ? "var(--primary)" : d.minutes > 0 ? "var(--ti-solid)" : "var(--surface-subtle)";
    bars += `
      <g>
        <title>${d.label}: ${Math.round(d.minutes)} min ${d.goal_met ? "(Meta batida)" : ""}</title>
        <rect x="${x}" y="${y}" width="${barW}" height="${bh}" rx="5" fill="${fill}" />
        <text x="${x + barW / 2}" y="${h - 10}" text-anchor="middle" fill="var(--text-muted)" font-size="10.5" font-weight="600" font-family="var(--font-mono)">${d.label}</text>
      </g>
    `;
  });

  return `
    <svg viewBox="0 0 ${w} ${h}" width="100%" height="210" role="img" aria-label="Gráfico de minutos estudados nos últimos 14 dias">
      ${gridLines}
      <line x1="${padL}" y1="${goalY}" x2="${w - padR}" y2="${goalY}" stroke="var(--warning)" stroke-width="1.8" stroke-dasharray="5 4" />
      <text x="${w - padR}" y="${Math.max(12, goalY - 6)}" text-anchor="end" fill="var(--warning)" font-size="11" font-weight="700">Meta ${goalMinutes} min</text>
      ${bars}
    </svg>
  `;
}

function renderDashboard(container) {
  const { analytics: an, modules, exam } = state.bootstrap;
  const remainingToday = Math.max(0, Math.round(an.daily_goal_minutes - an.today_minutes));
  const resumeTarget = resolveResumeTarget(an.settings.last_activity, modules);
  const filteredModsForTimer = modules.filter((m) => m.discipline === state.timer.discipline);
  const urgentToday = new Date().toISOString().slice(0, 10);

  const grouped = {
    ti: modules.filter((m) => m.discipline === "ti"),
    legislacao: modules.filter((m) => m.discipline === "legislacao"),
    portugues: modules.filter((m) => m.discipline === "portugues"),
  };

  container.innerHTML = `
    <!-- Faixa Hero Colorida -->
    <section class="hero-banner" aria-label="Resumo do concurso e meta de hoje">
      <div>
        <h2>Concurso IFFar 2026 — Analista de TI (Desenvolvedor Python)</h2>
        <p>Faltam <strong>${an.days_remaining} dias</strong> para a prova em 31/01/2027 (manhã, Santa Maria/RS). ${escapeHtml(resumeTarget.summary)}.</p>
        <div class="hero-cta-row">
          <button type="button" id="btnHeroContinue" class="btn btn-hero">
            ${ICONS.play}
            <span>Continuar de onde parei</span>
          </button>
        </div>
      </div>

      <div class="hero-goal-side">
        <div class="hero-goal-numbers">
          <span style="font-size:0.86rem;font-weight:700;color:var(--hero-sub);">Meta diária de estudo</span>
          <span class="hero-goal-big">${Math.round(an.today_minutes)} / ${an.daily_goal_minutes} min</span>
        </div>
        <div class="hero-progress-track" role="progressbar" aria-valuenow="${an.today_progress_pct}" aria-valuemin="0" aria-valuemax="100">
          <div class="hero-progress-fill" style="width:${an.today_progress_pct}%"></div>
        </div>
        <div style="display:flex;justify-content:space-between;font-size:0.82rem;font-weight:600;color:var(--hero-sub);">
          <span>${an.today_progress_pct}% concluído hoje</span>
          <span>${remainingToday === 0 ? "Meta batida!" : `Faltam ${formatMinutesHuman(remainingToday)}`}</span>
        </div>
      </div>
    </section>

    <!-- 4 Blocos KPI Coloridos -->
    <section class="kpi-blocks-grid" aria-label="Indicadores principais">
      <div class="kpi-block tone-emerald">
        <div class="kpi-block-head">
          <span>Estudo acumulado</span>
          <span>Sequência: ${an.streak_days}d</span>
        </div>
        <div class="kpi-block-value">${formatMinutesHuman(an.total_study_minutes)}</div>
        <div class="kpi-block-foot">
          <span>Hoje: ${Math.round(an.today_minutes)} min</span>
          <button type="button" id="btnKpiManual" class="btn btn-sm" style="min-height:30px;padding:4px 10px;font-size:0.78rem;">+ Manual</button>
        </div>
      </div>

      <div class="kpi-block tone-ti">
        <div class="kpi-block-head">
          <span>Apostilas do edital</span>
          <span>${an.modules.pct}%</span>
        </div>
        <div class="kpi-block-value">${an.modules.completed} / ${an.modules.total}</div>
        <div class="kpi-block-foot">
          <span>${an.modules.reviewed} revisadas</span>
          <span>100% do Anexo IX e X</span>
        </div>
      </div>

      <div class="kpi-block tone-pt">
        <div class="kpi-block-head">
          <span>Questões FUNDATEC</span>
          <span>Meta: 84%+</span>
        </div>
        <div class="kpi-block-value">${an.questions.answered ? `${an.questions.accuracy_pct}%` : "0%"}</div>
        <div class="kpi-block-foot">
          <span>${an.questions.correct} acertos de ${an.questions.answered}</span>
          <span>${an.questions.total} no banco</span>
        </div>
      </div>

      <div class="kpi-block tone-leg">
        <div class="kpi-block-head">
          <span>Caderno de erros</span>
          <span>Revisão ativa</span>
        </div>
        <div class="kpi-block-value">${an.questions.error_notebook}</div>
        <div class="kpi-block-foot">
          <span>${an.questions.error_notebook > 0 ? "Questões para refazer" : "Nenhum erro pendente"}</span>
          ${an.questions.error_notebook > 0 ? `<button type="button" id="btnJumpErrors" class="btn btn-sm" style="min-height:30px;padding:4px 10px;font-size:0.78rem;">Revisar</button>` : ""}
        </div>
      </div>
    </section>

    <!-- MAPA VISUAL EM BLOCOS DAS 18 APOSTILAS (CLIQUE DIRETO PARA ABRIR AMPLIADA!) -->
    <section aria-label="Mapa de apostilas por disciplina">
      <div class="section-bar" style="margin-bottom: var(--sp-4);">
        <div>
          <h2>Mapa de Conteúdos e Apostilas do Edital</h2>
          <p class="panel-sub">Clique em qualquer apostila abaixo para abrir o material completo ocupando toda a página.</p>
        </div>
        <button type="button" id="btnSeeAllCatalog" class="btn btn-sm">Ver catálogo em grade</button>
      </div>

      <div class="edital-blocks-grid">
        ${["ti", "legislacao", "portugues"]
          .map((disc) => {
            const list = grouped[disc];
            const meta = state.bootstrap.disciplines[disc];
            const ds = an.discipline_stats[disc];
            const doneCount = list.filter((m) => m.status === "completed" || m.status === "reviewed").length;
            const pct = Math.round((doneCount / Math.max(1, list.length)) * 100);
            return `
              <div class="disc-block">
                <div class="disc-block-banner ${disc}">
                  <div class="disc-block-top">
                    <div class="disc-block-title">${escapeHtml(meta.name)}</div>
                    <span class="disc-block-weight">${meta.exam_questions}q · ${meta.weight_percent}%</span>
                  </div>
                  <div style="display:flex;justify-content:space-between;font-size:0.82rem;font-weight:700;">
                    <span>${doneCount}/${list.length} apostilas concluídas</span>
                    <span>Acerto: ${ds.answered ? `${ds.accuracy_pct}%` : "—"}</span>
                  </div>
                  <div class="progress-track" style="background:rgba(255,255,255,0.45);">
                    <div class="progress-fill ${disc}" style="width:${pct}%"></div>
                  </div>
                </div>

                <div class="disc-block-list">
                  ${list
                    .map(
                      (m) => `
                    <button type="button" class="disc-mod-row" data-dash-open-mod="${m.id}">
                      <div style="display:flex;align-items:flex-start;gap:10px;min-width:0;">
                        <span class="status-dot ${m.status}" style="margin-top:6px;" title="${STATUS_LABELS[m.status]}"></span>
                        <div style="min-width:0;">
                          <div class="disc-mod-name">${escapeHtml(m.title)}</div>
                          <div class="disc-mod-meta tabular">${m.sections_count} seções · ~${m.estimated_minutes} min · ${m.questions_count} questões</div>
                        </div>
                      </div>
                      <span class="disc-mod-chevron">${ICONS.chevronRight}</span>
                    </button>`
                    )
                    .join("")}
                </div>

                <div class="disc-block-footer">
                  <span style="font-size:0.82rem;font-weight:700;color:var(--text-secondary);">Tempo: ${formatMinutesHuman(ds.study_minutes)}</span>
                  <button type="button" class="btn btn-sm" data-dash-practice-disc="${disc}">Praticar questões</button>
                </div>
              </div>
            `;
          })
          .join("")}
      </div>
    </section>

    <!-- Cronômetro de Foco + Gráfico 14 Dias -->
    <section class="dash-ops-grid" aria-label="Cronômetro e consistência diária">
      <div class="panel timer-stage">
        <div class="panel-header" style="margin-bottom:0;">
          <div>
            <h2 class="panel-title">Cronômetro de Estudo</h2>
            <p class="panel-sub">Fica ativo na barra superior enquanto você lê apostilas ou faz questões.</p>
          </div>
          <div class="timer-mode-tabs" role="tablist" aria-label="Modo do cronômetro">
            <button type="button" class="mode-tab ${state.timer.mode === "livre" ? "active" : ""}" data-timer-mode="livre">Livre</button>
            <button type="button" class="mode-tab ${state.timer.mode === "pomodoro50" ? "active" : ""}" data-timer-mode="pomodoro50">Bloco 50m</button>
            <button type="button" class="mode-tab ${state.timer.mode === "pomodoro25" ? "active" : ""}" data-timer-mode="pomodoro25">Sprint 25m</button>
          </div>
        </div>

        <div class="timer-readout-row">
          <div id="dashTimerClock" class="timer-clock">${formatHMS(getTimerDisplaySeconds())}</div>
          <span class="tag ${state.timer.running ? "tag-success" : "tag-neutral"}">
            ${state.timer.running ? "Cronometrando" : state.timer.elapsedSeconds > 0 ? "Pausado" : "Pronto"}
          </span>
        </div>

        <div class="timer-controls-grid">
          <div class="field-group">
            <label class="field-label" for="selTimerDisc">Disciplina</label>
            <select id="selTimerDisc" class="field-select">
              <option value="ti" ${state.timer.discipline === "ti" ? "selected" : ""}>TI / Python (50%)</option>
              <option value="legislacao" ${state.timer.discipline === "legislacao" ? "selected" : ""}>Legislação (30%)</option>
              <option value="portugues" ${state.timer.discipline === "portugues" ? "selected" : ""}>Português (20%)</option>
            </select>
          </div>
          <div class="field-group">
            <label class="field-label" for="selTimerModule">Apostila vinculada</label>
            <select id="selTimerModule" class="field-select">
              <option value="">Estudo geral / Videoaula / Questões</option>
              ${filteredModsForTimer
                .map((m) => `<option value="${m.id}" ${state.timer.moduleId === m.id ? "selected" : ""}>${escapeHtml(m.title)}</option>`)
                .join("")}
            </select>
          </div>
        </div>

        <div class="timer-btn-row">
          <button type="button" id="btnTimerToggle" class="btn btn-primary">
            ${state.timer.running ? ICONS.pause : ICONS.play}
            <span>${state.timer.running ? "Pausar" : state.timer.elapsedSeconds > 0 ? "Retomar" : "Iniciar estudo"}</span>
          </button>
          <button type="button" id="btnTimerSave" class="btn" ${state.timer.elapsedSeconds < 10 ? "disabled" : ""}>
            ${ICONS.check}
            <span>Encerrar e salvar</span>
          </button>
          <button type="button" id="btnTimerReset" class="btn btn-ghost" ${state.timer.elapsedSeconds === 0 ? "disabled" : ""}>
            ${ICONS.reset}
            <span>Zerar</span>
          </button>
          <button type="button" id="btnOpenManual" class="btn btn-ghost" style="margin-left:auto;">
            ${ICONS.plus}
            <span>Lançar manual</span>
          </button>
        </div>
      </div>

      <div class="panel">
        <div class="panel-header">
          <div>
            <h2 class="panel-title">Consistência diária (14 dias)</h2>
            <p class="panel-sub">Meta diária de ${an.daily_goal_minutes} min marcada na linha pontilhada.</p>
          </div>
        </div>
        <div class="chart-canvas-wrap">
          ${build14DayChartSvg(an.last_14_days, an.daily_goal_minutes)}
        </div>
      </div>
    </section>

    <!-- Marcos do Edital -->
    <section class="panel" aria-label="Datas oficiais do concurso">
      <div class="panel-header" style="margin-bottom: var(--sp-3);">
        <div>
          <h2 class="panel-title">Calendário Oficial — Edital nº 406/2026</h2>
          <p class="panel-sub">Lembrete crítico: pagamento do boleto até 22/12/2026.</p>
        </div>
      </div>
      <div class="dates-strip">
        ${exam.key_dates
          .map((item) => {
            const isUrgent = item.date === "2026-12-22" && urgentToday <= "2026-12-22";
            const [y, m, d] = item.date.split("-");
            return `
              <div class="date-item ${isUrgent ? "urgent" : ""}">
                <span class="date-code">${d}/${m}/${y}${isUrgent ? " · Urgente" : ""}</span>
                <span class="date-desc">${escapeHtml(item.label)}</span>
              </div>
            `;
          })
          .join("")}
      </div>
    </section>
  `;

  // Bindings Dashboard
  document.getElementById("btnHeroContinue")?.addEventListener("click", () => {
    resumeTarget.run();
  });

  document.getElementById("btnSeeAllCatalog")?.addEventListener("click", () => navigateTo("apostilas"));
  document.getElementById("btnKpiManual")?.addEventListener("click", openManualModal);
  document.getElementById("btnOpenManual")?.addEventListener("click", openManualModal);

  document.getElementById("btnJumpErrors")?.addEventListener("click", async () => {
    state.qbank.discipline = "all";
    state.qbank.moduleId = "all";
    state.qbank.status = "wrong";
    state.qbank.items = [];
    await navigateTo("questoes");
  });

  container.querySelectorAll("[data-dash-open-mod]").forEach((btn) => {
    btn.addEventListener("click", () => openApostilaFullPage(btn.dataset.dashOpenMod));
  });

  container.querySelectorAll("[data-dash-practice-disc]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      state.qbank.discipline = btn.dataset.dashPracticeDisc;
      state.qbank.moduleId = "all";
      state.qbank.status = "all";
      state.qbank.difficulty = "all";
      state.qbank.searchQuery = "";
      state.qbank.items = [];
      await navigateTo("questoes");
    });
  });

  container.querySelectorAll("[data-timer-mode]").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.timer.mode = btn.dataset.timerMode;
      persistTimerDraft();
      renderView();
    });
  });

  document.getElementById("selTimerDisc")?.addEventListener("change", (e) => {
    state.timer.discipline = e.target.value;
    state.timer.moduleId = "";
    persistTimerDraft();
    renderView();
  });

  document.getElementById("selTimerModule")?.addEventListener("change", (e) => {
    state.timer.moduleId = e.target.value;
    persistTimerDraft();
  });

  document.getElementById("btnTimerToggle")?.addEventListener("click", () => {
    if (state.timer.running) pauseStudyTimer();
    else startStudyTimer();
  });

  document.getElementById("btnTimerSave")?.addEventListener("click", saveStudyTimerSession);
  document.getElementById("btnTimerReset")?.addEventListener("click", resetStudyTimer);
}

/* ==========================================================================
   VIEW 2: APOSTILAS — CATÁLOGO EM BLOCOS + LEITOR EM LARGURA TOTAL
   ========================================================================== */

function renderApostilas(container) {
  if (state.reader.mode === "article") {
    renderApostilaFullReader(container);
    return;
  }

  const { modules } = state.bootstrap;
  const q = state.reader.searchQuery.trim().toLowerCase();
  const filtered = modules.filter((m) => {
    if (state.reader.filterDiscipline !== "all" && m.discipline !== state.reader.filterDiscipline) return false;
    if (q && !(`${m.title} ${m.subtitle}`.toLowerCase().includes(q))) return false;
    return true;
  });

  container.innerHTML = `
    <section class="filters-bar" aria-label="Filtrar apostilas">
      <div class="disc-filter-row" role="group" aria-label="Filtrar por disciplina">
        ${[
          ["all", "Todas (18)"],
          ["ti", "TI / Python (8)"],
          ["legislacao", "Legislação (6)"],
          ["portugues", "Português (4)"],
        ]
          .map(
            ([id, label]) =>
              `<button type="button" class="chip-btn ${state.reader.filterDiscipline === id ? "active" : ""}" data-reader-disc="${id}">${label}</button>`
          )
          .join("")}
      </div>
      <input
        type="search"
        id="readerSearchInput"
        class="field-input"
        placeholder="Buscar tema ou lei nas apostilas... (/)"
        value="${escapeHtml(state.reader.searchQuery)}"
        aria-label="Buscar apostila"
      />
      <span class="tag tag-neutral tabular">${filtered.length} apostilas</span>
    </section>

    ${
      filtered.length === 0
        ? `<section class="panel empty-state">
             <h3>Nenhuma apostila encontrada</h3>
             <p>Limpe a busca ou troque o filtro de disciplina para ver todos os 18 módulos.</p>
             <button type="button" id="btnClearReaderSearch" class="btn btn-primary">Mostrar todas</button>
           </section>`
        : `<section class="catalog-grid" aria-label="Catálogo de apostilas">
             ${filtered
               .map(
                 (m) => `
               <article class="apostila-card">
                 <div class="apostila-card-top ${m.discipline}">
                   <span class="tag tag-${m.discipline}">${DISC_LABELS[m.discipline]}</span>
                   <span style="display:inline-flex;align-items:center;gap:6px;font-size:0.78rem;font-weight:700;color:var(--text-secondary);">
                     <span class="status-dot ${m.status}"></span>
                     ${STATUS_LABELS[m.status] || "Não iniciado"}
                   </span>
                 </div>
                 <div class="apostila-card-body">
                   <h3 class="apostila-card-title">${escapeHtml(m.title)}</h3>
                   <p class="apostila-card-sub">${escapeHtml(m.subtitle)}</p>
                   <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:4px;">
                     <span class="tag tag-neutral tabular">${m.sections_count} seções</span>
                     <span class="tag tag-neutral tabular">~${m.estimated_minutes} min</span>
                     <span class="tag tag-neutral tabular">${m.questions_count} questões</span>
                   </div>
                   <div class="apostila-card-foot">
                     <span class="tag ${m.priority === "Alta" ? "tag-warning" : "tag-neutral"}">Prioridade ${escapeHtml(m.priority)}</span>
                     <button type="button" class="btn btn-primary btn-sm" data-open-full-mod="${m.id}">
                       <span>Abrir apostila</span>
                       ${ICONS.arrowRight}
                     </button>
                   </div>
                 </div>
               </article>`
               )
               .join("")}
           </section>`
    }
  `;

  document.getElementById("readerSearchInput")?.addEventListener("input", (e) => {
    state.reader.searchQuery = e.target.value;
    renderView();
    const inp = document.getElementById("readerSearchInput");
    if (inp) {
      inp.focus();
      inp.setSelectionRange(inp.value.length, inp.value.length);
    }
  });

  document.getElementById("btnClearReaderSearch")?.addEventListener("click", () => {
    state.reader.searchQuery = "";
    state.reader.filterDiscipline = "all";
    renderView();
  });

  container.querySelectorAll("[data-reader-disc]").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.reader.filterDiscipline = btn.dataset.readerDisc;
      renderView();
    });
  });

  container.querySelectorAll("[data-open-full-mod]").forEach((btn) => {
    btn.addEventListener("click", () => openApostilaFullPage(btn.dataset.openFullMod));
  });
}

function hideHighlightBars() {
  document.getElementById("hlToolbar")?.classList.add("hidden");
  document.getElementById("hlEditPopover")?.classList.add("hidden");
  state.pendingHighlight = null;
  state.editingHighlightId = null;
}

function positionFloatingBar(barEl, rect) {
  barEl.classList.remove("hidden");
  const bw = barEl.offsetWidth || 210;
  const bh = barEl.offsetHeight || 42;
  let left = rect.left + rect.width / 2 - bw / 2;
  let top = rect.top - bh - 10;
  left = Math.max(12, Math.min(window.innerWidth - bw - 12, left));
  if (top < 12) top = rect.bottom + 10;
  barEl.style.left = `${Math.round(left)}px`;
  barEl.style.top = `${Math.round(top)}px`;
}

function renderApostilaFullReader(container) {
  hideHighlightBars();
  const { modules } = state.bootstrap;
  const detail = state.reader.moduleDetail;

  if (state.reader.loading || !detail) {
    container.innerHTML = `
      <section class="panel">
        <div class="skeleton-line" style="width:45%;height:30px;margin-bottom:14px;"></div>
        <div class="skeleton-line" style="width:92%;margin-bottom:10px;"></div>
        <div class="skeleton-line" style="width:78%;height:140px;"></div>
      </section>
    `;
    return;
  }

  const currentIdx = modules.findIndex((m) => m.id === detail.id);
  const prevMod = currentIdx > 0 ? modules[currentIdx - 1] : null;
  const nextMod = currentIdx >= 0 && currentIdx < modules.length - 1 ? modules[currentIdx + 1] : null;
  const readSet = new Set(detail.read_sections || []);
  const readCount = detail.sections.filter((s) => readSet.has(s.id)).length;
  const readPct = Math.round((readCount / Math.max(1, detail.sections.length)) * 100);
  const highlights = detail.highlights || [];
  const glossary = detail.glossary || [];
  const mStats = detail.module_stats || { total: detail.questions_count, answered: 0, correct: 0, wrong: 0, accuracy_pct: 0 };

  container.innerHTML = `
    <!-- Cabeçalho Colorido em Largura Total -->
    <section class="reader-full-header ${detail.discipline}" aria-label="Cabeçalho da apostila">
      <div class="reader-toolbar-row">
        <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
          <button type="button" id="btnBackToCatalog" class="btn btn-sm">
            ${ICONS.arrowLeft}
            <span>Todas as apostilas</span>
          </button>
          <span class="tag tag-${detail.discipline}">${escapeHtml(detail.discipline_label)}</span>
          <span class="tag ${detail.priority === "Alta" ? "tag-warning" : "tag-neutral"}">Prioridade ${escapeHtml(detail.priority)}</span>
          <span class="tag tag-neutral tabular">~${detail.estimated_minutes} min de leitura</span>
          <span class="hl-hint-chip" title="Selecione qualquer trecho da apostila com o mouse para grifar em 4 cores">
            ${ICONS.highlighter}
            <span>Marca-texto ativo · Selecione texto para grifar</span>
          </span>
        </div>

        <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
          <button type="button" id="btnFontMinus" class="btn btn-sm" aria-label="Diminuir fonte">A-</button>
          <button type="button" id="btnFontPlus" class="btn btn-sm" aria-label="Aumentar fonte">A+</button>
          <select id="selModStatus" class="field-select" style="min-height:36px;padding:4px 10px;font-size:0.84rem;" aria-label="Status de estudo da apostila">
            ${["pending", "in_progress", "completed", "reviewed"]
              .map((st) => `<option value="${st}" ${detail.status === st ? "selected" : ""}>${STATUS_LABELS[st]}</option>`)
              .join("")}
          </select>
          <button type="button" id="btnStartTimerMod" class="btn btn-sm">
            ${ICONS.timer}
            <span>Cronometrar</span>
          </button>
          <button type="button" id="btnPracticeMod" class="btn btn-primary btn-sm">
            <span>Praticar ${detail.questions_count} questões</span>
          </button>
        </div>
      </div>

      <div>
        <h1 class="reader-headline">${escapeHtml(detail.title)}</h1>
        <p class="reader-subtitle">${escapeHtml(detail.subtitle)}</p>
      </div>

      <div class="reader-progress-strip">
        <span class="tabular" style="font-size:0.84rem;font-weight:700;color:var(--text-secondary);">
          Leitura: <strong style="color:var(--text-primary);">${readCount}/${detail.sections.length} seções (${readPct}%)</strong>
        </span>
        <div class="reader-progress-track" role="progressbar" aria-valuenow="${readPct}" aria-valuemin="0" aria-valuemax="100">
          <div class="reader-progress-fill" style="width:${readPct}%"></div>
        </div>
        <span class="tabular" style="font-size:0.84rem;font-weight:700;color:var(--text-secondary);">
          Validação prática: <strong style="color:var(--text-primary);">${mStats.answered > 0 ? `${mStats.correct}/${mStats.answered} acertos (${mStats.accuracy_pct}%)` : `0/${mStats.total} respondidas`}</strong>
        </span>
      </div>
    </section>

    <!-- Corpo Largo (Conteúdo Principal Amplo + Sumário & Marca-Texto Lateral) -->
    <div class="reader-full-body">
      <article id="readerArticleMain" class="reader-article-main" aria-label="Texto completo da apostila">
        ${
          glossary.length > 0
            ? `<details class="glossary-panel" ${detail.discipline === "ti" ? "open" : ""}>
                 <summary class="glossary-summary">
                   <span style="display:inline-flex;align-items:center;gap:8px;">
                     ${ICONS.globe}
                     <span>Dicionário Rápido ${detail.discipline === "ti" ? "(Inglês ↔ Português)" : "(Termos-Chave em Português Claro)"}</span>
                   </span>
                   <span class="tag tag-neutral tabular">${glossary.length} termos</span>
                 </summary>
                 <div class="glossary-grid">
                   ${glossary
                     .map(
                       (g) => `
                     <div class="glossary-item">
                       <div class="glossary-term-line">
                         <span class="glossary-term">${escapeHtml(g.term)}</span>
                         <span style="color:var(--text-muted);">→</span>
                         <span class="glossary-pt">${escapeHtml(g.pt)}</span>
                       </div>
                       <div class="glossary-meaning">${escapeHtml(g.meaning)}</div>
                     </div>`
                     )
                     .join("")}
                 </div>
               </details>`
            : ""
        }

        ${detail.sections
          .map((s) => {
            const isRead = readSet.has(s.id);
            return `
          <section id="sec-${escapeHtml(s.id)}" class="editorial-section">
            <div class="sec-head-row">
              <h2>${escapeHtml(s.heading)}</h2>
              <button type="button" class="btn-sec-read ${isRead ? "is-read" : ""}" data-toggle-sec-read="${escapeHtml(s.id)}">
                ${ICONS.check}
                <span>${isRead ? "Seção lida" : "Marcar como lida"}</span>
              </button>
            </div>

            ${
              s.easy_explanation
                ? `<div class="easy-callout" data-hl-scope>
                     <div class="easy-callout-title">${ICONS.lightbulb}<span>Em linguagem simples (Explicação facilitadora)</span></div>
                     <div class="easy-callout-body">${renderMarkdown(s.easy_explanation).replace(/^<p>|<\/p>$/g, "")}</div>
                   </div>`
                : ""
            }

            <div class="prose" data-hl-scope>${renderMarkdown(s.body_md)}</div>

            ${
              s.fundatec_trap
                ? `<div class="trap-callout" data-hl-scope>
                     <div class="trap-callout-title">${ICONS.alert}<span>Pegadinha clássica da FUNDATEC</span></div>
                     <div>${renderMarkdown(s.fundatec_trap)}</div>
                   </div>`
                : ""
            }

            ${
              s.check_question && s.check_question.prompt
                ? `<div class="check-card">
                     <div class="check-card-head">
                       <span class="check-card-label">${ICONS.sparkles}<span>Valide seu entendimento (Teste rápido de 10s)</span></span>
                       <button type="button" class="btn btn-sm" data-toggle-check="${escapeHtml(s.id)}">Ver resposta explicada</button>
                     </div>
                     <div class="check-prompt">${renderMarkdown(s.check_question.prompt).replace(/^<p>|<\/p>$/g, "")}</div>
                     <div id="chk-ans-${escapeHtml(s.id)}" class="check-answer hidden">
                       ${renderMarkdown(s.check_question.answer).replace(/^<p>|<\/p>$/g, "")}
                     </div>
                   </div>`
                : ""
            }
          </section>`;
          })
          .join("")}

        <section class="review-box" aria-label="Resumo rápido de véspera">
          <h3>Revisão rápida de véspera</h3>
          <ul>
            ${detail.quick_review.map((pt) => `<li>${renderMarkdown(pt).replace(/^<p>|<\/p>$/g, "")}</li>`).join("")}
          </ul>
        </section>

        <section class="reader-notes-box" aria-label="Anotações pessoais">
          <label class="field-label" for="txtModNotes">Suas anotações pessoais deste módulo (sincronizadas na nuvem)</label>
          <textarea id="txtModNotes" class="reader-notes-area" placeholder="Anote dúvidas, artigos que precisa reler ou links das videoaulas que gostou...">${escapeHtml(detail.notes || "")}</textarea>
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
            <button type="button" id="btnSaveModNotes" class="btn btn-sm">Salvar anotações</button>
            <div style="display:flex;gap:8px;">
              ${prevMod ? `<button type="button" id="btnPrevMod" class="btn btn-sm">${ICONS.arrowLeft}<span>Anterior</span></button>` : ""}
              ${nextMod ? `<button type="button" id="btnNextMod" class="btn btn-primary btn-sm"><span>Próxima apostila</span>${ICONS.arrowRight}</button>` : ""}
            </div>
          </div>
        </section>
      </article>

      <!-- Sumário Lateral + Marca-Textos + Validação -->
      <aside class="reader-aside-toc" aria-label="Navegação interna e marca-textos da apostila">
        <div class="toc-panel">
          <div class="toc-panel-title">Neste módulo (${readCount}/${detail.sections.length})</div>
          ${detail.sections
            .map(
              (s) => `
            <a class="toc-link" href="#sec-${escapeHtml(s.id)}">
              <span class="toc-link-row">
                <span class="toc-read-dot ${readSet.has(s.id) ? "done" : ""}"></span>
                <span>${escapeHtml(s.heading)}</span>
              </span>
            </a>`
            )
            .join("")}
        </div>

        <div class="toc-panel">
          <div class="toc-panel-title">Meus Marca-Textos (${highlights.length})</div>
          ${
            highlights.length === 0
              ? `<p style="font-size:0.82rem;color:var(--text-muted);line-height:1.5;">Selecione qualquer frase da apostila para grifar em amarelo, verde, azul ou rosa. Suas marcações ficam salvas na nuvem.</p>`
              : `<div class="hl-sidebar-list">
                   ${highlights
                     .map(
                       (hl) => `
                     <div class="hl-sidebar-item">
                       <span class="hl-item-dot ${escapeHtml(hl.color)}"></span>
                       <button type="button" class="hl-jump-btn" data-jump-hl="${hl.id}" title="Ir para este destaque">“${escapeHtml(hl.quote.length > 96 ? hl.quote.slice(0, 96) + "…" : hl.quote)}”</button>
                       <button type="button" class="hl-del-mini" data-del-hl="${hl.id}" aria-label="Remover marcação">${ICONS.trash}</button>
                     </div>`
                     )
                     .join("")}
                 </div>`
          }
        </div>

        <div class="toc-panel">
          <div class="toc-panel-title">Como estou neste módulo</div>
          <div class="mastery-meter-row">
            <span>Aproveitamento</span>
            <span class="mastery-meter-big">${mStats.answered > 0 ? `${mStats.accuracy_pct}%` : "—"}</span>
          </div>
          <div style="font-size:0.81rem;color:var(--text-secondary);">
            ${mStats.correct} acertos · ${mStats.wrong} erros · ${Math.max(0, mStats.total - mStats.answered)} pendentes
          </div>
          <button type="button" id="btnSidePracticeMod" class="btn btn-primary btn-sm" style="width:100%;margin-top:4px;">
            <span>${mStats.wrong > 0 ? `Revisar ${mStats.wrong} erro(s) do módulo` : `Testar com ${detail.questions_count} questões`}</span>
          </button>
        </div>

        <div class="toc-panel">
          <div class="toc-panel-title">Trocar rápido de apostila</div>
          <select id="selQuickSwitchMod" class="field-select" style="min-height:38px;font-size:0.84rem;" aria-label="Ir para outra apostila">
            ${modules
              .map(
                (m) =>
                  `<option value="${m.id}" ${m.id === detail.id ? "selected" : ""}>[${DISC_LABELS[m.discipline]}] ${escapeHtml(m.title)}</option>`
              )
              .join("")}
          </select>
        </div>
      </aside>
    </div>
  `;

  // Aplica marca-textos salvos inline sobre o artigo renderizado
  const articleEl = document.getElementById("readerArticleMain");
  applyHighlightsToArticle(articleEl, highlights);

  // Seleção de texto -> barra flutuante de marca-texto
  const handleSelection = () => {
    const sel = window.getSelection();
    const ctx = extractSelectionContext(sel, articleEl);
    if (!ctx) {
      document.getElementById("hlToolbar")?.classList.add("hidden");
      state.pendingHighlight = null;
      return;
    }
    document.getElementById("hlEditPopover")?.classList.add("hidden");
    state.editingHighlightId = null;
    state.pendingHighlight = ctx;
    positionFloatingBar(document.getElementById("hlToolbar"), ctx.rect);
  };
  articleEl?.addEventListener("mouseup", () => setTimeout(handleSelection, 10));
  articleEl?.addEventListener("touchend", () => setTimeout(handleSelection, 40));

  // Clique em marcação já existente -> popover para trocar cor ou remover
  articleEl?.addEventListener("click", (e) => {
    const mark = e.target.closest("mark.hl-mark");
    if (!mark) {
      document.getElementById("hlEditPopover")?.classList.add("hidden");
      state.editingHighlightId = null;
      return;
    }
    e.stopPropagation();
    const hlId = Number(mark.dataset.hlId);
    if (!hlId) return;
    document.getElementById("hlToolbar")?.classList.add("hidden");
    state.pendingHighlight = null;
    state.editingHighlightId = hlId;
    positionFloatingBar(document.getElementById("hlEditPopover"), mark.getBoundingClientRect());
  });

  // Botões "Marcar como lida" por seção
  container.querySelectorAll("[data-toggle-sec-read]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const secId = btn.dataset.toggleSecRead;
      const curSet = new Set(detail.read_sections || []);
      if (curSet.has(secId)) curSet.delete(secId);
      else curSet.add(secId);
      const nextList = Array.from(curSet);
      let nextStatus = detail.status || "pending";
      if (nextList.length === detail.sections.length && nextStatus !== "reviewed") nextStatus = "completed";
      else if (nextList.length > 0 && nextStatus === "pending") nextStatus = "in_progress";

      const res = await dataClient.updateModuleProgress(detail.id, {
        status: nextStatus,
        read_sections: nextList,
      });
      detail.read_sections = res.progress.read_sections || nextList;
      detail.status = res.progress.status || nextStatus;
      const sumItem = state.bootstrap.modules.find((m) => m.id === detail.id);
      if (sumItem) {
        sumItem.status = detail.status;
        sumItem.read_sections_count = detail.read_sections.length;
      }
      state.bootstrap.analytics = res.analytics;
      syncChrome();
      renderView();
    });
  });

  // Mini-checagem de 10s (revelar resposta)
  container.querySelectorAll("[data-toggle-check]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.dataset.toggleCheck;
      const ans = document.getElementById(`chk-ans-${id}`);
      if (!ans) return;
      const isHidden = ans.classList.toggle("hidden");
      btn.textContent = isHidden ? "Ver resposta explicada" : "Ocultar resposta";
    });
  });

  // Saltar para destaque ou excluir na barra lateral
  container.querySelectorAll("[data-jump-hl]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const hlId = btn.dataset.jumpHl;
      const mark = articleEl?.querySelector(`mark.hl-mark[data-hl-id="${hlId}"]`);
      if (mark) {
        mark.scrollIntoView({ behavior: "smooth", block: "center" });
        mark.classList.add("hl-pulse");
        setTimeout(() => mark.classList.remove("hl-pulse"), 1500);
      }
    });
  });

  container.querySelectorAll("[data-del-hl]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const hlId = Number(btn.dataset.delHl);
      await dataClient.deleteHighlight(hlId);
      detail.highlights = (detail.highlights || []).filter((x) => x.id !== hlId);
      showToast("Marcação removida.");
      renderView();
    });
  });

  document.getElementById("btnSidePracticeMod")?.addEventListener("click", async () => {
    state.qbank.discipline = detail.discipline;
    state.qbank.moduleId = detail.id;
    state.qbank.status = mStats.wrong > 0 ? "wrong" : "all";
    state.qbank.difficulty = "all";
    state.qbank.searchQuery = "";
    state.qbank.items = [];
    await navigateTo("questoes");
  });

  document.getElementById("btnBackToCatalog")?.addEventListener("click", () => {
    cleanupSectionObserver();
    hideHighlightBars();
    state.reader.mode = "catalog";
    syncChrome();
    window.scrollTo({ top: 0, behavior: "instant" });
    renderView();
  });

  document.getElementById("selQuickSwitchMod")?.addEventListener("change", (e) => {
    openApostilaFullPage(e.target.value);
  });

  container.querySelectorAll("[data-copy-code]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const idx = btn.dataset.copyCode;
      const codeEl = btn.closest(".code-block-wrap")?.querySelector(`code[data-code-idx="${idx}"]`);
      if (!codeEl) return;
      try {
        await navigator.clipboard.writeText(codeEl.textContent || "");
        btn.textContent = "Copiado";
        setTimeout(() => { btn.textContent = "Copiar"; }, 1400);
      } catch (_) {}
    });
  });

  document.getElementById("btnFontMinus")?.addEventListener("click", () => adjustReaderFont(-1));
  document.getElementById("btnFontPlus")?.addEventListener("click", () => adjustReaderFont(1));

  document.getElementById("selModStatus")?.addEventListener("change", async (e) => {
    const status = e.target.value;
    const res = await dataClient.updateModuleProgress(detail.id, { status });
    detail.status = status;
    const summaryItem = state.bootstrap.modules.find((m) => m.id === detail.id);
    if (summaryItem) summaryItem.status = status;
    state.bootstrap.analytics = res.analytics;
    syncChrome();
    showToast(`Apostila marcada como "${STATUS_LABELS[status]}".`);
  });

  document.getElementById("btnSaveModNotes")?.addEventListener("click", async () => {
    const notes = document.getElementById("txtModNotes")?.value || "";
    const res = await dataClient.updateModuleProgress(detail.id, { status: detail.status || "in_progress", notes });
    detail.notes = notes;
    state.bootstrap.analytics = res.analytics;
    showToast("Anotações salvas na nuvem.");
  });

  document.getElementById("btnStartTimerMod")?.addEventListener("click", () => {
    state.timer.discipline = detail.discipline;
    state.timer.moduleId = detail.id;
    startStudyTimer();
    showToast(`Cronômetro iniciado para "${detail.title}".`);
  });

  document.getElementById("btnPracticeMod")?.addEventListener("click", async () => {
    state.qbank.discipline = detail.discipline;
    state.qbank.moduleId = detail.id;
    state.qbank.status = "all";
    state.qbank.difficulty = "all";
    state.qbank.searchQuery = "";
    state.qbank.items = [];
    await navigateTo("questoes");
  });

  document.getElementById("btnPrevMod")?.addEventListener("click", () => prevMod && openApostilaFullPage(prevMod.id));
  document.getElementById("btnNextMod")?.addEventListener("click", () => nextMod && openApostilaFullPage(nextMod.id));

  // Rastreia a seção atual durante a leitura para o botão "Continuar de onde parei"
  cleanupSectionObserver();
  const sectionMap = Object.fromEntries(detail.sections.map((s) => [`sec-${s.id}`, s]));
  container.querySelectorAll(".toc-link").forEach((link) => {
    link.addEventListener("click", () => {
      const targetKey = (link.getAttribute("href") || "").replace(/^#/, "");
      const sec = sectionMap[targetKey];
      if (sec) {
        saveLastActivity({
          type: "module",
          module_id: detail.id,
          module_title: detail.title,
          discipline: detail.discipline,
          section_id: sec.id,
          section_heading: sec.heading,
        });
      }
    });
  });

  if (typeof IntersectionObserver !== "undefined") {
    _sectionObserver = new IntersectionObserver(
      (entries) => {
        const visible = entries.find((entry) => entry.isIntersecting);
        if (!visible) return;
        const sec = sectionMap[visible.target.id];
        if (!sec) return;
        const cur = state.bootstrap?.analytics?.settings?.last_activity;
        if (cur && cur.type === "module" && cur.module_id === detail.id && cur.section_id === sec.id) return;
        saveLastActivity(
          {
            type: "module",
            module_id: detail.id,
            module_title: detail.title,
            discipline: detail.discipline,
            section_id: sec.id,
            section_heading: sec.heading,
          },
          { debounceMs: 1200 }
        );
      },
      { rootMargin: "-15% 0px -65% 0px", threshold: 0.05 }
    );
    container.querySelectorAll(".editorial-section").forEach((el) => _sectionObserver.observe(el));
  }
}

async function adjustReaderFont(delta) {
  const cur = state.bootstrap.analytics.settings.reader_font_size || 16.5;
  const next = Math.min(22, Math.max(14, cur + delta));
  state.bootstrap.analytics.settings.reader_font_size = next;
  applyReaderFontSize(next);
  await dataClient.patchSettings({ reader_font_size: Math.round(next) });
}

/* ==========================================================================
   VIEW 3: BANCO DE QUESTÕES (150 QUESTÕES FUNDATEC)
   ========================================================================== */

async function fetchQuestions() {
  state.qbank.loading = true;
  if (state.view === "questoes") renderView();
  try {
    const data = await dataClient.listQuestions({
      discipline: state.qbank.discipline,
      moduleId: state.qbank.moduleId,
      difficulty: state.qbank.difficulty,
      status: state.qbank.status,
      searchQuery: state.qbank.searchQuery,
    });
    state.qbank.items = data.items;
    state.qbank.currentIndex = 0;
    state.qbank.selectedOption = null;
    state.qbank.feedback = null;
    state.qbank.eliminated = new Set();
  } catch (err) {
    showToast(`Erro ao carregar questões: ${err.message}`);
  } finally {
    state.qbank.loading = false;
    if (state.view === "questoes") renderView();
  }
}

function renderQuestoes(container) {
  const { modules } = state.bootstrap;
  const modsFiltered =
    state.qbank.discipline === "all"
      ? modules
      : modules.filter((m) => m.discipline === state.qbank.discipline);
  const items = state.qbank.items;
  const q = items[state.qbank.currentIndex];

  container.innerHTML = `
    <section class="filters-bar" aria-label="Filtros do banco de questões">
      <select id="qFilterDisc" class="field-select" aria-label="Filtrar disciplina">
        <option value="all" ${state.qbank.discipline === "all" ? "selected" : ""}>Todas disciplinas</option>
        <option value="ti" ${state.qbank.discipline === "ti" ? "selected" : ""}>TI / Python (75)</option>
        <option value="legislacao" ${state.qbank.discipline === "legislacao" ? "selected" : ""}>Legislação (45)</option>
        <option value="portugues" ${state.qbank.discipline === "portugues" ? "selected" : ""}>Português (30)</option>
      </select>

      <select id="qFilterMod" class="field-select" style="max-width:270px;" aria-label="Filtrar apostila">
        <option value="all" ${state.qbank.moduleId === "all" ? "selected" : ""}>Todos os módulos</option>
        ${modsFiltered
          .map((m) => `<option value="${m.id}" ${state.qbank.moduleId === m.id ? "selected" : ""}>${escapeHtml(m.title)}</option>`)
          .join("")}
      </select>

      <select id="qFilterStatus" class="field-select" aria-label="Filtrar status">
        <option value="all" ${state.qbank.status === "all" ? "selected" : ""}>Todos status</option>
        <option value="unanswered" ${state.qbank.status === "unanswered" ? "selected" : ""}>Não resolvidas</option>
        <option value="wrong" ${state.qbank.status === "wrong" ? "selected" : ""}>Caderno de Erros</option>
        <option value="correct" ${state.qbank.status === "correct" ? "selected" : ""}>Já acertadas</option>
        <option value="bookmarked" ${state.qbank.status === "bookmarked" ? "selected" : ""}>Favoritadas</option>
      </select>

      <select id="qFilterDiff" class="field-select" aria-label="Filtrar dificuldade">
        <option value="all" ${state.qbank.difficulty === "all" ? "selected" : ""}>Dificuldade</option>
        <option value="Fácil" ${state.qbank.difficulty === "Fácil" ? "selected" : ""}>Fácil</option>
        <option value="Média" ${state.qbank.difficulty === "Média" ? "selected" : ""}>Média</option>
        <option value="Difícil" ${state.qbank.difficulty === "Difícil" ? "selected" : ""}>Difícil</option>
      </select>

      <input type="search" id="qSearchInput" class="field-input" placeholder="Palavra-chave... (/)" value="${escapeHtml(state.qbank.searchQuery)}" aria-label="Buscar nas questões" />
      <span class="tag tag-neutral tabular">${items.length} questões</span>
    </section>

    ${
      state.qbank.loading
        ? `<section class="panel"><div class="skeleton-line" style="width:40%;margin-bottom:12px;"></div><div class="skeleton-line" style="width:90%;height:70px;"></div></section>`
        : !q
        ? `<section class="panel empty-state">
             <h3>Nenhuma questão corresponde aos filtros atuais</h3>
             <p>Ajuste os filtros acima ou limpe a busca para visualizar todas as questões disponíveis.</p>
             <button type="button" id="btnResetQFilters" class="btn btn-primary">Limpar filtros</button>
           </section>`
        : renderSingleQuestionCard(q, state.qbank.currentIndex, items.length)
    }
  `;

  document.getElementById("qFilterDisc")?.addEventListener("change", (e) => {
    state.qbank.discipline = e.target.value;
    state.qbank.moduleId = "all";
    fetchQuestions();
  });
  document.getElementById("qFilterMod")?.addEventListener("change", (e) => {
    state.qbank.moduleId = e.target.value;
    fetchQuestions();
  });
  document.getElementById("qFilterStatus")?.addEventListener("change", (e) => {
    state.qbank.status = e.target.value;
    fetchQuestions();
  });
  document.getElementById("qFilterDiff")?.addEventListener("change", (e) => {
    state.qbank.difficulty = e.target.value;
    fetchQuestions();
  });

  let searchDebounce = null;
  document.getElementById("qSearchInput")?.addEventListener("input", (e) => {
    state.qbank.searchQuery = e.target.value;
    clearTimeout(searchDebounce);
    searchDebounce = setTimeout(fetchQuestions, 280);
  });

  document.getElementById("btnResetQFilters")?.addEventListener("click", () => {
    state.qbank.discipline = "all";
    state.qbank.moduleId = "all";
    state.qbank.difficulty = "all";
    state.qbank.status = "all";
    state.qbank.searchQuery = "";
    fetchQuestions();
  });

  if (!q) return;

  container.querySelectorAll("[data-pick-opt]").forEach((btn) => {
    btn.addEventListener("click", () => {
      if (state.qbank.feedback) return;
      state.qbank.selectedOption = btn.dataset.pickOpt;
      renderView();
    });
  });

  container.querySelectorAll("[data-elim-opt]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const opt = btn.dataset.elimOpt;
      if (state.qbank.eliminated.has(opt)) state.qbank.eliminated.delete(opt);
      else state.qbank.eliminated.add(opt);
      renderView();
    });
  });

  document.getElementById("btnSubmitAnswer")?.addEventListener("click", submitCurrentQuestionAnswer);
  document.getElementById("btnBookmarkQ")?.addEventListener("click", async () => {
    const res = await dataClient.toggleBookmark(q.id);
    q.bookmarked = res.bookmarked;
    showToast(res.bookmarked ? "Questão adicionada às favoritas." : "Removida das favoritas.");
    renderView();
  });

  document.getElementById("btnReadModOfQ")?.addEventListener("click", () => openApostilaFullPage(q.module_id));
  document.getElementById("btnPrevQ")?.addEventListener("click", () => moveQuestion(-1));
  document.getElementById("btnNextQ")?.addEventListener("click", () => moveQuestion(1));
}

function renderSingleQuestionCard(q, idx, total) {
  const fb = state.qbank.feedback;
  const letters = ["A", "B", "C", "D"];

  return `
    <section class="question-stage" aria-label="Questão ${idx + 1} de ${total}">
      <div class="question-meta-row">
        <div class="question-tags">
          <span class="tag tag-neutral mono">Questão ${idx + 1}/${total}</span>
          <span class="tag tag-${q.discipline}">${DISC_LABELS[q.discipline]}</span>
          <span class="tag tag-neutral">${escapeHtml(q.topic)}</span>
          <span class="tag ${q.difficulty === "Difícil" ? "tag-danger" : q.difficulty === "Média" ? "tag-warning" : "tag-success"}">${escapeHtml(q.difficulty)}</span>
          <span class="tag tag-neutral">${escapeHtml(q.style_tag)}</span>
        </div>
        <div style="display:flex;align-items:center;gap:8px;">
          <button type="button" id="btnReadModOfQ" class="btn btn-sm">${ICONS.book}<span>Abrir apostila</span></button>
          <button type="button" id="btnBookmarkQ" class="btn btn-sm btn-icon" aria-label="Favoritar questão" title="Favoritar para revisão">
            ${q.bookmarked ? ICONS.starFilled : ICONS.star}
          </button>
        </div>
      </div>

      <div class="question-stem prose">${renderMarkdown(q.stem)}</div>

      <div class="options-list" role="radiogroup" aria-label="Alternativas">
        ${letters
          .map((letter) => {
            let cls = "option-btn";
            if (fb) {
              if (letter === fb.correct_option) cls += " correct";
              else if (letter === fb.selected_option && !fb.is_correct) cls += " wrong";
            } else if (state.qbank.selectedOption === letter) {
              cls += " selected";
            }
            if (!fb && state.qbank.eliminated.has(letter)) cls += " eliminated";

            return `
              <div class="option-row">
                <button type="button" class="${cls}" data-pick-opt="${letter}" ${fb ? "disabled" : ""}>
                  <span class="option-letter">${letter}</span>
                  <span class="option-text">${renderMarkdown(q.options[letter]).replace(/^<p>|<\/p>$/g, "")}</span>
                </button>
                ${
                  !fb
                    ? `<button type="button" class="eliminate-btn" data-elim-opt="${letter}" title="Riscar alternativa ${letter}" aria-label="Riscar alternativa ${letter}">${ICONS.strike}</button>`
                    : ""
                }
              </div>
            `;
          })
          .join("")}
      </div>

      ${
        fb
          ? `<div class="explanation-box ${fb.is_correct ? "ok" : "err"}" role="status">
               <strong>${fb.is_correct ? "Resposta correta!" : `Incorreta — Gabarito oficial: alternativa ${fb.correct_option}`}</strong>
               <div class="prose" style="margin-top:8px;">${renderMarkdown(fb.explanation)}</div>
             </div>`
          : ""
      }

      <div class="question-footer">
        <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;">
          ${
            !fb
              ? `<button type="button" id="btnSubmitAnswer" class="btn btn-primary" ${!state.qbank.selectedOption ? "disabled" : ""}>
                   ${ICONS.check}
                   <span>Confirmar resposta</span>
                 </button>`
              : `<button type="button" id="btnNextQ" class="btn btn-primary" ${idx >= total - 1 ? "disabled" : ""}>
                   <span>Próxima questão</span>
                   ${ICONS.arrowRight}
                 </button>`
          }
          <span style="font-size:0.83rem;color:var(--text-muted);">Atalhos: teclas 1–4 para marcar · Enter para confirmar</span>
        </div>

        <div style="display:flex;gap:8px;">
          <button type="button" id="btnPrevQ" class="btn btn-sm" ${idx === 0 ? "disabled" : ""}>${ICONS.arrowLeft}<span>Anterior</span></button>
          ${!fb ? `<button type="button" id="btnNextQ" class="btn btn-sm" ${idx >= total - 1 ? "disabled" : ""}><span>Pular</span>${ICONS.arrowRight}</button>` : ""}
        </div>
      </div>
    </section>
  `;
}

async function submitCurrentQuestionAnswer() {
  const q = state.qbank.items[state.qbank.currentIndex];
  if (!q || !state.qbank.selectedOption || state.qbank.feedback) return;
  try {
    const res = await dataClient.answerQuestion(q.id, state.qbank.selectedOption);
    state.qbank.feedback = res;
    q.last_attempt = {
      selected_option: res.selected_option,
      is_correct: res.is_correct,
      answered_at: res.attempt.answered_at,
    };
    state.bootstrap.analytics = res.analytics;
    saveLastActivity({
      type: "questions",
      discipline: state.qbank.discipline !== "all" ? state.qbank.discipline : q.discipline,
      module_id: state.qbank.moduleId !== "all" ? state.qbank.moduleId : q.module_id,
      question_id: q.id,
      topic: q.topic,
    });
    syncChrome();
    renderView();
  } catch (err) {
    showToast(`Erro ao registrar resposta: ${err.message}`);
  }
}

function moveQuestion(delta) {
  const next = state.qbank.currentIndex + delta;
  if (next < 0 || next >= state.qbank.items.length) return;
  state.qbank.currentIndex = next;
  state.qbank.selectedOption = null;
  state.qbank.feedback = null;
  state.qbank.eliminated = new Set();
  renderView();
}

/* ==========================================================================
   VIEW 4: SIMULADO OFICIAL
   ========================================================================== */

async function startSimulado(kind) {
  try {
    const data = await dataClient.generateSimulado(kind);
    clearInterval(state.simulado.intervalId);
    state.simulado = {
      active: true,
      kind: data.kind,
      questions: data.questions,
      currentIndex: 0,
      answers: {},
      flagged: new Set(),
      eliminatedByQ: {},
      durationLimit: data.duration_limit_seconds,
      elapsedSeconds: 0,
      intervalId: setInterval(() => {
        state.simulado.elapsedSeconds += 1;
        const clock = document.getElementById("simCountdownClock");
        if (clock) {
          const left = Math.max(0, state.simulado.durationLimit - state.simulado.elapsedSeconds);
          clock.textContent = formatHMS(left);
        }
        if (state.simulado.elapsedSeconds >= state.simulado.durationLimit) finishSimulado(true);
      }, 1000),
      lastResult: null,
      reviewFilter: "all",
    };
    window.scrollTo({ top: 0, behavior: "instant" });
    saveLastActivity({ type: "simulado", kind: data.kind });
    renderView();
  } catch (err) {
    showToast(err.message);
  }
}

async function finishSimulado(autoTimeout = false) {
  const sim = state.simulado;
  const answeredCount = Object.keys(sim.answers).length;
  if (!autoTimeout && answeredCount < sim.questions.length) {
    const ok = window.confirm(
      `Você respondeu ${answeredCount} de ${sim.questions.length} questões. Deseja entregar a folha de respostas agora?`
    );
    if (!ok) return;
  }

  clearInterval(sim.intervalId);
  sim.intervalId = null;

  try {
    const res = await dataClient.submitSimulado({
      kind: sim.kind,
      duration_seconds: Math.max(1, sim.elapsedSeconds),
      question_ids: sim.questions.map((q) => q.id),
      answers: sim.answers,
    });
    sim.active = false;
    sim.lastResult = res;
    state.bootstrap.analytics = res.analytics;
    state.bootstrap.recent_simulados.unshift(res.simulado);
    syncChrome();
    showToast(`Simulado corrigido: ${res.simulado.score_points.toFixed(1)} pontos.`);
    renderView();
  } catch (err) {
    showToast(`Erro ao enviar simulado: ${err.message}`);
  }
}

function renderSimulado(container) {
  const sim = state.simulado;

  if (sim.active) {
    const q = sim.questions[sim.currentIndex];
    const leftSec = Math.max(0, sim.durationLimit - sim.elapsedSeconds);
    const answeredCount = Object.keys(sim.answers).length;
    const elimSet = sim.eliminatedByQ[q.id] || new Set();

    container.innerHTML = `
      <div class="simulado-shell">
        <section class="question-stage">
          <div class="question-meta-row">
            <div class="question-tags">
              <span class="tag tag-neutral mono">Questão ${q.number} de ${sim.questions.length}</span>
              <span class="tag tag-${q.discipline}">${DISC_LABELS[q.discipline]}</span>
              <span class="tag tag-neutral">${escapeHtml(q.topic)}</span>
            </div>
            <button type="button" id="btnFlagSimQ" class="btn btn-sm ${sim.flagged.has(q.id) ? "btn-primary" : ""}">
              ${ICONS.flag}
              <span>${sim.flagged.has(q.id) ? "Marcada p/ revisão" : "Marcar revisão"}</span>
            </button>
          </div>

          <div class="question-stem prose">${renderMarkdown(q.stem)}</div>

          <div class="options-list">
            ${["A", "B", "C", "D"]
              .map((letter) => {
                const selected = sim.answers[q.id] === letter;
                const elim = elimSet.has(letter);
                return `
                  <div class="option-row">
                    <button type="button" class="option-btn ${selected ? "selected" : ""} ${elim ? "eliminated" : ""}" data-sim-opt="${letter}">
                      <span class="option-letter">${letter}</span>
                      <span class="option-text">${renderMarkdown(q.options[letter]).replace(/^<p>|<\/p>$/g, "")}</span>
                    </button>
                    <button type="button" class="eliminate-btn" data-sim-elim="${letter}" aria-label="Riscar alternativa ${letter}">${ICONS.strike}</button>
                  </div>
                `;
              })
              .join("")}
          </div>

          <div class="question-footer">
            <button type="button" id="btnSimPrev" class="btn" ${sim.currentIndex === 0 ? "disabled" : ""}>${ICONS.arrowLeft}<span>Anterior</span></button>
            <span class="tabular" style="font-size:0.88rem;color:var(--text-secondary);">${answeredCount} de ${sim.questions.length} respondidas</span>
            <button type="button" id="btnSimNext" class="btn btn-primary" ${sim.currentIndex >= sim.questions.length - 1 ? "disabled" : ""}><span>Próxima</span>${ICONS.arrowRight}</button>
          </div>
        </section>

        <aside class="sheet-panel" aria-label="Folha de respostas do simulado">
          <div>
            <div style="font-size:0.84rem;color:var(--text-secondary);font-weight:700;">Tempo restante</div>
            <div id="simCountdownClock" class="mono" style="font-size:1.75rem;font-weight:700;margin-top:2px;">${formatHMS(leftSec)}</div>
          </div>

          <div>
            <div style="font-size:0.86rem;font-weight:700;margin-bottom:8px;">Folha de Respostas</div>
            <div class="sheet-grid">
              ${sim.questions
                .map((item, idx) => {
                  let c = "sheet-cell";
                  if (idx === sim.currentIndex) c += " current";
                  if (sim.flagged.has(item.id)) c += " flagged";
                  else if (sim.answers[item.id]) c += " answered";
                  return `<button type="button" class="${c}" data-sim-jump="${idx}">${item.number}</button>`;
                })
                .join("")}
            </div>
          </div>

          <button type="button" id="btnFinishSimulado" class="btn btn-primary" style="width:100%;">Entregar e corrigir prova</button>
        </aside>
      </div>
    `;

    container.querySelectorAll("[data-sim-opt]").forEach((btn) => {
      btn.addEventListener("click", () => { sim.answers[q.id] = btn.dataset.simOpt; renderView(); });
    });
    container.querySelectorAll("[data-sim-elim]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (!sim.eliminatedByQ[q.id]) sim.eliminatedByQ[q.id] = new Set();
        const s = sim.eliminatedByQ[q.id];
        if (s.has(btn.dataset.simElim)) s.delete(btn.dataset.simElim);
        else s.add(btn.dataset.simElim);
        renderView();
      });
    });
    document.getElementById("btnFlagSimQ")?.addEventListener("click", () => {
      if (sim.flagged.has(q.id)) sim.flagged.delete(q.id);
      else sim.flagged.add(q.id);
      renderView();
    });
    document.getElementById("btnSimPrev")?.addEventListener("click", () => {
      if (sim.currentIndex > 0) { sim.currentIndex -= 1; renderView(); }
    });
    document.getElementById("btnSimNext")?.addEventListener("click", () => {
      if (sim.currentIndex < sim.questions.length - 1) { sim.currentIndex += 1; renderView(); }
    });
    container.querySelectorAll("[data-sim-jump]").forEach((btn) => {
      btn.addEventListener("click", () => { sim.currentIndex = Number(btn.dataset.simJump); renderView(); });
    });
    document.getElementById("btnFinishSimulado")?.addEventListener("click", () => finishSimulado(false));
    return;
  }

  const res = sim.lastResult;
  const history = state.bootstrap.recent_simulados || [];
  const errCount = state.bootstrap.analytics.questions.error_notebook;

  container.innerHTML = `
    ${
      res
        ? `
      <section class="panel" aria-label="Resultado do simulado">
        <div class="panel-header">
          <div>
            <h2 class="panel-title">Resultado da Prova (${escapeHtml(res.simulado.kind)})</h2>
            <p class="panel-sub">Tempo gasto: ${formatHMS(res.simulado.duration_seconds)} · Fórmula oficial DPO = 2 × (CG + CE)</p>
          </div>
          <span class="tag ${res.simulado.approved ? "tag-success" : "tag-danger"}" style="font-size:0.9rem;padding:6px 14px;">
            ${res.simulado.approved ? "Habilitado pelos mínimos do edital" : "Abaixo do mínimo eliminatório"}
          </span>
        </div>

        <div class="kpi-blocks-grid" style="margin-bottom: var(--sp-5);">
          <div class="kpi-block tone-emerald">
            <div class="kpi-block-head"><span>Nota Final</span></div>
            <div class="kpi-block-value">${res.simulado.score_points.toFixed(1)} / 100</div>
          </div>
          <div class="kpi-block tone-ti">
            <div class="kpi-block-head"><span>TI / Python (mín. ${res.breakdown.ti.min_required})</span></div>
            <div class="kpi-block-value">${res.breakdown.ti.correct}/${res.breakdown.ti.total}</div>
          </div>
          <div class="kpi-block tone-leg">
            <div class="kpi-block-head"><span>Legislação (mín. ${res.breakdown.legislacao.min_required})</span></div>
            <div class="kpi-block-value">${res.breakdown.legislacao.correct}/${res.breakdown.legislacao.total}</div>
          </div>
          <div class="kpi-block tone-pt">
            <div class="kpi-block-head"><span>Português (mín. ${res.breakdown.portugues.min_required})</span></div>
            <div class="kpi-block-value">${res.breakdown.portugues.correct}/${res.breakdown.portugues.total}</div>
          </div>
        </div>

        <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:var(--sp-3);flex-wrap:wrap;gap:8px;">
          <h3 style="font-size:1.05rem;">Gabarito comentado desta prova</h3>
          <div class="disc-filter-row">
            <button type="button" class="chip-btn ${sim.reviewFilter === "all" ? "active" : ""}" data-sim-rev="all">Todas (${res.simulado.details.length})</button>
            <button type="button" class="chip-btn ${sim.reviewFilter === "wrong" ? "active" : ""}" data-sim-rev="wrong">Somente erros (${res.simulado.total_questions - res.simulado.correct_total})</button>
          </div>
        </div>

        <div style="display:flex;flex-direction:column;gap:12px;">
          ${res.simulado.details
            .filter((d) => sim.reviewFilter === "all" || !d.is_correct)
            .map(
              (d) => `
            <div style="padding:14px 0;border-top:1px solid var(--border);">
              <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:8px;">
                <span class="tag tag-${d.discipline}">${DISC_LABELS[d.discipline]}</span>
                <span class="tag ${d.is_correct ? "tag-success" : "tag-danger"}">
                  ${d.is_correct ? `Acertou (${d.correct_option})` : `Marcou: ${d.selected_option || "Branco"} · Gabarito: ${d.correct_option}`}
                </span>
                <span style="font-size:0.86rem;font-weight:700;color:var(--text-secondary);">${escapeHtml(d.topic)}</span>
              </div>
              <div class="prose" style="font-size:0.95rem;">${renderMarkdown(d.stem)}</div>
              <div class="prose" style="font-size:0.9rem;margin-top:8px;color:var(--text-secondary);"><strong>Comentário:</strong> ${renderMarkdown(d.explanation)}</div>
            </div>`
            )
            .join("")}
        </div>
      </section>
    `
        : ""
    }

    <section aria-label="Iniciar novo simulado">
      <div class="section-bar" style="margin-bottom: var(--sp-4);">
        <div>
          <h2>Gerar Simulado Cronometrado</h2>
          <p class="panel-sub">Estrutura fiel ao Anexo III do Edital IFFar nº 406/2026 (4 alternativas A–D, fórmula DPO = 2 × (CG + CE)).</p>
        </div>
      </div>

      <div class="sim-modes-grid">
        <div class="apostila-card">
          <div class="apostila-card-top ti"><span class="tag tag-ti">Formato Oficial</span><span class="mono" style="font-size:0.8rem;font-weight:700;">3h30</span></div>
          <div class="apostila-card-body">
            <h3 class="apostila-card-title">Simulado Completo (50 questões)</h3>
            <p class="apostila-card-sub">25 TI/Python + 15 Legislação + 10 Português com verificação dos mínimos eliminatórios do edital.</p>
            <button type="button" class="btn btn-primary" data-start-sim="completo" style="margin-top:auto;">Iniciar simulado completo</button>
          </div>
        </div>

        <div class="apostila-card">
          <div class="apostila-card-top legislacao"><span class="tag tag-legislacao">Rotina 2h/dia</span><span class="mono" style="font-size:0.8rem;font-weight:700;">1h20</span></div>
          <div class="apostila-card-body">
            <h3 class="apostila-card-title">Mini-Simulado Proporcional (20q)</h3>
            <p class="apostila-card-sub">10 TI/Python + 6 Legislação + 4 Português — perfeito para testar ritmo durante a semana.</p>
            <button type="button" class="btn" data-start-sim="rapido" style="margin-top:auto;">Iniciar mini-simulado</button>
          </div>
        </div>

        <div class="apostila-card">
          <div class="apostila-card-top portugues"><span class="tag tag-danger">Revisão Ativa</span><span class="mono" style="font-size:0.8rem;font-weight:700;">${errCount} erros</span></div>
          <div class="apostila-card-body">
            <h3 class="apostila-card-title">Simulado do Caderno de Erros</h3>
            <p class="apostila-card-sub">Reúne até 20 questões que você errou anteriormente para transformar pontos fracos em acertos.</p>
            <button type="button" class="btn" data-start-sim="erros" ${errCount === 0 ? "disabled" : ""} style="margin-top:auto;">Treinar erros</button>
          </div>
        </div>
      </div>
    </section>

    <section class="panel" aria-label="Histórico de simulados">
      <div class="panel-header" style="margin-bottom: var(--sp-3);">
        <div>
          <h2 class="panel-title">Histórico de Simulados Realizados</h2>
          <p class="panel-sub">Acompanhe sua evolução de nota até a prova em 31/01/2027.</p>
        </div>
      </div>
      ${
        history.length === 0
          ? `<div class="empty-state" style="padding: 28px;"><p>Nenhum simulado finalizado ainda. Comece por um Mini-Simulado de 20 questões.</p></div>`
          : `<div class="data-table-wrap">
               <table class="data-table">
                 <thead>
                   <tr>
                     <th>Data</th><th>Modalidade</th><th class="num">TI</th><th class="num">Legislação</th><th class="num">Português</th><th class="num">Acertos</th><th class="num">Nota</th><th>Status</th>
                   </tr>
                 </thead>
                 <tbody>
                   ${history
                     .map(
                       (h) => `
                     <tr>
                       <td class="mono">${escapeHtml(h.created_at.replace("T", " ").slice(0, 16))}</td>
                       <td>${escapeHtml(h.kind)}</td>
                       <td class="num">${h.correct_ti}</td>
                       <td class="num">${h.correct_leg}</td>
                       <td class="num">${h.correct_pt}</td>
                       <td class="num">${h.correct_total}/${h.total_questions}</td>
                       <td class="num"><strong>${Number(h.score_points).toFixed(1)}</strong></td>
                       <td><span class="tag ${h.approved ? "tag-success" : "tag-danger"}">${h.approved ? "Habilitado" : "Abaixo mín."}</span></td>
                     </tr>`
                     )
                     .join("")}
                 </tbody>
               </table>
             </div>`
      }
    </section>
  `;

  container.querySelectorAll("[data-start-sim]").forEach((btn) => {
    btn.addEventListener("click", () => startSimulado(btn.dataset.startSim));
  });
  container.querySelectorAll("[data-sim-rev]").forEach((btn) => {
    btn.addEventListener("click", () => { sim.reviewFilter = btn.dataset.simRev; renderView(); });
  });
}

/* ==========================================================================
   VIEW 5: PLANO DE 6 SEMANAS E HISTÓRICO
   ========================================================================== */

function renderPlano(container) {
  const { weeks, recent_sessions } = state.bootstrap;

  container.innerHTML = `
    <section aria-label="Cronograma de 6 semanas">
      <div class="weeks-grid">
        ${weeks
          .map((w) => {
            const doneCount = w.tasks.filter((t) => t.done).length;
            return `
              <div class="week-block">
                <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;">
                  <span class="tag tag-ti mono">Semana ${w.week} · ${escapeHtml(w.period)}</span>
                  <span class="tag ${doneCount === w.tasks.length ? "tag-success" : "tag-neutral"} tabular">${doneCount}/${w.tasks.length}</span>
                </div>
                <h3 style="font-size:1.05rem;">${escapeHtml(w.title)}</h3>
                <div>
                  ${w.tasks
                    .map(
                      (t) => `
                    <div class="task-row">
                      <input type="checkbox" id="chk-${t.id}" data-plan-task="${t.id}" ${t.done ? "checked" : ""} />
                      <div style="flex:1;">
                        <label for="chk-${t.id}" class="task-text ${t.done ? "done" : ""}" style="cursor:pointer;font-size:0.92rem;">${escapeHtml(t.text)}</label>
                        ${
                          t.module_id
                            ? `<div style="margin-top:5px;"><button type="button" class="btn btn-ghost btn-sm" style="padding:2px 9px;min-height:28px;font-size:0.8rem;color:var(--primary);" data-open-mod="${t.module_id}">Abrir apostila</button></div>`
                            : ""
                        }
                      </div>
                    </div>`
                    )
                    .join("")}
                </div>
              </div>
            `;
          })
          .join("")}
      </div>
    </section>

    <section class="panel" aria-label="Registro de sessões de estudo">
      <div class="panel-header" style="margin-bottom: var(--sp-3);">
        <div>
          <h2 class="panel-title">Histórico de Sessões de Estudo</h2>
          <p class="panel-sub">Todas as sessões cronometradas e lançamentos manuais registrados.</p>
        </div>
        <button type="button" id="btnAddSessionFromPlan" class="btn btn-primary btn-sm">${ICONS.plus}<span>Registrar sessão manual</span></button>
      </div>

      ${
        recent_sessions.length === 0
          ? `<div class="empty-state" style="padding: 28px;"><p>Nenhuma sessão registrada ainda. Inicie o cronômetro no Painel ou adicione um registro manual.</p></div>`
          : `<div class="data-table-wrap">
               <table class="data-table">
                 <thead>
                   <tr>
                     <th>Data</th><th>Disciplina</th><th>Modo</th><th class="num">Duração</th><th>Observações</th><th class="num">Ação</th>
                   </tr>
                 </thead>
                 <tbody>
                   ${recent_sessions
                     .map(
                       (s) => `
                     <tr>
                       <td class="mono">${escapeHtml(s.study_date)}</td>
                       <td><span class="tag tag-${s.discipline}">${DISC_LABELS[s.discipline] || s.discipline}</span></td>
                       <td>${escapeHtml(s.mode)}</td>
                       <td class="num mono">${formatMinutesHuman(s.duration_seconds / 60)}</td>
                       <td style="color:var(--text-secondary);">${escapeHtml(s.notes || "—")}</td>
                       <td class="num">
                         <button type="button" class="btn btn-ghost btn-sm btn-icon" data-del-session="${s.id}" aria-label="Excluir sessão">${ICONS.trash}</button>
                       </td>
                     </tr>`
                     )
                     .join("")}
                 </tbody>
               </table>
             </div>`
      }
    </section>
  `;

  container.querySelectorAll("[data-plan-task]").forEach((chk) => {
    chk.addEventListener("change", async (e) => {
      const taskId = chk.dataset.planTask;
      const done = e.target.checked;
      await dataClient.togglePlanTask(taskId, done);
      for (const w of state.bootstrap.weeks) {
        const found = w.tasks.find((t) => t.id === taskId);
        if (found) found.done = done;
      }
      renderView();
    });
  });

  container.querySelectorAll("[data-open-mod]").forEach((btn) => {
    btn.addEventListener("click", () => openApostilaFullPage(btn.dataset.openMod));
  });

  document.getElementById("btnAddSessionFromPlan")?.addEventListener("click", openManualModal);

  container.querySelectorAll("[data-del-session]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const id = Number(btn.dataset.delSession);
      const res = await dataClient.deleteSession(id);
      state.bootstrap.analytics = res.analytics;
      state.bootstrap.recent_sessions = state.bootstrap.recent_sessions.filter((s) => s.id !== id);
      syncChrome();
      showToast("Sessão removida.");
      renderView();
    });
  });
}

/* ==========================================================================
   MODALS, DRAWER & SHORTCUTS
   ========================================================================== */

function openMobileDrawer() {
  document.getElementById("sidebar").classList.add("open");
  document.getElementById("sidebarBackdrop").classList.add("open");
  document.getElementById("btnMenuToggle").setAttribute("aria-expanded", "true");
}

function closeMobileDrawer() {
  document.getElementById("sidebar").classList.remove("open");
  document.getElementById("sidebarBackdrop").classList.remove("open");
  document.getElementById("btnMenuToggle").setAttribute("aria-expanded", "false");
}

function openGoalModal() {
  const input = document.getElementById("inputGoalMinutes");
  input.value = state.bootstrap?.analytics?.daily_goal_minutes || 120;
  document.getElementById("goalModal").classList.remove("hidden");
  input.focus();
}

function closeGoalModal() { document.getElementById("goalModal").classList.add("hidden"); }

function openManualModal() {
  document.getElementById("manualDate").value = new Date().toISOString().slice(0, 10);
  document.getElementById("manualNotes").value = "";
  document.getElementById("manualModal").classList.remove("hidden");
  document.getElementById("manualMinutes").focus();
}

function closeManualModal() { document.getElementById("manualModal").classList.add("hidden"); }

async function openAccountModal() {
  const isAdmin = state.user?.role === "admin";
  state.accountTab = isAdmin ? "users" : "password";
  document.getElementById("tabBtnUsers").classList.toggle("hidden", !isAdmin);
  document.getElementById("accountModal").classList.remove("hidden");
  if (isAdmin) {
    try {
      state.adminUsers = await dataClient.listAdminUsers();
    } catch (err) {
      showToast(`Erro ao carregar usuários: ${err.message}`);
    }
  }
  renderAccountModalBody();
}

function closeAccountModal() {
  document.getElementById("accountModal").classList.add("hidden");
}

function renderAccountModalBody() {
  const isAdmin = state.user?.role === "admin";
  document.querySelectorAll("[data-account-tab]").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.accountTab === state.accountTab);
  });

  const body = document.getElementById("accountModalBody");
  if (!body) return;

  if (state.accountTab === "users" && isAdmin) {
    body.innerHTML = `
      <form id="adminCreateUserForm" style="display:flex;flex-direction:column;gap:12px;padding-bottom:16px;border-bottom:1px solid var(--border);">
        <div style="font-size:0.94rem;font-weight:800;">Liberar acesso para novo usuário</div>
        <div class="admin-create-grid">
          <div class="field-group">
            <label class="field-label" for="newUserName">Nome completo</label>
            <input id="newUserName" type="text" class="field-input" placeholder="Ex: João Silva" required />
          </div>
          <div class="field-group">
            <label class="field-label" for="newUserUsername">Usuário de login</label>
            <input id="newUserUsername" type="text" class="field-input" placeholder="Ex: joao.silva" required />
          </div>
          <div class="field-group">
            <label class="field-label" for="newUserPassword">Senha inicial (mín. 6)</label>
            <input id="newUserPassword" type="password" class="field-input" placeholder="Mínimo 6 caracteres" required />
          </div>
          <div class="field-group">
            <label class="field-label" for="newUserRole">Perfil</label>
            <select id="newUserRole" class="field-select">
              <option value="student">Estudante (acesso individual)</option>
              <option value="admin">Administrador</option>
            </select>
          </div>
        </div>
        <div style="display:flex;justify-content:flex-end;">
          <button type="submit" class="btn btn-primary btn-sm">${ICONS.plus}<span>Criar usuário</span></button>
        </div>
      </form>

      <div style="margin-top:14px;">
        <div style="font-size:0.94rem;font-weight:800;margin-bottom:8px;">Usuários cadastrados (${state.adminUsers.length})</div>
        <div class="users-list">
          ${state.adminUsers
            .map((u) => {
              const isSelf = u.id === state.user?.id;
              return `
                <div class="user-row">
                  <div class="user-row-meta">
                    <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
                      <strong>${escapeHtml(u.display_name)}</strong>
                      <span class="mono" style="font-size:0.8rem;color:var(--text-muted);">@${escapeHtml(u.username)}</span>
                      <span class="tag ${u.role === "admin" ? "tag-ti" : "tag-neutral"}">${u.role === "admin" ? "Admin" : "Estudante"}</span>
                      ${!u.is_active ? `<span class="tag tag-danger">Bloqueado</span>` : ""}
                    </div>
                    <span style="font-size:0.8rem;color:var(--text-secondary);">
                      ${formatMinutesHuman(u.study_minutes)} estudados · ${u.completed_modules}/18 apostilas · ${u.answered_questions} questões
                    </span>
                  </div>
                  <div class="user-row-actions">
                    <button type="button" class="btn btn-sm" data-reset-user-pwd="${u.id}">Redefinir senha</button>
                    ${
                      !isSelf
                        ? `<button type="button" class="btn btn-sm" data-toggle-user-active="${u.id}" data-active="${u.is_active ? "1" : "0"}">${u.is_active ? "Bloquear" : "Reativar"}</button>
                           <button type="button" class="btn btn-ghost btn-sm btn-icon" data-del-user="${u.id}" aria-label="Excluir usuário">${ICONS.trash}</button>`
                        : ""
                    }
                  </div>
                </div>
              `;
            })
            .join("")}
        </div>
      </div>
    `;

    document.getElementById("adminCreateUserForm")?.addEventListener("submit", async (e) => {
      e.preventDefault();
      try {
        await dataClient.createAdminUser({
          display_name: document.getElementById("newUserName").value.trim(),
          username: document.getElementById("newUserUsername").value.trim(),
          password: document.getElementById("newUserPassword").value,
          role: document.getElementById("newUserRole").value,
        });
        state.adminUsers = await dataClient.listAdminUsers();
        showToast("Novo usuário criado com sucesso!");
        renderAccountModalBody();
      } catch (err) {
        showToast(err.message);
      }
    });

    body.querySelectorAll("[data-reset-user-pwd]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const uid = Number(btn.dataset.resetUserPwd);
        const pwd = window.prompt("Digite a nova senha para este usuário (mínimo 6 caracteres):");
        if (!pwd) return;
        try {
          await dataClient.updateAdminUser(uid, { password: pwd });
          showToast("Senha redefinida.");
        } catch (err) {
          showToast(err.message);
        }
      });
    });

    body.querySelectorAll("[data-toggle-user-active]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const uid = Number(btn.dataset.toggleUserActive);
        const currentlyActive = btn.dataset.active === "1";
        try {
          await dataClient.updateAdminUser(uid, { is_active: !currentlyActive });
          state.adminUsers = await dataClient.listAdminUsers();
          showToast(currentlyActive ? "Acesso bloqueado." : "Acesso reativado.");
          renderAccountModalBody();
        } catch (err) {
          showToast(err.message);
        }
      });
    });

    body.querySelectorAll("[data-del-user]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const uid = Number(btn.dataset.delUser);
        if (!window.confirm("Excluir este usuário e todo o histórico dele permanentemente?")) return;
        try {
          await dataClient.deleteAdminUser(uid);
          state.adminUsers = await dataClient.listAdminUsers();
          showToast("Usuário removido.");
          renderAccountModalBody();
        } catch (err) {
          showToast(err.message);
        }
      });
    });
    return;
  }

  body.innerHTML = `
    <form id="changeOwnPwdForm" style="display:flex;flex-direction:column;gap:12px;">
      <div class="field-group">
        <label class="field-label" for="ownCurPwd">Senha atual</label>
        <input id="ownCurPwd" type="password" class="field-input" autocomplete="current-password" required />
      </div>
      <div class="field-group">
        <label class="field-label" for="ownNewPwd">Nova senha (mín. 6 caracteres)</label>
        <input id="ownNewPwd" type="password" class="field-input" autocomplete="new-password" required />
      </div>
      <div class="field-group">
        <label class="field-label" for="ownConfirmPwd">Confirmar nova senha</label>
        <input id="ownConfirmPwd" type="password" class="field-input" autocomplete="new-password" required />
      </div>
      <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:4px;">
        <button type="submit" class="btn btn-primary">Atualizar minha senha</button>
      </div>
    </form>
  `;

  document.getElementById("changeOwnPwdForm")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const cur = document.getElementById("ownCurPwd").value;
    const nw = document.getElementById("ownNewPwd").value;
    const cf = document.getElementById("ownConfirmPwd").value;
    if (nw !== cf) {
      showToast("A confirmação da nova senha não confere.");
      return;
    }
    try {
      await dataClient.changePassword(cur, nw);
      showToast("Sua senha foi atualizada com segurança!");
      closeAccountModal();
    } catch (err) {
      showToast(err.message);
    }
  });
}

function bindGlobalEvents() {
  setUnauthorizedHandler(() => {
    if (state.user) showToast("Sua sessão expirou. Faça login novamente.");
    showLoginScreen();
  });

  // Login Form & Theme Toggle
  document.getElementById("btnLoginTheme")?.addEventListener("click", () => {
    const cur = document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light";
    const next = cur === "dark" ? "light" : "dark";
    localStorage.setItem("iffar_login_theme", next);
    applyTheme(next);
  });

  document.getElementById("btnToggleLoginPwd")?.addEventListener("click", () => {
    const inp = document.getElementById("loginPassword");
    if (!inp) return;
    inp.type = inp.type === "password" ? "text" : "password";
  });

  document.getElementById("loginForm")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const username = document.getElementById("loginUsername").value.trim();
    const password = document.getElementById("loginPassword").value;
    const errBox = document.getElementById("loginError");
    const submitBtn = document.getElementById("btnLoginSubmit");

    if (!username || !password) {
      errBox.textContent = "Informe seu usuário e senha.";
      errBox.classList.remove("hidden");
      return;
    }

    errBox.classList.add("hidden");
    submitBtn.disabled = true;
    submitBtn.querySelector("span").textContent = "Entrando...";
    try {
      const res = await dataClient.login(username, password);
      state.user = res.user;
      showAppShell();
      await loadBootstrap();
    } catch (err) {
      errBox.textContent = err.message || "Usuário ou senha inválidos.";
      errBox.classList.remove("hidden");
    } finally {
      submitBtn.disabled = false;
      submitBtn.querySelector("span").textContent = "Entrar na plataforma";
    }
  });

  document.getElementById("btnLogout")?.addEventListener("click", async () => {
    try {
      await dataClient.logout();
    } catch (_) {}
    showLoginScreen();
    showToast("Você saiu da conta.");
  });

  document.getElementById("btnOpenAccountModal")?.addEventListener("click", openAccountModal);
  document.getElementById("btnCloseAccountModal")?.addEventListener("click", closeAccountModal);
  document.querySelectorAll("[data-account-tab]").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.accountTab = btn.dataset.accountTab;
      renderAccountModalBody();
    });
  });

  // Marca-texto flutuante: criar destaque
  document.querySelectorAll("[data-hl-color]").forEach((btn) => {
    btn.addEventListener("mousedown", (e) => e.preventDefault());
    btn.addEventListener("click", async () => {
      const ctx = state.pendingHighlight;
      const detail = state.reader.moduleDetail;
      if (!ctx || !detail) return;
      const color = btn.dataset.hlColor;
      try {
        const res = await dataClient.createHighlight(detail.id, {
          section_id: ctx.sectionId,
          quote: ctx.quote,
          prefix: ctx.prefix,
          suffix: ctx.suffix,
          color,
        });
        detail.highlights = [...(detail.highlights || []), res.highlight];
        window.getSelection()?.removeAllRanges();
        hideHighlightBars();
        renderView();
        showToast("Trecho destacado e salvo na nuvem.");
      } catch (err) {
        showToast(`Não foi possível marcar: ${err.message}`);
      }
    });
  });

  // Marca-texto existente: trocar cor ou remover
  document.querySelectorAll("[data-hl-recolor]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const hlId = state.editingHighlightId;
      const detail = state.reader.moduleDetail;
      if (!hlId || !detail) return;
      const color = btn.dataset.hlRecolor;
      try {
        const res = await dataClient.updateHighlight(hlId, { color });
        detail.highlights = (detail.highlights || []).map((x) => (x.id === hlId ? res.highlight : x));
        hideHighlightBars();
        renderView();
      } catch (err) {
        showToast(err.message);
      }
    });
  });

  document.getElementById("btnRemoveHlPop")?.addEventListener("click", async () => {
    const hlId = state.editingHighlightId;
    const detail = state.reader.moduleDetail;
    if (!hlId || !detail) return;
    try {
      await dataClient.deleteHighlight(hlId);
      detail.highlights = (detail.highlights || []).filter((x) => x.id !== hlId);
      hideHighlightBars();
      renderView();
      showToast("Marcação removida.");
    } catch (err) {
      showToast(err.message);
    }
  });

  document.addEventListener("mousedown", (e) => {
    const tb = document.getElementById("hlToolbar");
    const ep = document.getElementById("hlEditPopover");
    if (tb && !tb.contains(e.target) && ep && !ep.contains(e.target) && !e.target.closest("mark.hl-mark")) {
      ep.classList.add("hidden");
      state.editingHighlightId = null;
    }
  });

  document.querySelectorAll(".nav-btn").forEach((btn) => {
    btn.addEventListener("click", () => navigateTo(btn.dataset.view));
  });

  document.getElementById("btnMenuToggle").addEventListener("click", () => {
    const isOpen = document.getElementById("sidebar").classList.contains("open");
    if (isOpen) closeMobileDrawer();
    else openMobileDrawer();
  });

  document.getElementById("sidebarBackdrop").addEventListener("click", closeMobileDrawer);

  document.getElementById("btnToggleTheme").addEventListener("click", async () => {
    const cur = document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light";
    const next = cur === "dark" ? "light" : "dark";
    applyTheme(next);
    if (state.bootstrap) state.bootstrap.analytics.settings.theme = next;
    await dataClient.patchSettings({ theme: next });
  });

  document.getElementById("miniTimerToggle").addEventListener("click", () => {
    if (state.timer.running) pauseStudyTimer();
    else startStudyTimer();
  });
  document.getElementById("miniTimerSave").addEventListener("click", saveStudyTimerSession);

  document.getElementById("btnOpenGoalModal").addEventListener("click", openGoalModal);
  document.getElementById("btnCloseGoalModal").addEventListener("click", closeGoalModal);
  document.getElementById("btnCancelGoal").addEventListener("click", closeGoalModal);
  document.getElementById("btnSaveGoal").addEventListener("click", async () => {
    const mins = Math.max(30, Math.min(600, Number(document.getElementById("inputGoalMinutes").value) || 120));
    await dataClient.patchSettings({ daily_goal_minutes: mins });
    closeGoalModal();
    showToast(`Meta diária atualizada para ${mins} minutos.`);
    await loadBootstrap();
  });

  document.getElementById("btnCloseManualModal").addEventListener("click", closeManualModal);
  document.getElementById("btnCancelManual").addEventListener("click", closeManualModal);
  document.getElementById("btnSaveManual").addEventListener("click", async () => {
    const discipline = document.getElementById("manualDiscipline").value;
    const mins = Math.max(5, Math.min(480, Number(document.getElementById("manualMinutes").value) || 30));
    const studyDate = document.getElementById("manualDate").value;
    const notes = document.getElementById("manualNotes").value.trim();
    const res = await dataClient.createSession({
      discipline,
      duration_seconds: mins * 60,
      mode: "manual",
      notes: notes || "Registro manual",
      study_date: studyDate,
    });
    state.bootstrap.analytics = res.analytics;
    state.bootstrap.recent_sessions.unshift(res.session);
    closeManualModal();
    syncChrome();
    showToast(`Sessão manual registrada (+${mins} min).`);
    renderView();
  });

  document.addEventListener("keydown", (e) => {
    const tag = (e.target?.tagName || "").toLowerCase();
    const isTyping = tag === "input" || tag === "textarea" || tag === "select";

    if (e.key === "Escape") {
      closeMobileDrawer();
      closeGoalModal();
      closeManualModal();
      closeAccountModal();
      hideHighlightBars();
      return;
    }

    if ((e.ctrlKey && e.key.toLowerCase() === "k") || (!isTyping && e.key === "/")) {
      const target =
        state.view === "apostilas"
          ? document.getElementById("readerSearchInput")
          : state.view === "questoes"
          ? document.getElementById("qSearchInput")
          : null;
      if (target) {
        e.preventDefault();
        target.focus();
      }
      return;
    }

    if (!isTyping && state.view === "questoes" && state.qbank.items.length > 0) {
      const map = { "1": "A", "2": "B", "3": "C", "4": "D" };
      if (map[e.key] && !state.qbank.feedback) {
        state.qbank.selectedOption = map[e.key];
        renderView();
      } else if (e.key === "Enter" && state.qbank.selectedOption && !state.qbank.feedback) {
        submitCurrentQuestionAnswer();
      } else if (e.key === "ArrowRight") {
        moveQuestion(1);
      } else if (e.key === "ArrowLeft") {
        moveQuestion(-1);
      }
    }
  });
}

restoreTimerDraft();
bindGlobalEvents();
initAuthAndBoot();
