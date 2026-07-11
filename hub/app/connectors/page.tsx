import { CONNECTOR_GROUPS } from "@/lib/connectors";
import { getEnvState } from "@/lib/repo";
import { CircleCheck, CircleDashed } from "lucide-react";

export const dynamic = "force-dynamic";

export default function ConnectorsPage() {
  const env = getEnvState();
  const connectedCount = CONNECTOR_GROUPS.flatMap((g) => g.connectors).filter((c) =>
    c.envKeys.some((k) => env.keys.has(k)),
  ).length;

  return (
    <div className="mx-auto max-w-5xl space-y-8">
      <header>
        <h1 className="text-2xl font-bold tracking-tight">Connectors</h1>
        <p className="mt-1 text-sm text-slate-500">
          Optional tools that unlock extra lanes. Add keys one at a time to{" "}
          <code className="rounded bg-slate-100 px-1">.env</code> (copy{" "}
          <code className="rounded bg-slate-100 px-1">.env.example</code> first).
          The hub only checks whether a key is present; it never displays values.
        </p>
        {!env.exists && (
          <p className="mt-3 rounded-lg bg-slate-100 px-4 py-3 text-sm text-slate-600">
            No <code>.env</code> file yet. That is completely fine: the whole kit
            works with zero keys. Create one when you want your first connector.
          </p>
        )}
        {env.exists && (
          <p className="hub-num mt-3 text-sm text-slate-500">
            {connectedCount} connected
          </p>
        )}
      </header>

      {CONNECTOR_GROUPS.map((group) => (
        <section key={group.group}>
          <h2 className="text-base font-semibold">{group.group}</h2>
          <p className="mt-0.5 text-xs text-slate-500">{group.blurb}</p>
          <div className="mt-3 grid grid-cols-1 gap-4 md:grid-cols-2">
            {group.connectors.map((c) => {
              const connected = c.envKeys.some((k) => env.keys.has(k));
              return (
                <div key={c.name} className="hub-card p-4">
                  <div className="flex items-center justify-between gap-3">
                    <h3 className="text-sm font-semibold">{c.name}</h3>
                    {connected ? (
                      <span
                        className="inline-flex items-center gap-1 rounded-full px-2 py-0.5 text-xs font-medium"
                        style={{
                          background: "var(--hub-accent-soft)",
                          color: "var(--hub-accent)",
                        }}
                      >
                        <CircleCheck className="h-3.5 w-3.5" aria-hidden />
                        Connected
                      </span>
                    ) : (
                      <span className="inline-flex items-center gap-1 rounded-full bg-slate-100 px-2 py-0.5 text-xs font-medium text-slate-500">
                        <CircleDashed className="h-3.5 w-3.5" aria-hidden />
                        Not connected
                      </span>
                    )}
                  </div>
                  <p className="mt-2 text-xs leading-5 text-slate-600">{c.unlocks}</p>
                  <p className="mt-2 text-[11px] text-slate-400">
                    Key{c.envKeys.length > 1 ? "s" : ""}:{" "}
                    {c.envKeys.map((k) => (
                      <code key={k} className="mr-1 rounded bg-slate-100 px-1">
                        {k}
                      </code>
                    ))}
                    {c.doc ? <span className="ml-1">· docs: {c.doc}</span> : null}
                  </p>
                </div>
              );
            })}
          </div>
        </section>
      ))}
    </div>
  );
}
