// Shared helpers for blog comments (The Candi Atlas)
import { getStore } from "@netlify/blobs";
import { signedToken, checkSigned } from "./visits.mts";

export const comments = () => getStore({ name: "blog-comments", consistency: "strong" });

export type Comment = {
  id: string;
  post: string;
  name: string;
  text: string;
  lang: string;
  status: "live" | "hidden";
  created: string;
  reports: { at: string; reason: string }[];
};

export const isSlug = (s: string) => /^[a-z0-9-]{1,80}$/.test(s);
export const isCid = (s: string | null | undefined): s is string => !!s && /^[0-9a-z]{9}-[0-9a-f]{8}$/.test(s);
export const key = (post: string, id: string) => `c/${post}/${id}`;
export const publicView = (c: Comment) => ({ id: c.id, name: c.name, text: c.text, created: c.created });

export const commentToken = (post: string, id: string) => signedToken(`comment:${post}:${id}`);
export const checkCommentToken = (post: string, id: string, t: string | null) => checkSigned(`comment:${post}:${id}`, t);
