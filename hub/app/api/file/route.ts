import fs from "node:fs";
import path from "node:path";
import { NextRequest, NextResponse } from "next/server";
import { resolveAssetPath } from "@/lib/repo";

const MIME: Record<string, string> = {
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".svg": "image/svg+xml",
  ".webp": "image/webp",
  ".gif": "image/gif",
};

export async function GET(req: NextRequest) {
  const rel = req.nextUrl.searchParams.get("f");
  if (!rel) return NextResponse.json({ error: "Missing f" }, { status: 400 });
  const abs = resolveAssetPath(rel);
  if (!abs) return NextResponse.json({ error: "Not found" }, { status: 404 });
  const type = MIME[path.extname(abs).toLowerCase()];
  if (!type) {
    return NextResponse.json({ error: "Not an image" }, { status: 415 });
  }
  const body = new Uint8Array(fs.readFileSync(abs));
  return new NextResponse(body, {
    headers: { "content-type": type, "cache-control": "no-store" },
  });
}
