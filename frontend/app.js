const API_BASE = "";
const THEME_STORAGE_KEY = "selvarani_portfolio_theme";

let portfolioState = null;
let quotesList = [];
let activeQuoteIndex = 0;

const ICON_MAP = {
  code: "{ }",
  layout: "UI",
  database: "SQL",
  grid: "MS",
};

function applyTheme(mode) {
  const isDark = mode === "dark";
  document.body.classList.toggle("dark-mode", isDark);

  const toggleBtn = document.getElementById("theme-toggle");
  const iconEl = document.getElementById("theme-icon");
  const labelEl = document.getElementById("theme-label");

  if (toggleBtn && iconEl && labelEl) {
    toggleBtn.setAttribute("aria-pressed", String(isDark));
    iconEl.innerHTML = isDark ? "&#9728;" : "&#9790;";
    labelEl.textContent = isDark ? "LIGHT MODE" : "DARK MODE";
  }

  try {
    localStorage.setItem(THEME_STORAGE_KEY, mode);
  } catch (_) {
    // Ignore storage access errors
  }
}

function setupThemeToggle() {
  let savedMode = "light";
  try {
    savedMode = localStorage.getItem(THEME_STORAGE_KEY) || "light";
  } catch (_) {
    savedMode = "light";
  }
  applyTheme(savedMode);

  const toggleBtn = document.getElementById("theme-toggle");
  if (!toggleBtn) return;

  toggleBtn.addEventListener("click", () => {
    const nextMode = document.body.classList.contains("dark-mode") ? "light" : "dark";
    applyTheme(nextMode);
  });
}

function renderPillars(pillars) {
  const container = document.getElementById("pillars-grid");
  container.innerHTML = pillars
    .map(
      (p) => `
      <div class="flip-card" tabindex="0">
        <div class="flip-card-inner">
          <div class="flip-face flip-front">
            <div class="pillar-icon">${ICON_MAP[p.icon] || "&#9733;"}</div>
            <h3 class="pillar-title">${p.title}</h3>
            <div class="pillar-bar"></div>
            <p class="pillar-detail">${p.detail}</p>
          </div>
          <div class="flip-face flip-back">
            <span class="flip-back-badge">${p.back_tag || "SKILL DETAIL"}</span>
            <h4>${p.back_title || p.title}</h4>
            <p>${p.back_detail || p.detail}</p>
          </div>
        </div>
      </div>
    `
    )
    .join("");
}

function renderDarkBand(band) {
  document.getElementById("navy-heading").textContent = band.heading;
  document.getElementById("navy-desc-1").textContent = band.description_1;
  document.getElementById("navy-desc-2").textContent = band.description_2;

  const matrix = document.getElementById("badge-matrix");
  matrix.innerHTML = band.highlights
    .map(
      (item) => `
      <div class="badge-tile">
        <strong>${item.label}</strong>
        <span>${item.sub}</span>
      </div>
    `
    )
    .join("");
}

function renderQuote(index) {
  if (!quotesList.length) return;
  activeQuoteIndex = ((index % quotesList.length) + quotesList.length) % quotesList.length;
  const current = quotesList[activeQuoteIndex];
  document.getElementById("quote-text").textContent = `“${current.text}”`;
  document.getElementById("quote-author").textContent = `— ${current.author}`;

  const dotsContainer = document.getElementById("quote-dots");
  dotsContainer.innerHTML = quotesList
    .map(
      (_, idx) => `
      <button
        class="quote-dot ${idx === activeQuoteIndex ? "active" : ""}"
        aria-label="Quote ${idx + 1}"
        data-quote-idx="${idx}"
      ></button>
    `
    )
    .join("");

  dotsContainer.querySelectorAll(".quote-dot").forEach((dot) => {
    dot.addEventListener("click", () => {
      renderQuote(Number(dot.dataset.quoteIdx));
    });
  });
}

function renderCards(items) {
  const grid = document.getElementById("cards-grid");
  if (!items.length) {
    grid.innerHTML = `<p class="lead-copy">No entries found for this filter.</p>`;
    return;
  }

  grid.innerHTML = items
    .map(
      (item) => `
      <article class="flip-card flip-card-work" tabindex="0">
        <div class="flip-card-inner">
          <div class="flip-face flip-front">
            <span class="card-tag">${item.category}</span>
            <h3>${item.title}</h3>
            <p class="card-meta">${item.meta}</p>
            <p class="card-summary">${item.summary}</p>
          </div>
          <div class="flip-face flip-back">
            <span class="flip-back-badge">${item.category} • DETAILS</span>
            <h4>${item.title}</h4>
            <p>${item.back_note || item.summary}</p>
          </div>
        </div>
      </article>
    `
    )
    .join("");
}

function renderContactAndFooter(profile) {
  const details = document.getElementById("contact-details");
  details.innerHTML = `
    <li><strong>Location:</strong> ${profile.location}</li>
    <li><strong>Phone:</strong> <a href="tel:${profile.phone.replace(/\s+/g, "")}">${profile.phone}</a></li>
    <li><strong>Email:</strong> <a href="mailto:${profile.email}">${profile.email}</a></li>
    <li><strong>LinkedIn:</strong> <a href="${profile.linkedin}" target="_blank" rel="noopener">LinkedIn Profile</a></li>
    <li><strong>GitHub:</strong> <a href="${profile.github}" target="_blank" rel="noopener">GitHub Profile</a></li>
  `;

  document.getElementById("footer-copy").textContent =
    `© 2026 ${profile.name.split(" ")[0]} V. All rights reserved.`;

  document.getElementById("footer-links").innerHTML = `
    <a href="${profile.linkedin}" target="_blank" rel="noopener">LinkedIn</a>
    <a href="${profile.github}" target="_blank" rel="noopener">GitHub</a>
    <a href="mailto:${profile.email}">Email</a>
  `;
}

async function loadPortfolio(category = "ALL") {
  const url =
    category === "ALL"
      ? `${API_BASE}/api/portfolio`
      : `${API_BASE}/api/portfolio?category=${encodeURIComponent(category)}`;

  const res = await fetch(url);
  if (!res.ok) throw new Error("Failed to load portfolio data");
  const data = await res.json();

  if (!portfolioState) {
    portfolioState = data;
    const p = data.profile;
    document.getElementById("hero-name").textContent = p.name;
    document.getElementById("hero-tagline").textContent = p.tagline;
    document.getElementById("hero-location").textContent = p.location;
    document.getElementById("brand-monogram").textContent = p.monogram;
    document.getElementById("intro-headline").textContent = p.headline;
    document.getElementById("intro-objective").textContent = p.objective;

    renderPillars(data.pillars);
    renderDarkBand(data.dark_band);
    quotesList = data.quotes || [];
    renderQuote(0);
    renderContactAndFooter(p);
  }

  renderCards(data.items || []);
}

function setupFilters() {
  const buttons = document.querySelectorAll(".filter-btn");
  buttons.forEach((btn) => {
    btn.addEventListener("click", async () => {
      buttons.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      try {
        await loadPortfolio(btn.dataset.category);
      } catch (err) {
        console.error(err);
      }
    });
  });
}

function setupNavToggle() {
  const toggle = document.getElementById("nav-toggle");
  const links = document.getElementById("nav-links");

  toggle.addEventListener("click", () => {
    const isOpen = links.classList.toggle("open");
    toggle.setAttribute("aria-expanded", String(isOpen));
  });

  links.querySelectorAll("a").forEach((a) => {
    a.addEventListener("click", () => {
      links.classList.remove("open");
      toggle.setAttribute("aria-expanded", "false");
    });
  });
}

function setupContactForm() {
  const form = document.getElementById("contact-form");
  const statusEl = document.getElementById("form-status");
  const submitBtn = document.getElementById("contact-submit");

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    statusEl.textContent = "";
    statusEl.className = "form-status";

    const payload = {
      name: form.name.value.trim(),
      email: form.email.value.trim(),
      subject: form.subject.value.trim(),
      message: form.message.value.trim(),
    };

    submitBtn.disabled = true;
    submitBtn.textContent = "SENDING...";

    try {
      const res = await fetch(`${API_BASE}/api/contact`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      if (!res.ok) {
        const errData = await res.json().catch(() => ({}));
        throw new Error(errData.detail || "Please check all fields and try again.");
      }

      const saved = await res.json();
      statusEl.textContent = `Message received (#${saved.id}). Thank you for reaching out!`;
      statusEl.classList.add("success");
      form.reset();
    } catch (err) {
      statusEl.textContent = err.message || "Unable to send message.";
      statusEl.classList.add("error");
    } finally {
      submitBtn.disabled = false;
      submitBtn.textContent = "SEND MESSAGE";
    }
  });
}

document.addEventListener("DOMContentLoaded", async () => {
  setupThemeToggle();
  setupNavToggle();
  setupFilters();
  setupContactForm();
  try {
    await loadPortfolio("ALL");
  } catch (err) {
    console.error(err);
    document.getElementById("cards-grid").innerHTML =
      `<p class="lead-copy">Could not connect to FastAPI backend. Make sure uvicorn is running.</p>`;
  }
});