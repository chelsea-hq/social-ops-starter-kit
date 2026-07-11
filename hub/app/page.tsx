import Link from "next/link";
import { CheckCircle2, Circle, ArrowRight } from "lucide-react";
import { getChecklist, getPipeline, getEnvState } from "@/lib/repo";

export const dynamic = "force-dynamic";

export default function OverviewPage() {
  const checklist = getChecklist();
  const pipeline = getPipeline();
  const env = getEnvState();
  const done = checklist.filter((c) => c.done).length;
  const pct = Math.round((done / checklist.length) * 100);
  const drafts = pipeline.find((s) => s.key === "drafts")?.count ?? 0;
  const review = pipeline.find((s) => s.key === "review")?.count ?? 0;
  const approved = pipeline.find((s) => s.key === "approved")?.count ?? 0;

  return (
    <div className="mx-auto max-w-4xl space-y-8">
      <header>
        <h1 className="text-2xl font-bold tracking-tight">Overview</h1>
        <p className="mt-1 text-sm text-slate-500">
          Your whole marketing operation, in one place. Work top to bottom.
        </p>
      </header>

      <section className="grid grid-cols-1 gap-4 sm:grid-cols-3">
        {[
          { label: "Drafts waiting", value: drafts, href: "/pipeline" },
          { label: "In review", value: review, href: "/pipeline" },
          { label: "Approved", value: approved, href: "/pipeline" },
        ].map((s) => (
          <Link key={s.label} href={s.href} className="hub-card px-5 py-4 hover:bg-slate-50">
            <p className="text-xs font-medium uppercase tracking-wide text-slate-500">
              {s.label}
            </p>
            <p className="hub-num mt-1 text-3xl font-bold">{s.value}</p>
          </Link>
        ))}
      </section>

      <section className="hub-card p-6">
        <div className="flex items-center justify-between">
          <h2 className="text-base font-semibold">Setup checklist</h2>
          <span className="hub-num text-sm font-medium text-slate-500">
            {done}/{checklist.length} done
          </span>
        </div>
        <div className="mt-3 h-2 overflow-hidden rounded-full bg-slate-100">
          <div
            className="h-full rounded-full transition-all"
            style={{ width: `${pct}%`, background: "var(--hub-accent)" }}
          />
        </div>
        <ul className="mt-5 space-y-3">
          {checklist.map((item) => (
            <li key={item.label} className="flex items-start gap-3">
              {item.done ? (
                <CheckCircle2
                  className="mt-0.5 h-5 w-5 shrink-0"
                  style={{ color: "var(--hub-accent)" }}
                  aria-hidden
                />
              ) : (
                <Circle className="mt-0.5 h-5 w-5 shrink-0 text-slate-300" aria-hidden />
              )}
              <div className="min-w-0">
                <p
                  className={`text-sm font-medium ${
                    item.done ? "text-slate-400 line-through" : ""
                  }`}
                >
                  {item.label}
                </p>
                {!item.done && (
                  <p className="text-xs text-slate-500">
                    {item.hint}{" "}
                    <Link
                      href={item.href}
                      className="inline-flex items-center gap-0.5 font-medium"
                      style={{ color: "var(--hub-accent)" }}
                    >
                      Go <ArrowRight className="h-3 w-3" aria-hidden />
                    </Link>
                  </p>
                )}
              </div>
            </li>
          ))}
        </ul>
      </section>

      <section className="hub-card p-6">
        <h2 className="text-base font-semibold">How this works</h2>
        <ol className="mt-3 list-decimal space-y-1.5 pl-5 text-sm text-slate-600">
          <li>Open this folder in Claude Code (or Codex/Cursor) and type “Set me up”.</li>
          <li>Drop raw material (transcripts, notes, ideas) into the inbox.</li>
          <li>Ask your agent for briefs and content packs. Everything lands as drafts.</li>
          <li>Review and approve here or in the approval gallery. You have the final say.</li>
          <li>
            Publish through your own scheduler, or connect one on the{" "}
            <Link href="/connectors" className="font-medium" style={{ color: "var(--hub-accent)" }}>
              Connectors
            </Link>{" "}
            page. {env.exists ? "" : "No keys connected yet, and that is fine."}
          </li>
        </ol>
      </section>
    </div>
  );
}
