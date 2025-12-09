// ================================
// UI ELEMENTS
// ================================
const modelSelect = document.getElementById("model-select");
const imgszSelect = document.getElementById("imgsz-select");
const encoderSelect = document.getElementById("encoder-select");
const confSlider = document.getElementById("conf-slider");
const iouSlider = document.getElementById("iou-slider");
const confValue = document.getElementById("conf-value");
const iouValue = document.getElementById("iou-value");
const fpsLabel = document.getElementById("fps-label");
const statsFps = document.getElementById("stats-fps");
const deviceValue = document.getElementById("device-value");
const deviceValueDup = document.getElementById("device-value-dup");
const currentModelLabel = document.getElementById("current-model-label");
const currentModelLabelDup = document.getElementById("current-model-label-dup");

const themeCardsContainer = document.querySelector(".theme-cards");
const themePrevBtn = document.getElementById("theme-prev");
const themeNextBtn = document.getElementById("theme-next");

// Risk elements
const riskBanner = document.getElementById("risk-banner");
const riskText = document.getElementById("risk-text");
const riskScoreLabel = document.getElementById("risk-score");
const statsRisk = document.getElementById("stats-risk");
const statsScore = document.getElementById("stats-score");


// ================================
// THEMES (PACK D - Mixed)
// ================================
const THEMES = [
  { id: "dark", name: "Dark Neon" },      // default
  { id: "light", name: "Light Frost" },
  { id: "blue", name: "Ocean Deep" },
  { id: "green", name: "Matrix Green" },
  { id: "orange", name: "Solar Horizon" },
];

let currentThemeIndex = 0;

// ================================
// THEME APPLICATION
// ================================
function applyTheme(themeId) {
  document.body.setAttribute("data-theme", themeId);
  localStorage.setItem("dashboard-theme", themeId);
}

function initTheme() {
  const saved = localStorage.getItem("dashboard-theme");
  const idx = THEMES.findIndex((t) => t.id === saved);
  if (idx >= 0) {
    currentThemeIndex = idx;
    applyTheme(THEMES[idx].id);
  } else {
    applyTheme(THEMES[0].id);
  }
  renderThemeCards();
}

// ================================
// THEME CAROUSEL RENDERING
// ================================
function renderThemeCards() {
  themeCardsContainer.innerHTML = "";

  THEMES.forEach((theme, index) => {
    const card = document.createElement("div");
    card.classList.add("theme-card");

    // For per-card styling in CSS
    card.dataset.theme = theme.id;
    card.dataset.themeId = theme.id;

    // Positioning classes
    if (index === currentThemeIndex) {
      card.classList.add("center");
    } else if (
      index === (currentThemeIndex - 1 + THEMES.length) % THEMES.length
    ) {
      card.classList.add("left");
    } else if (index === (currentThemeIndex + 1) % THEMES.length) {
      card.classList.add("right");
    } else {
      card.classList.add("hidden");
    }

    // Your current card template
    card.innerHTML = `
      <div class="theme-card-header">
        <span>${theme.name}</span>
        <div class="theme-card-footer">
          <span class="theme-pill">${theme.id.toUpperCase()}</span>
        </div>
      </div>

      <div class="theme-card-preview">
        <div class="preview-video"></div>
        <div class="preview-bars">
          <div class="bar"></div>
          <div class="bar short"></div>
          <div class="bar medium"></div>
        </div>
        <div class="preview-accent"></div>
      </div>
    `;

    // Click on card = pick theme directly, do NOT also trigger container click
    card.addEventListener("click", (e) => {
      e.stopPropagation();
      const id = card.dataset.themeId;
      const idx = THEMES.findIndex((t) => t.id === id);
      if (idx >= 0) {
        currentThemeIndex = idx;
        applyTheme(id);
        renderThemeCards();
      }
    });

    themeCardsContainer.appendChild(card);
  });
}

// Click left/right of the cards area to slide
themeCardsContainer.onclick = (e) => {
  const bounds = themeCardsContainer.getBoundingClientRect();
  const x = e.clientX - bounds.left;

  if (x < bounds.width / 2) {
    // Move left
    currentThemeIndex =
      (currentThemeIndex - 1 + THEMES.length) % THEMES.length;
  } else {
    // Move right
    currentThemeIndex = (currentThemeIndex + 1) % THEMES.length;
  }

  applyTheme(THEMES[currentThemeIndex].id);
  renderThemeCards();
};

// Optional: keep arrow buttons working too
themePrevBtn?.addEventListener("click", (e) => {
  e.stopPropagation();
  currentThemeIndex =
    (currentThemeIndex - 1 + THEMES.length) % THEMES.length;
  applyTheme(THEMES[currentThemeIndex].id);
  renderThemeCards();
});

themeNextBtn?.addEventListener("click", (e) => {
  e.stopPropagation();
  currentThemeIndex = (currentThemeIndex + 1) % THEMES.length;
  applyTheme(THEMES[currentThemeIndex].id);
  renderThemeCards();
});

// ================================
// MODEL LOADING
// ================================
async function loadModels() {
  try {
    const res = await fetch("/models");
    if (!res.ok) return;
    const data = await res.json();

    modelSelect.innerHTML = "";
    data.models.forEach((name) => {
      const opt = document.createElement("option");
      opt.value = name;
      opt.textContent = name;
      if (name === data.current) opt.selected = true;
      modelSelect.appendChild(opt);
    });

    currentModelLabel.textContent = data.current;
    currentModelLabelDup.textContent = data.current;
  } catch (e) {
    console.error(e);
  }
}

modelSelect?.addEventListener("change", async () => {
  const name = modelSelect.value;
  try {
    await fetch("/select_model", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name }),
    });
    currentModelLabel.textContent = name;
    currentModelLabelDup.textContent = name;
  } catch (error) {
    console.error(error);
  }
});

// ================================
// SETTINGS
// ================================
async function updateSettings() {
  const body = {
    conf: parseFloat(confSlider.value),
    iou: parseFloat(iouSlider.value),
    imgsz: parseInt(imgszSelect.value),
    encoder: encoderSelect.value,
  };

  try {
    await fetch("/settings", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
  } catch (e) {
    console.error(e);
  }
}

imgszSelect?.addEventListener("change", updateSettings);
encoderSelect?.addEventListener("change", updateSettings);

confSlider?.addEventListener("input", () => {
  confValue.textContent = confSlider.value;
});
confSlider?.addEventListener("change", updateSettings);

iouSlider?.addEventListener("input", () => {
  iouValue.textContent = iouSlider.value;
});
iouSlider?.addEventListener("change", updateSettings);

function updateRisk(risk, score) {
  if (!riskBanner || !riskText || !riskScoreLabel) return;

  const numericScore =
    typeof score === "number"
      ? score
      : parseInt(score, 10) || 0;

  // Update score text in both banner and stats
  riskScoreLabel.textContent = numericScore;
  if (statsScore) {
    statsScore.textContent = numericScore;
  }

  let cssClass = "risk-banner ";
  let label = "NO RISK";

  if (risk === "danger") {
    cssClass += "risk-danger";
    label = "DANGER";
    if (statsRisk) statsRisk.textContent = "DANGER";
  } else if (risk === "potential") {
    cssClass += "risk-potential";
    label = "POTENTIAL RISK";
    if (statsRisk) statsRisk.textContent = "POTENTIAL";
  } else {
    cssClass += "risk-low";
    label = "NO RISK";
    if (statsRisk) statsRisk.textContent = "LOW";
  }

  riskText.textContent = label;
  riskBanner.className = cssClass;
}


// ================================
// STATS POLLING
// ================================
async function fetchStats() {
  try {
    const res = await fetch("/stats", { cache: "no-store" });
    if (!res.ok) return;
    const data = await res.json();

    if (typeof data.fps === "number") {
      fpsLabel.textContent = data.fps.toFixed(1);
      statsFps.textContent = data.fps.toFixed(1);
    }

    if (data.device) {
      deviceValue.textContent = data.device;
      deviceValueDup.textContent = data.device;
    }

    if (data.current_model) {
      currentModelLabel.textContent = data.current_model;
      currentModelLabelDup.textContent = data.current_model;
    }

    if (typeof data.score !== "undefined" && typeof data.risk !== "undefined") {
      updateRisk(data.risk, data.score);
    }
  } catch (e) {
    console.error(e);
  }
}

// ================================
// INIT
// ================================
initTheme();
loadModels();
setInterval(fetchStats, 1000);
