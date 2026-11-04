const screens = {
  welcome: document.getElementById("screen-welcome"),
  auth: document.getElementById("screen-auth"),
  home: document.getElementById("screen-home"),
  chapters: document.getElementById("screen-chapters"),
  chapterSets: document.getElementById("screen-chapter-sets"),
  mocks: document.getElementById("screen-mocks"),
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
let finishing = false;
let chapterSetsParent = "air-regulations";
let voiceOn = localStorage.getItem("genzVoice") !== "off";
let speechLang = localStorage.getItem("genzSpeechLang") || "en";
const SPEECH_LANGS = {
  en: "en-US",
  hi: "hi-IN",
  te: "te-IN",
  ta: "ta-IN",
  kn: "kn-IN",
  ml: "ml-IN",
};
const sfx = {
  landing: new Audio("./sounds/landing.wav"),
  crash: new Audio("./sounds/crash.wav"),
};
Object.values(sfx).forEach((a) => {
  a.preload = "auto";
});

function playResultSound(ok) {
  const clip = ok ? sfx.landing : sfx.crash;
  clip.pause();
  clip.currentTime = 0;
  clip.play().catch(() => {});
}

let langAudio = null;
let speakSeq = 0;

function stopSpeak() {
  speakSeq += 1;
  if (window.speechSynthesis) window.speechSynthesis.cancel();
  if (langAudio) {
    langAudio.pause();
    langAudio.removeAttribute("src");
    langAudio.load();
  }
}

function pickVoice() {
  const voices = window.speechSynthesis ? window.speechSynthesis.getVoices() : [];
  const wanted = (SPEECH_LANGS[speechLang] || "en-US").toLowerCase();
  const prefix = wanted.slice(0, 2);
  const matchLang = voices.find((v) => v.lang.toLowerCase().replace("_", "-") === wanted)
    || voices.find((v) => v.lang.toLowerCase().startsWith(prefix));
  if (speechLang !== "en") return matchLang || null;
  const score = (v) => {
    const label = `${v.name} ${v.lang}`.toLowerCase();
    if (/en-in|india|hindi|bengali|tamil|telugu|kannada|malayalam/.test(label)) return -20;
    if (/zira|david|samantha|alex|google us|en-us/.test(label)) return 8;
    if (/hazel|george|daniel|google uk|en-gb|british/.test(label)) return 7;
    if (/^en[-_]/.test(v.lang.toLowerCase())) return 3;
    return 0;
  };
  return voices.slice().sort((a, b) => score(b) - score(a))[0] || null;
}

function forSpeech(raw) {
  let text = String(raw);
  const swaps = [
    [/\bDGCA\b/g, "D G C A"],
    [/\bICAO\b/g, "I C A O"],
    [/\bVFR\b/g, "V F R"],
    [/\bIFR\b/g, "I F R"],
    [/\bVMC\b/g, "V M C"],
    [/\bIMC\b/g, "I M C"],
    [/\bATC\b/g, "A T C"],
    [/\bATS\b/g, "A T S"],
    [/\bPIC\b/g, "pilot in command"],
    [/\bQNH\b/g, "Q N H"],
    [/\bQFE\b/g, "Q F E"],
    [/\bCTR\b/g, "control zone"],
    [/\bATZ\b/g, "A T Z"],
    [/\bAIP\b/g, "A I P"],
    [/\bNOTAM\b/g, "notice to airmen"],
    [/\bMEL\b/g, "M E L"],
    [/\bSSR\b/g, "S S R"],
    [/\bUTC\b/g, "U T C"],
    [/\bAMSL\b/g, "above mean sea level"],
    [/\bAGL\b/g, "above ground level"],
    [/\bRVSM\b/g, "R V S M"],
    [/\bRPAS\b/g, "R P A S"],
    [/\bCAR\b/g, "C A R"],
    [/\bCPL\b/g, "C P L"],
    [/\bATPL\b/g, "A T P L"],
    [/\bhPa\b/g, "hectopascals"],
    [/\bMHz\b/g, "megahertz"],
    [/\bkts?\b/gi, "knots"],
    [/\bNM\b/g, "nautical miles"],
    [/FL\s?(\d+)/g, "flight level $1"],
    [/\b(\d+)\s*ft\b/gi, "$1 feet"],
    [/\bft\b/gi, "feet"],
    [/°/g, " degrees "],
    [/·/g, ". "],
  ];
  swaps.forEach(([pattern, replacement]) => {
    text = text.replace(pattern, replacement);
  });
  return text.replace(/\s+/g, " ").trim();
}

async function speak(text) {
  if (!text) return;
  const seq = ++speakSeq;
  if (window.speechSynthesis) window.speechSynthesis.cancel();
  if (langAudio) {
    langAudio.pause();
    langAudio.removeAttribute("src");
    langAudio.load();
  }
  if (speechLang === "en") {
    if (!window.speechSynthesis) return;
    const utter = new SpeechSynthesisUtterance(forSpeech(text));
    utter.rate = 0.82;
    utter.pitch = 1;
    utter.volume = 1;
    const voice = pickVoice();
    if (voice) {
      utter.voice = voice;
      utter.lang = voice.lang || "en-US";
    } else {
      utter.lang = "en-US";
    }
    window.speechSynthesis.speak(utter);
    return;
  }
  try {
    const res = await fetch("/api/speak/", {
      method: "POST",
      credentials: "same-origin",
      headers: {
        Accept: "audio/mpeg",
        "Content-Type": "application/json",
        "X-CSRFToken": csrfToken(),
      },
      body: JSON.stringify({ text, lang: speechLang }),
    });
    if (seq !== speakSeq) return;
    if (!res.ok) {
      const data = await res.json().catch(() => ({}));
      throw new Error(data.error || "Could not speak that language.");
    }
    const blob = await res.blob();
    if (seq !== speakSeq) return;
    const url = URL.createObjectURL(blob);
    langAudio = new Audio(url);
    langAudio.onended = () => URL.revokeObjectURL(url);
    await langAudio.play();
  } catch (err) {
    if (seq !== speakSeq) return;
    window.alert(err.message || "Could not speak that language. Check internet.");
  }
}

async function playRemoteSpeech(path, body) {
  const seq = ++speakSeq;
  if (window.speechSynthesis) window.speechSynthesis.cancel();
  if (langAudio) {
    langAudio.pause();
    langAudio.removeAttribute("src");
    langAudio.load();
  }
  const res = await fetch(path, {
    method: "POST",
    credentials: "same-origin",
    headers: {
      Accept: "audio/mpeg",
      "Content-Type": "application/json",
      "X-CSRFToken": csrfToken(),
    },
    body: JSON.stringify(body),
  });
  if (seq !== speakSeq) return;
  if (!res.ok) {
    const data = await res.json().catch(() => ({}));
    throw new Error(data.error || "Could not speak.");
  }
  const blob = await res.blob();
  if (seq !== speakSeq) return;
  const url = URL.createObjectURL(blob);
  langAudio = new Audio(url);
  langAudio.onended = () => URL.revokeObjectURL(url);
  await langAudio.play();
}

function speakQuizLesson(kind) {
  if (!quiz) return;
  if (speechLang === "en") {
    speak(kind === "result" ? resultSpeech() : questionSpeech());
    return;
  }
  const q = quiz.questions[quiz.index];
  const letters = ["A", "B", "C", "D"];
  const payload =
    kind === "result"
      ? {
          lang: speechLang,
          mode: "result",
          correct: quiz.answers[quiz.index] === q.answer,
          explain: q.explain || "",
          correctLetter: letters[q.answer] || "",
          correctText: q.options[q.answer] || "",
        }
      : {
          lang: speechLang,
          mode: "question",
          number: quiz.index + 1,
          question: q.q,
          options: q.options,
        };
  playRemoteSpeech("/api/tutor-speak/", payload).catch((err) => {
    window.alert(err.message || "Could not speak that language. Check internet.");
  });
}

function questionSpeech() {
  if (!quiz) return "";
  const q = quiz.questions[quiz.index];
  const letters = ["A", "B", "C", "D"];
  let text = `Question ${quiz.index + 1}. ${q.q}. Now the options. `;
  q.options.forEach((opt, i) => {
    text += `Option ${letters[i] || i + 1}. ${opt}. `;
  });
  return text;
}

function resultSpeech() {
  if (!quiz) return "";
  const q = quiz.questions[quiz.index];
  const letters = ["A", "B", "C", "D"];
  const chosen = quiz.answers[quiz.index];
  const ok = chosen === q.answer;
  if (ok) {
    let text = "Your answer is correct. ";
    if (q.explain) text += q.explain;
    return text;
  }
  let text = "Your answer is wrong. ";
  if (q.explain) text += `${q.explain} `;
  text += `The correct option is ${letters[q.answer]}. ${q.options[q.answer]}.`;
  return text;
}

function updateVoiceButtons() {
  const toggle = document.getElementById("quizVoiceToggle");
  const listen = document.getElementById("quizListen");
  const supported = Boolean(window.speechSynthesis);
  toggle.hidden = !supported;
  listen.hidden = !supported;
  toggle.textContent = voiceOn ? "Voice on" : "Voice off";
  toggle.classList.toggle("on", voiceOn);
  const langSel = document.getElementById("quizVoiceLang");
  if (langSel && langSel.value !== speechLang) langSel.value = speechLang;
}

if (window.speechSynthesis) {
  window.speechSynthesis.addEventListener("voiceschanged", () => pickVoice());
}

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

function showScreen(name) {
  Object.values(screens).forEach((el) => el.classList.remove("active"));
  screens[name].classList.add("active");
  const inApp = ["home", "chapters", "chapterSets", "mocks", "history", "studio", "profile"].includes(name);
  tabbar.classList.toggle("visible", inApp);
  document.querySelectorAll(".tab").forEach((t) => {
    const tabName = ["chapters", "chapterSets", "mocks", "studio"].includes(name) ? "home" : name;
    t.classList.toggle("active", inApp && t.dataset.tab === tabName);
  });
  document.querySelectorAll(".site-link").forEach((t) => {
    const map = { navHome: "home", navHistory: "history", navProfile: "profile" };
    t.classList.toggle("active", inApp && map[t.id] === name);
  });
}

function setLoggedInNav(on) {
  ["navHome", "navHistory", "navProfile"].forEach((id) => {
    document.getElementById(id).classList.toggle("hidden", !on);
  });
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
  document.getElementById("authTitle").textContent = signup ? "Create account" : "Log in";
  document.getElementById("authSub").textContent = signup
    ? "Enter name, mobile number and email ID to start practising DGCA papers."
    : "Use the email and password you registered with.";
  document.getElementById("signupFields").classList.toggle("hidden", !signup);
  document.getElementById("authSubmit").textContent = signup ? "Create account" : "Log in";
  document.getElementById("switchText").textContent = signup ? "Already flying with us?" : "New student?";
  document.getElementById("switchAuth").textContent = signup ? "Log in" : "Create account";
  document.getElementById("authError").textContent = "";
  document.getElementById("password").autocomplete = signup ? "new-password" : "current-password";
}

function validMobile(n) {
  return /^[6-9]\d{9}$/.test(n);
}

function validEmail(e) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e);
}

async function boot() {
  try {
    currentUser = await api("me/");
    await renderHome();
    setLoggedInNav(true);
    showScreen("home");
  } catch (err) {
    if (err.code === "offline") {
      setServerOnline(false);
      if (currentUser) return;
      showScreen("welcome");
      return;
    }
    currentUser = null;
    setLoggedInNav(false);
    showScreen("welcome");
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

  const data = await api("subjects/");
  subjects = data.subjects || [];
  document.getElementById("subjectList").innerHTML = subjects
    .map(
      (s) => `
    <button class="subject" data-subject="${s.id}" type="button">
      <span class="badge">${s.code}</span>
      <span>
        <strong>${s.name}</strong>
        <p>${s.blurb}</p>
      </span>
      <span class="chev">›</span>
    </button>`
    )
    .join("");
}

function renderProfile() {
  const role = isFounder() ? "Founder (owner)" : "Student";
  document.getElementById("profileCard").innerHTML = `
    <div class="profile-row"><span>Name</span><strong>${escapeHtml(currentUser.name)}</strong></div>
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

function startQuiz(paper) {
  clearInterval(timerId);
  finishing = false;
  quiz = {
    title: paper.title,
    subjectId: paper.subjectId,
    questions: paper.questions,
    answers: Array(paper.questions.length).fill(null),
    revealed: Array(paper.questions.length).fill(false),
    index: 0,
    seconds: paper.duration * 60,
    lastAttempt: null,
  };
  renderQuiz({ speak: true });
  showScreen("quiz");
  timerId = setInterval(() => {
    quiz.seconds -= 1;
    if (quiz.seconds <= 0) {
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
  startQuiz(paper);
}

async function openSubject(slug) {
  const data = await api(`subjects/${slug}/chapters/`);
  document.getElementById("chaptersKicker").textContent = data.subject;
  document.getElementById("chaptersAvatar").textContent = initials(currentUser.name);
  document.getElementById("chaptersHint").textContent =
    data.hint || "One paper per chapter. Combined paper is every chapter together.";
  const rows = [];
  (data.chapters || []).forEach((ch) => {
    if (ch.sets) {
      rows.push(`
      <button class="subject" data-open-sets="${ch.id}" data-set-name="${escapeHtml(ch.name)}" data-set-size="${ch.setSize}" type="button">
        <span class="badge">${ch.sets}</span>
        <span>
          <strong>${escapeHtml(ch.name)}</strong>
          <p>${ch.sets} sets · ${ch.setSize} questions each · ${ch.setDuration} min · ${ch.count} in the bank</p>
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
          <p>${ch.count} questions · ${ch.duration} min${ch.joshi ? ` · Joshi topic: ${escapeHtml(ch.joshi)}` : ""}</p>
        </span>
        <span class="chev">›</span>
      </button>`);
  });
  rows.push(`
    <button class="subject featured" data-paper="${slug}" type="button">
      <span class="badge">ALL</span>
      <span>
        <strong>Combined paper</strong>
        <p>All chapters together · ${data.combinedCount} questions · ${data.combinedDuration} min</p>
      </span>
      <span class="chev">›</span>
    </button>`);
  document.getElementById("chapterList").innerHTML = rows.join("");
  showScreen("chapters");
}

function openChapterSets(chapterId, chapterName, setSize) {
  chapterSetsParent = "air-regulations";
  const size = Number(setSize) || 40;
  document.getElementById("chapterSetsKicker").textContent = chapterName;
  document.getElementById("chapterSetsAvatar").textContent = initials(currentUser.name);
  document.getElementById("chapterSetList").innerHTML = Array.from({ length: 5 }, (_, i) => {
    const n = i + 1;
    return `
      <button class="subject" data-paper="air-regulations:${chapterId}:set-${n}" type="button">
        <span class="badge">${String(n).padStart(2, "0")}</span>
        <span>
          <strong>Set ${n}</strong>
          <p>${size} original questions · ${size} min · no repeats in the other sets</p>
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
          <p>50 questions from overall syllabus · 50 min</p>
        </span>
        <span class="chev">›</span>
      </button>`;
  }).join("");
  showScreen("mocks");
}

function updateClock() {
  const m = Math.floor(Math.max(quiz.seconds, 0) / 60);
  const s = Math.max(quiz.seconds, 0) % 60;
  document.getElementById("quizClock").textContent = `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
}

function renderQuiz(opts = {}) {
  const q = quiz.questions[quiz.index];
  const total = quiz.questions.length;
  const chosen = quiz.answers[quiz.index];
  const revealed = quiz.revealed[quiz.index];
  document.getElementById("quizSubject").textContent = `${quiz.title} · Q${quiz.index + 1}/${total}`;
  document.getElementById("quizBar").style.width = `${((quiz.index + 1) / total) * 100}%`;
  document.getElementById("quizQuestion").textContent = q.q;
  updateClock();
  document.getElementById("quizOptions").innerHTML = q.options
    .map((opt, i) => {
      const classes = ["option"];
      if (chosen === i) classes.push("selected");
      if (revealed && q.answer === i) classes.push("correct");
      if (revealed && chosen === i && chosen !== q.answer) classes.push("wrong");
      return `<button class="${classes.join(" ")}" data-opt="${i}" type="button" ${revealed ? "disabled" : ""}>${escapeHtml(opt)}</button>`;
    })
    .join("");
  const explainEl = document.getElementById("quizExplain");
  const studyEl = document.getElementById("quizStudyRef");
  if (revealed && q.explain != null) {
    const ok = chosen === q.answer;
    explainEl.classList.remove("hidden", "ok", "no");
    explainEl.classList.add(ok ? "ok" : "no");
    explainEl.textContent = `${ok ? "Correct. " : "Wrong. "}Correct: ${q.options[q.answer]}. ${q.explain}`;
    if (q.studyRef) {
      studyEl.classList.remove("hidden");
      studyEl.textContent = q.studyRef;
    } else {
      studyEl.classList.add("hidden");
      studyEl.textContent = "";
    }
  } else {
    explainEl.classList.add("hidden");
    explainEl.textContent = "";
    studyEl.classList.add("hidden");
    studyEl.textContent = "";
  }
  document.getElementById("quizPrev").disabled = quiz.index === 0;
  document.getElementById("quizNext").textContent = quiz.index === total - 1 ? "Submit" : "Next";
  const viewBtn = document.getElementById("quizViewAnswer");
  viewBtn.disabled = chosen == null;
  viewBtn.textContent = revealed ? "Answer shown" : "View answer";
  updateVoiceButtons();
  if (opts.speak && voiceOn) speakQuizLesson("question");
}

async function showQuizAnswer() {
  if (!quiz || quiz.answers[quiz.index] == null) {
    window.alert("Select an option first, then tap View answer.");
    return;
  }
  if (quiz.revealed[quiz.index]) {
    renderQuiz();
    return;
  }
  try {
    const data = await api(`questions/${quiz.questions[quiz.index].id}/reveal/`);
    quiz.questions[quiz.index].answer = data.answer;
    quiz.questions[quiz.index].explain = data.explain;
    quiz.questions[quiz.index].studyRef = data.studyRef || "";
    quiz.revealed[quiz.index] = true;
    const ok = quiz.answers[quiz.index] === data.answer;
    renderQuiz();
    stopSpeak();
    playResultSound(ok);
    if (voiceOn) {
      window.setTimeout(() => speakQuizLesson("result"), 500);
    }
  } catch (err) {
    window.alert(err.message);
  }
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
        answers: quiz.questions.map((q, i) => ({ questionId: q.id, chosen: quiz.answers[i] })),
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
  document.getElementById("resultTitle").textContent = attempt.percent >= 70 ? "Solid pass range" : "Keep practising";
  document.getElementById("scorePct").textContent = `${attempt.percent}%`;
  document.getElementById("scoreRing").style.setProperty("--pct", `${attempt.percent * 3.6}deg`);
  document.getElementById("resultMeta").textContent = `${attempt.score} / ${attempt.total} correct · ${attempt.title}`;
  showScreen("result");
}

function showAnswers(attempt, back) {
  answersReturn = back;
  document.getElementById("answersMeta").textContent = `${attempt.title} · ${attempt.score}/${attempt.total} · ${attempt.when}`;
  document.getElementById("answersList").innerHTML = (attempt.review || [])
    .map((item, i) => {
      const ok = item.chosen === item.answer;
      const chosenText = item.chosen == null ? "Not answered" : item.options[item.chosen];
      return `
        <article class="card answer-item">
          <span class="tag ${ok ? "ok" : "no"}">${ok ? "Correct" : "Review"}</span>
          <h3>Q${i + 1}. ${escapeHtml(item.q)}</h3>
          <p class="explain">Your answer: ${escapeHtml(chosenText)}</p>
          <p class="explain">Correct: ${escapeHtml(item.options[item.answer])}</p>
          <p class="explain">${escapeHtml(item.explain)}</p>
          ${item.studyRef ? `<p class="study-ref">${escapeHtml(item.studyRef)}</p>` : ""}
        </article>`;
    })
    .join("");
  showScreen("answers");
  tabbar.classList.remove("visible");
}

document.getElementById("goSignup").addEventListener("click", () => {
  setAuthMode("signup");
  showScreen("auth");
});
document.getElementById("goLogin").addEventListener("click", () => {
  setAuthMode("login");
  showScreen("auth");
});
document.getElementById("authBack").addEventListener("click", () => showScreen("welcome"));
document.getElementById("switchAuth").addEventListener("click", () => {
  setAuthMode(authMode === "signup" ? "login" : "signup");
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
    } else {
      currentUser = await api("login/", {
        method: "POST",
        body: JSON.stringify({ email, password }),
      });
    }
    await renderHome();
    setLoggedInNav(true);
    showScreen("home");
  } catch (err) {
    errorBox.textContent = err.message;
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

document.getElementById("chapterList").addEventListener("click", async (e) => {
  const setsBtn = e.target.closest("[data-open-sets]");
  if (setsBtn) {
    openChapterSets(setsBtn.dataset.openSets, setsBtn.dataset.setName, setsBtn.dataset.setSize);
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

document.getElementById("quizOptions").addEventListener("click", (e) => {
  const btn = e.target.closest("[data-opt]");
  if (!btn || quiz.revealed[quiz.index]) return;
  quiz.answers[quiz.index] = Number(btn.dataset.opt);
  renderQuiz();
});

async function leaveQuizToHome() {
  if (!window.confirm("Leave this test and go Home? Answers will not be saved.")) return;
  stopSpeak();
  clearInterval(timerId);
  finishing = false;
  quiz = null;
  await renderHome();
  showScreen("home");
}

document.getElementById("quizVoiceToggle").addEventListener("click", () => {
  voiceOn = !voiceOn;
  localStorage.setItem("genzVoice", voiceOn ? "on" : "off");
  updateVoiceButtons();
  if (voiceOn && quiz) speakQuizLesson("question");
  else stopSpeak();
});
document.getElementById("quizListen").addEventListener("click", () => {
  if (!quiz) return;
  speakQuizLesson("question");
});
document.getElementById("quizVoiceLang").addEventListener("change", (e) => {
  speechLang = e.target.value;
  localStorage.setItem("genzSpeechLang", speechLang);
  if (voiceOn && quiz) speakQuizLesson("question");
});

document.getElementById("quizPrev").addEventListener("click", () => {
  if (quiz.index > 0) {
    quiz.index -= 1;
    renderQuiz({ speak: true });
  }
});

document.getElementById("quizHome").addEventListener("click", () => {
  leaveQuizToHome();
});
document.getElementById("quizHomeTop").addEventListener("click", () => {
  leaveQuizToHome();
});

document.getElementById("quizViewAnswer").addEventListener("click", () => {
  showQuizAnswer();
});

document.getElementById("quizNext").addEventListener("click", () => {
  if (quiz.index === quiz.questions.length - 1) {
    finishQuiz();
  } else {
    quiz.index += 1;
    renderQuiz({ speak: true });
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
});

tabbar.addEventListener("click", async (e) => {
  const tab = e.target.closest(".tab");
  if (!tab) return;
  if (tab.dataset.tab === "home") {
    await renderHome();
    showScreen("home");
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
    await renderHome();
    showScreen("home");
  } else if (name === "history") {
    await renderHistory();
    showScreen("history");
  } else {
    renderProfile();
    showScreen("profile");
  }
}

document.getElementById("navHome").addEventListener("click", () => goTab("home"));
document.getElementById("navHistory").addEventListener("click", () => goTab("history"));
document.getElementById("navProfile").addEventListener("click", () => goTab("profile"));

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
