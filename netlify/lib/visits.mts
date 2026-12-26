// Shared helpers for visitor photo posts (The Candi Atlas)
import { getStore } from "@netlify/blobs";

export const entries = () => getStore({ name: "visits", consistency: "strong" });
export const photos = () => getStore({ name: "visit-photos" });

export type Entry = {
  id: string;
  temple: string;
  name: string;
  visited: string; // "YYYY-MM" or ""
  comment: string;
  lang: string;
  photos: number; // how many photos are stored
  status: "live" | "hidden";
  created: string;
  reports: { at: string; reason: string; photo: number }[];
};

export const newId = () =>
  Date.now().toString(36).padStart(9, "0") + "-" + crypto.randomUUID().slice(0, 8);

export const isId = (s: string | null): s is string => !!s && /^[0-9a-z]{9}-[0-9a-f]{8}$/.test(s);

const enc = new TextEncoder();

async function hmac(msg: string) {
  const secret = Netlify.env.get("VISITS_ADMIN_KEY");
  if (!secret) throw new Error("VISITS_ADMIN_KEY is not set");
  const key = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = new Uint8Array(await crypto.subtle.sign("HMAC", key, enc.encode(msg)));
  return Array.from(sig.slice(0, 16), (b) => b.toString(16).padStart(2, "0")).join("");
}

export const adminToken = (id: string) => hmac("admin:" + id);
export const signedToken = (msg: string) => hmac(msg);
export async function checkSigned(msg: string, t: string | null) {
  if (!t) return false;
  const good = await hmac(msg);
  if (good.length !== t.length) return false;
  let d = 0;
  for (let i = 0; i < good.length; i++) d |= good.charCodeAt(i) ^ t.charCodeAt(i);
  return d === 0;
}

export async function checkToken(id: string, t: string | null) {
  if (!t) return false;
  const good = await adminToken(id);
  if (good.length !== t.length) return false;
  let d = 0;
  for (let i = 0; i < good.length; i++) d |= good.charCodeAt(i) ^ t.charCodeAt(i);
  return d === 0;
}

/** Keep only the image data of a JPEG: drops EXIF/GPS (APP1), XMP, IPTC, comments and all other APPn blocks. */
export function stripJpeg(buf: Uint8Array): Uint8Array | null {
  if (buf.length < 4 || buf[0] !== 0xff || buf[1] !== 0xd8) return null;
  const out: number[] = [0xff, 0xd8];
  const parts: Uint8Array[] = [];
  let i = 2;
  while (i + 4 <= buf.length) {
    if (buf[i] !== 0xff) return null;
    const m = buf[i + 1];
    if (m === 0xff) { i++; continue; }
    if (m === 0xda) { // start of scan: rest is image data
      parts.push(buf.subarray(i));
      break;
    }
    if (m === 0xd9) break;
    const len = (buf[i + 2] << 8) | buf[i + 3];
    if (len < 2 || i + 2 + len > buf.length) return null;
    const keep = !((m >= 0xe1 && m <= 0xef) || m === 0xfe); // drop APP1..APP15 and COM; keep APP0 (JFIF)
    if (keep) parts.push(buf.subarray(i, i + 2 + len));
    i += 2 + len;
  }
  if (!parts.length) return null;
  const total = 2 + parts.reduce((s, p) => s + p.length, 0);
  const res = new Uint8Array(total);
  res.set(out, 0);
  let o = 2;
  for (const p of parts) { res.set(p, o); o += p.length; }
  return res;
}

/** Send an alert email through the site's own Netlify Form "visit-alert". */
export async function alert(siteUrl: string, fields: Record<string, string>) {
  const body = new URLSearchParams({ "form-name": "visit-alert", ...fields });
  try {
    const r = await fetch(siteUrl.replace(/\/$/, "") + "/", {
      method: "POST",
      headers: { "content-type": "application/x-www-form-urlencoded" },
      body,
    });
    if (!r.ok) console.error("alert form post failed", r.status);
  } catch (e) {
    console.error("alert form post error", e);
  }
}

export const clip = (s: unknown, n: number) =>
  String(s ?? "").replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/g, "").trim().slice(0, n);

export const json = (data: unknown, status = 200, extra: Record<string, string> = {}) =>
  new Response(JSON.stringify(data), { status, headers: { "content-type": "application/json; charset=utf-8", ...extra } });

export const esc = (s: string) =>
  s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]!));
