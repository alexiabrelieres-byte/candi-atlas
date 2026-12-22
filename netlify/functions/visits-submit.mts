// POST /api/visits — a visitor shares photos and a comment. Goes live at once; Alexia gets an email.
import type { Config, Context } from "@netlify/functions";
import { entries, photos, newId, stripJpeg, alert, clip, json, adminToken, type Entry } from "../lib/visits.mts";
import { TEMPLES } from "../lib/temples.mts";

const MAX_PHOTO = 1_400_000; // bytes, after the browser has resized it

export default async (req: Request, context: Context) => {
  let form: FormData;
  try { form = await req.formData(); } catch { return json({ error: "bad_form" }, 400); }

  if (clip(form.get("bot-field"), 100)) return json({ ok: true }); // honeypot: pretend success
  const temple = clip(form.get("temple"), 120);
  const name = clip(form.get("name"), 60);
  const comment = clip(form.get("comment"), 500);
  const visitedRaw = clip(form.get("visited"), 7);
  const visited = /^\d{4}-(0[1-9]|1[0-2])$/.test(visitedRaw) ? visitedRaw : "";
  const lang = form.get("lang") === "id" ? "id" : "en";
  if (!TEMPLES.has(temple)) return json({ error: "temple" }, 400);
  if (!name) return json({ error: "name" }, 400);
  if (form.get("consent") !== "yes") return json({ error: "consent" }, 400);

  const imgs: Uint8Array[] = [];
  for (const k of ["photo1", "photo2", "photo3"]) {
    const f = form.get(k);
    if (!(f instanceof File) || !f.size) continue;
    if (f.size > MAX_PHOTO) return json({ error: "big" }, 413);
    const clean = stripJpeg(new Uint8Array(await f.arrayBuffer())); // second safety net: no location data is ever stored
    if (!clean) return json({ error: "type" }, 415);
    imgs.push(clean);
  }
  if (!imgs.length && !comment) return json({ error: "empty" }, 400);

  const id = newId();
  const ps = photos();
  for (let i = 0; i < imgs.length; i++) {
    await ps.set(`${id}/${i}`, new Blob([imgs[i]], { type: "image/jpeg" }));
  }
  const e: Entry = { id, temple, name, visited, comment, lang, photos: imgs.length, status: "live", created: new Date().toISOString(), reports: [] };
  await entries().setJSON(`e/${id}`, e);

  const site = context.site.url || new URL(req.url).origin;
  const t = await adminToken(id);
  context.waitUntil(alert(site, {
    kind: "New post (already live)",
    temple, name, visited, comment,
    photos: Array.from({ length: imgs.length }, (_, i) => `${site}/api/visits/photo/${id}/${i}`).join("\n"),
    manage: `${site}/api/visits/manage/${id}?t=${t}`,
  }));
  return json({ ok: true, id });
};

export const config: Config = {
  path: "/api/visits",
  method: "POST",
  rateLimit: { windowLimit: 6, windowSize: 600, aggregateBy: ["ip", "domain"] },
};
