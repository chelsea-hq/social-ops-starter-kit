import fs from "node:fs";
import path from "node:path";
import { CONNECTOR_GROUPS } from "./connectors";

/** Repo root: the hub lives at <root>/hub. */
export const REPO_ROOT = path.resolve(process.cwd(), "..");

export const ASSETS_ROOT = path.join(REPO_ROOT, "brand", "assets");

const IMAGE_EXTS = new Set([".png", ".jpg", ".jpeg", ".svg", ".webp", ".gif"]);

export interface AssetSlot {
  key: string;
  label: string;
  dir: string;
  hint: string;
  accept: string;
}

export const ASSET_SLOTS: AssetSlot[] = [
  {
    key: "logos",
    label: "Logos",
    dir: "logos",
    hint: "Wordmark and icon versions, PNG with transparency or SVG. The hub theme picks these up automatically.",
    accept: "image/*",
  },
  {
    key: "headshots",
    label: "Headshots",
    dir: "photos/founder",
    hint: "Founder and team photos used in graphics, thumbnails, and media kits.",
    accept: "image/*",
  },
  {
    key: "product",
    label: "Product Photos",
    dir: "photos/product",
    hint: "Product, location, or service photos for posts and pages.",
    accept: "image/*",
  },
  {
    key: "screenshots",
    label: "Screenshots",
    dir: "screenshots",
    hint: "App or result screenshots that prove your claims.",
    accept: "image/*",
  },
  {
    key: "colors",
    label: "Colors",
    dir: "colors",
    hint: "Palette exports or swatch files. Hex codes also live in brand/design.md.",
    accept: "*",
  },
  {
    key: "fonts",
    label: "Fonts",
    dir: "fonts",
    hint: "Licensed font files (woff2, otf, ttf) named in brand/design.md.",
    accept: ".woff2,.woff,.otf,.ttf",
  },
  {
    key: "video",
    label: "Video",
    dir: "video",
    hint: "Intros, outros, b-roll, and raw footage for the repurposing lane.",
    accept: "video/*",
  },
  {
    key: "examples",
    label: "Examples",
    dir: "examples",
    hint: "Past posts or designs you love, so the agent can match them.",
    accept: "*",
  },
];

export interface AssetFile {
  name: string;
  rel: string;
  size: number;
  mtime: number;
  isImage: boolean;
}

function safeList(dir: string): string[] {
  try {
    return fs.readdirSync(dir).filter((f) => !f.startsWith("."));
  } catch {
    return [];
  }
}

export function listSlotFiles(slot: AssetSlot): AssetFile[] {
  const abs = path.join(ASSETS_ROOT, slot.dir);
  return safeList(abs)
    .map((name) => {
      const fp = path.join(abs, name);
      try {
        const st = fs.statSync(fp);
        if (!st.isFile()) return null;
        return {
          name,
          rel: path.posix.join(slot.dir, name),
          size: st.size,
          mtime: st.mtimeMs,
          isImage: IMAGE_EXTS.has(path.extname(name).toLowerCase()),
        };
      } catch {
        return null;
      }
    })
    .filter((f): f is AssetFile => f !== null)
    .sort((a, b) => b.mtime - a.mtime);
}

/** Resolve a rel path under brand/assets, refusing traversal. */
export function resolveAssetPath(rel: string): string | null {
  const abs = path.resolve(ASSETS_ROOT, rel);
  if (!abs.startsWith(ASSETS_ROOT + path.sep)) return null;
  if (!fs.existsSync(abs) || !fs.statSync(abs).isFile()) return null;
  return abs;
}

function readIfExists(rel: string): string {
  try {
    return fs.readFileSync(path.join(REPO_ROOT, rel), "utf8");
  } catch {
    return "";
  }
}

/** A brand markdown file counts as "filled" once it has real content beyond
 * the shipped template: enough prose, no unfilled placeholders, and at most
 * two still-empty "- Field:" lines. */
export function fileFilled(rel: string): boolean {
  const text = readIfExists(rel);
  if (text.trim().length < 350) return false;
  const brackets = (text.match(/\[(your|fill|add|todo|tbd)/gi) ?? []).length;
  if (brackets > 0) return false;
  const emptyFields = (text.match(/^\s*-\s[^:\n]+:\s*$/gm) ?? []).length;
  return emptyFields <= 2;
}

const HEX_RE = /#([0-9a-fA-F]{6})\b/g;

/** Greys (including pure black/white) make bad accent colors. */
function isNeutral(hex: string): boolean {
  const n = parseInt(hex.replace("#", ""), 16);
  const r = (n >> 16) & 255;
  const g = (n >> 8) & 255;
  const b = n & 255;
  const max = Math.max(r, g, b);
  const min = Math.min(r, g, b);
  return max - min < 16; // grey-ish
}

export interface BrandInfo {
  name: string;
  accent: string;
  accentSoft: string;
  accentText: string;
  logoRel: string | null;
  hasCustomColors: boolean;
}

function accentTextFor(hex: string): string {
  const n = parseInt(hex.replace("#", ""), 16);
  const r = (n >> 16) & 255;
  const g = (n >> 8) & 255;
  const b = n & 255;
  const luma = 0.2126 * r + 0.7152 * g + 0.0722 * b;
  return luma > 165 ? "#0f172a" : "#ffffff";
}

export function getBrandInfo(): BrandInfo {
  const design = readIfExists("brand/design.md");
  const hexes = [...design.matchAll(HEX_RE)].map((m) => `#${m[1].toLowerCase()}`);
  const accent = hexes.find((h) => !isNeutral(h)) ?? null;

  const profile = readIfExists("brand/brand-profile.md");
  const field = profile.match(/^-[ \t]*Brand name:[ \t]*(\S.*)$/m)?.[1]?.trim() ?? "";
  const h1 = profile.match(/^#\s+(.+)$/m)?.[1]?.trim() ?? "";
  const generic = /brand.profile|template|starter/i.test(h1);
  const name = field || (h1 && !generic ? h1 : "Your Brand");

  const logos = listSlotFiles(ASSET_SLOTS[0]);
  const logo = logos.find((f) => f.isImage) ?? null;

  return {
    name,
    accent: accent ?? "#4f46e5",
    accentSoft: accent ? `${accent}1a` : "#eef2ff",
    accentText: accentTextFor(accent ?? "#4f46e5"),
    logoRel: logo ? logo.rel : null,
    hasCustomColors: accent !== null,
  };
}

export interface EnvState {
  exists: boolean;
  dryRun: boolean;
  keys: Set<string>;
}

/** Which .env keys have non-empty values. Values never leave the server. */
export function getEnvState(): EnvState {
  const raw = readIfExists(".env");
  if (!raw) return { exists: false, dryRun: true, keys: new Set() };
  const keys = new Set<string>();
  let dryRun = true;
  for (const line of raw.split("\n")) {
    const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)$/);
    if (!m) continue;
    const [, key, value] = m;
    if (key === "MARKETING_HUB_DRY_RUN") dryRun = value.trim() !== "false";
    if (value.trim().length > 0) keys.add(key);
  }
  return { exists: true, dryRun, keys };
}

export interface StageInfo {
  key: string;
  label: string;
  files: { name: string; mtime: number; isSample: boolean }[];
  /** Real (non-sample) file count. Drives stats and the checklist. */
  count: number;
}

const STAGES: { key: string; label: string }[] = [
  { key: "inbox", label: "Inbox" },
  { key: "briefs", label: "Briefs" },
  { key: "drafts", label: "Drafts" },
  { key: "review", label: "Review" },
  { key: "approved", label: "Approved" },
  { key: "scheduled", label: "Scheduled" },
  { key: "published", label: "Published" },
];

/** Demo/gallery artifacts that scripts generate (run_demo.py,
 * build_approval_gallery.py). They are display machinery, not work items,
 * so they count as samples just like `sample-` files. */
const GENERATED_NAMES = new Set(["index.html", "assets.json", "state.json"]);

function isSampleFile(name: string): boolean {
  return (
    name.startsWith("sample-") ||
    name.startsWith("demo-") ||
    GENERATED_NAMES.has(name)
  );
}

/** List stage files, looking one level into organizing subfolders
 * (e.g. inbox/transcripts/). Folders themselves are not work items. */
function walkStage(dir: string, depth = 0): StageInfo["files"] {
  const out: StageInfo["files"] = [];
  for (const name of safeList(dir)) {
    if (name === ".gitkeep" || name === "README.md") continue;
    const fp = path.join(dir, name);
    try {
      const st = fs.statSync(fp);
      if (st.isDirectory()) {
        if (depth === 0) {
          out.push(
            ...walkStage(fp, 1).map((f) => ({ ...f, name: `${name}/${f.name}` })),
          );
        }
      } else {
        out.push({
          name,
          mtime: st.mtimeMs,
          isSample: isSampleFile(name),
        });
      }
    } catch {
      // unreadable entry: skip
    }
  }
  return out;
}

export function getPipeline(): StageInfo[] {
  return STAGES.map(({ key, label }) => {
    const files = walkStage(path.join(REPO_ROOT, "content", key)).sort(
      (a, b) => b.mtime - a.mtime,
    );
    const realCount = files.filter((f) => !f.isSample).length;
    return { key, label, files: files.slice(0, 8), count: realCount };
  });
}

export interface ChecklistItem {
  label: string;
  done: boolean;
  hint: string;
  href: string;
}

export function getChecklist(): ChecklistItem[] {
  const brand = getBrandInfo();
  const pipeline = getPipeline();
  const byKey = Object.fromEntries(pipeline.map((s) => [s.key, s.count]));
  const env = getEnvState();
  return [
    {
      label: "Fill in your brand profile",
      done: fileFilled("brand/brand-profile.md"),
      hint: "Open the folder in Claude Code and type “Set me up” for a guided interview.",
      href: "/",
    },
    {
      label: "Define your colors in brand/design.md",
      done: brand.hasCustomColors,
      hint: "Add your hex codes. The hub recolors itself when you do.",
      href: "/",
    },
    {
      label: "Fill in your voice guide",
      done: fileFilled("brand/voice-guide.md"),
      hint: "How you talk: tone, vocabulary, things you never say.",
      href: "/",
    },
    {
      label: "Describe your offers and audience",
      done: fileFilled("brand/offers.md") && fileFilled("brand/audience.md"),
      hint: "What you sell and who it is for. Content quality depends on this.",
      href: "/",
    },
    {
      label: "Upload a logo",
      done: brand.logoRel !== null,
      hint: "PNG or SVG into brand/assets/logos/. It appears in the sidebar.",
      href: "/assets",
    },
    {
      label: "Upload a headshot",
      done: listSlotFiles(ASSET_SLOTS[1]).length > 0,
      hint: "Into brand/assets/photos/founder/ for graphics and media kits.",
      href: "/assets",
    },
    {
      label: "Drop your first raw material into the inbox",
      done: (byKey["inbox"] ?? 0) > 0 || (byKey["drafts"] ?? 0) > 0,
      hint: "A transcript, voice-note text, or rough idea into content/inbox/.",
      href: "/pipeline",
    },
    {
      label: "Generate and review your first draft",
      done: (byKey["drafts"] ?? 0) > 0 || (byKey["approved"] ?? 0) > 0,
      hint: "Ask your agent for a content pack. Drafts land in content/drafts/.",
      href: "/pipeline",
    },
    {
      label: "Connect a tool (optional)",
      // Registry-driven, not env.keys.size: .env.example ships harmless
      // defaults (MARKETING_HUB_DRY_RUN, ADHX_API_BASE, GHL_VERSION), so a
      // fresh copy of it must not count as "connected".
      done: CONNECTOR_GROUPS.flatMap((g) => g.connectors).some((c) =>
        c.envKeys.some((k) => env.keys.has(k)),
      ),
      hint: "Copy .env.example to .env and add one key at a time. Zero keys is fine.",
      href: "/connectors",
    },
  ];
}
