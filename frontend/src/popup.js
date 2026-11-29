/* Generic feature popup: a title plus a table of properties. */
"use strict";

(() => {
  const FF = (window.FireFrame = window.FireFrame || {});

  // simplestyle-spec keys are rendering hints, not data.
  const HIDDEN_KEYS = new Set([
    "marker-color", "marker-symbol", "marker-size", "stroke", "stroke-width",
    "stroke-opacity", "fill", "fill-opacity",
  ]);

  function formatValue(value) {
    if (value === null || value === undefined || value === "") return "—";
    if (typeof value === "number") return FF.format.number(value);
    if (typeof value === "object") return JSON.stringify(value);
    return String(value);
  }

  /**
   * @param {string} title
   * @param {object} properties feature properties
   * @param {object} [options]
   * @param {Array<[string, *]>} [options.prepend] rows shown before the properties (a DOM Node value is inserted as is)
   * @param {string[]} [options.only] show only these keys (in this order)
   * @param {string[]} [options.exclude] keys to hide
   */
  FF.popup = function popup(title, properties = {}, options = {}) {
    const container = document.createElement("div");
    const heading = document.createElement("strong");
    heading.className = "popup-title";
    heading.textContent = title;
    container.append(heading);

    const exclude = new Set(options.exclude || []);
    const keys = options.only || Object.keys(properties);
    const rows = [...(options.prepend || [])];
    for (const key of keys) {
      if (HIDDEN_KEYS.has(key) || exclude.has(key) || !(key in properties)) continue;
      rows.push([key, properties[key]]);
    }

    const table = document.createElement("table");
    table.className = "popup-table";
    for (const [key, value] of rows) {
      const tr = table.insertRow();
      const th = document.createElement("th");
      th.scope = "row";
      th.textContent = key;
      const td = tr.insertCell();
      if (value instanceof Node) td.append(value);
      else td.textContent = formatValue(value);
      tr.prepend(th);
    }
    container.append(table);
    return container;
  };
})();
