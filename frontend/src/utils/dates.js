// Display a stored ISO date (YYYY-MM-DD) as Israeli DD/MM/YYYY. This is a
// DISPLAY-ONLY helper — the stored value, the API, and DatePicker's onChange
// all stay ISO. Returns "" for empty input, and passes through anything that
// isn't a plain ISO date unchanged.
export function formatDate(iso) {
  if (!iso) return "";
  const [y, m, d] = String(iso).split("-");
  if (!y || !m || !d) return String(iso);
  return `${d}/${m}/${y}`;
}

// Today's date as ISO (YYYY-MM-DD) in the USER'S timezone. Never use
// `new Date().toISOString()` for this — it's UTC, so between midnight and
// ~02:00/03:00 Israel time it returns yesterday.
export function todayLocalISO() {
  const d = new Date();
  const pad = (n) => String(n).padStart(2, "0");
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
}
