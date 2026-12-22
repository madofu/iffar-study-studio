/**
 * Camada de Dados Unificada do IFFar Study Studio:
 * - Usa a API FastAPI (/api/*) conectada ao Neon PostgreSQL na Vercel e no ambiente local.
 * - Mantém fallback automático para /data/bundle.json + localStorage caso aberta puramente offline.
 */

const LS_KEY = "iffar_study_studio_state_v1";

let _mode = null; // "api" | "static"
let _bundle = null;
let _onUnauthorized = null;

export function setUnauthorizedHandler(fn) {
  _onUnauthorized = fn;
}

function todayIso() {
  const now = new Date();
  const y = now.getFullYear();
  const m = String(now.getMonth() + 1).padStart(2, "0");
  const d = String(now.getDate()).padStart(2, "0");
  return `${y}-${m}-${d}`;
}

function nowIso() {
  return new Date().toISOString().slice(0, 19);
}

function readLocalState() {
  const defaults = {
    settings: {
      daily_goal_minutes: 120,
      theme: "dark",
      cycle_index: 0,
      reader_font_size: 16.5,
      last_activity: null,
    },
    sessions: [],
    module_progress: {},
    attempts: [],
    bookmarks: [],
    simulados: [],
    plan_tasks: {},
    next_id: 1,
  };
  try {
    const raw = localStorage.getItem(LS_KEY);
    if (!raw) return defaults;
    const parsed = JSON.parse(raw);
    return {
      ...defaults,
      ...parsed,
      settings: { ...defaults.settings, ...(parsed.settings || {}) },
    };
  } catch (_) {
    return defaults;
  }
}

function writeLocalState(st) {
  localStorage.setItem(LS_KEY, JSON.stringify(st));
}

async function ensureMode() {
  if (_mode) return _mode;
  const isHttp = typeof window !== "undefined" && /^https?:$/i.test(window.location.protocol);
  for (let attempt = 0; attempt < (isHttp ? 2 : 1); attempt++) {
    try {
      const res = await fetch("/api/health", { cache: "no-store" });
      if (res.ok && (res.headers.get("content-type") || "").includes("application/json")) {
        const data = await res.json();
        if (data && data.status === "ok") {
          _mode = "api";
          return _mode;
        }
      }
    } catch (_) {}
  }
  if (isHttp) {
    // Nunca rebaixa silenciosamente para localStorage quando rodando na Vercel/servidor HTTP
    _mode = "api";
    return _mode;
  }
  _mode = "static";
  const bundleUrl = new URL("./data/bundle.json", import.meta.url);
  const bRes = await fetch(bundleUrl);
  if (!bRes.ok) throw new Error("Não foi possível carregar os dados das apostilas e questões.");
  _bundle = await bRes.json();
  return _mode;
}

async function rawApi(url, options = {}) {
  const res = await fetch(url, {
    credentials: "same-origin",
    cache: "no-store",
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });
  if (res.status === 401 && !url.includes("/api/auth/login") && typeof _onUnauthorized === "function") {
    _onUnauthorized();
  }
  if (!res.ok) {
    let detail = `Erro ${res.status}`;
    try {
      const errJson = await res.json();
      if (errJson.detail) detail = errJson.detail;
    } catch (_) {}
    const err = new Error(detail);
    err.status = res.status;
    throw err;
  }
  return res.json();
}

function latestAttemptsMap(st) {
  const summary = {};
  for (const r of st.attempts) {
    const prev = summary[r.question_id];
    summary[r.question_id] = {
      question_id: r.question_id,
      selected_option: r.selected_option,
      is_correct: Boolean(r.is_correct),
      answered_at: r.answered_at,
      attempts_count: prev ? prev.attempts_count + 1 : 1,
      wrong_count: (prev ? prev.wrong_count : 0) + (r.is_correct ? 0 : 1),
    };
  }
  return summary;
}

function computeLocalAnalytics(st) {
  const todayStr = todayIso();
  const todayDate = new Date(`${todayStr}T12:00:00`);
  const goal = st.settings.daily_goal_minutes || 120;

  const dailySec = {};
  const discSec = { ti: 0, legislacao: 0, portugues: 0 };
  let totalSec = 0;

  for (const s of st.sessions) {
    dailySec[s.study_date] = (dailySec[s.study_date] || 0) + Number(s.duration_seconds || 0);
    if (s.discipline in discSec) discSec[s.discipline] += Number(s.duration_seconds || 0);
    totalSec += Number(s.duration_seconds || 0);
  }

  const last14 = [];
  for (let offset = 13; offset >= 0; offset--) {
    const d = new Date(todayDate);
    d.setDate(d.getDate() - offset);
    const iso = d.toISOString().slice(0, 10);
    const mins = Math.round(((dailySec[iso] || 0) / 60) * 10) / 10;
    last14.push({
      date: iso,
      label: `${String(d.getDate()).padStart(2, "0")}/${String(d.getMonth() + 1).padStart(2, "0")}`,
      minutes: mins,
      goal_met: mins >= goal,
    });
  }

  let streak = 0;
  const cur = new Date(todayDate);
  if (!(dailySec[todayStr] > 0)) cur.setDate(cur.getDate() - 1);
  while (dailySec[cur.toISOString().slice(0, 10)] > 0) {
    streak += 1;
    cur.setDate(cur.getDate() - 1);
  }

  const todayMins = Math.round(((dailySec[todayStr] || 0) / 60) * 10) / 10;

  const modValues = Object.values(st.module_progress);
  const completedMods = modValues.filter((m) => m.status === "completed" || m.status === "reviewed").length;
  const reviewedMods = modValues.filter((m) => m.status === "reviewed").length;

  const latest = latestAttemptsMap(st);
  const answeredUnique = Object.keys(latest).length;
  const correctUnique = Object.values(latest).filter((v) => v.is_correct).length;
  const errCount = Object.values(latest).filter((v) => !v.is_correct).length;
  const accPct = answeredUnique ? Math.round((correctUnique / answeredUnique) * 1000) / 10 : 0;

  const byDisc = { ti: {}, legislacao: {}, portugues: {} };
  for (const a of st.attempts) {
    if (byDisc[a.discipline]) byDisc[a.discipline][a.question_id] = Boolean(a.is_correct);
  }
  const discStats = {};
  for (const disc of ["ti", "legislacao", "portugues"]) {
    const vals = Object.values(byDisc[disc]);
    const ans = vals.length;
    const cor = vals.filter(Boolean).length;
    discStats[disc] = {
      answered: ans,
      correct: cor,
      accuracy_pct: ans ? Math.round((cor / ans) * 1000) / 10 : 0,
      study_minutes: Math.round((discSec[disc] / 60) * 10) / 10,
    };
  }

  const examDate = new Date("2027-01-31T12:00:00");
  const diffDays = Math.max(0, Math.round((examDate - todayDate) / 86400000));

  return {
    today: todayStr,
    days_remaining: diffDays,
    daily_goal_minutes: goal,
    today_minutes: todayMins,
    today_progress_pct: Math.min(100, Math.round((todayMins / Math.max(1, goal)) * 1000) / 10),
    total_study_minutes: Math.round((totalSec / 60) * 10) / 10,
    streak_days: streak,
    last_14_days: last14,
    modules: {
      total: _bundle.modules.length,
      completed: completedMods,
      reviewed: reviewedMods,
      pct: Math.round((completedMods / Math.max(1, _bundle.modules.length)) * 1000) / 10,
    },
    questions: {
      total: _bundle.questions.length,
      answered: answeredUnique,
      correct: correctUnique,
      error_notebook: errCount,
      accuracy_pct: accPct,
    },
    discipline_stats: discStats,
    settings: st.settings,
  };
}

function shuffle(arr) {
  const copy = arr.slice();
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

function pickBalanced(pool, count, latest, prioritizeUnanswered) {
  if (!prioritizeUnanswered) return shuffle(pool).slice(0, count);
  const un = shuffle(pool.filter((q) => !latest[q.id]));
  const wr = shuffle(pool.filter((q) => latest[q.id] && !latest[q.id].is_correct));
  const ok = shuffle(pool.filter((q) => latest[q.id] && latest[q.id].is_correct));
  return [...un, ...wr, ...ok].slice(0, count);
}

/* -------------------- API Pública Unificada -------------------- */

export const dataClient = {
  async getAuthMe() {
    if ((await ensureMode()) === "api") return rawApi("/api/auth/me");
    return { authenticated: true, user: { id: 1, username: "local", display_name: "Estudante Local", role: "admin" } };
  },

  async login(username, password) {
    if ((await ensureMode()) === "api") {
      return rawApi("/api/auth/login", { method: "POST", body: JSON.stringify({ username, password }) });
    }
    return { authenticated: true, user: { id: 1, username: username || "local", display_name: "Estudante Local", role: "admin" } };
  },

  async logout() {
    if ((await ensureMode()) === "api") {
      return rawApi("/api/auth/logout", { method: "POST" });
    }
    return { authenticated: false };
  },

  async changePassword(currentPassword, newPassword) {
    return rawApi("/api/auth/change-password", {
      method: "POST",
      body: JSON.stringify({ current_password: currentPassword, new_password: newPassword }),
    });
  },

  async listAdminUsers() {
    return rawApi("/api/admin/users");
  },

  async createAdminUser(payload) {
    return rawApi("/api/admin/users", { method: "POST", body: JSON.stringify(payload) });
  },

  async updateAdminUser(userId, payload) {
    return rawApi(`/api/admin/users/${userId}`, { method: "PATCH", body: JSON.stringify(payload) });
  },

  async deleteAdminUser(userId) {
    return rawApi(`/api/admin/users/${userId}`, { method: "DELETE" });
  },

  async createHighlight(moduleId, payload) {
    if ((await ensureMode()) === "api") {
      return rawApi(`/api/modules/${moduleId}/highlights`, { method: "POST", body: JSON.stringify(payload) });
    }
    const st = readLocalState();
    st.highlights = st.highlights || [];
    const hl = { id: st.next_id++, module_id: moduleId, ...payload, created_at: nowIso() };
    st.highlights.push(hl);
    writeLocalState(st);
    return { highlight: hl };
  },

  async updateHighlight(highlightId, payload) {
    if ((await ensureMode()) === "api") {
      return rawApi(`/api/highlights/${highlightId}`, { method: "PATCH", body: JSON.stringify(payload) });
    }
    const st = readLocalState();
    st.highlights = st.highlights || [];
    const hl = st.highlights.find((x) => x.id === highlightId);
    if (hl) Object.assign(hl, payload);
    writeLocalState(st);
    return { highlight: hl };
  },

  async deleteHighlight(highlightId) {
    if ((await ensureMode()) === "api") {
      return rawApi(`/api/highlights/${highlightId}`, { method: "DELETE" });
    }
    const st = readLocalState();
    st.highlights = (st.highlights || []).filter((x) => x.id !== highlightId);
    writeLocalState(st);
    return { deleted: true };
  },

  async getBootstrap() {
    if ((await ensureMode()) === "api") return rawApi("/api/bootstrap");
    const st = readLocalState();
    const qCounts = {};
    for (const q of _bundle.questions) qCounts[q.module_id] = (qCounts[q.module_id] || 0) + 1;

    const modules = _bundle.modules.map((m) => {
      const mp = st.module_progress[m.id] || {};
      return {
        id: m.id,
        discipline: m.discipline,
        discipline_label: m.discipline_label,
        order: m.order,
        title: m.title,
        subtitle: m.subtitle,
        priority: m.priority,
        estimated_minutes: m.estimated_minutes,
        sections_count: m.sections.length,
        questions_count: qCounts[m.id] || 0,
        status: mp.status || "pending",
        updated_at: mp.updated_at || "",
      };
    });

    const weeks = _bundle.weeks.map((w) => ({
      ...w,
      tasks: w.tasks.map((t) => ({ ...t, done: Boolean(st.plan_tasks[t.id]) })),
    }));

    return {
      exam: _bundle.exam,
      disciplines: _bundle.disciplines,
      cycle_blocks: _bundle.cycle_blocks,
      analytics: computeLocalAnalytics(st),
      modules,
      weeks,
      recent_sessions: st.sessions.slice().reverse().slice(0, 25),
      recent_simulados: st.simulados.slice().reverse().slice(0, 15),
    };
  },

  async patchSettings(payload) {
    if ((await ensureMode()) === "api") {
      return rawApi("/api/settings", { method: "PATCH", body: JSON.stringify(payload) });
    }
    const st = readLocalState();
    st.settings = { ...st.settings, ...payload };
    writeLocalState(st);
    return st.settings;
  },

  async createSession(payload) {
    if ((await ensureMode()) === "api") {
      return rawApi("/api/sessions", { method: "POST", body: JSON.stringify(payload) });
    }
    const st = readLocalState();
    const sess = {
      id: st.next_id++,
      study_date: payload.study_date || todayIso(),
      discipline: payload.discipline,
      module_id: payload.module_id || "",
      duration_seconds: Number(payload.duration_seconds),
      mode: payload.mode || "livre",
      notes: payload.notes || "",
      created_at: nowIso(),
    };
    st.sessions.push(sess);
    if (sess.duration_seconds >= 1200) {
      st.settings.cycle_index = (st.settings.cycle_index + 1) % _bundle.cycle_blocks.length;
    }
    writeLocalState(st);
    return { session: sess, analytics: computeLocalAnalytics(st) };
  },

  async deleteSession(id) {
    if ((await ensureMode()) === "api") {
      return rawApi(`/api/sessions/${id}`, { method: "DELETE" });
    }
    const st = readLocalState();
    st.sessions = st.sessions.filter((s) => s.id !== id);
    writeLocalState(st);
    return { deleted: true, analytics: computeLocalAnalytics(st) };
  },

  async getFlashcards(filters = {}) {
    if ((await ensureMode()) === "api") {
      const params = new URLSearchParams();
      if (filters.discipline && filters.discipline !== "all") params.set("discipline", filters.discipline);
      if (filters.moduleId && filters.moduleId !== "all") params.set("module_id", filters.moduleId);
      const qs = params.toString();
      return rawApi(`/api/flashcards${qs ? `?${qs}` : ""}`);
    }
    const cards = [];
    for (const mod of _bundle.modules) {
      if (filters.discipline && filters.discipline !== "all" && mod.discipline !== filters.discipline) continue;
      if (filters.moduleId && filters.moduleId !== "all" && mod.id !== filters.moduleId) continue;
      (mod.glossary || []).forEach((g, idx) => {
        cards.push({
          id: `fc-g-${mod.id}-${idx + 1}`,
          kind: "Conceito / Glossário",
          discipline: mod.discipline,
          module_id: mod.id,
          module_title: mod.title,
          front: g.term,
          hint: mod.discipline_label,
          back_title: g.pt,
          back_body: g.meaning,
        });
      });
      (mod.sections || []).forEach((sec) => {
        if (sec.check_question?.prompt && sec.check_question?.answer) {
          cards.push({
            id: `fc-c-${sec.id}`,
            kind: "Teste Relâmpago",
            discipline: mod.discipline,
            module_id: mod.id,
            module_title: mod.title,
            front: sec.check_question.prompt,
            hint: sec.heading,
            back_title: "Resposta explicada",
            back_body: sec.check_question.answer,
          });
        }
      });
    }
    return { total: cards.length, items: cards };
  },

  async getModuleDetail(moduleId) {
    if ((await ensureMode()) === "api") return rawApi(`/api/modules/${moduleId}`);
    const st = readLocalState();
    const mod = _bundle.modules.find((m) => m.id === moduleId);
    if (!mod) throw new Error("Apostila não encontrada.");
    const prog = st.module_progress[moduleId] || {};
    const latest = latestAttemptsMap(st);
    const modQuestions = _bundle.questions
      .filter((q) => q.module_id === moduleId)
      .map((q) => ({ ...q, last_attempt: latest[q.id] || null }));
    return {
      ...mod,
      questions_count: modQuestions.length,
      module_questions: modQuestions,
      status: prog.status || "pending",
      notes: prog.notes || "",
      read_sections: prog.read_sections || [],
      highlights: (st.highlights || []).filter((h) => h.module_id === moduleId),
      updated_at: prog.updated_at || "",
    };
  },

  async updateModuleProgress(moduleId, payload) {
    if ((await ensureMode()) === "api") {
      return rawApi(`/api/modules/${moduleId}/progress`, { method: "PUT", body: JSON.stringify(payload) });
    }
    const st = readLocalState();
    const prev = st.module_progress[moduleId] || { notes: "" };
    const next = {
      module_id: moduleId,
      status: payload.status,
      notes: payload.notes !== undefined ? payload.notes : prev.notes || "",
      updated_at: nowIso(),
    };
    st.module_progress[moduleId] = next;
    writeLocalState(st);
    return { progress: next, analytics: computeLocalAnalytics(st) };
  },

  async listQuestions(filters) {
    if ((await ensureMode()) === "api") {
      const params = new URLSearchParams();
      if (filters.discipline && filters.discipline !== "all") params.set("discipline", filters.discipline);
      if (filters.moduleId && filters.moduleId !== "all") params.set("module_id", filters.moduleId);
      if (filters.difficulty && filters.difficulty !== "all") params.set("difficulty", filters.difficulty);
      if (filters.status && filters.status !== "all") params.set("status", filters.status);
      if (filters.searchQuery && filters.searchQuery.trim()) params.set("q", filters.searchQuery.trim());
      return rawApi(`/api/questions?${params.toString()}`);
    }
    const st = readLocalState();
    const latest = latestAttemptsMap(st);
    const bm = new Set(st.bookmarks);
    const qLow = (filters.searchQuery || "").trim().toLowerCase();
    const modsById = Object.fromEntries(_bundle.modules.map((m) => [m.id, m]));

    const items = _bundle.questions
      .filter((item) => {
        if (filters.discipline && filters.discipline !== "all" && item.discipline !== filters.discipline) return false;
        if (filters.moduleId && filters.moduleId !== "all" && item.module_id !== filters.moduleId) return false;
        if (filters.difficulty && filters.difficulty !== "all" && item.difficulty.toLowerCase() !== filters.difficulty.toLowerCase()) return false;
        const att = latest[item.id];
        if (filters.status === "unanswered" && att) return false;
        if (filters.status === "wrong" && (!att || att.is_correct)) return false;
        if (filters.status === "correct" && (!att || !att.is_correct)) return false;
        if (filters.status === "bookmarked" && !bm.has(item.id)) return false;
        if (qLow) {
          const blob = `${item.topic} ${item.stem} ${item.explanation} ${Object.values(item.options).join(" ")}`.toLowerCase();
          if (!blob.includes(qLow)) return false;
        }
        return true;
      })
      .map((item) => ({
        ...item,
        module_title: modsById[item.module_id]?.title || item.module_id,
        bookmarked: bm.has(item.id),
        last_attempt: latest[item.id] || null,
      }));

    return { total: items.length, items };
  },

  async answerQuestion(questionId, selectedOption) {
    if ((await ensureMode()) === "api") {
      return rawApi(`/api/questions/${questionId}/answer`, {
        method: "POST",
        body: JSON.stringify({ selected_option: selectedOption }),
      });
    }
    const st = readLocalState();
    const q = _bundle.questions.find((x) => x.id === questionId);
    if (!q) throw new Error("Questão não encontrada.");
    const isCorrect = selectedOption === q.answer;
    const att = {
      id: st.next_id++,
      question_id: q.id,
      discipline: q.discipline,
      module_id: q.module_id,
      selected_option: selectedOption,
      is_correct: isCorrect,
      answered_at: nowIso(),
    };
    st.attempts.push(att);
    writeLocalState(st);
    return {
      question_id: q.id,
      selected_option: selectedOption,
      correct_option: q.answer,
      is_correct: isCorrect,
      explanation: q.explanation,
      attempt: att,
      analytics: computeLocalAnalytics(st),
    };
  },

  async toggleBookmark(questionId) {
    if ((await ensureMode()) === "api") {
      return rawApi(`/api/questions/${questionId}/bookmark`, { method: "POST" });
    }
    const st = readLocalState();
    const idx = st.bookmarks.indexOf(questionId);
    let bookmarked = false;
    if (idx >= 0) st.bookmarks.splice(idx, 1);
    else {
      st.bookmarks.push(questionId);
      bookmarked = true;
    }
    writeLocalState(st);
    return { question_id: questionId, bookmarked };
  },

  async generateSimulado(kind) {
    if ((await ensureMode()) === "api") {
      return rawApi("/api/simulado/generate", {
        method: "POST",
        body: JSON.stringify({ kind, prioritize_unanswered: true }),
      });
    }
    const st = readLocalState();
    const latest = latestAttemptsMap(st);
    const modsById = Object.fromEntries(_bundle.modules.map((m) => [m.id, m]));
    let selected = [];
    let durationLimit = 210 * 60;

    if (kind === "erros") {
      const wr = _bundle.questions.filter((q) => latest[q.id] && !latest[q.id].is_correct);
      if (!wr.length) throw new Error("Seu Caderno de Erros está vazio. Responda algumas questões primeiro.");
      selected = shuffle(wr).slice(0, 20);
      durationLimit = Math.max(20, selected.length * 3) * 60;
    } else {
      const ti = _bundle.questions.filter((q) => q.discipline === "ti");
      const leg = _bundle.questions.filter((q) => q.discipline === "legislacao");
      const pt = _bundle.questions.filter((q) => q.discipline === "portugues");
      if (kind === "completo") {
        selected = [
          ...pickBalanced(pt, 10, latest, true),
          ...pickBalanced(leg, 15, latest, true),
          ...pickBalanced(ti, 25, latest, true),
        ];
        durationLimit = 210 * 60;
      } else {
        selected = [
          ...pickBalanced(pt, 4, latest, true),
          ...pickBalanced(leg, 6, latest, true),
          ...pickBalanced(ti, 10, latest, true),
        ];
        durationLimit = 80 * 60;
      }
    }

    return {
      kind,
      duration_limit_seconds: durationLimit,
      total_questions: selected.length,
      questions: selected.map((q, idx) => ({
        number: idx + 1,
        id: q.id,
        discipline: q.discipline,
        module_id: q.module_id,
        module_title: modsById[q.module_id]?.title || q.module_id,
        topic: q.topic,
        difficulty: q.difficulty,
        style_tag: q.style_tag,
        stem: q.stem,
        options: q.options,
      })),
    };
  },

  async submitSimulado(payload) {
    if ((await ensureMode()) === "api") {
      return rawApi("/api/simulado/submit", { method: "POST", body: JSON.stringify(payload) });
    }
    const st = readLocalState();
    const byId = Object.fromEntries(_bundle.questions.map((q) => [q.id, q]));
    let cTi = 0, cLeg = 0, cPt = 0, tTi = 0, tLeg = 0, tPt = 0;
    const details = [];

    for (const qid of payload.question_ids) {
      const q = byId[qid];
      if (!q) continue;
      const sel = payload.answers[qid] || "";
      const ok = Boolean(sel) && sel === q.answer;
      if (q.discipline === "ti") { tTi++; if (ok) cTi++; }
      else if (q.discipline === "legislacao") { tLeg++; if (ok) cLeg++; }
      else if (q.discipline === "portugues") { tPt++; if (ok) cPt++; }

      details.push({
        question_id: q.id,
        discipline: q.discipline,
        module_id: q.module_id,
        topic: q.topic,
        stem: q.stem,
        options: q.options,
        selected_option: sel,
        correct_option: q.answer,
        is_correct: ok,
        explanation: q.explanation,
      });

      if (sel) {
        st.attempts.push({
          id: st.next_id++,
          question_id: q.id,
          discipline: q.discipline,
          module_id: q.module_id,
          selected_option: sel,
          is_correct: ok,
          answered_at: nowIso(),
        });
      }
    }

    const totalQ = details.length;
    const correctTotal = cTi + cLeg + cPt;
    const isFull = payload.kind === "completo" && totalQ === 50;
    const score = isFull ? 2 * correctTotal : Math.round((correctTotal / Math.max(1, totalQ)) * 10000) / 100;
    const approved = isFull ? (score >= 50 && cTi >= 5 && cLeg >= 2 && cPt >= 2) : score >= 50;

    const sim = {
      id: st.next_id++,
      kind: payload.kind,
      total_questions: totalQ,
      correct_total: correctTotal,
      correct_ti: cTi,
      correct_leg: cLeg,
      correct_pt: cPt,
      score_points: score,
      approved,
      duration_seconds: payload.duration_seconds,
      details,
      created_at: nowIso(),
    };
    st.simulados.push(sim);

    if (payload.duration_seconds >= 60) {
      st.sessions.push({
        id: st.next_id++,
        study_date: todayIso(),
        discipline: "ti",
        module_id: "",
        duration_seconds: payload.duration_seconds,
        mode: `simulado_${payload.kind}`,
        notes: `Simulado ${payload.kind}: ${correctTotal}/${totalQ} acertos (${score.toFixed(1)} pts)`,
        created_at: nowIso(),
      });
    }

    writeLocalState(st);
    return {
      simulado: sim,
      breakdown: {
        ti: { correct: cTi, total: tTi, min_required: isFull ? 5 : 0 },
        legislacao: { correct: cLeg, total: tLeg, min_required: isFull ? 2 : 0 },
        portugues: { correct: cPt, total: tPt, min_required: isFull ? 2 : 0 },
      },
      analytics: computeLocalAnalytics(st),
    };
  },

  async togglePlanTask(taskId, done) {
    if ((await ensureMode()) === "api") {
      return rawApi(`/api/plan/tasks/${taskId}`, { method: "PUT", body: JSON.stringify({ done }) });
    }
    const st = readLocalState();
    st.plan_tasks[taskId] = Boolean(done);
    writeLocalState(st);
    return { task_id: taskId, done: Boolean(done) };
  },
};
