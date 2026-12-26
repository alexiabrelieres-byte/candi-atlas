// /api/comments/manage/:post/:id?t=… — Alexia's page (from her email) to remove, hide or restore a blog comment.
import type { Config, Context } from "@netlify/functions";
import { esc } from "../lib/visits.mts";
import { comments, isSlug, isCid, key, checkCommentToken, type Comment } from "../lib/comments.mts";
import { POSTS } from "../lib/blogposts.mts";

const page = (title: string, body: string) =>
  new Response(
    `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>${esc(title)} · The Candi Atlas</title>
<style>body{font:16px/1.5 "Helvetica Neue",Helvetica,Arial,sans-serif;background:#E6EBE0;color:#2b2833;margin:0;padding:24px}main{max-width:640px;margin:auto;background:#fbfbf5;border:2px solid #2b2833;border-radius:16px;padding:20px 22px;box-shadow:4px 4px 0 #2b2833}
h1{font-size:22px;margin:0 0 6px}.st{display:inline-block;padding:2px 10px;border-radius:999px;font-weight:700;font-size:13px;border:1.5px solid #2b2833}.live{background:#9BC1BC}.hidden{background:#F4F1BB}
blockquote{margin:10px 0;padding:10px 14px;background:#F4F1BB;border-radius:10px;white-space:pre-line}form{display:inline}button{font:inherit;font-weight:700;min-height:44px;padding:8px 18px;border-radius:999px;border:2px solid #2b2833;cursor:pointer;margin:6px 8px 0 0}
.del{background:#ED6A5A;color:#2b2833}.ok{background:#9BC1BC}.hide{background:#fff}small{color:#5D576B}ul{padding-left:18px}</style></head><body><main>${body}</main></body></html>`,
    { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex" } },
  );

export default async (req: Request, context: Context) => {
  const { post, id } = context.params;
  let t = new URL(req.url).searchParams.get("t");
  let action = "";
  if (req.method === "POST") {
    const f = await req.formData();
    t = String(f.get("t") ?? "");
    action = String(f.get("action") ?? "");
  }
  if (!isSlug(post) || !(post in POSTS) || !isCid(id) || !(await checkCommentToken(post, id, t)))
    return page("Link not valid", "<h1>This link isn’t valid</h1><p>Use the link from your most recent email about this comment.</p>");

  const store = comments();
  const c = (await store.get(key(post, id), { type: "json" })) as Comment | null;
  if (!c) return page("Removed", "<h1>This comment has been removed</h1>");
  if (action === "delete") {
    await store.delete(key(post, id));
    return page("Removed", `<h1>Removed</h1><p>${esc(c.name)}’s comment is deleted for good.</p>`);
  }
  if (action === "hide" || action === "restore") {
    c.status = action === "hide" ? "hidden" : "live";
    if (action === "restore") c.reports = [];
    await store.setJSON(key(post, id), c);
  }
  const tt = esc(t!);
  const btn = (a: string, label: string, cls: string) => `<form method="post"><input type="hidden" name="t" value="${tt}"><input type="hidden" name="action" value="${a}"><button class="${cls}">${label}</button></form>`;
  const reports = (c.reports || []).map((r) => `<li>${esc(r.reason)} · <small>${esc(r.at.slice(0, 16).replace("T", " "))} UTC</small></li>`).join("");
  const done = action === "hide" ? "<p><b>Hidden.</b> Nobody can see it now.</p>" : action === "restore" ? "<p><b>Back on the page.</b></p>" : "";
  return page("Manage comment", `<h1>${esc(POSTS[post])}</h1>
<p><span class="st ${c.status}">${c.status === "live" ? "Live on the page" : "Hidden"}</span></p>${done}
<p>By <b>${esc(c.name)}</b> · <small>${esc(c.created.slice(0, 16).replace("T", " "))} UTC · ${c.lang === "id" ? "Indonesian page" : "English page"}</small></p>
<blockquote>${esc(c.text)}</blockquote>
${reports ? `<p><b>Reports</b></p><ul>${reports}</ul>` : ""}
<p><a href="/${c.lang === "id" ? "id/" : ""}blog/${esc(post)}/#comments">Open the article</a></p>
${btn("delete", "Remove for good", "del")}${c.status === "live" ? btn("hide", "Hide for now", "hide") : btn("restore", "Put back on the page", "ok")}`);
};

export const config: Config = { path: "/api/comments/manage/:post/:id", method: ["GET", "POST"] };
