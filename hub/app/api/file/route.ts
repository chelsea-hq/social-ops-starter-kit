import fs from "node:fs";
import path from "node:path";
import { NextRequest, NextResponse } from "next/server";
import { resolveAssetPath } from "@/lib/repo";
import { isLocalRequest } from "@/lib/request-guard";

const MIME: Record<string, string> = {
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".svg": "image/svg+xml",
  ".webp": "image/webp",
  ".gif": "image/gif",
};

export async function GET(req: NextRequest) {
  if (!isLocalRequest(req)) {
    return NextResponse.json({ error: "Local requests only" }, { status: 403 });
  }
  const rel = req.nextUrl.searchParams.get("f");
  if (!rel) return NextResponse.json({ error: "Missing f" }, { status: 400 });
  const abs = resolveAssetPath(rel);
  if (!abs) return NextResponse.json({ error: "Not found" }, { status: 404 });
  const type = MIME[path.extname(abs).toLowerCase()];
  if (!type) {
    return NextResponse.json({ error: "Not an image" }, { status: 415 });
  }
  const body = new Uint8Array(fs.readFileSync(abs));
  const headers: Record<string, string> = {
    "content-type": type,
    "cache-control": "no-store",
    "x-content-type-options": "nosniff",
  };
  if (type === "image/svg+xml") {
    // SVG can carry <script>. Fine inside <img>, but if the file is opened
    // directly it would run on this origin (stored XSS). This CSP blocks
    // script execution while keeping the image rendering intact.
    headers["content-security-policy"] =
      "default-src 'none'; style-src 'unsafe-inline'; img-src data:; sandbox";
  }
  return new NextResponse(body, { headers });
}
