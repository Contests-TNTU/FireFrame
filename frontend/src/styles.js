/* Shared palettes and geometry helpers. */
"use strict";

(() => {
  const FF = (window.FireFrame = window.FireFrame || {});

  FF.palette = {
    // EFFIS FWI danger classes.
    fwiClass: {
      "Very Low": "#2e7d32",
      // Low is the peak class in the Pinhão week, so it is shown as the orange warning level.
      Low: "#f97316",
      Moderate: "#fb8c00",
      High: "#e53935",
      "Very High": "#8e2424",
      Extreme: "#3d0b1f",
    },
    slopeRisk: {
      Flat: "#ffffcc",
      Moderate: "#fecc5c",
      Steep: "#fd8d3c",
      "Very Steep": "#e31a1c",
    },
    effis: "#ff2d2d",
    burned: "#2b0f08",
    activeFill: "#ffc400",
    activeStroke: "#ff3d00",
    uav: "#2563eb",
    satError: "#7c3aed",
    // GNSS trust status of UAV frames (backend/src/trust_rate).
    trust: {
      ok: "#2e7d32",
      suspected_spoofing: "#c62828",
      unverified: "#757575",
    },
    wind: "#12355b",
    // Colours of sentinel2_pinhao_dnbr_overlay.png (USGS dNBR burn severity).
    dnbr: {
      Low: "#fee08b",
      "Moderate-Low": "#fdae61",
      "Moderate-High": "#f46d43",
      High: "#a50026",
    },
  };

  const R = 6378137;
  const rad = (deg) => (deg * Math.PI) / 180;

  // Spherical ring area (same approach as @mapbox/geojson-area).
  function ringArea(coords) {
    const n = coords.length;
    if (n < 3) return 0;
    let total = 0;
    for (let i = 0; i < n; i++) {
      const p1 = coords[i];
      const p2 = coords[(i + 1) % n];
      const p3 = coords[(i + 2) % n];
      total += (rad(p3[0]) - rad(p1[0])) * Math.sin(rad(p2[1]));
    }
    return Math.abs((total * R * R) / 2);
  }

  function polygonArea(rings) {
    if (!rings.length) return 0;
    return Math.max(0, ringArea(rings[0]) - rings.slice(1).reduce((sum, ring) => sum + ringArea(ring), 0));
  }

  FF.geo = {
    /** Area in square metres for Polygon / MultiPolygon / GeometryCollection; 0 otherwise. */
    areaM2(geometry) {
      if (!geometry) return 0;
      switch (geometry.type) {
        case "Polygon":
          return polygonArea(geometry.coordinates);
        case "MultiPolygon":
          return geometry.coordinates.reduce((sum, poly) => sum + polygonArea(poly), 0);
        case "GeometryCollection":
          return geometry.geometries.reduce((sum, g) => sum + FF.geo.areaM2(g), 0);
        default:
          return 0;
      }
    },
    areaHa(geometry) {
      return FF.geo.areaM2(geometry) / 10000;
    },
    /** Initial bearing in degrees (0 = north) from [lon, lat] a to b. */
    bearing(a, b) {
      const [l1, p1, l2, p2] = [rad(a[0]), rad(a[1]), rad(b[0]), rad(b[1])];
      const y = Math.sin(l2 - l1) * Math.cos(p2);
      const x = Math.cos(p1) * Math.sin(p2) - Math.sin(p1) * Math.cos(p2) * Math.cos(l2 - l1);
      return ((Math.atan2(y, x) * 180) / Math.PI + 360) % 360;
    },
  };

  const numberFormat = new Intl.NumberFormat("en", { maximumFractionDigits: 2 });
  FF.format = {
    number: (value) => numberFormat.format(value),
    ha: (value) => `${numberFormat.format(value)} ha`,
    m2: (value) => `${new Intl.NumberFormat("en", { maximumFractionDigits: 0 }).format(value)} m²`,
  };
})();
