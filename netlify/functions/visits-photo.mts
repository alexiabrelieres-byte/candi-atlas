// GET /api/visits/photo/:id/:i — serves one visitor photo, only while its post is live.
import type { Config, Context } from "@netlify/functions";
import { entries, photos, isId, checkToken, type Entry } from "../lib/visits.mts";

export default async (req: Request, context: Context) => {
  const { id, i } = context.params;
  if (!isId(id) || !/^[0-2]$/.test(i)) return new Response("Not found", { status: 404 });
  const e = (await entries().get(`e/${id}`, { type: "json" })) as Entry | null;
  if (!e || +i >= e.photos) return new Response("Not found", { status: 404 });
  // Hidden posts can still be seen by Alexia from her email link (it carries the admin token).
  const t = new URL(req.url).searchParams.get("t");
  const admin = e.status !== "live" && (await checkToken(id, t));
  if (e.status !== "live" && !admin) return new Response("Not found", { status: 404 });
  const img = await photos().get(`${id}/${i}`, { type: "arrayBuffer" });
  if (!img) return new Response("Not found", { status: 404 });
  return new Response(img, {
    headers: {
      "content-type": "image/jpeg",
      "content-disposition": "inline",
      "x-robots-tag": "noindex, noimageindex",
      "cache-control": admin ? "private, no-store" : "public, max-age=0, must-revalidate",
      ...(admin ? {} : { "netlify-cdn-cache-control": "public, s-maxage=60" }),
    },
  });
};

export const config: Config = { path: "/api/visits/photo/:id/:i", method: "GET" };
