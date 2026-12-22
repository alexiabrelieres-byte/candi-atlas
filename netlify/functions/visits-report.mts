// POST /api/visits/report — a visitor reports a post. It is hidden at once and Alexia gets an email.
import type { Config, Context } from "@netlify/functions";
import { entries, isId, alert, clip, json, adminToken, type Entry } from "../lib/visits.mts";

const REASONS = new Set(["offensive", "person", "not-temple", "spam", "other"]);

export default async (req: Request, context: Context) => {
  let body: Record<string, unknown>;
  try { body = await req.json(); } catch { return json({ error: "bad" }, 400); }
  const id = String(body.id ?? "");
  const reason = REASONS.has(String(body.reason)) ? String(body.reason) : "other";
  const note = clip(body.note, 300);
  const photo = Math.max(0, Math.min(2, Number(body.photo) || 0));
  const site = context.site.url || new URL(req.url).origin;

  // Photos that are part of the site itself (not visitor posts): just email.
  if (!isId(id)) {
    const src = clip(body.src, 200);
    if (!src.startsWith("/visits/")) return json({ error: "bad" }, 400);
    context.waitUntil(alert(site, { kind: "Report on a built-in photo", temple: clip(body.temple, 120), photos: site + src, comment: `Reason: ${reason}${note ? " — " + note : ""}` }));
    return json({ ok: true });
  }

  const store = entries();
  const e = (await store.get(`e/${id}`, { type: "json" })) as Entry | null;
  if (!e) return json({ ok: true });
  e.reports = [...(e.reports || []), { at: new Date().toISOString(), reason, photo }].slice(-20);
  const wasLive = e.status === "live";
  e.status = "hidden";
  await store.setJSON(`e/${id}`, e);

  if (wasLive) {
    const t = await adminToken(id);
    context.waitUntil(alert(site, {
      kind: "Reported (now hidden)",
      temple: e.temple, name: e.name, visited: e.visited,
      comment: `Reason: ${reason}${note ? " — " + note : ""}\nPhoto ${photo + 1}\n\nTheir comment: ${e.comment}`,
      photos: Array.from({ length: e.photos }, (_, i) => `${site}/api/visits/photo/${id}/${i}?t=${t}`).join("\n"),
      manage: `${site}/api/visits/manage/${id}?t=${t}`,
    }));
  }
  return json({ ok: true });
};

export const config: Config = {
  path: "/api/visits/report",
  method: "POST",
  rateLimit: { windowLimit: 10, windowSize: 600, aggregateBy: ["ip", "domain"] },
};
