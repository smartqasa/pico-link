/** Pure draft operations shared by the panel and its regression tests. */
export const clone = (value) => JSON.parse(JSON.stringify(value));
export const FIELDS = {
  light: "lights",
  cover: "covers",
  fan: "fans",
  media_player: "media_players",
  switch: "switches",
};
export const BUTTONS = {
  P2B: ["on", "off"],
  "2B": ["on", "off"],
  "2BRL": ["on", "raise", "lower", "off"],
  "3BRL": ["on", "raise", "stop", "lower", "off"],
  "4B": ["button_1", "button_2", "button_3", "off"],
  "4B2G": [
    "group_1_button_1",
    "group_1_button_2",
    "group_2_button_1",
    "group_2_button_2",
  ],
};
export const PER_BUTTON_PICO_TYPES = new Set(["4B", "4B2G"]);
export const GROUP_LIGHT_FIELDS = ["group_1_light", "group_2_light"];
export const GROUP_LIGHT_ON_PCT_FIELDS = [
  "group_1_light_on_pct",
  "group_2_light_on_pct",
];
export const LABELS = {
  on: "On",
  off: "Off",
  raise: "Raise",
  lower: "Lower",
  stop: "Stop / middle",
  button_1: "Button 1",
  button_2: "Button 2",
  button_3: "Button 3",
  group_1_button_1: "Group 1 On",
  group_1_button_2: "Group 1 Off",
  group_2_button_1: "Group 2 On",
  group_2_button_2: "Group 2 Off",
  tap: "Tap",
  hold: "Hold",
  double_tap: "Double tap",
  light: "Lights",
  cover: "Shades",
  fan: "Fans",
  media_player: "Media players",
  switch: "Switches",
};
export const TYPES = {
  P2B: "Paddle Pico",
  "2B": "Two-button Pico",
  "2BRL": "Four-button Raise/Lower Pico",
  "3BRL": "Five-button Pico",
  "4B": "Scene Pico",
  "4B2G": "Two-Group Pico",
};

export function gestureValue(raw, key) {
  if (Object.hasOwn(raw, key)) return raw[key];
  if (key === "stop_tap") return raw.middle_button;
  if (key.endsWith("_tap") && !key.endsWith("_double_tap"))
    return raw.buttons?.[key.slice(0, -4)];
  return undefined;
}
export function clearGesture(raw, key) {
  delete raw[key];
  if (key === "stop_tap") delete raw.middle_button;
  if (key.endsWith("_tap") && !key.endsWith("_double_tap") && raw.buttons) {
    delete raw.buttons[key.slice(0, -4)];
    if (!Object.keys(raw.buttons).length) delete raw.buttons;
  }
}
export function setGesture(raw, key, value) {
  clearGesture(raw, key);
  if (value !== undefined) raw[key] = clone(value);
}
export function behavior(value, shared = false) {
  if (value === "color_cycle") return "color_cycle";
  return value === undefined
    ? shared
      ? "disabled"
      : "normal"
    : value === "default"
      ? "shared"
      : value.length
        ? "custom"
        : "disabled";
}

export function colorPalette(raw, defaults, starter, key) {
  const own = raw.color_palettes?.[key];
  const shared = defaults.color_palettes?.[key];
  return clone(
    Array.isArray(own) ? own : Array.isArray(shared) ? shared : starter,
  );
}
export function setPalette(raw, key, palette) {
  raw.color_palettes ||= {};
  if (palette === undefined) delete raw.color_palettes[key];
  else raw.color_palettes[key] = clone(palette);
}
export function prepareCyclePalette(raw, defaults, starter, key) {
  // Retain a previous local choice when returning from shared/normal behavior.
  if (!Array.isArray(raw.color_palettes?.[key]))
    setPalette(raw, key, colorPalette(raw, defaults, starter, key));
}
export function movePaletteColor(palette, index, direction) {
  const next = clone(palette);
  const to = index + direction;
  if (index >= 0 && index < next.length && to >= 0 && to < next.length)
    [next[index], next[to]] = [next[to], next[index]];
  return next;
}
export function assignment(raw, defaults = {}) {
  const merged = { ...defaults, ...raw };
  return (
    Object.keys(FIELDS).find((domain) => merged[FIELDS[domain]]?.length) ||
    "light"
  );
}
export function clearEntityAssignments(raw) {
  for (const field of Object.values(FIELDS)) raw[field] = [];
}
export function assignEntities(raw, domain, entities) {
  clearEntityAssignments(raw);
  raw[FIELDS[domain]] = clone(entities);
}
export function setGroupLights(raw, values) {
  for (const field of [...GROUP_LIGHT_FIELDS, ...GROUP_LIGHT_ON_PCT_FIELDS]) {
    const value = values[field];
    if (value === undefined || value === null || value === "") delete raw[field];
    else raw[field] = value;
  }
}
export function updateLayoutAssignments(raw, type) {
  if (PER_BUTTON_PICO_TYPES.has(type)) clearEntityAssignments(raw);
  if (type && type !== "4B2G") setGroupLights(raw, {});
}
function lightOnPct(value) {
  let integer = 0;
  if (typeof value === "number") {
    integer = Math.trunc(value);
  } else if (typeof value === "string" && /^[+-]?\d(?:_?\d)*$/.test(value.trim())) {
    integer = Number(value.replaceAll("_", ""));
  }
  return Math.min(100, Math.max(1, integer || 100));
}
export function groupTapTarget(raw, button) {
  const index = BUTTONS["4B2G"].indexOf(button);
  if (index < 0) return undefined;
  // The two adjacent buttons for each group control the same light.
  const group = Math.floor(index / 2);
  const entityId = raw[GROUP_LIGHT_FIELDS[group]];
  if (!entityId) return undefined;
  if (index % 2 !== 0) return { entityId, state: "off" };
  const brightnessPct = lightOnPct(raw[GROUP_LIGHT_ON_PCT_FIELDS[group]]);
  return { entityId, state: "on", brightnessPct };
}
export function deviceMeta(raw, catalog) {
  const device = catalog.find((d) => d.id === raw.device_id);
  return {
    name: device?.name || raw.name || "Unavailable Pico",
    area: device?.area || "",
    type: raw.type || device?.type,
    model: device?.model || "",
    available: !!device,
  };
}
export function listRows(document, catalog, search = "") {
  return document.devices
    .map((raw, index) => ({ index, raw, ...deviceMeta(raw, catalog) }))
    .filter((row) =>
      `${row.name} ${row.area} ${row.type || ""}`
        .toLowerCase()
        .includes(search.toLowerCase()),
    )
    .sort(
      (a, b) =>
        a.name.localeCompare(b.name, undefined, {
          numeric: true,
          sensitivity: "base",
        }) || a.index - b.index,
    );
}
