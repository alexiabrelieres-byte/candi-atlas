// GET /api/comments/list?post=slug — live comments on one blog article, oldest first.
import type { Config } from "@netlify/functions";
import { json } from "../lib/visits.mts";
import { comments, isSlug, publicView, type Comment } from "../lib/comments.mts";
import { POSTS } from "../lib/blogposts.mts";

export default async (req: Request) => {
  const post = new URL(req.url).searchParams.get("post") ?? "";
  if (!isSlug(post) || !(post in POSTS)) return json([], 404);
  const store = comments();
  const { blobs } = await store.list({ prefix: `c/${post}/` });
  const keys = blobs.map((b) => b.key).sort().slice(-500); // ids start with a timestamp
  const all = await Promise.all(keys.map((k) => store.get(k, { type: "json" }) as Promise<Comment | null>));
  const live = all.filter((c): c is Comment => !!c && c.status === "live").map(publicView);
  return json(live, 200, { "cache-control": "public, max-age=0, must-revalidate", "netlify-cdn-cache-control": "public, s-maxage=10, stale-while-revalidate=30" });
};

export const config: Config = { path: "/api/comments/list", method: "GET" };
