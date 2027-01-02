const screens = {
  welcome: document.getElementById("screen-welcome"),
  about: document.getElementById("screen-about"),
  contact: document.getElementById("screen-contact"),
  auth: document.getElementById("screen-auth"),
  track: document.getElementById("screen-track"),
  home: document.getElementById("screen-home"),
  chapters: document.getElementById("screen-chapters"),
  chapterSets: document.getElementById("screen-chapter-sets"),
  mocks: document.getElementById("screen-mocks"),
  updates: document.getElementById("screen-updates"),
  schools: document.getElementById("screen-schools"),
  pilots: document.getElementById("screen-pilots"),
  brief: document.getElementById("screen-brief"),
  quiz: document.getElementById("screen-quiz"),
  result: document.getElementById("screen-result"),
  answers: document.getElementById("screen-answers"),
  history: document.getElementById("screen-history"),
  studio: document.getElementById("screen-studio"),
  profile: document.getElementById("screen-profile"),
};

const tabbar = document.getElementById("tabbar");
let authMode = "signup";
let currentUser = null;
let subjects = [];
let quiz = null;
let timerId = null;
let answersReturn = "result";
let answersAttempt = null;
let finishing = false;
let auditFilter = { status: "", subject: "" };
let chapterSetsParent = "air-regulations";
let navBrowse = null;
let navCatalog = null;
let lessonTimer = null;
let lessonPlaying = false;

function stopLessonVideo() {
  lessonPlaying = false;
  if (lessonTimer) {
    window.clearInterval(lessonTimer);
    lessonTimer = null;
  }
  if (window.ConceptVideos) window.ConceptVideos.stop();
  const playBtn = document.getElementById("lessonPlay");
  if (playBtn) playBtn.textContent = "Play explanation video";
  const overlay = document.getElementById("lessonOverlay");
  if (overlay) overlay.classList.remove("playing");
  const video = document.getElementById("lessonVideoEl");
  if (video) {
    video.pause();
  }
}

function stopSpeak() {
  stopLessonVideo();
}

// Explanation videos are switched off: hide every video element in the lesson card.
(function hideLessonVideoStyles() {
  const style = document.createElement("style");
  style.textContent =
    "#lessonStage, #lessonPlay, #lessonYoutubeWrap, #lessonImageCap, #lessonVideoCaption, #lessonBar, #lessonOverlay { display: none !important; }";
  document.head.appendChild(style);
  const bar = document.getElementById("lessonBar");
  const wrap = bar && bar.parentElement;
  if (wrap && wrap.id !== "quizLesson" && wrap.children.length === 1) wrap.style.display = "none";
})();

function csrfToken() {
  const match = document.cookie.match(/(?:^|; )csrftoken=([^;]+)/);
  return match ? decodeURIComponent(match[1]) : "";
}

function setServerOnline(ok) {
  const el = document.getElementById("serverBanner");
  if (el) el.classList.toggle("hidden", ok);
}

function fail(code, message) {
  const err = new Error(message);
  err.code = code;
  return err;
}

async function api(path, options = {}) {
  const headers = { Accept: "application/json", ...(options.headers || {}) };
  if (options.body) headers["Content-Type"] = "application/json";
  const token = csrfToken();
  if (token) headers["X-CSRFToken"] = token;
  let res;
  try {
    res = await fetch(`/api/${path}`, {
      credentials: "same-origin",
      ...options,
      headers,
    });
  } catch {
    setServerOnline(false);
    throw fail("offline", "Practice server is not running.");
  }
  setServerOnline(true);
  const data = await res.json().catch(() => ({}));
  if (res.status === 401) {
    throw fail("auth", data.error || "Please log in.");
  }
  if (!res.ok) {
    throw new Error(data.error || "Request failed.");
  }
  return data;
}

function publicRouteFromLocation() {
  const path = (location.pathname || "/").replace(/\/+$/, "") || "/";
  const hash = (location.hash || "").replace(/^#/, "");
  if (hash === "about" || path === "/about") return "about";
  if (hash === "contact" || path === "/contact") return "contact";
  if (hash === "login" || path === "/login") return "login";
  if (hash === "signup" || path === "/signup") return "signup";
  return "home";
}

function setPublicUrl(route) {
  const next = route === "home" ? "/" : "/" + route;
  if (location.pathname !== next || location.hash) {
    history.replaceState(null, "", next);
  }
}

function showScreen(name) {
  Object.values(screens).forEach((el) => el.classList.remove("active"));
  screens[name].classList.add("active");
  const featurePage = ["updates", "schools", "pilots"].includes(name);
  const inApp = ["home", "chapters", "chapterSets", "mocks", "history", "studio", "profile"].includes(name) || (featurePage && Boolean(currentUser));
  const publicPage = ["welcome", "about", "contact", "auth"].includes(name) || (featurePage && !currentUser);
  tabbar.classList.toggle("visible", inApp);
  document.body.classList.toggle("public-site", publicPage);
  document.querySelectorAll(".tab").forEach((t) => {
    const tabName = ["chapters", "chapterSets", "mocks", "updates", "schools", "pilots", "studio"].includes(name) ? "home" : name;
    t.classList.toggle("active", inApp && t.dataset.tab === tabName);
  });
  document.querySelectorAll(".site-link").forEach((t) => {
    const map = {
      navPublicHome: "welcome",
      navAbout: "about",
      navContact: "contact",
      navHome: "home",
      navHistory: "history",
      navProfile: "profile",
      navLogin: "auth",
      navSignup: "auth",
    };
    let active = map[t.id] === name;
    if (t.id === "navLogin") active = name === "auth" && authMode === "login";
    if (t.id === "navSignup") active = name === "auth" && authMode === "signup";
    if (t.id === "navPublicHome") active = name === "welcome";
    t.classList.toggle("active", active);
  });
  if (name === "welcome") setPublicUrl("home");
  if (name === "about") setPublicUrl("about");
  if (name === "contact") setPublicUrl("contact");
  if (name === "auth") setPublicUrl(authMode === "login" ? "login" : authMode === "signup" ? "signup" : "login");
  if (inApp && location.pathname !== "/") setPublicUrl("home");
}

function setLoggedInNav(on) {
  ["navHome", "navHistory", "navNotify", "navProfile"].forEach((id) => {
    document.getElementById(id).classList.toggle("hidden", !on);
  });
  ["navPublicHome", "navLogin", "navSignup", "aboutSignup", "aboutLogin", "contactSignup", "contactLogin"].forEach((id) => {
    document.getElementById(id).classList.toggle("hidden", on);
  });
}

function openAuth(mode) {
  setAuthMode(mode);
  showScreen("auth");
}

function openPublicHome() {
  if (currentUser) {
    enterApp();
    return;
  }
  showScreen("welcome");
}

function initials(name) {
  return (name || "GP")
    .split(" ")
    .filter(Boolean)
    .slice(0, 2)
    .map((p) => p[0].toUpperCase())
    .join("");
}

function setAuthMode(mode) {
  authMode = mode;
  const signup = mode === "signup";
  const reset = mode === "reset";
  document.getElementById("authTitle").textContent = signup
    ? "Create account"
    : reset
      ? "Reset password"
      : "Log in";
  document.getElementById("authSub").textContent = signup
    ? "Enter name, mobile number and email ID to start practising DGCA papers."
    : reset
      ? "Enter the email and mobile number on your account, then choose a new password."
      : "Use the email and password you registered with.";
  document.getElementById("signupFields").classList.toggle("hidden", !signup);
  document.getElementById("resetFields").classList.toggle("hidden", !reset);
  document.getElementById("forgotPassword").classList.toggle("hidden", mode !== "login");
  document.getElementById("passwordLabel").textContent = reset ? "New password" : "Password";
  document.getElementById("authSubmit").textContent = signup
    ? "Create account"
    : reset
      ? "Save new password"
      : "Log in";
  document.getElementById("switchText").textContent = signup
    ? "Already flying with us?"
    : reset
      ? "Remembered it?"
      : "New student?";
  document.getElementById("switchAuth").textContent = mode === "login" ? "Create account" : "Log in";
  document.getElementById("authError").textContent = "";
  document.getElementById("password").autocomplete = mode === "login" ? "current-password" : "new-password";
}

function validMobile(n) {
  return /^[6-9]\d{9}$/.test(n);
}

function validEmail(e) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e);
}

async function enterApp() {
  setLoggedInNav(true);
  if (!currentUser.track) {
    document.getElementById("trackError").textContent = "";
    showScreen("track");
    return;
  }
  await renderHome();
  showScreen("home");
}

async function chooseTrack(track) {
  document.getElementById("trackError").textContent = "";
  currentUser = await api("track/", {
    method: "POST",
    body: JSON.stringify({ track }),
  });
  await renderHome();
  showScreen("home");
}

function showPublicRoute() {
  const route = publicRouteFromLocation();
  if (route === "about") showScreen("about");
  else if (route === "contact") showScreen("contact");
  else if (route === "login") openAuth("login");
  else if (route === "signup") openAuth("signup");
  else showScreen("welcome");
}

async function boot() {
  try {
    currentUser = await api("me/");
    const route = publicRouteFromLocation();
    if (route === "about" || route === "contact") {
      setLoggedInNav(true);
      showScreen(route);
      return;
    }
    await enterApp();
  } catch (err) {
    if (err.code === "offline") {
      setServerOnline(false);
      if (currentUser) return;
      showPublicRoute();
      return;
    }
    currentUser = null;
    setLoggedInNav(false);
    showPublicRoute();
  }
}

function isFounder() {
  return Boolean(currentUser && currentUser.isFounder);
}

async function renderHome() {
  const founder = isFounder();
  document.querySelector(".hello").classList.toggle("founder-hello", founder);
  document.getElementById("homeGreeting").textContent = founder ? "Founder" : "Welcome aboard";
  document.getElementById("homeName").textContent = founder
    ? currentUser.name
    : currentUser.name.split(" ")[0] || "Pilot";
  document.getElementById("homeAvatar").textContent = initials(currentUser.name);
  document.getElementById("studioBtn").classList.toggle("hidden", !founder);
  const stats = currentUser.stats || {};
  document.getElementById("statTests").textContent = String(stats.tests || 0);
  document.getElementById("statBest").textContent = stats.best == null ? "—" : `${stats.best}%`;
  document.getElementById("statAvg").textContent = stats.avg == null ? "—" : `${stats.avg}%`;
  const atpl = currentUser.track === "atpl";
  document.getElementById("practiceTitle").textContent = atpl ? "ATPL practice" : "CPL practice";
  document.getElementById("practiceNote").textContent = atpl
    ? "ATPL chapters use the same computer-exam controls. Pass mark 70%. No negative marking."
    : "Open a subject for the DGCA paper or a chapter. Timer, options and palette follow the computer exam.";
  document.getElementById("mixedTitle").textContent = atpl ? "All ATPL mock tests" : "All mock tests";
  document.getElementById("mixedBlurb").textContent = atpl
    ? "10 ATPL sets · 50 questions · about 75 min · pass 70% · no negative marking"
    : "10 full-syllabus sets · 50 questions · about 75 min · practice mix, not one DGCA subject paper";

  const data = await api("subjects/");
  subjects = data.subjects || [];
  document.getElementById("subjectList").innerHTML = subjects
    .map(
      (s) => `
    <button class="subject" data-subject="${s.id}" type="button">
      <span class="badge">${s.questionCount ?? 0}</span>
      <span>
        <strong>${s.name}</strong>
        <p>${s.questionCount ?? 0} questions · ${s.verifiedCount ?? 0} verified · ${escapeHtml(s.blurb)}</p>
      </span>
      <span class="chev">›</span>
    </button>`
    )
    .join("");
  if (window.refreshDgcaNotifications) {
    window.refreshDgcaNotifications().catch(() => {});
  }
}

function renderProfile() {
  const role = isFounder() ? "Founder (owner)" : "Student";
  const licence = currentUser.track === "atpl" ? "ATPL" : currentUser.track === "cpl" ? "CPL" : "Not chosen";
  document.getElementById("switchTrack").textContent = currentUser.track === "atpl" ? "Switch to CPL" : "Switch to ATPL";
  document.getElementById("profileCard").innerHTML = `
    <div class="profile-row"><span>Name</span><strong>${escapeHtml(currentUser.name)}</strong></div>
    <div class="profile-row"><span>Licence bank</span><strong>${licence}</strong></div>
    <div class="profile-row"><span>Role</span><strong>${role}</strong></div>
    <div class="profile-row"><span>Mobile</span><strong>${escapeHtml(currentUser.mobile)}</strong></div>
    <div class="profile-row"><span>Email ID</span><strong>${escapeHtml(currentUser.email)}</strong></div>
    <div class="profile-row" style="border:0"><span>Member since</span><strong>${escapeHtml(currentUser.joined)}</strong></div>
  `;
}

async function renderStudio() {
  const data = await api("studio/");
  document.getElementById("studioAvatar").textContent = initials(currentUser.name);
  document.getElementById("studioStats").innerHTML = `
    <div class="stat"><b>${data.studentCount}</b><span>Students</span></div>
    <div class="stat"><b>${data.questionCount}</b><span>Questions</span></div>
    <div class="stat"><b>${data.flaggedCount}</b><span>Need review</span></div>
  `;
  document.getElementById("studioSubjects").innerHTML = (data.subjects || [])
    .map(
      (s) => `
      <div class="history-item">
        <strong>${escapeHtml(s.name)}</strong>
        <p class="explain">${s.count} questions in the bank</p>
      </div>`
    )
    .join("");
  try {
    await renderAuditPanel();
  } catch (err) {
    const meta = document.getElementById("auditMeta");
    if (meta) meta.textContent = err.message || "Audit panel unavailable.";
  }
  const students = data.students || [];
  document.getElementById("studioStudents").innerHTML = students.length
    ? students
        .map(
          (s) => `
      <div class="history-item">
        <strong>${escapeHtml(s.name)}</strong>
        <p class="explain">${escapeHtml(s.email)} · ${escapeHtml(s.mobile)} · ${s.tests} tests · joined ${escapeHtml(s.joined)}</p>
      </div>`
        )
        .join("")
    : `<p class="empty">No student accounts yet. People who Create account will show here.</p>`;
}

async function renderAuditPanel() {
  const summary = await api("studio/audit/");
  const by = summary.byStatus || {};
  const remaining = summary.remaining ?? "—";
  document.getElementById("auditStats").innerHTML = `
    <div class="stat"><b>${summary.auditedCount || 0}</b><span>Audited</span></div>
    <div class="stat"><b>${remaining}</b><span>Left</span></div>
    <div class="stat"><b>${by.incorrect || 0}</b><span>Incorrect</span></div>
    <div class="stat"><b>${by.needs_expert_review || 0}</b><span>Expert</span></div>
  `;
  const subjectEl = document.getElementById("auditSubject");
  const current = auditFilter.subject;
  subjectEl.innerHTML = `<option value="">All subjects</option>${(summary.subjects || [])
    .map(
      (s) =>
        `<option value="${escapeHtml(s.id)}" ${s.id === current ? "selected" : ""}>${escapeHtml(s.name)} · ${s.remaining} left / ${s.total}</option>`
    )
    .join("")}`;
  document.querySelectorAll("[data-audit-status]").forEach((btn) => {
    btn.classList.toggle("on", btn.dataset.auditStatus === auditFilter.status);
  });
  const last = summary.lastRun;
  let meta = summary.llmReady
    ? "AI key is set. Verified only when the independent solve matches and citations are strong."
    : "No AI key yet. Find duplicates now, or set OPENAI_API_KEY / ANTHROPIC_API_KEY on the server.";
  if (last) {
    meta += ` Last run #${last.id}: ${last.status}, ${last.processed} items.`;
  }
  document.getElementById("auditMeta").textContent = meta;
  const params = new URLSearchParams();
  if (auditFilter.status) params.set("status", auditFilter.status);
  if (auditFilter.subject) params.set("subject", auditFilter.subject);
  const qs = params.toString();
  const list = await api(`studio/audit/results/${qs ? `?${qs}` : ""}`);
  const rows = list.results || [];
  document.getElementById("auditList").innerHTML = rows.length
    ? rows
        .map(
          (r) => `
      <button class="history-item" type="button" data-audit="${r.id}">
        <strong>${escapeHtml(r.status)}</strong>
        <p class="explain">${escapeHtml(r.subject || "")} · ${escapeHtml((r.text || "").slice(0, 140))}</p>
      </button>`
        )
        .join("")
    : `<p class="empty">No rows in this filter. Run AI verify or duplicates.</p>`;
}

function letterOf(index) {
  return ["A", "B", "C", "D"][index] || "—";
}

async function openAuditDetail(id) {
  const data = await api(`studio/audit/results/${id}/`);
  const box = document.getElementById("auditDetail");
  box.classList.remove("hidden");
  const opts = (data.options || [])
    .map((o, i) => `${letterOf(i)}. ${escapeHtml(o)}${i === data.storedAnswer ? " (stored)" : ""}`)
    .join("<br>");
  const refs = (data.references || [])
    .map((r) => escapeHtml(r.title || r.cite || JSON.stringify(r)))
    .join("<br>");
  const issues = (data.issues || []).map((x) => escapeHtml(String(x))).join(" · ");
  box.innerHTML = `
    <p class="kicker">${escapeHtml(data.status)} · ${escapeHtml(data.subject || "")} / ${escapeHtml(data.chapter || "")}</p>
    <h3>${escapeHtml(data.text || "")}</h3>
    <p>${opts}</p>
    <p>Stored: <strong>${letterOf(data.storedAnswer)}</strong> · AI chose: <strong>${letterOf(data.independentAnswer)}</strong> · confidence ${Number(data.confidence || 0).toFixed(2)}</p>
    <p>${escapeHtml(data.storedExplain || "")}</p>
    <p class="explain">${escapeHtml(data.reasoning || "")}</p>
    <p class="explain">${issues || "No extra issues."}</p>
    ${refs ? `<p class="explain">${refs}</p>` : ""}
    <label class="audit-label" for="auditNote">Founder note</label>
    <textarea id="auditNote">${escapeHtml(data.founderNote || "")}</textarea>
    <button class="btn btn-primary" type="button" data-audit-action="verified" data-id="${data.id}">Confirm verified</button>
    <button class="btn btn-ghost" type="button" data-audit-action="needs_expert_review" data-id="${data.id}">Keep for expert</button>
    <button class="btn btn-ghost" type="button" data-audit-action="incorrect" data-id="${data.id}">Mark incorrect</button>
  `;
}

async function runAuditBatch(duplicatesOnly) {
  const btn = document.getElementById("auditRunBtn");
  const dupBtn = document.getElementById("auditDupBtn");
  btn.disabled = true;
  dupBtn.disabled = true;
  document.getElementById("auditMeta").textContent = duplicatesOnly
    ? "Scanning duplicates…"
    : "AI is solving a small batch. Questions are not overwritten.";
  try {
    const result = await api("studio/audit/runs/", {
      method: "POST",
      body: JSON.stringify({
        batchSize: 3,
        duplicatesOnly: Boolean(duplicatesOnly),
        subject: auditFilter.subject || "",
      }),
    });
    document.getElementById("auditMeta").textContent = `Run ${result.runId}: ${result.status}, ${result.processed} checked.`;
    await renderStudio();
  } catch (err) {
    document.getElementById("auditMeta").textContent = err.message;
  } finally {
    btn.disabled = false;
    dupBtn.disabled = false;
  }
}

document.getElementById("auditRunBtn").addEventListener("click", () => runAuditBatch(false));
document.getElementById("auditDupBtn").addEventListener("click", () => runAuditBatch(true));
document.getElementById("auditSubject").addEventListener("change", async (e) => {
  auditFilter.subject = e.target.value;
  await renderAuditPanel();
});
document.getElementById("auditFilters").addEventListener("click", async (e) => {
  const btn = e.target.closest("[data-audit-status]");
  if (!btn) return;
  auditFilter.status = btn.dataset.auditStatus || "";
  await renderAuditPanel();
});
document.getElementById("auditList").addEventListener("click", async (e) => {
  const item = e.target.closest("[data-audit]");
  if (!item) return;
  await openAuditDetail(item.dataset.audit);
});
document.getElementById("auditDetail").addEventListener("click", async (e) => {
  const btn = e.target.closest("[data-audit-action]");
  if (!btn) return;
  const note = document.getElementById("auditNote");
  try {
    await api(`studio/audit/results/${btn.dataset.id}/status/`, {
      method: "POST",
      body: JSON.stringify({ status: btn.dataset.auditAction, note: note ? note.value : "" }),
    });
    await renderAuditPanel();
    await openAuditDetail(btn.dataset.id);
  } catch (err) {
    document.getElementById("auditMeta").textContent = err.message;
  }
});

async function renderHistory() {
  const list = document.getElementById("historyList");
  const data = await api("attempts/");
  const attempts = data.attempts || [];
  if (!attempts.length) {
    list.innerHTML = `<p class="empty">No practice tests yet. Take a paper from Home, then view answers here.</p>`;
    return;
  }
  list.innerHTML = attempts
    .map(
      (a) => `
      <button class="history-item" data-attempt="${a.id}" type="button">
        <strong>${escapeHtml(a.title)}</strong>
        <p class="explain">${a.score} / ${a.total} · ${a.percent}% · ${a.when}</p>
      </button>`
    )
    .join("");
}

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

function formatMinutes(mins) {
  const n = Number(mins) || 0;
  if (n < 60) return `${n} min`;
  const h = Math.floor(n / 60);
  const m = n % 60;
  return m ? `${h} h ${m} min` : `${h} h`;
}

let pendingPaper = null;
let briefReturn = "home";

function showBrief(paper) {
  const active = document.querySelector(".screen.active");
  if (active && active.id !== "screen-brief") briefReturn = active.id.replace("screen-", "");
  pendingPaper = paper;
  document.getElementById("briefTitle").textContent = paper.title;
  document.getElementById("briefBody").textContent =
    paper.instructions ||
    `${paper.questions.length} questions · ${paper.duration} minutes. Pass 70%. No negative marking.`;
  showScreen("brief");
}

function startQuiz(paper) {
  clearInterval(timerId);
  finishing = false;
  const total = paper.questions.length;
  quiz = {
    title: paper.title,
    subjectId: paper.subjectId,
    questions: paper.questions,
    answers: Array(total).fill(null),
    pending: Array(total).fill(undefined),
    revealed: Array(total).fill(false),
    marked: Array(total).fill(false),
    visited: Array(total).fill(false),
    index: 0,
    seconds: paper.duration * 60,
    marksEach: paper.marksEach || 1,
    passPercent: paper.passPercent || 70,
    timedOut: false,
    lastAttempt: null,
    note: "",
  };
  quiz.visited[0] = true;
  renderQuiz();
  showScreen("quiz");
  timerId = setInterval(() => {
    if (!quiz) return;
    quiz.seconds -= 1;
    if (quiz.seconds <= 0) {
      quiz.seconds = 0;
      quiz.timedOut = true;
      finishQuiz();
      return;
    }
    updateClock();
  }, 1000);
}

async function loadPaper(paperKey) {
  let path = `papers/${paperKey}/`;
  if (paperKey.startsWith("mock-")) {
    path = `papers/mocks/${paperKey.slice(5)}/`;
  } else if (paperKey.includes(":set-")) {
    const parts = paperKey.split(":");
    const chapter = parts[1];
    const num = parts[2].replace("set-", "");
    path = `papers/sets/${chapter}/${num}/`;
  } else if (paperKey.includes(":")) {
    const [slug, chapter] = paperKey.split(":");
    path = `papers/${slug}/?chapter=${encodeURIComponent(chapter)}`;
  }
  const paper = await api(path);
  if (!paper.questions || !paper.questions.length) {
    throw new Error("No questions in this paper yet.");
  }
  showBrief(paper);
}

function chapterCard(slug, ch) {
  if (ch.sets) {
    return `
      <button class="subject" data-open-sets="${ch.id}" data-set-name="${escapeHtml(ch.name)}" data-set-size="${ch.setSize}" data-sets="${ch.sets}" data-checked-size="${ch.checkedSetSize || 0}" data-total="${ch.count}" type="button">
        <span class="badge">${ch.count}</span>
        <span>
          <strong>${escapeHtml(ch.name)}</strong>
          <p>${ch.checkedSetSize || 0} questions that match the chapter come first. The other ${Math.max(ch.count - (ch.checkedSetSize || 0), 0)} come last.</p>
        </span>
        <span class="chev">›</span>
      </button>`;
  }
  const featured = ch.featured ? " featured" : "";
  const note = ch.featured
    ? `${ch.count} mathematical calculations · ${formatMinutes(ch.duration)} · worked answers after submit`
    : `${ch.count} questions · ${formatMinutes(ch.duration)} · same option rules as the exam`;
  return `
      <button class="subject${featured}" data-paper="${slug}:${ch.id}" type="button">
        <span class="badge">${ch.count}</span>
        <span>
          <strong>${escapeHtml(ch.name)}</strong>
          <p>${note}</p>
        </span>
        <span class="chev">›</span>
      </button>`;
}

function renderNavParts(data) {
  navBrowse = "parts";
  navCatalog = data;
  document.getElementById("chaptersBack").textContent = "‹ Home";
  document.getElementById("chaptersKicker").textContent = data.subject;
  document.getElementById("chaptersTitle").textContent = "Navigation";
  document.getElementById("chaptersAvatar").textContent = initials(currentUser.name);
  document.getElementById("chaptersHint").textContent =
    "Choose one of the three DGCA Air Navigation parts.";
  const rows = (data.parts || []).map(
    (part) => `
      <button class="subject" data-nav-part="${part.id}" type="button">
        <span class="badge">${part.count ?? 0}</span>
        <span>
          <strong>${escapeHtml(part.name)}</strong>
          <p>${part.count ?? 0} questions · ${escapeHtml(part.blurb || "")}</p>
        </span>
        <span class="chev">›</span>
      </button>`
  );
  rows.push(`
    <button class="subject featured" data-paper="air-navigation" type="button">
      <span class="badge">${data.paperQuestions ?? data.combinedCount ?? 0}</span>
      <span>
        <strong>DGCA paper</strong>
        <p>${data.paperQuestions ?? data.combinedCount ?? 0} questions · ${formatMinutes(data.combinedDuration)} · pass ${data.passPercent || 70}% · no negative marking</p>
      </span>
      <span class="chev">›</span>
    </button>`);
  document.getElementById("chapterList").innerHTML = rows.join("");
  showScreen("chapters");
}

async function openNavPart(partId) {
  const data = navCatalog || (await api("subjects/air-navigation/chapters/"));
  navCatalog = data;
  navBrowse = partId;
  const part = (data.parts || []).find((item) => item.id === partId);
  document.getElementById("chaptersBack").textContent = "‹ Navigation";
  document.getElementById("chaptersKicker").textContent = "Air Navigation";
  document.getElementById("chaptersTitle").textContent = part ? part.name : "Navigation";
  document.getElementById("chaptersAvatar").textContent = initials(currentUser.name);
  const rows = [];
  if (partId === "instruments") {
    document.getElementById("chaptersHint").textContent =
      "Calculations is a separate set of mathematical questions. The instrument chapters follow.";
    const chapters = (data.chapters || []).filter((ch) => ch.part === "instruments");
    const calculations = chapters.filter((ch) => ch.id === "inst-calculations");
    const topics = chapters.filter((ch) => ch.id !== "inst-calculations");
    calculations.forEach((ch) => rows.push(chapterCard("air-navigation", { ...ch, featured: true })));
    topics.forEach((ch) => rows.push(chapterCard("air-navigation", ch)));
  } else if (partId === "radio") {
    document.getElementById("chaptersHint").textContent =
      "Radio Navigation chapters: propagation, VDF, ADF, VOR, DME, ILS, radar and GNSS.";
    const radio = await api("subjects/radio-aids/chapters/");
    const radioChapters = (radio.chapters || []).filter((ch) => ch.id !== "_all");
    radioChapters.forEach((ch) => rows.push(chapterCard("radio-aids", ch)));
  } else {
    document.getElementById("chaptersHint").textContent =
      "General Navigation chapters from the DGCA syllabus.";
    (data.chapters || [])
      .filter((ch) => ch.part === "general")
      .forEach((ch) => rows.push(chapterCard("air-navigation", ch)));
  }
  document.getElementById("chapterList").innerHTML = rows.join("");
  showScreen("chapters");
}

function renderTgParts(data) {
  navBrowse = "tg-parts";
  navCatalog = data;
  document.getElementById("chaptersBack").textContent = "‹ Home";
  document.getElementById("chaptersKicker").textContent = data.subject;
  document.getElementById("chaptersTitle").textContent = "Technical General";
  document.getElementById("chaptersAvatar").textContent = initials(currentUser.name);
  document.getElementById("chaptersHint").textContent =
    "Choose Technical General theory or the Calculations set.";
  const rows = (data.parts || []).map(
    (part) => `
      <button class="subject" data-tg-part="${part.id}" type="button">
        <span class="badge">${part.count ?? 0}</span>
        <span>
          <strong>${escapeHtml(part.name)}</strong>
          <p>${part.count ?? 0} questions · ${escapeHtml(part.blurb || "")}</p>
        </span>
        <span class="chev">›</span>
      </button>`
  );
  rows.push(`
    <button class="subject featured" data-paper="tech-general" type="button">
      <span class="badge">${data.paperQuestions ?? data.combinedCount ?? 0}</span>
      <span>
        <strong>Full paper</strong>
        <p>${data.paperQuestions ?? data.combinedCount ?? 0} questions · ${formatMinutes(data.combinedDuration)} · pass ${data.passPercent || 70}% · no negative marking</p>
      </span>
      <span class="chev">›</span>
    </button>`);
  document.getElementById("chapterList").innerHTML = rows.join("");
  showScreen("chapters");
}

async function openTgPart(partId) {
  const data = navCatalog || (await api("subjects/tech-general/chapters/"));
  navCatalog = data;
  navBrowse = `tg-${partId}`;
  const part = (data.parts || []).find((item) => item.id === partId);
  document.getElementById("chaptersBack").textContent = "‹ Technical General";
  document.getElementById("chaptersKicker").textContent = "Technical General";
  document.getElementById("chaptersTitle").textContent = part ? part.name : "Technical General";
  document.getElementById("chaptersAvatar").textContent = initials(currentUser.name);
  const rows = [];
  if (partId === "calculations") {
    document.getElementById("chaptersHint").textContent =
      "Calculations is a separate set of mathematical questions. Chapter calculation sets follow.";
    const chapters = (data.chapters || []).filter((ch) => ch.part === "calculations");
    const calculations = chapters.filter((ch) => ch.id === "tg-calculations");
    const topics = chapters.filter((ch) => ch.id !== "tg-calculations");
    calculations.forEach((ch) => rows.push(chapterCard("tech-general", { ...ch, featured: true })));
    topics.forEach((ch) => rows.push(chapterCard("tech-general", ch)));
  } else {
    document.getElementById("chaptersHint").textContent =
      "Technical General theory chapters: aerodynamics, engines, propeller, systems, structures, stability and limitations.";
    (data.chapters || [])
      .filter((ch) => ch.part === "theory")
      .forEach((ch) => rows.push(chapterCard("tech-general", ch)));
  }
  document.getElementById("chapterList").innerHTML = rows.join("");
  showScreen("chapters");
}

async function openSubject(slug) {
  const data = await api(`subjects/${slug}/chapters/`);
  if (slug === "air-navigation" && data.parts && data.parts.length) {
    renderNavParts(data);
    return;
  }
  if (slug === "tech-general" && data.parts && data.parts.length) {
    renderTgParts(data);
    return;
  }
  navBrowse = null;
  navCatalog = null;
  document.getElementById("chaptersBack").textContent = "‹ Home";
  document.getElementById("chaptersTitle").textContent = "Chapter practice";
  document.getElementById("chaptersKicker").textContent = data.subject;
  document.getElementById("chaptersAvatar").textContent = initials(currentUser.name);
  document.getElementById("chaptersHint").textContent =
    data.hint ||
    "Practice every chapter here. Each card shows question count and verified count.";
  const rows = [];
  const catalog = data.chapters || [];
  catalog.forEach((ch) => {
    if (ch.sets) {
      rows.push(`
      <button class="subject" data-open-sets="${ch.id}" data-set-name="${escapeHtml(ch.name)}" data-set-size="${ch.setSize}" data-sets="${ch.sets}" data-checked-size="${ch.checkedSetSize || 0}" data-total="${ch.count}" type="button">
        <span class="badge">${ch.count}</span>
        <span>
          <strong>${escapeHtml(ch.name)}</strong>
          <p>${ch.checkedSetSize || 0} questions that match the chapter come first. The other ${Math.max(ch.count - (ch.checkedSetSize || 0), 0)} come last.</p>
        </span>
        <span class="chev">›</span>
      </button>`);
      return;
    }
    rows.push(`
      <button class="subject" data-paper="${slug}:${ch.id}" type="button">
        <span class="badge">${ch.count}</span>
        <span>
          <strong>${escapeHtml(ch.name)}</strong>
          <p>${ch.count} questions · ${formatMinutes(ch.duration)} · same option rules as the exam</p>
        </span>
        <span class="chev">›</span>
      </button>`);
  });
  const onlyAll = catalog.length === 1 && catalog[0].id === "_all";
  if (!onlyAll) {
    rows.push(`
    <button class="subject featured" data-paper="${slug}" type="button">
      <span class="badge">${data.paperQuestions ?? data.combinedCount ?? 0}</span>
      <span>
        <strong>${data.paperQuestions ? "DGCA paper" : "Full paper"}</strong>
        <p>${data.paperQuestions ?? data.combinedCount ?? 0} questions · ${formatMinutes(data.combinedDuration)} · pass ${data.passPercent || 70}% · no negative marking</p>
      </span>
      <span class="chev">›</span>
    </button>`);
  }
  document.getElementById("chapterList").innerHTML = rows.join("");
  showScreen("chapters");
}

function openChapterSets(chapterId, chapterName, setSize, checkedSize, setCount, totalCount) {
  chapterSetsParent = "air-regulations";
  const size = Number(setSize) || 30;
  const checked = Number(checkedSize) || 0;
  const total = Number(totalCount) || 0;
  const sets = Number(setCount) || 5;
  document.getElementById("chapterSetsKicker").textContent = chapterName;
  document.getElementById("chapterSetsAvatar").textContent = initials(currentUser.name);
  document.getElementById("chapterSetsHint").textContent =
    "Questions that match the chapter come first. Questions not found on those pages come last. No question is repeated in another set.";
  document.getElementById("chapterSetList").innerHTML = Array.from({ length: sets }, (_, i) => {
    const n = i + 1;
    const start = (n - 1) * size;
    const count = Math.max(0, Math.min(size, total - start));
    const end = start + count;
    const mins = formatMinutes(Math.max(1, Math.ceil(count * 120 / 50)));
    let note = `${count} questions · ${mins} · 2 marks each`;
    if (end <= checked) note = `${count} questions that match the chapter · ${mins}`;
    else if (start >= checked) note = `${count} questions not found on the chapter pages · ${mins}`;
    else note = `${count} questions · matching ones first · ${mins}`;
    return `
      <button class="subject" data-paper="air-regulations:${chapterId}:set-${n}" type="button">
        <span class="badge">${String(n).padStart(2, "0")}</span>
        <span>
          <strong>Set ${n}</strong>
          <p>${note}</p>
        </span>
        <span class="chev">›</span>
      </button>`;
  }).join("");
  showScreen("chapterSets");
}

function openMocks() {
  document.getElementById("mocksAvatar").textContent = initials(currentUser.name);
  document.getElementById("mockList").innerHTML = Array.from({ length: 10 }, (_, i) => {
    const n = i + 1;
    return `
      <button class="subject" data-paper="mock-${n}" type="button">
        <span class="badge">${String(n).padStart(2, "0")}</span>
        <span>
          <strong>Set ${n}</strong>
          <p>50 questions · about 75 min · pass 70% · no negative marking</p>
        </span>
        <span class="chev">›</span>
      </button>`;
  }).join("");
  showScreen("mocks");
}

function updateClock() {
  const left = Math.max(quiz.seconds, 0);
  const h = Math.floor(left / 3600);
  const m = Math.floor((left % 3600) / 60);
  const s = left % 60;
  const clock = document.getElementById("quizClock");
  clock.textContent = `${String(h).padStart(2, "0")}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
  clock.classList.toggle("warn", left > 0 && left <= 300);
}

function shownChoice(i) {
  if (quiz.pending[i] !== undefined) return quiz.pending[i];
  return quiz.answers[i];
}

function isDirty(i) {
  return quiz.pending[i] !== undefined && quiz.pending[i] !== quiz.answers[i];
}

function paletteClass(i) {
  if (isDirty(i)) return "hold";
  if (quiz.answers[i] != null) return "saved";
  return "open";
}

function renderQuiz() {
  const q = quiz.questions[quiz.index];
  const total = quiz.questions.length;
  const chosen = shownChoice(quiz.index);
  const revealed = Boolean(quiz.revealed[quiz.index]);
  quiz.visited[quiz.index] = true;
  const saved = quiz.answers.filter((a) => a != null).length;
  document.getElementById("quizSubject").textContent = quiz.title;
  document.getElementById("quizStatus").textContent = `Saved ${saved} · Question ${quiz.index + 1} of ${total}`;
  document.getElementById("quizBar").style.width = `${(saved / total) * 100}%`;
  document.getElementById("quizIndex").textContent = `Q${quiz.index + 1}`;
  document.getElementById("quizQuestion").textContent = q.q;
  document.getElementById("quizNote").textContent = quiz.note || "";
  updateClock();
  document.getElementById("quizOptions").innerHTML = q.options
    .map((opt, i) => {
      const classes = ["option"];
      if (revealed && q.answer === i) classes.push("correct");
      else if (revealed && chosen === i) classes.push("wrong");
      else if (chosen === i) classes.push("selected");
      return `<button class="${classes.join(" ")}" data-opt="${i}" type="button" aria-pressed="${chosen === i}" ${revealed ? "disabled" : ""}>${escapeHtml(opt)}</button>`;
    })
    .join("");
  document.getElementById("quizPrev").disabled = quiz.index === 0;
  document.getElementById("quizClear").disabled = chosen == null;
  document.getElementById("quizPalette").innerHTML = quiz.questions
    .map((_, i) => {
      const classes = ["pal", paletteClass(i)];
      if (i === quiz.index) classes.push("current");
      return `<button class="${classes.filter(Boolean).join(" ")}" data-jump="${i}" type="button">${i + 1}</button>`;
    })
    .join("");
  const lesson = document.getElementById("quizLesson");
  if (lesson) lesson.classList.add("hidden");
}

function goNext(note) {
  quiz.note = note || "";
  if (quiz.index < quiz.questions.length - 1) {
    quiz.index += 1;
    quiz.visited[quiz.index] = true;
  }
  renderQuiz();
}

function questionConcept(q) {
  if (q && q.concept) return q.concept;
  const t = `${(q && q.q) || ""} ${(q && q.explain) || ""} ${(q && q.whyCorrect) || ""} ${(q && q.chapter) || ""}`.toLowerCase();
  if (/dry adiabatic|dalr/.test(t)) {
    return { id: "dalr", rateC: 3, seaLevelC: 15, maxFt: 10000, durationMs: 12000, title: "Dry adiabatic lapse rate", hint: "Unsaturated air cools 3°C every 1,000 ft." };
  }
  if (/saturated adiabatic|salr/.test(t)) {
    return { id: "salr", rateC: 1.5, seaLevelC: 15, maxFt: 10000, durationMs: 12000, title: "Saturated adiabatic lapse rate", hint: "In cloud, temperature falls more slowly — about 1.5°C / 1,000 ft." };
  }
  if (/lapse|falls with height|2°c per 1000|2 c per 1000/.test(t)) {
    return { id: "isa-lapse", rateC: 2, seaLevelC: 15, maxFt: 10000, durationMs: 13000, title: "ISA lapse rate — temperature falling", hint: "Sea level +15°C. Every 1,000 ft the temperature falls 2°C." };
  }
  if (/lift/.test(t) && /wing|camber|pressure|aerofoil/.test(t)) {
    return { id: "lift", durationMs: 9000, title: "How a wing makes lift", hint: "Faster flow over the top → lower pressure → net lift." };
  }
  if (/glide path|glide slope/.test(t)) {
    return { id: "ils", durationMs: 9000, title: "ILS glide path about 3 degrees", hint: "The beam slopes down to the runway." };
  }
  if (/nationality|registration mark|vt-|indian civil aircraft/.test(t)) {
    return { id: "nationality-mark", durationMs: 14000, title: "Nationality mark on the aeroplane", hint: "India’s nationality mark is VT. Painted as VT-ABC." };
  }
  if (/nautical mile|1° of latitude/.test(t)) {
    return { id: "lat-nm", durationMs: 8000, title: "One degree of latitude is 60 NM", hint: "1 NM = 1 minute of latitude." };
  }
  if (/hypoxia|oxygen/.test(t) && /altitud|cabin|hypoxia/.test(t)) {
    return { id: "hypoxia", durationMs: 11000, title: "Oxygen falls as you climb", hint: "Partial pressure of oxygen drops with altitude." };
  }
  if (/\bqnh\b|\bqfe\b|altimeter setting/.test(t)) {
    return { id: "altimeter", durationMs: 11000, title: "Altimeter, QNH and QFE", hint: "QNH: AMSL. QFE: aerodrome." };
  }
  if (/\bvor\b|radial/.test(t)) {
    return { id: "vor", durationMs: 11000, title: "VOR radials from the station", hint: "A radial is the magnetic bearing FROM the VOR." };
  }
  if (/thunderstorm|cumulonimbus|\bcb\b/.test(t)) {
    return { id: "storm", durationMs: 11000, title: "Thunderstorm cell — stay clear", hint: "Avoid CB: turbulence, hail, icing, lightning." };
  }
  if (/warm front|cold front/.test(t)) {
    return { id: "fronts", durationMs: 10000, title: "Warm front and cold front", hint: "Cold front steep/showers. Warm front slope/layered cloud." };
  }
  if (/icao|chicago convention|\bdgca\b/.test(t)) {
    return { id: "icao", durationMs: 11000, title: "ICAO, DGCA and the Chicago Convention", hint: "ICAO writes SARPs. DGCA applies them in India." };
  }
  return {
    id: "lesson-sky",
    durationMs: 12000,
    title: "Explanation video",
    hint: "Watch the aeroplane. Your answer, then the correct answer.",
  };
}

function visualFor(q, chosen) {
  const concept = questionConcept(q);
  const extra = {
    options: q.options || [],
    chosen,
    answer: q.answer,
    correctLetter: q.correctLetter,
  };
  return { ...concept, ...extra };
}

function fillLessonCard(q, chosen, revealed) {
  const card = document.getElementById("quizLesson");
  const studyEl = document.getElementById("quizStudyRef");
  if (!revealed || q.explain == null) {
    card.classList.add("hidden");
    return;
  }
  const ok = chosen === q.answer;
  const letters = ["A", "B", "C", "D"];
  card.classList.remove("hidden", "ok", "no");
  card.classList.add(ok ? "ok" : "no");
  document.getElementById("lessonHeadline").textContent = "Explanation";
  const yourText = chosen == null ? "Not answered" : `${letters[chosen] || ""}. ${q.options[chosen] || ""}`;
  document.getElementById("lessonYourAns").textContent = yourText;
  document.getElementById("lessonYourWrap").classList.toggle("yours", !ok);
  const wrongEl = document.getElementById("lessonWhyWrong");
  if (!ok && q.whyWrong) {
    wrongEl.classList.remove("hidden");
    wrongEl.textContent = q.whyWrong;
    wrongEl.style.background = "";
    wrongEl.style.color = "";
    wrongEl.style.borderColor = "";
  } else if (ok) {
    wrongEl.classList.remove("hidden");
    wrongEl.textContent = "You picked the right option.";
    wrongEl.style.background = "rgba(46, 204, 113, 0.18)";
    wrongEl.style.color = "#c8f7da";
    wrongEl.style.borderColor = "rgba(46, 204, 113, 0.55)";
  } else {
    wrongEl.classList.add("hidden");
    wrongEl.textContent = "";
  }
  const correctLine = q.whyCorrect || q.explain || "";
  document.getElementById("lessonCorrectAns").textContent = `${q.correctLetter || letters[q.answer] || ""}. ${q.correctText || q.options[q.answer] || ""}`;
  document.getElementById("lessonWhyCorrect").textContent = correctLine;
  if (q.studyRef) {
    studyEl.classList.remove("hidden");
    studyEl.textContent = q.studyRef;
  } else {
    studyEl.classList.add("hidden");
  }
  // No explanation video: only the text explanation is shown.
  const yt = document.getElementById("lessonYoutube");
  if (yt) yt.removeAttribute("src");
}

function playExplanationVideo() {
  // Explanation videos are removed.
}

async function showQuizAnswer() {
  if (!quiz) return;
  const q = quiz.questions[quiz.index];
  const chosen = shownChoice(quiz.index);
  if (!quiz.revealed[quiz.index]) {
    try {
      const query = chosen == null ? "" : `?chosen=${encodeURIComponent(chosen)}`;
      const data = await api(`questions/${q.id}/reveal/${query}`);
      q.answer = data.answer;
      quiz.revealed[quiz.index] = true;
    } catch (err) {
      window.alert(err.message);
      return;
    }
  }
  if (chosen == null) quiz.note = "The correct option is green.";
  else if (chosen === q.answer) quiz.note = "Correct.";
  else quiz.note = "Wrong. The correct option is green.";
  renderQuiz();
}

async function finishQuiz() {
  if (finishing) return;
  finishing = true;
  stopSpeak();
  clearInterval(timerId);
  try {
    const attempt = await api("attempts/", {
      method: "POST",
      body: JSON.stringify({
        subjectId: quiz.subjectId,
        answers: quiz.questions.map((q, i) => ({ questionId: q.id, chosen: shownChoice(i) })),
      }),
    });
    quiz.lastAttempt = attempt;
    currentUser = await api("me/");
    showResult(attempt);
  } catch (err) {
    document.getElementById("resultTitle").textContent = "Could not save score";
    document.getElementById("scorePct").textContent = "!";
    document.getElementById("resultMeta").textContent = err.message;
    showScreen("result");
  }
}

function showResult(attempt) {
  const passAt = (quiz && quiz.passPercent) || 70;
  const each = (quiz && quiz.marksEach) || 1;
  const marks = attempt.score * each;
  const outOf = attempt.total * each;
  const passed = attempt.percent >= passAt;
  document.getElementById("resultTitle").textContent = quiz && quiz.timedOut
    ? (passed ? "Time is up · Pass" : "Time is up · Below pass mark")
    : (passed ? "Pass" : "Below pass mark");
  document.getElementById("scorePct").textContent = `${attempt.percent}%`;
  document.getElementById("scoreRing").style.setProperty("--pct", `${attempt.percent * 3.6}deg`);
  document.getElementById("resultMeta").textContent = `${marks} / ${outOf} marks · ${attempt.score} / ${attempt.total} correct · ${attempt.title}`;
  document.getElementById("resultRule").textContent = `Pass mark is ${passAt}%. No negative marking, so an unanswered question scores the same as a wrong one: zero. Open View answers to see the correct option.`;
  showScreen("result");
}

function showAnswers(attempt, back) {
  answersReturn = back;
  answersAttempt = attempt;
  document.getElementById("answersMeta").textContent = `${attempt.title} · ${attempt.score}/${attempt.total} · ${attempt.when}`;
  document.getElementById("answersList").innerHTML = (attempt.review || [])
    .map((item, i) => {
      const ok = item.chosen === item.answer;
      const letters = ["A", "B", "C", "D"];
      const chosenText = item.chosen == null ? "Not answered" : `${letters[item.chosen] || ""}. ${item.options[item.chosen]}`;
      const correctText = `${item.correctLetter || letters[item.answer] || ""}. ${item.correctText || item.options[item.answer] || ""}`;
      return `
        <article class="card answer-item">
          <span class="tag ${ok ? "ok" : "no"}">${ok ? "Correct" : "Wrong — see why"}</span>
          <h3>Q${i + 1}. ${escapeHtml(item.q)}</h3>
          <div class="answer-explain">
            <div class="ans-block ${ok ? "" : "yours"}">
              <span class="ans-label">Your answer</span>
              <p>${escapeHtml(chosenText)}</p>
              ${!ok && item.whyWrong ? `<p class="why-wrong">${escapeHtml(item.whyWrong)}</p>` : ""}
            </div>
            <div class="ans-block right">
              <span class="ans-label">Correct answer</span>
              <p>${escapeHtml(correctText)}</p>
              <p class="why-correct">${escapeHtml(item.whyCorrect || item.explain || "")}</p>
            </div>
          </div>
          ${item.studyRef ? `<p class="study-ref">${escapeHtml(item.studyRef)}</p>` : ""}
        </article>`;
    })
    .join("");
  showScreen("answers");
  tabbar.classList.remove("visible");
}

document.getElementById("goSignup").addEventListener("click", () => openAuth("signup"));
document.getElementById("goLogin").addEventListener("click", () => openAuth("login"));
document.getElementById("aboutSignup").addEventListener("click", () => openAuth("signup"));
document.getElementById("aboutLogin").addEventListener("click", () => openAuth("login"));
document.getElementById("contactSignup").addEventListener("click", () => openAuth("signup"));
document.getElementById("contactLogin").addEventListener("click", () => openAuth("login"));
document.getElementById("navLogin").addEventListener("click", () => openAuth("login"));
document.getElementById("navSignup").addEventListener("click", () => openAuth("signup"));
document.getElementById("navAbout").addEventListener("click", () => showScreen("about"));
document.getElementById("navContact").addEventListener("click", () => showScreen("contact"));
document.getElementById("navPublicHome").addEventListener("click", () => openPublicHome());
document.getElementById("brandHome").addEventListener("click", () => openPublicHome());
document.getElementById("authBack").addEventListener("click", () => showScreen("welcome"));
document.getElementById("switchAuth").addEventListener("click", () => {
  setAuthMode(authMode === "login" ? "signup" : "login");
  showScreen("auth");
});
document.getElementById("forgotPassword").addEventListener("click", () => {
  setAuthMode("reset");
  showScreen("auth");
});

document.getElementById("passwordView").addEventListener("click", () => {
  const input = document.getElementById("password");
  const btn = document.getElementById("passwordView");
  const show = input.type === "password";
  input.type = show ? "text" : "password";
  btn.textContent = show ? "Hide" : "View";
  btn.setAttribute("aria-pressed", show ? "true" : "false");
});

document.getElementById("authForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const errorBox = document.getElementById("authError");
  errorBox.textContent = "";
  const email = document.getElementById("email").value.trim().toLowerCase();
  const password = document.getElementById("password").value;

  if (!validEmail(email)) {
    errorBox.textContent = "Enter a valid email ID.";
    return;
  }
  if (password.length < 6) {
    errorBox.textContent = "Password must be at least 6 characters.";
    return;
  }

  try {
    if (authMode === "signup") {
      const name = document.getElementById("fullName").value.trim();
      const mobile = document.getElementById("mobile").value.trim();
      if (name.length < 3) {
        errorBox.textContent = "Enter your full name.";
        return;
      }
      if (!validMobile(mobile)) {
        errorBox.textContent = "Enter a valid 10-digit Indian mobile number.";
        return;
      }
      currentUser = await api("signup/", {
        method: "POST",
        body: JSON.stringify({ name, mobile, email, password }),
      });
    } else if (authMode === "reset") {
      const mobile = document.getElementById("resetMobile").value.trim();
      if (!validMobile(mobile)) {
        errorBox.textContent = "Enter the 10-digit mobile number on this account.";
        return;
      }
      currentUser = await api("password-reset/", {
        method: "POST",
        body: JSON.stringify({ email, mobile, password }),
      });
    } else {
      currentUser = await api("login/", {
        method: "POST",
        body: JSON.stringify({ email, password }),
      });
    }
    await enterApp();
  } catch (err) {
    errorBox.textContent = err.message;
  }
});

document.getElementById("chooseCpl").addEventListener("click", async () => {
  try {
    await chooseTrack("cpl");
  } catch (err) {
    document.getElementById("trackError").textContent = err.message;
  }
});
document.getElementById("chooseAtpl").addEventListener("click", async () => {
  try {
    await chooseTrack("atpl");
  } catch (err) {
    document.getElementById("trackError").textContent = err.message;
  }
});
document.getElementById("switchTrack").addEventListener("click", async () => {
  try {
    await chooseTrack(currentUser.track === "atpl" ? "cpl" : "atpl");
  } catch (err) {
    window.alert(err.message);
  }
});

document.getElementById("subjectList").addEventListener("click", async (e) => {
  const btn = e.target.closest("[data-subject]");
  if (!btn) return;
  try {
    await openSubject(btn.dataset.subject);
  } catch (err) {
    window.alert(err.message);
  }
});

document.getElementById("mixedTest").addEventListener("click", () => {
  openMocks();
});
document.getElementById("openUpdates").addEventListener("click", () => showScreen("updates"));
document.getElementById("openSchools").addEventListener("click", () => showScreen("schools"));
document.getElementById("openPilots").addEventListener("click", () => showScreen("pilots"));
document.getElementById("publicMixedTest").addEventListener("click", () => {
  if (currentUser) openMocks();
  else openAuth("login");
});
document.getElementById("publicOpenUpdates").addEventListener("click", () => showScreen("updates"));
document.getElementById("publicOpenSchools").addEventListener("click", () => showScreen("schools"));
document.getElementById("publicOpenPilots").addEventListener("click", () => showScreen("pilots"));
async function backToHome() {
  if (currentUser) {
    try {
      await renderHome();
    } catch {
      /* stay on the home screen even if the subject list cannot refresh */
    }
    showScreen("home");
    return;
  }
  showScreen("welcome");
}
document.getElementById("updatesBack").addEventListener("click", backToHome);
document.getElementById("schoolsBack").addEventListener("click", backToHome);
document.getElementById("pilotsBack").addEventListener("click", backToHome);

document.getElementById("chapterList").addEventListener("click", async (e) => {
  const partBtn = e.target.closest("[data-nav-part]");
  if (partBtn) {
    try {
      await openNavPart(partBtn.dataset.navPart);
    } catch (err) {
      window.alert(err.message);
    }
    return;
  }
  const tgPartBtn = e.target.closest("[data-tg-part]");
  if (tgPartBtn) {
    try {
      await openTgPart(tgPartBtn.dataset.tgPart);
    } catch (err) {
      window.alert(err.message);
    }
    return;
  }
  const setsBtn = e.target.closest("[data-open-sets]");
  if (setsBtn) {
    openChapterSets(
      setsBtn.dataset.openSets,
      setsBtn.dataset.setName,
      setsBtn.dataset.setSize,
      setsBtn.dataset.checkedSize,
      setsBtn.dataset.sets,
      setsBtn.dataset.total
    );
    return;
  }
  const btn = e.target.closest("[data-paper]");
  if (!btn) return;
  try {
    await loadPaper(btn.dataset.paper);
  } catch (err) {
    window.alert(err.message);
  }
});

document.getElementById("chapterSetList").addEventListener("click", async (e) => {
  const btn = e.target.closest("[data-paper]");
  if (!btn) return;
  try {
    await loadPaper(btn.dataset.paper);
  } catch (err) {
    window.alert(err.message);
  }
});

document.getElementById("mockList").addEventListener("click", async (e) => {
  const btn = e.target.closest("[data-paper]");
  if (!btn) return;
  try {
    await loadPaper(btn.dataset.paper);
  } catch (err) {
    window.alert(err.message);
  }
});

document.getElementById("chaptersBack").addEventListener("click", async () => {
  if (navBrowse && navBrowse !== "parts" && navBrowse !== "tg-parts" && navCatalog) {
    if (String(navBrowse).startsWith("tg-")) {
      renderTgParts(navCatalog);
    } else {
      renderNavParts(navCatalog);
    }
    return;
  }
  navBrowse = null;
  navCatalog = null;
  await renderHome();
  showScreen("home");
});
document.getElementById("mocksBack").addEventListener("click", async () => {
  await renderHome();
  showScreen("home");
});
document.getElementById("chapterSetsBack").addEventListener("click", async () => {
  try {
    await openSubject(chapterSetsParent);
  } catch (err) {
    window.alert(err.message);
  }
});
document.getElementById("chapterSetsAvatar").addEventListener("click", () => {
  renderProfile();
  showScreen("profile");
});
document.getElementById("chaptersAvatar").addEventListener("click", () => {
  renderProfile();
  showScreen("profile");
});
document.getElementById("mocksAvatar").addEventListener("click", () => {
  renderProfile();
  showScreen("profile");
});

document.getElementById("briefStart").addEventListener("click", () => {
  if (!pendingPaper) return;
  const paper = pendingPaper;
  pendingPaper = null;
  startQuiz(paper);
});
document.getElementById("briefBack").addEventListener("click", () => {
  pendingPaper = null;
  showScreen(briefReturn || "home");
});

document.getElementById("quizOptions").addEventListener("click", (e) => {
  const btn = e.target.closest("[data-opt]");
  if (!btn || !quiz || quiz.revealed[quiz.index]) return;
  quiz.pending[quiz.index] = Number(btn.dataset.opt);
  quiz.note = "Chosen. Tap Save & next to keep it.";
  renderQuiz();
});

document.getElementById("quizPalette").addEventListener("click", (e) => {
  const btn = e.target.closest("[data-jump]");
  if (!btn || !quiz) return;
  quiz.index = Number(btn.dataset.jump);
  quiz.visited[quiz.index] = true;
  quiz.note = "";
  renderQuiz();
});

document.getElementById("quizClear").addEventListener("click", () => {
  if (!quiz) return;
  quiz.pending[quiz.index] = null;
  quiz.note = "Cleared. Tap Save & next to keep this.";
  renderQuiz();
});

document.getElementById("quizSave").addEventListener("click", () => {
  if (!quiz) return;
  quiz.answers[quiz.index] = shownChoice(quiz.index);
  quiz.pending[quiz.index] = undefined;
  const last = quiz.index === quiz.questions.length - 1;
  goNext(last ? "Saved. Submit the paper when you are ready." : "");
});

document.getElementById("quizView").addEventListener("click", () => {
  showQuizAnswer();
});

document.getElementById("quizSubmit").addEventListener("click", () => {
  if (!quiz) return;
  const total = quiz.questions.length;
  const saved = quiz.answers.filter((a) => a != null).length;
  const unsaved = quiz.questions.filter((_, i) => isDirty(i) && shownChoice(i) != null).length;
  const blank = quiz.questions.filter((_, i) => shownChoice(i) == null).length;
  const ok = window.confirm(
    `Submit this paper?\n\nSaved: ${saved}\nChosen, not saved yet: ${unsaved}\nNot answered: ${blank}\n\nA choice you can see is counted, even if its circle only has a coloured border. Grey questions score zero. Pass mark is ${quiz.passPercent}%.`
  );
  if (ok) finishQuiz();
});

async function leaveQuizToHome() {
  if (!window.confirm("Leave this paper? It will not be submitted and the score will not be saved.")) return;
  stopSpeak();
  clearInterval(timerId);
  finishing = false;
  quiz = null;
  await renderHome();
  showScreen("home");
}

document.getElementById("quizPrev").addEventListener("click", () => {
  if (quiz && quiz.index > 0) {
    quiz.index -= 1;
    quiz.note = "";
    renderQuiz();
  }
});

document.getElementById("quizHome").addEventListener("click", () => {
  leaveQuizToHome();
});
document.getElementById("answersList").addEventListener("click", (e) => {
  const btn = e.target.closest("[data-toggle-explain]");
  if (!btn) return;
  const i = btn.dataset.toggleExplain;
  const box = document.getElementById(`reviewLesson-${i}`);
  if (!box) return;
  box.classList.toggle("hidden");
  const open = !box.classList.contains("hidden");
  btn.textContent = open ? "Hide explanation" : "Explain";
  const item = answersAttempt && answersAttempt.review && answersAttempt.review[Number(i)];
  const canvas = document.getElementById(`reviewCanvas-${i}`);
  if (open && item && item.concept && canvas && window.ConceptVideos) {
    window.ConceptVideos.play(item.concept, canvas, {});
  }
});


document.getElementById("viewAnswers").addEventListener("click", () => {
  if (quiz && quiz.lastAttempt) showAnswers(quiz.lastAttempt, "result");
});

document.getElementById("retakeTest").addEventListener("click", async () => {
  if (!quiz) return;
  try {
    await loadPaper(quiz.subjectId);
  } catch (err) {
    window.alert(err.message);
  }
});

document.getElementById("resultHome").addEventListener("click", async () => {
  await renderHome();
  showScreen("home");
});

document.getElementById("answersBack").addEventListener("click", async () => {
  if (answersReturn === "result") showScreen("result");
  else {
    await renderHistory();
    showScreen("history");
  }
});

document.getElementById("historyList").addEventListener("click", async (e) => {
  const btn = e.target.closest("[data-attempt]");
  if (!btn) return;
  const attempt = await api(`attempts/${btn.dataset.attempt}/`);
  showAnswers(attempt, "history");
});

document.getElementById("studioBtn").addEventListener("click", async () => {
  try {
    await renderStudio();
    showScreen("studio");
  } catch (err) {
    window.alert(err.message);
  }
});
document.getElementById("studioBack").addEventListener("click", async () => {
  await renderHome();
  showScreen("home");
});
document.getElementById("studioAvatar").addEventListener("click", () => {
  renderProfile();
  showScreen("profile");
});

document.getElementById("homeAvatar").addEventListener("click", () => {
  renderProfile();
  showScreen("profile");
  document.querySelectorAll(".tab").forEach((t) => t.classList.toggle("active", t.dataset.tab === "profile"));
});

document.getElementById("logoutBtn").addEventListener("click", async () => {
  try {
    await api("logout/", { method: "POST", body: "{}" });
  } catch {
    /* still return to welcome */
  }
  currentUser = null;
  document.getElementById("authForm").reset();
  setLoggedInNav(false);
  showScreen("welcome");
  tabbar.classList.remove("visible");
  if (window.refreshDgcaNotifications) window.refreshDgcaNotifications().catch(() => {});
});

tabbar.addEventListener("click", async (e) => {
  const tab = e.target.closest(".tab");
  if (!tab) return;
  if (tab.dataset.tab === "home") {
    await enterApp();
  } else if (tab.dataset.tab === "history") {
    await renderHistory();
    showScreen("history");
  } else {
    renderProfile();
    showScreen("profile");
  }
});

async function goTab(name) {
  if (name === "home") {
    await enterApp();
  } else if (name === "history") {
    await renderHistory();
    showScreen("history");
  } else {
    renderProfile();
    showScreen("profile");
  }
}

document.getElementById("navHome").addEventListener("click", () => goTab("home"));
document.getElementById("navNotify").addEventListener("click", () => {
  showScreen("updates");
  if (window.loadUpdates) window.loadUpdates().catch((err) => window.alert(err.message));
});
document.getElementById("navHistory").addEventListener("click", () => goTab("history"));
document.getElementById("navProfile").addEventListener("click", () => goTab("profile"));

window.addEventListener("popstate", () => {
  if (currentUser) {
    const route = publicRouteFromLocation();
    if (route === "about" || route === "contact") showScreen(route);
    return;
  }
  showPublicRoute();
});

let installEvent = null;
const installHelp = document.getElementById("installHelp");

window.addEventListener("beforeinstallprompt", (event) => {
  event.preventDefault();
  installEvent = event;
});

async function offerInstall() {
  if (installEvent) {
    installEvent.prompt();
    await installEvent.userChoice;
    installEvent = null;
    return;
  }
  installHelp.classList.remove("hidden");
}

document.getElementById("installBtn").addEventListener("click", offerInstall);
document.getElementById("installBtnMobile").addEventListener("click", offerInstall);
document.getElementById("installBtnProfile").addEventListener("click", offerInstall);

document.getElementById("installHelpClose").addEventListener("click", () => {
  installHelp.classList.add("hidden");
});

document.getElementById("serverRetry").addEventListener("click", () => boot());
setInterval(() => {
  const banner = document.getElementById("serverBanner");
  if (banner && !banner.classList.contains("hidden")) boot();
}, 4000);

if ("serviceWorker" in navigator) {
  navigator.serviceWorker.register("./sw.js").catch(() => {});
}

boot();
