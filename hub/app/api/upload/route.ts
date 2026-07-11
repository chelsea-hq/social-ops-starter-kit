import fs from "node:fs";
import path from "node:path";
import { NextRequest, NextResponse } from "next/server";
import { ASSETS_ROOT, ASSET_SLOTS } from "@/lib/repo";
import { isLocalRequest } from "@/lib/request-guard";

const MAX_FILE_BYTES = 100 * 1024 * 1024; // 100 MB, videos included
const MAX_BODY_BYTES = 500 * 1024 * 1024; // formData() buffers in memory

function safeName(name: string): string {
  const base = path
    .basename(name)
    .replace(/[^\w.\- ]+/g, "_")
    .replace(/^\.+/, "") // no hidden files, no "." / ".."
    .trim();
  return base.length > 0 ? base : `file-${Date.now()}`;
}

export async function POST(req: NextRequest) {
  if (!isLocalRequest(req)) {
    return NextResponse.json({ error: "Local requests only" }, { status: 403 });
  }
  const contentLength = Number(req.headers.get("content-length") ?? 0);
  if (contentLength > MAX_BODY_BYTES) {
    return NextResponse.json({ error: "Upload too large" }, { status: 413 });
  }
  const form = await req.formData();
  const slotKey = form.get("slot");
  const slot = ASSET_SLOTS.find((s) => s.key === slotKey);
  if (!slot) {
    return NextResponse.json({ error: "Unknown asset slot" }, { status: 400 });
  }
  const files = form.getAll("files").filter((f): f is File => f instanceof File);
  if (files.length === 0) {
    return NextResponse.json({ error: "No files received" }, { status: 400 });
  }

  const dir = path.join(ASSETS_ROOT, slot.dir);
  fs.mkdirSync(dir, { recursive: true });

  const saved: string[] = [];
  for (const file of files) {
    if (file.size > MAX_FILE_BYTES) {
      return NextResponse.json(
        { error: `${file.name} is larger than 100 MB` },
        { status: 413 },
      );
    }
    let name = safeName(file.name);
    let target = path.join(dir, name);
    let i = 1;
    while (fs.existsSync(target)) {
      const ext = path.extname(name);
      name = `${path.basename(name, ext)}-${i}${ext}`;
      target = path.join(dir, name);
      i += 1;
    }
    const bytes = Buffer.from(await file.arrayBuffer());
    fs.writeFileSync(target, bytes);
    saved.push(name);
  }
  return NextResponse.json({ saved });
}
