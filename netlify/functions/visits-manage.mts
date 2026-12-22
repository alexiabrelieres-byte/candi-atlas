// /api/visits/manage/:id?t=… — Alexia's page (from her email) to remove, hide or restore a post.
import type { Config, Context } from "@netlify/functions";
import { entries, photos, isId, checkToken, esc, type Entry } from "../lib/visits.mts";

const page = (title: string, body: string) =>
  new Response(
    `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>${esc(title)} · The Candi Atlas</title>
<style>body{font:16px/1.5 "Helvetica Neue",Helvetica,Arial,sans-serif;background:#E6EBE0;color:#2b2833;margin:0;padding:24px}main{max-width:640px;margin:auto;background:#fbfbf5;border:2px solid #2b2833;border-radius:16px;padding:20px 22px;box-shadow:4px 4px 0 #2b2833}
h1{font-size:24px;margin:0 0 6px}.st{display:inline-block;padding:2px 10px;border-radius:999px;font-weight:700;font-size:13px;border:1.5px solid #2b2833}.live{background:#9BC1BC}.hidden{background:#F4F1BB}
.ph{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;margin:14px 0}.ph img{width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:10px;border:2px solid #2b2833}
blockquote{margin:10px 0;padding:8px 12px;background:#F4F1BB;border-radius:10px}form{display:inline}button{font:inherit;font-weight:700;min-height:44px;padding:8px 18px;border-radius:999px;border:2px solid #2b2833;cursor:pointer;margin:6px 8px 0 0}
.del{background:#ED6A5A;color:#2b2833}.ok{background:#9BC1BC}.hide{background:#fff}small{color:#5D576B}ul{padding-left:18px}</style></head><body><main>${body}</main></body></html>`,
    { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex" } },
  );

export default async (req: Request, context: Context) => {
  const id = context.params.id;
  const url = new URL(req.url);
  let t = url.searchParams.get("t");
  let action = "";
  if (req.method === "POST") {
    const f = await req.formData();
    t = String(f.get("t") ?? "");
    action = String(f.get("action") ?? "");
  }
  if (!isId(id) || !(await checkToken(id, t))) return page("Link not valid", "<h1>This link isn’t valid</h1><p>Use the link from your most recent email about this post.</p>");

  const store = entries();
  const e = (await store.get(`e/${id}`, { type: "json" })) as Entry | null;
  if (!e) return page("Removed", "<h1>This post has been removed</h1><p>Its photos and comment are deleted.</p>");

  if (action === "delete") {
    for (let i = 0; i < e.photos; i++) await photos().delete(`${id}/${i}`);
    await store.delete(`e/${id}`);
    return page("Removed", `<h1>Removed</h1><p>${esc(e.name)}’s post for ${esc(e.temple)} is deleted for good, photos and comment.</p>`);
  }
  if (action === "hide" || action === "restore") {
    e.status = action === "hide" ? "hidden" : "live";
    if (action === "restore") e.reports = [];
    await store.setJSON(`e/${id}`, e);
  }

  const tt = esc(t!);
  const imgs = Array.from({ length: e.photos }, (_, i) => `<img src="/api/visits/photo/${id}/${i}?t=${tt}" alt="Photo ${i + 1}">`).join("");
  const reports = (e.reports || []).map((r) => `<li>${esc(r.reason)} · photo ${r.photo + 1} · <small>${esc(r.at.slice(0, 16).replace("T", " "))} UTC</small></li>`).join("");
  const btn = (a: string, label: string, cls: string) => `<form method="post"><input type="hidden" name="t" value="${tt}"><input type="hidden" name="action" value="${a}"><button class="${cls}">${label}</button></form>`;
  const done = action === "hide" ? "<p><b>Hidden.</b> Nobody can see it now.</p>" : action === "restore" ? "<p><b>Back on the site.</b></p>" : "";
  return page("Manage post", `<h1>${esc(e.temple)}</h1>
<p><span class="st ${e.status}">${e.status === "live" ? "Live on the site" : "Hidden"}</span></p>${done}
<p>By <b>${esc(e.name)}</b>${e.visited ? " · visited " + esc(e.visited) : ""} · <small>posted ${esc(e.created.slice(0, 16).replace("T", " "))} UTC</small></p>
${e.comment ? `<blockquote>${esc(e.comment)}</blockquote>` : ""}<div class="ph">${imgs}</div>
${reports ? `<p><b>Reports</b></p><ul>${reports}</ul>` : ""}
${btn("delete", "Remove for good", "del")}${e.status === "live" ? btn("hide", "Hide for now", "hide") : btn("restore", "Put back on the site", "ok")}`);
};

export const config: Config = { path: "/api/visits/manage/:id", method: ["GET", "POST"] };
