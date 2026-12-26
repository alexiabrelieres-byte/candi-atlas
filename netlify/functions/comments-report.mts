// POST /api/comments/report — a reader reports a comment. It is hidden at once and Alexia gets an email.
import type { Config, Context } from "@netlify/functions";
import { alert, json } from "../lib/visits.mts";
import { comments, isSlug, isCid, key, commentToken, type Comment } from "../lib/comments.mts";
import { POSTS } from "../lib/blogposts.mts";

const REASONS = new Set(["offensive", "spam", "personal", "other"]);

export default async (req: Request, context: Context) => {
  let b: Record<string, unknown>;
  try { b = await req.json(); } catch { return json({ error: "bad" }, 400); }
  const post = String(b.post ?? ""), id = String(b.id ?? "");
  if (!isSlug(post) || !(post in POSTS) || !isCid(id)) return json({ error: "bad" }, 400);
  const reason = REASONS.has(String(b.reason)) ? String(b.reason) : "other";
  const store = comments();
  const c = (await store.get(key(post, id), { type: "json" })) as Comment | null;
  if (!c) return json({ ok: true });
  const wasLive = c.status === "live";
  c.status = "hidden";
  c.reports = [...(c.reports || []), { at: new Date().toISOString(), reason }].slice(-20);
  await store.setJSON(key(post, id), c);
  if (wasLive) {
    const site = context.site.url || new URL(req.url).origin;
    const t = await commentToken(post, id);
    context.waitUntil(alert(site, {
      kind: "Blog comment reported (now hidden)",
      temple: `Blog: ${POSTS[post]}`, name: c.name, comment: `Reason: ${reason}\n\nTheir comment: ${c.text}`,
      manage: `${site}/api/comments/manage/${post}/${id}?t=${t}`,
    }));
  }
  return json({ ok: true });
};

export const config: Config = {
  path: "/api/comments/report",
  method: "POST",
  rateLimit: { windowLimit: 10, windowSize: 600, aggregateBy: ["ip", "domain"] },
};
