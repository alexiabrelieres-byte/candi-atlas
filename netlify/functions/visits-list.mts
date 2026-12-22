// GET /api/visits/list — every live visitor post, newest first.
import type { Config } from "@netlify/functions";
import { entries, json, type Entry } from "../lib/visits.mts";

export default async () => {
  const store = entries();
  const { blobs } = await store.list({ prefix: "e/" });
  const keys = blobs.map((b) => b.key).sort().reverse().slice(0, 300); // ids start with a timestamp
  const all = await Promise.all(keys.map((k) => store.get(k, { type: "json" }) as Promise<Entry | null>));
  const live = all
    .filter((e): e is Entry => !!e && e.status === "live")
    .map((e) => ({ id: e.id, temple: e.temple, name: e.name, visited: e.visited, comment: e.comment, photos: e.photos, created: e.created }));
  return json(live, 200, { "cache-control": "public, max-age=0, must-revalidate", "netlify-cdn-cache-control": "public, s-maxage=30, stale-while-revalidate=60" });
};

export const config: Config = { path: "/api/visits/list", method: "GET" };
