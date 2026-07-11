import { getPipeline } from "@/lib/repo";

export const dynamic = "force-dynamic";

export default function PipelinePage() {
  const stages = getPipeline();
  return (
    <div className="space-y-6">
      <header className="mx-auto max-w-5xl">
        <h1 className="text-2xl font-bold tracking-tight">Pipeline</h1>
        <p className="mt-1 text-sm text-slate-500">
          Content moves left to right through the folders in{" "}
          <code className="rounded bg-slate-100 px-1">content/</code>. Your agent
          moves files forward; only you approve.
        </p>
      </header>

      <div className="overflow-x-auto pb-4">
        <div className="flex min-w-max gap-4">
          {stages.map((stage) => (
            <section key={stage.key} className="hub-card w-56 shrink-0 p-4">
              <div className="flex items-baseline justify-between">
                <h2 className="text-sm font-semibold">{stage.label}</h2>
                <span
                  className="hub-num rounded-full px-2 py-0.5 text-xs font-semibold"
                  style={{
                    background: stage.count > 0 ? "var(--hub-accent-soft)" : "#f1f5f9",
                    color: stage.count > 0 ? "var(--hub-accent)" : "#94a3b8",
                  }}
                >
                  {stage.count}
                </span>
              </div>
              <ul className="mt-3 space-y-2">
                {stage.files.length === 0 && (
                  <li className="rounded-md border border-dashed border-slate-200 px-3 py-4 text-center text-[11px] text-slate-400">
                    Empty
                  </li>
                )}
                {stage.files.map((f) => (
                  <li
                    key={f.name}
                    className={`rounded-md border border-slate-200 px-3 py-2 ${
                      f.isSample ? "bg-white opacity-60" : "bg-slate-50"
                    }`}
                  >
                    <p className="truncate text-xs font-medium" title={f.name}>
                      {f.name}
                    </p>
                    <p className="text-[11px] text-slate-400">
                      {f.isSample
                        ? "demo sample"
                        : new Date(f.mtime).toLocaleDateString()}
                    </p>
                  </li>
                ))}
                {stage.count > stage.files.length && (
                  <li className="text-[11px] text-slate-400">
                    +{stage.count - stage.files.length} more
                  </li>
                )}
              </ul>
            </section>
          ))}
        </div>
      </div>
    </div>
  );
}
