/* FireFrame story player. Serve the repository root over HTTP and open index.html. */
"use strict";

(() => {
  const FF = window.FireFrame;
  const $ = (id) => document.getElementById(id);
  const ui = {
    status: $("status"), stepper: $("stepper"), card: $("card"), time: $("time-label"), slider: $("slider"),
    alert: $("map-alert"), prev: $("prev"), play: $("play"), next: $("next"), speed: $("speed"), speedWrap: $("speed-wrap"),
  };

  function setStatus(text, isError = false) {
    ui.status.textContent = text;
    ui.status.dataset.error = String(isError);
  }

  if (!window.L || !FF?.buildStory) {
    setStatus("Leaflet or the app scripts could not load. Check your internet connection and reload.", true);
    return;
  }

  // Map ------------------------------------------------------------------------
  const map = L.map("map", { zoomSnap: 0.25, maxZoom: 21 });
  const satellite = L.tileLayer("https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}", {
    maxZoom: 21, maxNativeZoom: 19,
    attribution: 'Imagery &copy; <a href="https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer">Esri</a>, Earthstar Geographics, and the GIS User Community',
  }).addTo(map);
  const streets = L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 21, maxNativeZoom: 19,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
  });
  L.control.layers({ Satellite: satellite, Streets: streets }, null, { position: "bottomright" }).addTo(map);
  L.control.scale({ imperial: false }).addTo(map);
  map.attributionControl.addAttribution("Contains modified Copernicus Sentinel data 2019");
  map.fitBounds(FF.PINHAO_BOUNDS);

  // Draw order: rasters < satellite error zone < zones < default vectors (400) < burned history < active fire < markers (600).
  for (const [name, zIndex] of Object.entries({ rasters: 350, errorZone: 370, zones: 380, burnedHistory: 420, activeFire: 430 })) {
    map.createPane(name).style.zIndex = String(zIndex);
  }
  map.getPane("burnedHistory").classList.add("burned-history-pane");

  // Data -----------------------------------------------------------------------
  async function fetchJson(url) {
    const response = await fetch(url);
    if (!response.ok) throw new Error(`HTTP ${response.status} fetching ${url}`);
    return response.json();
  }

  async function loadData() {
    const entries = await Promise.all(Object.entries(FF.dataUrls).map(async ([key, url]) => {
      try {
        return [key, await fetchJson(url)];
      } catch (error) {
        const hint = key === "fire" ? " Run: python3 scripts/prepare_fire_history.py" : "";
        throw new Error(`${error.message}.${hint}`);
      }
    }));
    return Object.fromEntries(entries);
  }

  // Player ---------------------------------------------------------------------
  const app = { map, data: null, layers: {}, windControl: FF.createWindControl() };
  let stages = [];
  let current = -1;
  let step = 0;
  let playing = false;
  let timer = null;

  app.showOnly = (ids) => {
    const wanted = new Set(ids);
    for (const [id, layer] of Object.entries(app.layers)) {
      if (wanted.has(id)) layer.addTo(map);
      else map.removeLayer(layer);
    }
  };
  app.rerender = () => render();

  function render() {
    const stage = stages[current];
    ui.card.innerHTML = stage.render(step);
    stage.bindCard?.(ui.card);
    ui.time.textContent = stage.label(step);
    ui.slider.value = String(step);
    showAlert(stage.alert?.(step));
  }

  let alertKey = "";
  function showAlert(alert) {
    const key = alert ? `${alert.level}|${alert.title}|${alert.text}` : "";
    if (key === alertKey) return;
    alertKey = key;
    ui.alert.hidden = !alert;
    if (!alert) return;
    ui.alert.className = `map-alert ${alert.level}`;
    ui.alert.setAttribute("role", alert.level === "danger" ? "alert" : "status");
    ui.alert.querySelector(".map-alert-icon").textContent = alert.level === "danger" ? "🔥" : "⚠";
    ui.alert.querySelector("strong").textContent = alert.title;
    ui.alert.querySelector(".map-alert-body > span").textContent = alert.text;
  }

  function goTo(stageIndex, stepIndex = 0) {
    stageIndex = Math.max(0, Math.min(stages.length - 1, stageIndex));
    if (stageIndex !== current) {
      stages[current]?.exit?.();
      current = stageIndex;
      const stage = stages[current];
      app.showOnly(stage.layers);
      stage.enter?.();
      ui.slider.max = String(stage.steps - 1);
      ui.slider.disabled = stage.steps < 2;
      ui.speedWrap.hidden = stage.id !== "spread";
      [...ui.stepper.querySelectorAll("button")].forEach((button, i) => {
        if (i === current) button.setAttribute("aria-current", "step");
        else button.removeAttribute("aria-current");
        button.classList.toggle("done", i < current);
      });
    }
    step = Math.max(0, Math.min(stages[current].steps - 1, stepIndex));
    render();
  }

  function setPlaying(on) {
    playing = on;
    ui.play.textContent = on ? "Pause" : "Play";
    schedule();
  }

  function schedule() {
    clearTimeout(timer);
    if (!playing) return;
    const stage = stages[current];
    if (step < stage.steps - 1) {
      timer = setTimeout(() => { goTo(current, step + 1); schedule(); }, stage.stepMs(step, Number(ui.speed.value)));
    } else if (current < stages.length - 1) {
      timer = setTimeout(() => { goTo(current + 1, 0); schedule(); }, stage.holdMs);
    } else {
      setPlaying(false);
    }
  }

  function buildStepper() {
    ui.stepper.replaceChildren(...stages.map((stage, i) => {
      const li = document.createElement("li");
      const button = document.createElement("button");
      button.type = "button";
      button.innerHTML = `<span class="num">${i + 1}</span><span class="title"></span><span class="when"></span>`;
      button.querySelector(".title").textContent = stage.title;
      button.querySelector(".when").textContent = stage.when;
      button.addEventListener("click", () => { goTo(i, 0); schedule(); });
      li.append(button);
      return li;
    }));
  }

  ui.play.addEventListener("click", () => {
    if (!playing && current === stages.length - 1 && step === stages[current].steps - 1) goTo(0, 0);
    setPlaying(!playing);
  });
  ui.prev.addEventListener("click", () => { goTo(current - 1, 0); schedule(); });
  ui.next.addEventListener("click", () => { goTo(current + 1, 0); schedule(); });
  ui.slider.addEventListener("input", () => { goTo(current, Number(ui.slider.value)); schedule(); });
  ui.speed.addEventListener("change", schedule);
  for (const el of [ui.play, ui.prev, ui.next, ui.slider]) el.disabled = true;

  loadData().then((data) => {
    app.data = data;
    const story = FF.buildStory(app);
    app.layers = story.layers;
    stages = story.stages;
    buildStepper();
    for (const el of [ui.play, ui.prev, ui.next]) el.disabled = false;
    goTo(0, 0);
    setStatus(`${data.fire.frames.length} UAV frames loaded. Press Play to run the story.`);
  }).catch((error) => {
    const hint = location.protocol === "file:" ? " Serve the folder over HTTP: python3 -m http.server" : "";
    setStatus(`Could not load data: ${error.message}${hint}`, true);
  });
})();
