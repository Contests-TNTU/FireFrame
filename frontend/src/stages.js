/*
 * Story stages. Each stage declares:
 *   id, title, when          stepper labels
 *   layers                   ids of app.layers shown during the stage
 *   steps                    number of positions on the stage slider
 *   label(step)              time label for a position
 *   stepMs(step, speed)      autoplay delay before the next position
 *   holdMs                   autoplay pause before moving to the next stage
 *   enter()                  called when the stage becomes active (camera moves)
 *   render(step)             updates the map and returns the card HTML
 *   bindCard(card)           optional: wire buttons rendered in the card
 *   alert(step)              optional: map banner { level: "warning" | "danger", title, text } or null
 */
"use strict";

(() => {
  const FF = (window.FireFrame = window.FireFrame || {});
  const P = FF.palette;

  const PINHAO_BOUNDS = [[41.38052, -7.628077], [41.402478, -7.598919]];
  const DATA = "../data/satellite/";
  FF.dataUrls = {
    fwi: DATA + "pinhao_fire_risk_7d.geojson",
    terrain: DATA + "pinhao_terrain_dem_slope.geojson",
    effis: DATA + "pinhao_effis_burnt_area.geojson",
    effisError: DATA + "pinhao_effis_error_zone.geojson",
    passes: DATA + "pinhao_sentinel_passes.geojson",
    uav: DATA + "pinhao_uav_drone.geojson",
    weather: DATA + "pinhao_weather_wind.geojson",
    severity: DATA + "pinhao_burn_severity_dnbr_ndvi.geojson",
    fire: "../data/drone/fire_history.min.json",
  };
  const FRAMES = "../data/drone/frames/";
  FF.PINHAO_BOUNDS = PINHAO_BOUNDS;

  const esc = (value) => String(value).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
  const hms = (iso) => iso.slice(11, 19);
  const fwiColor = (cls) => P.fwiClass[cls] || "#888";
  const FWI_ORDER = ["Very Low", "Low", "Moderate", "High", "Very High", "Extreme"];
  /** FWI classes from "Low" up are shown in orange and raise a warning. */
  const fwiWarning = (cls) => FWI_ORDER.indexOf(cls) >= FWI_ORDER.indexOf("Low");
  const mmss = (seconds) => `${Math.floor(seconds / 60)}:${String(Math.round(seconds) % 60).padStart(2, "0")}`;

  // GNSS trust of a UAV frame (backend/src/trust_rate/add_trust_rate.py).
  const TRUST_LABELS = { ok: "OK", suspected_spoofing: "Suspected spoofing", unverified: "Unverified" };
  const trustStatus = (fr) => (fr.trust_status in TRUST_LABELS ? fr.trust_status : "unverified");
  const trustRate = (fr) => (fr.trust_rate == null ? "—" : `${Math.round(fr.trust_rate * 100)}%`);
  const trustPillHtml = (fr) =>
    `<span class="pill" style="background:${P.trust[trustStatus(fr)]}">${TRUST_LABELS[trustStatus(fr)]}</span>`;
  function trustPill(fr) {
    const pill = document.createElement("span");
    pill.className = "pill";
    pill.style.background = P.trust[trustStatus(fr)];
    pill.textContent = TRUST_LABELS[trustStatus(fr)];
    return pill;
  }

  /** Popup for the active-fire polygons of one UAV frame. */
  function firePopup(fr) {
    const popup = FF.popup(`UAV active fire · ${hms(fr.time)} UTC`, {}, {
      prepend: [
        ["GNSS trust rate", trustRate(fr)],
        ["GNSS status", trustPill(fr)],
        ["Time (UTC)", fr.time.replace("T", " ").replace("+00:00", "")],
        ["Active fire", FF.format.m2(fr.active_m2)],
        ["Burned so far", FF.format.m2(fr.burned_m2)],
        ["Fire polygons", fr.polygons.length],
      ],
    });
    // Video frame from scripts/extract_fire_frames.py; hidden if it was not generated.
    const src = `${FRAMES}frame_${String(fr.frame_index).padStart(6, "0")}.jpg`;
    const link = document.createElement("a");
    link.className = "popup-frame";
    link.href = src;
    link.target = "_blank";
    link.rel = "noopener";
    const img = document.createElement("img");
    img.src = src;
    img.alt = `UAV video frame ${fr.frame_index}`;
    img.width = 480;
    img.height = 270;
    img.addEventListener("error", () => link.remove());
    link.append(img);
    popup.querySelector(".popup-title").after(link);
    return popup;
  }

  // ----- Small SVG charts ------------------------------------------------------
  function barChart(values, current, colors) {
    const w = 300, h = 70, gap = 6;
    const max = Math.max(...values) * 1.15 || 1;
    const bw = (w - gap * (values.length - 1)) / values.length;
    const bars = values.map((v, i) => {
      const bh = (v / max) * (h - 14);
      const x = i * (bw + gap);
      return `<rect x="${x}" y="${h - bh}" width="${bw}" height="${bh}" rx="2" fill="${colors[i]}" opacity="${i === current ? 1 : 0.35}"/>`
        + (i === current ? `<text x="${x + bw / 2}" y="${h - bh - 3}" font-size="11" text-anchor="middle" font-weight="700">${v}</text>` : "");
    });
    return `<svg class="chart" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none">${bars.join("")}</svg>`;
  }

  function lineChart(xs, ys, current, color) {
    const w = 300, h = 70;
    const xMax = xs[xs.length - 1] || 1, yMax = Math.max(...ys) * 1.05 || 1;
    const px = (x) => (x / xMax) * w, py = (y) => h - (y / yMax) * (h - 4);
    const all = xs.map((x, i) => `${px(x).toFixed(1)},${py(ys[i]).toFixed(1)}`).join(" ");
    const done = xs.slice(0, current + 1).map((x, i) => `${px(x).toFixed(1)},${py(ys[i]).toFixed(1)}`).join(" ");
    return `<svg class="chart" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none">`
      + `<polyline points="${all}" fill="none" stroke="#ccc" stroke-width="1.5" vector-effect="non-scaling-stroke"/>`
      + `<polyline points="${done}" fill="none" stroke="${color}" stroke-width="2.5" vector-effect="non-scaling-stroke"/>`
      + `<circle cx="${px(xs[current])}" cy="${py(ys[current])}" r="3.5" fill="${color}" vector-effect="non-scaling-stroke"/></svg>`;
  }

  const legend = (items) => `<ul class="legend">${items.map(({ color, label, shape = "" }) =>
    `<li><span class="swatch ${shape}" style="${shape === "line" ? `border-color:${color}` : `background:${color}`}"></span>${esc(label)}</li>`).join("")}</ul>`;

  // ----- Wind interpolation (ERA5 hourly) ---------------------------------------
  function windModel(weather) {
    const hours = weather.features
      .filter((f) => f.properties.layer === "weather_point")
      .map((f) => ({ ...f.properties, ms: Date.parse(f.properties.timestamp_utc + ":00Z") }))
      .sort((a, b) => a.ms - b.ms);
    return function at(ms) {
      if (ms <= hours[0].ms) return { ...hours[0], interpolated: false };
      const last = hours[hours.length - 1];
      if (ms >= last.ms) return { ...last, interpolated: false };
      const i = hours.findIndex((h, k) => h.ms <= ms && ms < hours[k + 1].ms);
      const a = hours[i], b = hours[i + 1], f = (ms - a.ms) / (b.ms - a.ms);
      const lerp = (x, y) => x + (y - x) * f;
      const turn = ((b.wind_from_deg - a.wind_from_deg + 540) % 360) - 180;
      return {
        wind_speed_kmh: lerp(a.wind_speed_kmh, b.wind_speed_kmh),
        wind_from_deg: (a.wind_from_deg + turn * f + 360) % 360,
        temperature_c: lerp(a.temperature_c, b.temperature_c),
        relative_humidity_pct: lerp(a.relative_humidity_pct, b.relative_humidity_pct),
        interpolated: true,
      };
    };
  }

  /** Arrow-shaped UAV marker pointing along the camera heading (gimbal yaw, 0 = north). */
  function droneIcon(headingDeg) {
    return L.divIcon({
      className: "drone-icon",
      iconSize: [44, 44],
      iconAnchor: [22, 22],
      popupAnchor: [0, -16],
      html: `<svg viewBox="-22 -22 44 44" width="44" height="44" style="transform:rotate(${headingDeg}deg)" aria-hidden="true">
        <circle r="20" class="drone-pulse"/>
        <path d="M0 -17 L11 13 L0 6 L-11 13 Z" fill="${P.uav}" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/>
      </svg>`,
    });
  }

  const COMPASS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"];
  const compass = (deg) => COMPASS[Math.round(deg / 45) % 8];

  // ----- Story ------------------------------------------------------------------
  /** Builds map layers and stage definitions from loaded data. */
  FF.buildStory = function buildStory(app) {
    const { map, data } = app;
    const layers = {};

    // Stage 1 — fire danger.
    const fwiDays = data.fwi.features.slice().sort((a, b) => a.properties.date.localeCompare(b.properties.date));
    layers.fwi = L.geoJSON(null, { pane: "zones", interactive: false });
    layers.slope = L.geoJSON(data.terrain, {
      pane: "zones",
      filter: (f) => f.properties.layer === "terrain_dem_slope" && /Steep/.test(f.properties.slope_fire_risk),
      style: (f) => ({ color: P.slopeRisk[f.properties.slope_fire_risk], weight: 1, fillColor: P.slopeRisk[f.properties.slope_fire_risk], fillOpacity: 0.45 }),
      onEachFeature: (f, l) => l.bindPopup(() => FF.popup(`Terrain · ${f.properties.slope_fire_risk}`, f.properties, { exclude: ["layer", "source"] })),
    });

    // Stage 2 — satellite detection (the Sentinel-2 images are shown only in the Explore stage).
    layers.swir = L.imageOverlay(DATA + "sentinel2_pinhao_2019-03-01_swir.png", PINHAO_BOUNDS, { pane: "rasters", opacity: 0.85 });
    layers.rgb = L.imageOverlay(DATA + "sentinel2_pinhao_2019-03-01_rgb.png", PINHAO_BOUNDS, { pane: "rasters", opacity: 0.9 });
    layers.swirPost = L.imageOverlay(DATA + "sentinel2_pinhao_2019-03-16_swir.png", PINHAO_BOUNDS, { pane: "rasters", opacity: 0.85 });
    layers.dnbr = L.imageOverlay(DATA + "sentinel2_pinhao_dnbr_overlay.png", PINHAO_BOUNDS, { pane: "rasters", opacity: 0.9 });
    layers.effis = L.geoJSON(data.effis, {
      pane: "zones",
      style: () => ({ color: P.effis, weight: 2.5, dashArray: "7 5", fillOpacity: 0.05 }),
      onEachFeature: (f, l) => l.bindPopup(() => FF.popup(`EFFIS burnt area ${f.properties.id}`, f.properties)),
    });
    // EFFIS is mapped from 20–250 m imagery, so its perimeter can be off by hundreds of metres
    // (scripts/make_effis_error_zone.py buffers it).
    const satErrorM = data.effisError.features[0]?.properties.buffer_m ?? 0;
    layers.satError = L.geoJSON(data.effisError, {
      pane: "errorZone",
      style: () => ({ color: P.satError, weight: 2, dashArray: "8 6", fillColor: P.satError, fillOpacity: 0.08 }),
      onEachFeature: (f, l) => l.bindPopup(() => FF.popup("Satellite position error zone", {}, {
        prepend: [
          ["Buffer", `${f.properties.buffer_m} m`],
          ["Around", `EFFIS burnt area ${f.properties.effis_id}`],
          ["Zone area", FF.format.ha(f.properties.area_ha)],
          ["Why", "EFFIS perimeters are mapped from 20–250 m satellite imagery, so the real fire edge can be anywhere in this zone"],
        ],
      })),
    });
    layers.detection = L.marker(layers.effis.getBounds().getCenter(), {
      pane: "markerPane",
      interactive: false,
      keyboard: false,
      icon: L.divIcon({ className: "detection-icon", iconSize: [26, 26], html: "<span></span>" }),
    });
    const satView = () => L.latLngBounds(PINHAO_BOUNDS).extend(layers.satError.getBounds());
    const s2Pass = data.passes.features
      .map((f) => f.properties)
      .find((p) => p.collection === "sentinel-2-l2a" && p.datetime_utc.startsWith("2019-03-01"));

    // Stage 3 — UAV.
    layers.uav = L.geoJSON(data.uav, {
      style: () => ({ color: P.uav, weight: 3, dashArray: "2 5" }),
      pointToLayer: (f, latlng) => L.marker(latlng, { icon: droneIcon(f.properties.gimbal_yaw_deg ?? 0), keyboard: false }),
      onEachFeature: (f, l) => l.bindPopup(() => FF.popup(f.properties.name, f.properties, { exclude: ["layer", "name"] })),
    });
    const uavPoint = data.uav.features.find((f) => f.properties.layer === "uav_position");

    // Stage 4 — fire spread from UAV frames.
    const frames = data.fire.frames.map((fr) => ({
      ...fr,
      ms: Date.parse(fr.time),
      latlngs: fr.polygons.map((poly) => poly.map((ring) => ring.map(([lon, lat]) => [lat, lon]))),
    }));
    const [w, s, e, n] = data.fire.bbox;
    const fireBounds = L.latLngBounds([s, w], [n, e]);
    const burnedRenderer = L.canvas({ pane: "burnedHistory", padding: 0.3 });
    // SVG (not canvas) so only the painted fire captures clicks and layers below stay clickable.
    const activeRenderer = L.svg({ pane: "activeFire", padding: 0.3 });
    layers.burned = L.layerGroup();
    layers.active = L.layerGroup();
    const burnedLayers = new Array(frames.length);
    let drawnUpTo = -1;
    function drawBurnedUntil(index) {
      if (index < drawnUpTo) {
        layers.burned.clearLayers();
        drawnUpTo = -1;
      }
      for (let k = drawnUpTo + 1; k <= index; k++) {
        if (!frames[k].latlngs.length) continue;
        burnedLayers[k] ||= L.polygon(frames[k].latlngs, {
          renderer: burnedRenderer, stroke: false, fillColor: P.burned, fillOpacity: 1, interactive: false,
        });
        layers.burned.addLayer(burnedLayers[k]);
      }
      drawnUpTo = index;
    }
    /** Shows the clickable active fire of one frame; an open popup follows the playback. */
    function drawActive(index) {
      const fr = frames[index];
      const previous = layers.active.getLayers()[0];
      const reopenAt = previous?.isPopupOpen() ? previous.getPopup().getLatLng() : null;
      layers.active.clearLayers();
      if (!fr.latlngs.length) return;
      const polygon = L.polygon(fr.latlngs, {
        renderer: activeRenderer, color: P.activeStroke, weight: 1.5, fillColor: P.activeFill, fillOpacity: 0.9,
      }).bindPopup(() => firePopup(fr), { minWidth: 300, maxWidth: 320 });
      layers.active.addLayer(polygon);
      if (reopenAt) polygon.openPopup(reopenAt);
    }
    let exploreControl = null;
    const severity = data.severity.features[0]?.properties || {};
    const windAt = windModel(data.weather);
    const windControl = app.windControl;

    const uavView = () => {
      const bounds = L.latLngBounds(fireBounds.getSouthWest(), fireBounds.getNorthEast());
      if (uavPoint) bounds.extend([uavPoint.geometry.coordinates[1], uavPoint.geometry.coordinates[0]]);
      return bounds;
    };

    const stages = [
      {
        id: "risk",
        title: "Fire danger",
        when: `${fwiDays[0].properties.date.slice(5)} → ${fwiDays.at(-1).properties.date.slice(5)}`,
        layers: ["fwi", "slope"],
        steps: fwiDays.length,
        label: (i) => fwiDays[i].properties.date,
        stepMs: () => 900,
        holdMs: 1500,
        enter: () => map.flyToBounds(PINHAO_BOUNDS, { duration: 1 }),
        alert(i) {
          const p = fwiDays[i].properties;
          if (!fwiWarning(p.effis_danger_class)) return null;
          return {
            level: "warning",
            title: `Fire danger rising · ${p.date}`,
            text: `FWI ${p.fwi} (${p.effis_danger_class}), ${p.temp_c} °C, RH ${p.rh_pct}%, ${p.rain_mm} mm rain. Fuels on the steep slopes dry out.`,
          };
        },
        render(i) {
          const f = fwiDays[i];
          const p = f.properties;
          const color = fwiColor(p.effis_danger_class);
          layers.fwi.clearLayers().addData(f).setStyle({ color, weight: 3, fillColor: color, fillOpacity: 0.22 });
          const warn = fwiWarning(p.effis_danger_class)
            ? `<div class="callout warning"><strong>Warning:</strong> fire danger reached the orange level. Fire would spread faster on the steep slopes.</div>`
            : "";
          return `<h2>Pre-fire danger · ${esc(p.date)}</h2>${warn}
            <p>Daily Canadian Fire Weather Index from Copernicus ERA5 for the week before the burn. Steep slopes, where fire climbs fastest, are highlighted.</p>
            <dl class="stats">
              <div><dt>FWI</dt><dd>${p.fwi} <span class="pill" style="background:${color}">${esc(p.effis_danger_class)}</span></dd></div>
              <div><dt>Temperature · RH</dt><dd>${p.temp_c} °C · ${p.rh_pct}%</dd></div>
              <div><dt>Wind</dt><dd>${p.wind_kmh} km/h</dd></div>
              <div><dt>Rain</dt><dd>${p.rain_mm} mm</dd></div>
            </dl>
            ${barChart(fwiDays.map((d) => d.properties.fwi), i, fwiDays.map((d) => fwiColor(d.properties.effis_danger_class)))}
            <div class="chart-caption">FWI per day, ${esc(fwiDays[0].properties.date)} – ${esc(fwiDays.at(-1).properties.date)}</div>
            ${legend([
              { color, label: "FWI area (ERA5 cell)" },
              { color: P.slopeRisk.Steep, label: "Steep slope (Copernicus DEM)" },
              { color: P.slopeRisk["Very Steep"], label: "Very steep slope" },
            ])}`;
        },
      },
      {
        id: "satellite",
        title: "Satellite detection",
        when: `03-01 ${s2Pass ? s2Pass.datetime_utc.slice(11, 16) : ""} UTC`,
        layers: ["effis", "satError", "detection"],
        steps: 1,
        label: () => `2019-03-01 ${s2Pass ? s2Pass.datetime_utc.slice(11, 19) : ""} UTC`,
        stepMs: () => 0,
        holdMs: 5000,
        enter: () => map.flyToBounds(satView(), { duration: 1 }),
        alert: () => ({
          level: "danger",
          title: "Fire detected from space",
          text: `${s2Pass?.platform || "Sentinel-2"} · ${s2Pass ? s2Pass.datetime_utc.slice(11, 19) : ""} UTC · EFFIS burnt area ${data.effis.features[0]?.properties.AREA_HA ?? "—"} ha. UAV team dispatched.`,
        }),
        render() {
          return `<h2>Satellite detection</h2>
            <div class="callout danger"><strong>Alert:</strong> active fire confirmed by satellite on ${esc((data.effis.features[0]?.properties.FIREDATE || "2019-03-01").slice(0, 10))}.</div>
            <p>Sentinel-2 passed over the burn on the fire day, and Copernicus EFFIS mapped the burnt area. The satellite perimeter comes from 20–250 m imagery, so the dashed purple zone shows where the real fire edge can be. The Sentinel-2 images are in the last step.</p>
            <dl class="stats">
              <div><dt>Platform</dt><dd>${esc(s2Pass?.platform || "Sentinel-2")}</dd></div>
              <div><dt>Satellite error zone</dt><dd>±${satErrorM} m</dd></div>
              <div><dt>EFFIS burnt area</dt><dd>${esc(data.effis.features[0]?.properties.AREA_HA ?? "—")} ha</dd></div>
              <div><dt>EFFIS fire date</dt><dd>${esc((data.effis.features[0]?.properties.FIREDATE || "—").slice(0, 10))}</dd></div>
            </dl>
            ${legend([
              { color: P.effis, label: "EFFIS MODIS burnt-area perimeter", shape: "line" },
              { color: P.satError, label: `Satellite error zone (±${satErrorM} m)`, shape: "line" },
            ])}`;
        },
      },
      {
        id: "uav",
        title: "UAV on site",
        when: `03-01 ${uavPoint ? uavPoint.properties.timestamp_utc.slice(11, 16) : ""} UTC`,
        layers: ["uav", "effis"],
        steps: 1,
        label: () => `2019-03-01 ${uavPoint ? uavPoint.properties.timestamp_utc.slice(11) : ""} UTC`,
        stepMs: () => 0,
        holdMs: 4000,
        enter: () => map.flyToBounds(uavView(), { padding: [60, 60], duration: 1.5, maxZoom: 20 }),
        render() {
          const p = uavPoint?.properties || {};
          return `<h2>UAV reaches the burn</h2>
            <p>${esc(p.name || "UAV")} films the fire from the ground station; the dashed ray is the estimated camera line of sight.</p>
            <dl class="stats">
              <div><dt>Height above ground</dt><dd>${p.relative_altitude_agl_m ?? "—"} m</dd></div>
              <div><dt>Altitude (ASL)</dt><dd>${p.altitude_asl_m ?? "—"} m</dd></div>
              <div><dt>Gimbal pitch / yaw</dt><dd>${p.gimbal_pitch_deg ?? "—"}° / ${p.gimbal_yaw_deg ?? "—"}°</dd></div>
              <div><dt>Video frames</dt><dd>${frames.length}</dd></div>
            </dl>
            <p>Fire recording: ${hms(frames[0].time)} – ${hms(frames.at(-1).time)} UTC.</p>
            ${legend([{ color: P.uav, label: "UAV position & heading", shape: "arrow" }, { color: P.uav, label: "Camera line of sight", shape: "line" }])}`;
        },
      },
      {
        id: "spread",
        title: "Fire spread",
        when: `${hms(frames[0].time).slice(0, 5)} → ${hms(frames.at(-1).time).slice(0, 5)} UTC`,
        layers: ["burned", "active", "uav"],
        steps: frames.length,
        label: (i) => `${hms(frames[i].time)} UTC`,
        stepMs: (i, speed) => i + 1 < frames.length ? ((frames[i + 1].ms - frames[i].ms) / speed) : 0,
        holdMs: 0,
        enter: () => {
          map.flyToBounds(fireBounds, { padding: [40, 40], duration: 1.5, maxZoom: 21 });
          windControl.addTo(map);
        },
        exit: () => windControl.remove(),
        render(i) {
          const fr = frames[i];
          drawBurnedUntil(i);
          drawActive(i);
          const wind = windAt(fr.ms);
          windControl.update(wind);
          return `<h2>Fire spread from UAV frames</h2>
            <p>Dark: area burned so far. Bright: flames detected in the current frame (click for details). Wind from ERA5, interpolated between hourly values.</p>
            <dl class="stats">
              <div><dt>Burned so far</dt><dd>${FF.format.m2(fr.burned_m2)}</dd></div>
              <div><dt>Active fire now</dt><dd>${FF.format.m2(fr.active_m2)}</dd></div>
              <div><dt>Wind</dt><dd>${wind.wind_speed_kmh.toFixed(1)} km/h → ${compass((wind.wind_from_deg + 180) % 360)}</dd></div>
              <div><dt>Elapsed</dt><dd>${mmss(fr.t)}</dd></div>
              <div><dt>UAV GNSS trust</dt><dd>${trustRate(fr)} ${trustPillHtml(fr)}</dd></div>
            </dl>
            ${lineChart(frames.map((f) => f.t), frames.map((f) => f.burned_m2), i, P.activeStroke)}
            <div class="chart-caption">Cumulative burned area (m²), ${hms(frames[0].time)} – ${hms(frames.at(-1).time)} UTC</div>
            ${legend([
              { color: P.burned, label: "Burned area (cumulative)" },
              { color: P.activeFill, label: "Active fire front" },
              { color: P.uav, label: "UAV position & heading", shape: "arrow" },
            ])}`;
        },
      },
      {
        id: "severity",
        title: "Burned land",
        when: `${esc(severity.pre_date || "02-24")} → ${esc(severity.post_date || "03-16")}`.replace(/2019-/g, ""),
        layers: ["dnbr"],
        steps: 1,
        label: () => `Sentinel-2 · ${severity.post_date || "2019-03-16"}`,
        stepMs: () => 0,
        holdMs: 5000,
        enter: () => map.flyToBounds(layers.effis.getBounds(), { padding: [80, 80], duration: 1.5 }),
        render() {
          const m = data.severity.metadata || {};
          return `<h2>Burned land after the fire</h2>
            <p>Burn severity (dNBR) from Sentinel-2 images before (${esc(severity.pre_date)}) and after (${esc(severity.post_date)}) the fire. The darker the red, the more vegetation burned.</p>
            <dl class="stats">
              <div><dt>Burned · dNBR ≥ 0.10</dt><dd>${m.pixel_burned_area_ha_dnbr_ge_010 ?? "—"} ha</dd></div>
              <div><dt>Core · dNBR ≥ 0.27</dt><dd>${m.pixel_burned_area_ha_dnbr_ge_027 ?? "—"} ha</dd></div>
              <div><dt>EFFIS burnt area</dt><dd>${esc(data.effis.features[0]?.properties.AREA_HA ?? "—")} ha</dd></div>
              <div><dt>NDVI in burned area</dt><dd>${m.mean_ndvi_pre_burned ?? "—"} → ${m.mean_ndvi_post_burned ?? "—"}</dd></div>
            </dl>
            ${legend([
              ...Object.entries(P.dnbr).map(([cls, color]) => ({ color, label: `${cls} severity` })),
            ])}`;
        },
      },
      {
        id: "explore",
        title: "Explore all layers",
        when: "compare satellite and UAV",
        layers: ["swir", "effis", "satError", "burned", "uav"],
        steps: 1,
        label: () => "All data · 2019-03-01",
        stepMs: () => 0,
        holdMs: 0,
        enter: () => {
          const last = frames.length - 1;
          drawBurnedUntil(last);
          drawActive(last);
          const lastDay = fwiDays.at(-1);
          const color = fwiColor(lastDay.properties.effis_danger_class);
          layers.fwi.clearLayers().addData(lastDay).setStyle({ color, weight: 3, fillColor: color, fillOpacity: 0.22 });

          const swatch = (color, line = false) => `<span class="swatch${line ? " line" : ""}" style="${line ? `border-color:${color}` : `background:${color}`}"></span>`;
          exploreControl = L.control.layers(null, {
            [`${swatch(P.activeStroke)}Sentinel-2 SWIR (${s2Pass ? s2Pass.datetime_utc.slice(11, 16) : ""} UTC)`]: layers.swir,
            [`${swatch("#7a9a6a")}Sentinel-2 true colour`]: layers.rgb,
            [`${swatch(P.activeStroke)}Sentinel-2 SWIR 2019-03-16 (post-fire)`]: layers.swirPost,
            [`${swatch("#b45309")}Sentinel-2 dNBR burn severity (02-24 → 03-16)`]: layers.dnbr,
            [`${swatch(P.effis, true)}EFFIS burnt area`]: layers.effis,
            [`${swatch(P.satError, true)}Satellite error zone (±${satErrorM} m)`]: layers.satError,
            [`${swatch(color)}FWI ${esc(lastDay.properties.date)}`]: layers.fwi,
            [`${swatch(P.slopeRisk.Steep)}Steep slopes`]: layers.slope,
            [`${swatch(P.uav)}UAV position &amp; line of sight`]: layers.uav,
            [`${swatch(P.burned)}UAV burned area (${hms(frames[last].time)})`]: layers.burned,
            [`${swatch(P.activeFill)}UAV active fire (${hms(frames[last].time)})`]: layers.active,
          }, { collapsed: false, position: "topright", sortLayers: false }).addTo(map);
          exploreControl.getContainer().classList.add("explore-control");

          const view = layers.satError.getBounds().extend(fireBounds);
          map.flyToBounds(view, { padding: [40, 40], duration: 1.5 });
        },
        exit: () => {
          exploreControl?.remove();
          exploreControl = null;
        },
        render() {
          const last = frames.at(-1);
          return `<h2>Explore all layers</h2>
            <p>Every layer from the story is available in the list at the top right. Turn them on together to compare the satellite data with the UAV fire record. Click a feature for details.</p>
            <dl class="stats">
              <div><dt>UAV burned area</dt><dd>${FF.format.m2(last.burned_m2)}</dd></div>
              <div><dt>EFFIS burnt area</dt><dd>${esc(data.effis.features[0]?.properties.AREA_HA ?? "—")} ha</dd></div>
              <div><dt>Satellite error zone</dt><dd>±${satErrorM} m</dd></div>
            </dl>
            <p class="note">The UAV polygons lie about 200 m west of the EFFIS perimeter. EFFIS is mapped from 20–250 m imagery, while the UAV footprint is georeferenced from an oblique camera, so both can be off by tens to hundreds of metres. The purple zone marks ${satErrorM} m around the EFFIS perimeter: the real satellite-mapped fire edge can be anywhere inside it, and the UAV fire lies within it.</p>
            ${legend([
              { color: P.effis, label: "EFFIS burnt-area perimeter", shape: "line" },
              { color: P.satError, label: `Satellite error zone (±${satErrorM} m)`, shape: "line" },
              { color: P.burned, label: "UAV burned area" },
            ])}`;
        },
      },
    ];

    return { layers, stages };
  };

  /** Leaflet control showing wind direction (arrow points downwind) and speed. */
  FF.createWindControl = function createWindControl() {
    const control = L.control({ position: "topright" });
    let root;
    control.onAdd = () => {
      root = L.DomUtil.create("div", "wind-control");
      root.innerHTML = `<svg width="44" height="44" viewBox="-22 -22 44 44"><circle r="20" fill="none" stroke="#ccd" />
        <text y="-12" font-size="8" text-anchor="middle" fill="#889">N</text>
        <g class="arrow"><line y1="14" y2="-8" stroke="${P.wind}" stroke-width="3" stroke-linecap="round"/><path d="M0 -16 l-7 10 h14 z" fill="${P.wind}"/></g></svg>
        <div><strong class="speed">—</strong><span class="dir">—</span></div>`;
      return root;
    };
    control.update = (wind) => {
      if (!root) return;
      const towards = (wind.wind_from_deg + 180) % 360;
      root.querySelector(".arrow").setAttribute("transform", `rotate(${towards.toFixed(1)})`);
      root.querySelector(".speed").textContent = `Wind ${wind.wind_speed_kmh.toFixed(1)} km/h`;
      root.querySelector(".dir").textContent =
        `from ${compass(wind.wind_from_deg)} (${Math.round(wind.wind_from_deg)}°) · ${wind.temperature_c.toFixed(1)} °C · RH ${Math.round(wind.relative_humidity_pct)}%`;
    };
    return control;
  };
})();
