// POST /api/comments — a reader comments on a blog article. Goes live at once; Alexia gets an email with a link to remove it.
import type { Config, Context } from "@netlify/functions";
import { newId, alert, clip, json } from "../lib/visits.mts";
import { comments, isSlug, key, publicView, commentToken, type Comment } from "../lib/comments.mts";
import { POSTS } from "../lib/blogposts.mts";

export default async (req: Request, context: Context) => {
  let b: Record<string, unknown>;
  try { b = await req.json(); } catch { return json({ error: "bad" }, 400); }
  if (clip(b.website, 100)) return json({ ok: true }); // honeypot: pretend success, store nothing
  const post = clip(b.post, 80);
  if (!isSlug(post) || !(post in POSTS)) return json({ error: "post" }, 400);
  const name = clip(b.name, 60);
  const text = String(b.text ?? "").replace(/\r\n?/g, "\n").replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/g, "").replace(/\n{3,}/g, "\n\n").trim().slice(0, 1500);
  const lang = b.lang === "id" ? "id" : "en";
  if (!name) return json({ error: "name" }, 400);
  if (text.length < 2) return json({ error: "text" }, 400);
  if (b.consent !== "yes") return json({ error: "consent" }, 400);
  if ((text.match(/https?:\/\//g) || []).length > 2) return json({ error: "links" }, 400); // most spam is links

  const c: Comment = { id: newId(), post, name, text, lang, status: "live", created: new Date().toISOString(), reports: [] };
  await comments().setJSON(key(post, c.id), c);

  const site = context.site.url || new URL(req.url).origin;
  const t = await commentToken(post, c.id);
  context.waitUntil(alert(site, {
    kind: "New blog comment (already live)",
    temple: `Blog: ${POSTS[post]}`, name, comment: `${text}\n\n${site}/${lang === "id" ? "id/" : ""}blog/${post}/#comments`,
    manage: `${site}/api/comments/manage/${post}/${c.id}?t=${t}`,
  }));
  return json({ ok: true, comment: publicView(c) });
};

export const config: Config = {
  path: "/api/comments",
  method: "POST",
  rateLimit: { windowLimit: 5, windowSize: 600, aggregateBy: ["ip", "domain"] },
};
