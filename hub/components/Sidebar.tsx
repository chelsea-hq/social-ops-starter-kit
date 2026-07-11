"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  LayoutDashboard,
  Images,
  KanbanSquare,
  Plug,
  ShieldCheck,
} from "lucide-react";

const NAV = [
  { href: "/", label: "Overview", icon: LayoutDashboard },
  { href: "/assets", label: "Brand & Assets", icon: Images },
  { href: "/pipeline", label: "Pipeline", icon: KanbanSquare },
  { href: "/connectors", label: "Connectors", icon: Plug },
];

export default function Sidebar({
  brandName,
  logoRel,
  dryRun,
}: {
  brandName: string;
  logoRel: string | null;
  dryRun: boolean;
}) {
  const pathname = usePathname();
  return (
    <aside className="fixed inset-y-0 left-0 w-60 border-r border-slate-200 bg-white flex flex-col">
      <div className="flex items-center gap-3 px-5 py-5 border-b border-slate-100">
        {logoRel ? (
          // eslint-disable-next-line @next/next/no-img-element
          <img
            src={`/api/file?f=${encodeURIComponent(logoRel)}`}
            alt={`${brandName} logo`}
            className="h-9 w-9 rounded-lg object-contain"
          />
        ) : (
          <div
            className="h-9 w-9 rounded-lg grid place-items-center text-sm font-bold"
            style={{ background: "var(--hub-accent)", color: "var(--hub-accent-text)" }}
          >
            {brandName.slice(0, 1).toUpperCase()}
          </div>
        )}
        <div className="min-w-0">
          <p className="truncate text-sm font-semibold">{brandName}</p>
          <p className="text-xs text-slate-500">Marketing&nbsp;Hub</p>
        </div>
      </div>
      <nav className="flex-1 px-3 py-4 space-y-1">
        {NAV.map(({ href, label, icon: Icon }) => {
          const active = pathname === href;
          return (
            <Link
              key={href}
              href={href}
              className={`flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium transition-colors ${
                active ? "" : "text-slate-600 hover:bg-slate-100"
              }`}
              style={
                active
                  ? { background: "var(--hub-accent-soft)", color: "var(--hub-accent)" }
                  : undefined
              }
            >
              <Icon className="h-4 w-4" aria-hidden />
              {label}
            </Link>
          );
        })}
      </nav>
      <div className="px-5 py-4 border-t border-slate-100">
        <div
          className={`flex items-center gap-2 rounded-lg px-3 py-2 text-xs font-medium ${
            dryRun ? "bg-emerald-50 text-emerald-700" : "bg-amber-50 text-amber-700"
          }`}
        >
          <ShieldCheck className="h-4 w-4" aria-hidden />
          {dryRun ? "Dry-run mode: on" : "Dry-run mode: OFF"}
        </div>
        <p className="mt-2 text-[11px] leading-4 text-slate-400">
          Nothing publishes without your explicit approval.
        </p>
      </div>
    </aside>
  );
}
