import { ASSET_SLOTS, listSlotFiles } from "@/lib/repo";
import UploadZone from "@/components/UploadZone";

export const dynamic = "force-dynamic";

function prettySize(bytes: number): string {
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${Math.round(bytes / 1024)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

export default function AssetsPage() {
  return (
    <div className="mx-auto max-w-5xl space-y-8">
      <header>
        <h1 className="text-2xl font-bold tracking-tight">Brand &amp; Assets</h1>
        <p className="mt-1 text-sm text-slate-500">
          Everything your agent uses to stay on-brand. Drop files into each slot;
          they land in <code className="rounded bg-slate-100 px-1">brand/assets/</code>.
        </p>
      </header>

      <div className="grid grid-cols-1 gap-5 md:grid-cols-2">
        {ASSET_SLOTS.map((slot) => {
          const files = listSlotFiles(slot);
          return (
            <section key={slot.key} className="hub-card flex flex-col p-5">
              <div className="flex items-baseline justify-between">
                <h2 className="text-sm font-semibold">{slot.label}</h2>
                <span className="hub-num text-xs text-slate-400">
                  {files.length} file{files.length === 1 ? "" : "s"}
                </span>
              </div>
              <p className="mt-1 text-xs leading-5 text-slate-500">{slot.hint}</p>

              {files.length > 0 && (
                <ul className="mt-3 space-y-2">
                  {files.slice(0, 4).map((f) => (
                    <li key={f.rel} className="flex items-center gap-3">
                      {f.isImage ? (
                        // eslint-disable-next-line @next/next/no-img-element
                        <img
                          src={`/api/file?f=${encodeURIComponent(f.rel)}`}
                          alt={f.name}
                          className="h-9 w-9 rounded-md border border-slate-200 bg-slate-50 object-contain"
                        />
                      ) : (
                        <div className="grid h-9 w-9 place-items-center rounded-md border border-slate-200 bg-slate-50 text-[10px] font-semibold text-slate-400">
                          {f.name.split(".").pop()?.toUpperCase().slice(0, 4)}
                        </div>
                      )}
                      <div className="min-w-0 flex-1">
                        <p className="truncate text-xs font-medium">{f.name}</p>
                        <p className="hub-num text-[11px] text-slate-400">
                          {prettySize(f.size)}
                        </p>
                      </div>
                    </li>
                  ))}
                  {files.length > 4 && (
                    <li className="text-[11px] text-slate-400">
                      +{files.length - 4} more in brand/assets/{slot.dir}/
                    </li>
                  )}
                </ul>
              )}

              <div className="mt-auto pt-4">
                <UploadZone slotKey={slot.key} accept={slot.accept} />
              </div>
            </section>
          );
        })}
      </div>
    </div>
  );
}
