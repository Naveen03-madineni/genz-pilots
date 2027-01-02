function isFounderUser() {
  return Boolean(currentUser && currentUser.isFounder);
}

function setFounderForms() {
  document.querySelectorAll(".founder-form").forEach((form) => {
    form.classList.toggle("hidden", !isFounderUser());
  });
  const studioBox = document.getElementById("studioBookingsBox");
  if (studioBox) studioBox.classList.toggle("hidden", !isFounderUser());
}

function fillDgcaBanner(buttonId, titleId, textId, data) {
  const button = document.getElementById(buttonId);
  if (!button) return;
  const items = data.updates || [];
  const unreadItems = currentUser ? items.filter((item) => !item.seen) : items;
  if (!items.length || (currentUser && !unreadItems.length)) {
    button.classList.add("hidden");
    return;
  }
  const first = unreadItems[0] || items[0];
  document.getElementById(titleId).textContent = currentUser && data.unread
    ? `${data.unread} new DGCA update${data.unread === 1 ? "" : "s"}`
    : "DGCA updates";
  document.getElementById(textId).textContent = first.title;
  button.classList.remove("hidden");
}

let lastDgcaUnread = null;
let dgcaPollStarted = false;

function fillDgcaAlertAsk() {
  const button = document.getElementById("homeDgcaAlertAsk");
  if (!button) return;
  const canAsk = Boolean(
    currentUser && "Notification" in window && Notification.permission === "default"
  );
  button.classList.toggle("hidden", !canAsk);
}

async function showDgcaOsAlert(title, body) {
  if (!("Notification" in window) || Notification.permission !== "granted") return;
  try {
    if (navigator.serviceWorker) {
      const registration = await navigator.serviceWorker.ready;
      await registration.showNotification(title, {
        body,
        icon: "/icons/icon-192.png",
        badge: "/icons/icon-192.png",
      });
      return;
    }
  } catch {
    /* fall back to a page notification */
  }
  try {
    new Notification(title, { body });
  } catch {
    /* phone may block notifications */
  }
}

function maybeBrowserDgcaAlert(data) {
  if (!currentUser || !data.unread) return;
  const first = (data.updates || []).find((item) => !item.seen);
  if (!first) return;
  const unread = Number(data.unread || 0);
  const arrived = lastDgcaUnread !== null && unread > lastDgcaUnread;
  const key = `dgca-alert-${first.id}-${unread}`;
  if (!arrived && sessionStorage.getItem(key)) {
    lastDgcaUnread = unread;
    return;
  }
  sessionStorage.setItem(key, "1");
  lastDgcaUnread = unread;
  showDgcaOsAlert("Genz Pilots · DGCA update", first.title);
}

async function refreshDgcaNotifications() {
  try {
    const data = await api("updates/");
    fillDgcaBanner("publicDgcaNotify", "publicDgcaNotifyTitle", "publicDgcaNotifyText", data);
    fillDgcaBanner("homeDgcaNotify", "homeDgcaNotifyTitle", "homeDgcaNotifyText", data);
    fillDgcaAlertAsk();
    const count = document.getElementById("navNotifyCount");
    if (count) {
      const unread = currentUser ? Number(data.unread || 0) : 0;
      count.textContent = String(unread);
      count.classList.toggle("hidden", !unread);
    }
    maybeBrowserDgcaAlert(data);
    if (currentUser && lastDgcaUnread === null) lastDgcaUnread = Number(data.unread || 0);
    return data;
  } catch {
    return null;
  }
}

function startDgcaPoll() {
  if (dgcaPollStarted) return;
  dgcaPollStarted = true;
  window.setInterval(() => {
    refreshDgcaNotifications().catch(() => {});
  }, 60000);
}

window.loadUpdates = loadUpdates;
window.refreshDgcaNotifications = refreshDgcaNotifications;

async function loadUpdates() {
  setFounderForms();
  const prefBox = document.getElementById("updatePrefBox");
  prefBox.classList.toggle("hidden", !currentUser);
  const data = await api("updates/");
  if (currentUser) {
    const prefs = await api("updates/preferences/");
    document.getElementById("prefExam").checked = Boolean(prefs.exam_schedule);
    document.getElementById("prefApplication").checked = Boolean(prefs.application);
    document.getElementById("prefResult").checked = Boolean(prefs.result);
    document.getElementById("prefAnnouncement").checked = Boolean(prefs.announcement);
    document.getElementById("prefTraining").checked = Boolean(prefs.training);
    document.getElementById("updateUnread").textContent = data.unread
      ? `${data.unread} update${data.unread === 1 ? "" : "s"} not opened yet.`
      : "No new updates in your chosen categories.";
    const emailPref = await api("updates/email/");
    const emailStatus = document.getElementById("dgcaEmailStatus");
    const emailToggle = document.getElementById("toggleDgcaEmail");
    if (emailStatus) {
      emailStatus.textContent = emailPref.emailSendingEnabled
        ? (emailPref.subscribed
          ? "You are subscribed to DGCA notice emails."
          : "You are unsubscribed from DGCA notice emails. In-app alerts stay on.")
        : (emailPref.subscribed
          ? "You are subscribed to DGCA notice emails. Sending stays off until a Resend API key is configured."
          : "You are unsubscribed from DGCA notice emails. In-app alerts stay on.");
    }
    if (emailToggle) {
      emailToggle.textContent = emailPref.subscribed
        ? "Unsubscribe from DGCA emails"
        : "Subscribe to DGCA emails";
      emailToggle.dataset.subscribed = emailPref.subscribed ? "1" : "0";
    }
  }
  const list = document.getElementById("updateList");
  if (!data.updates.length) {
    list.innerHTML = `<div class="public-block"><p>No updates are stored yet.</p></div>`;
    return;
  }
  list.innerHTML = data.updates
    .map(
      (item) => `
      <article class="public-block">
        <p class="kicker">${escapeHtml(item.categoryLabel)}${item.isOfficial ? " · Official" : " · Not marked official"}</p>
        <h3>${escapeHtml(item.title)}</h3>
        <p>${escapeHtml(item.body)}</p>
        <p class="explain">Published: ${escapeHtml(item.publishedOn || "not entered")} · Checked: ${escapeHtml(item.checkedOn || "not entered")}</p>
        ${item.sourceUrl ? `<p><a href="${escapeHtml(item.sourceUrl)}" target="_blank" rel="noopener noreferrer">${escapeHtml(item.sourceName || item.sourceUrl)}</a></p>` : ""}
        ${currentUser && !item.seen ? `<button class="btn btn-ghost" data-seen="${item.id}" type="button">Mark as opened</button>` : ""}
      </article>`
    )
    .join("");
  await refreshDgcaNotifications();
}

async function loadSchools() {
  setFounderForms();
  const q = document.getElementById("schoolQuery").value.trim();
  const country = document.getElementById("schoolCountry").value;
  const params = new URLSearchParams();
  if (q) params.set("q", q);
  if (country) params.set("country", country);
  const data = await api(`schools/?${params.toString()}`);
  const list = document.getElementById("schoolList");
  if (!data.schools.length) {
    list.innerHTML = `<div class="public-block"><p>No flying-school listings match this search. No school is ranked here.</p></div>`;
    return;
  }
  list.innerHTML = data.schools
    .map(
      (item) => `
      <article class="public-block">
        <label class="check-row"><input type="checkbox" data-compare="${item.id}" /> Compare</label>
        <h3>${escapeHtml(item.name)}</h3>
        <p>${escapeHtml([item.city, item.state, item.country].filter(Boolean).join(", "))}</p>
        ${item.website ? `<p><a href="${escapeHtml(item.website)}" target="_blank" rel="noopener noreferrer">${escapeHtml(item.website)}</a></p>` : ""}
        ${item.contactPhone ? `<p>Phone: ${escapeHtml(item.contactPhone)}</p>` : ""}
        ${item.contactEmail ? `<p>Email: ${escapeHtml(item.contactEmail)}</p>` : ""}
        ${item.trainingDetails ? `<p>${escapeHtml(item.trainingDetails)}</p>` : ""}
        ${item.feesNote ? `<p>Published fees: ${escapeHtml(item.feesNote)}</p>` : ""}
        ${item.facilitiesNote ? `<p>Facilities: ${escapeHtml(item.facilitiesNote)}</p>` : ""}
        ${item.fleetNote ? `<p>Fleet: ${escapeHtml(item.fleetNote)}</p>` : ""}
        <p class="explain">Last checked: ${escapeHtml(item.lastChecked || "not entered")}</p>
        <label for="report-${item.id}">Report outdated information</label>
        <textarea id="report-${item.id}" rows="2"></textarea>
        <button class="btn btn-ghost" data-report="${item.id}" type="button">Send report</button>
      </article>`
    )
    .join("");
}

async function loadPilots() {
  setFounderForms();
  const q = document.getElementById("pilotQuery").value.trim();
  const params = new URLSearchParams();
  if (q) params.set("q", q);
  const data = await api(`pilots/?${params.toString()}`);
  const list = document.getElementById("pilotList");
  if (!data.pilots.length) {
    list.innerHTML = `<div class="public-block"><p>No pilot profiles are stored yet.</p></div>`;
  } else {
    list.innerHTML = data.pilots
      .map(
        (item) => `
        <article class="public-block">
          <p class="kicker">${item.verified ? "Verified" : "Not verified"}</p>
          <h3>${escapeHtml(item.displayName)}</h3>
          <p class="explain">Profile ID ${item.id}</p>
          ${item.expertise ? `<p>Expertise: ${escapeHtml(item.expertise)}</p>` : ""}
          ${item.qualifications ? `<p>Qualifications: ${escapeHtml(item.qualifications)}</p>` : ""}
          ${item.experience ? `<p>Experience: ${escapeHtml(item.experience)}</p>` : ""}
          ${
            item.slots && item.slots.length
              ? item.slots
                  .map(
                    (slot) => `
                <button class="btn btn-ghost" data-book-pilot="${item.id}" data-book-slot="${slot.id}" type="button">
                  Request ${escapeHtml(slot.startsAt)}
                </button>`
                  )
                  .join("")
              : `<p class="explain">No open slots.</p>`
          }
          ${
            isFounderUser()
              ? `<button class="btn btn-ghost" data-verify="${item.id}" data-verified="${item.verified ? "0" : "1"}" type="button">${item.verified ? "Remove verification" : "Mark verified"}</button>`
              : ""
          }
        </article>`
      )
      .join("");
  }
  const mine = document.getElementById("myBookings");
  if (!currentUser) {
    mine.innerHTML = `<p>Login to request a slot and see your bookings.</p>`;
  } else {
    const bookings = await api("appointments/");
    mine.innerHTML = bookings.appointments.length
      ? bookings.appointments
          .map(
            (item) => `
            <p>${escapeHtml(item.pilotName)} · ${escapeHtml(item.startsAt)} · ${escapeHtml(item.status)}
            ${item.status === "requested" || item.status === "confirmed" ? `<button class="btn btn-ghost" data-cancel="${item.id}" type="button">Cancel</button>` : ""}</p>`
          )
          .join("")
      : `<p>You have no bookings.</p>`;
  }
  if (isFounderUser()) {
    const studio = await api("studio/appointments/");
    document.getElementById("studioBookings").innerHTML = studio.appointments.length
      ? studio.appointments
          .map(
            (item) => `
            <p>${escapeHtml(item.studentName || "Student")} · ${escapeHtml(item.pilotName)} · ${escapeHtml(item.status)}
            <button class="btn btn-ghost" data-status-id="${item.id}" data-status="confirmed" type="button">Confirm</button>
            <button class="btn btn-ghost" data-status-id="${item.id}" data-status="completed" type="button">Complete</button>
            <button class="btn btn-ghost" data-status-id="${item.id}" data-status="cancelled" type="button">Cancel</button></p>`
          )
          .join("")
      : `<p>No booking requests yet.</p>`;
  }
}

function bindHub() {
  ["openUpdates", "publicOpenUpdates"].forEach((id) => {
    document.getElementById(id).addEventListener("click", () => loadUpdates().catch((err) => window.alert(err.message)));
  });
  ["openSchools", "publicOpenSchools"].forEach((id) => {
    document.getElementById(id).addEventListener("click", () => loadSchools().catch((err) => window.alert(err.message)));
  });
  ["openPilots", "publicOpenPilots"].forEach((id) => {
    document.getElementById(id).addEventListener("click", () => loadPilots().catch((err) => window.alert(err.message)));
  });

  const emailToggle = document.getElementById("toggleDgcaEmail");
  if (emailToggle) {
    emailToggle.addEventListener("click", async () => {
      try {
        const next = emailToggle.dataset.subscribed !== "1";
        await api("updates/email/", {
          method: "POST",
          body: JSON.stringify({ subscribed: next }),
        });
        await loadUpdates();
      } catch (err) {
        window.alert(err.message);
      }
    });
  }

  document.getElementById("saveUpdatePrefs").addEventListener("click", async () => {
    try {
      await api("updates/preferences/", {
        method: "POST",
        body: JSON.stringify({
          exam_schedule: document.getElementById("prefExam").checked,
          application: document.getElementById("prefApplication").checked,
          result: document.getElementById("prefResult").checked,
          announcement: document.getElementById("prefAnnouncement").checked,
          training: document.getElementById("prefTraining").checked,
        }),
      });
      await loadUpdates();
    } catch (err) {
      window.alert(err.message);
    }
  });

  async function askDgcaAlertPermission() {
    if (!("Notification" in window)) {
      window.alert("This browser cannot show phone alerts. DGCA updates still appear in the app.");
      return;
    }
    const permission = await Notification.requestPermission();
    fillDgcaAlertAsk();
    if (permission === "granted") {
      await refreshDgcaNotifications();
    }
  }

  const enableAlerts = document.getElementById("enableDgcaAlerts");
  if (enableAlerts) {
    enableAlerts.addEventListener("click", () => {
      askDgcaAlertPermission().catch((err) => window.alert(err.message));
    });
  }
  const homeAsk = document.getElementById("homeDgcaAlertAsk");
  if (homeAsk) {
    homeAsk.addEventListener("click", () => {
      askDgcaAlertPermission().catch((err) => window.alert(err.message));
    });
  }

  ["publicDgcaNotify", "homeDgcaNotify"].forEach((id) => {
    const button = document.getElementById(id);
    if (!button) return;
    button.addEventListener("click", () => {
      showScreen("updates");
      loadUpdates().catch((err) => window.alert(err.message));
    });
  });

  document.getElementById("updateList").addEventListener("click", async (e) => {
    const btn = e.target.closest("[data-seen]");
    if (!btn) return;
    try {
      await api(`updates/${btn.dataset.seen}/seen/`, { method: "POST", body: "{}" });
      await loadUpdates();
    } catch (err) {
      window.alert(err.message);
    }
  });

  document.getElementById("updateForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const errorBox = document.getElementById("updateFormError");
    errorBox.textContent = "";
    try {
      await api("studio/updates/", {
        method: "POST",
        body: JSON.stringify({
          title: document.getElementById("updateTitle").value,
          body: document.getElementById("updateBody").value,
          category: document.getElementById("updateCategory").value,
          sourceName: document.getElementById("updateSourceName").value,
          sourceUrl: document.getElementById("updateSourceUrl").value,
          publishedOn: document.getElementById("updatePublished").value,
          isOfficial: document.getElementById("updateOfficial").checked,
        }),
      });
      e.target.reset();
      await loadUpdates();
    } catch (err) {
      errorBox.textContent = err.message;
    }
  });

  document.getElementById("schoolSearchBtn").addEventListener("click", () => {
    loadSchools().catch((err) => window.alert(err.message));
  });

  document.getElementById("schoolForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const errorBox = document.getElementById("schoolFormError");
    errorBox.textContent = "";
    try {
      await api("studio/schools/", {
        method: "POST",
        body: JSON.stringify({
          name: document.getElementById("schoolName").value,
          city: document.getElementById("schoolCity").value,
          state: document.getElementById("schoolState").value,
          country: document.getElementById("schoolCountryInput").value,
          website: document.getElementById("schoolWebsite").value,
          contactPhone: document.getElementById("schoolPhone").value,
          contactEmail: document.getElementById("schoolEmail").value,
          trainingDetails: document.getElementById("schoolTraining").value,
          feesNote: document.getElementById("schoolFees").value,
          facilitiesNote: document.getElementById("schoolFacilities").value,
          fleetNote: document.getElementById("schoolFleet").value,
          lastChecked: document.getElementById("schoolChecked").value,
        }),
      });
      e.target.reset();
      document.getElementById("schoolCountryInput").value = "India";
      await loadSchools();
    } catch (err) {
      errorBox.textContent = err.message;
    }
  });

  document.getElementById("schoolList").addEventListener("click", async (e) => {
    const btn = e.target.closest("[data-report]");
    if (!btn) return;
    const box = document.getElementById(`report-${btn.dataset.report}`);
    try {
      await api(`schools/${btn.dataset.report}/report/`, {
        method: "POST",
        body: JSON.stringify({ message: box.value }),
      });
      box.value = "";
      window.alert("Report saved.");
    } catch (err) {
      window.alert(err.message);
    }
  });

  document.getElementById("compareSchoolsBtn").addEventListener("click", async () => {
    const ids = [...document.querySelectorAll("[data-compare]:checked")].map((el) => el.dataset.compare);
    const box = document.getElementById("schoolCompare");
    if (ids.length < 2 || ids.length > 3) {
      box.innerHTML = `<p>Select two or three schools.</p>`;
      return;
    }
    const data = await api("schools/?country=");
    const rows = data.schools.filter((item) => ids.includes(String(item.id)));
    box.innerHTML = `
      <div class="compare-table">
        ${rows
          .map(
            (item) => `
            <article class="public-card">
              <strong>${escapeHtml(item.name)}</strong>
              <p>${escapeHtml([item.city, item.state, item.country].filter(Boolean).join(", "))}</p>
              <p>${escapeHtml(item.trainingDetails || "Training details not entered")}</p>
              <p>${escapeHtml(item.feesNote || "Published fees not entered")}</p>
              <p>Last checked: ${escapeHtml(item.lastChecked || "not entered")}</p>
            </article>`
          )
          .join("")}
      </div>`;
  });

  document.getElementById("pilotSearchBtn").addEventListener("click", () => {
    loadPilots().catch((err) => window.alert(err.message));
  });

  document.getElementById("pilotForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const errorBox = document.getElementById("pilotFormError");
    errorBox.textContent = "";
    try {
      await api("studio/pilots/", {
        method: "POST",
        body: JSON.stringify({
          displayName: document.getElementById("pilotName").value,
          experience: document.getElementById("pilotExperience").value,
          qualifications: document.getElementById("pilotQualifications").value,
          expertise: document.getElementById("pilotExpertise").value,
        }),
      });
      e.target.reset();
      await loadPilots();
    } catch (err) {
      errorBox.textContent = err.message;
    }
  });

  document.getElementById("slotForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const errorBox = document.getElementById("slotFormError");
    errorBox.textContent = "";
    try {
      await api("studio/slots/", {
        method: "POST",
        body: JSON.stringify({
          pilotId: Number(document.getElementById("slotPilotId").value),
          startsAt: document.getElementById("slotStart").value,
          endsAt: document.getElementById("slotEnd").value,
        }),
      });
      e.target.reset();
      await loadPilots();
    } catch (err) {
      errorBox.textContent = err.message;
    }
  });

  document.getElementById("pilotList").addEventListener("click", async (e) => {
    const book = e.target.closest("[data-book-slot]");
    const verify = e.target.closest("[data-verify]");
    try {
      if (book) {
        if (!currentUser) {
          openAuth("login");
          return;
        }
        await api(`pilots/${book.dataset.bookPilot}/book/`, {
          method: "POST",
          body: JSON.stringify({ slotId: Number(book.dataset.bookSlot) }),
        });
        await loadPilots();
      }
      if (verify) {
        await api(`studio/pilots/${verify.dataset.verify}/verify/`, {
          method: "POST",
          body: JSON.stringify({ verified: verify.dataset.verified === "1" }),
        });
        await loadPilots();
      }
    } catch (err) {
      window.alert(err.message);
    }
  });

  document.getElementById("myBookings").addEventListener("click", async (e) => {
    const btn = e.target.closest("[data-cancel]");
    if (!btn) return;
    try {
      await api(`appointments/${btn.dataset.cancel}/cancel/`, { method: "POST", body: "{}" });
      await loadPilots();
    } catch (err) {
      window.alert(err.message);
    }
  });

  document.getElementById("studioBookings").addEventListener("click", async (e) => {
    const btn = e.target.closest("[data-status-id]");
    if (!btn) return;
    try {
      await api(`studio/appointments/${btn.dataset.statusId}/status/`, {
        method: "POST",
        body: JSON.stringify({ status: btn.dataset.status }),
      });
      await loadPilots();
    } catch (err) {
      window.alert(err.message);
    }
  });
}

bindHub();
refreshDgcaNotifications();
startDgcaPoll();
