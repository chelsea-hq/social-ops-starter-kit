"use client";

import { useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { toast } from "sonner";
import { UploadCloud } from "lucide-react";

export default function UploadZone({
  slotKey,
  accept,
}: {
  slotKey: string;
  accept: string;
}) {
  const inputRef = useRef<HTMLInputElement>(null);
  const [dragging, setDragging] = useState(false);
  const [busy, setBusy] = useState(false);
  const router = useRouter();

  async function upload(files: FileList | File[]) {
    const list = Array.from(files);
    if (list.length === 0) return;
    setBusy(true);
    const form = new FormData();
    form.set("slot", slotKey);
    for (const f of list) form.append("files", f);
    try {
      const res = await fetch("/api/upload", { method: "POST", body: form });
      const data = (await res.json()) as { saved?: string[]; error?: string };
      if (!res.ok || data.error) {
        toast.error(data.error ?? "Upload failed");
      } else {
        toast.success(
          data.saved && data.saved.length === 1
            ? `Saved ${data.saved[0]}`
            : `Saved ${data.saved?.length ?? 0} files`,
        );
        router.refresh();
      }
    } catch {
      toast.error("Upload failed");
    } finally {
      setBusy(false);
    }
  }

  return (
    <button
      type="button"
      onClick={() => inputRef.current?.click()}
      onDragOver={(e) => {
        e.preventDefault();
        setDragging(true);
      }}
      onDragLeave={() => setDragging(false)}
      onDrop={(e) => {
        e.preventDefault();
        setDragging(false);
        void upload(e.dataTransfer.files);
      }}
      className={`w-full rounded-lg border-2 border-dashed px-4 py-4 text-center text-xs font-medium transition-colors ${
        dragging
          ? "border-slate-400 bg-slate-50 text-slate-700"
          : "border-slate-200 text-slate-500 hover:border-slate-300 hover:bg-slate-50"
      }`}
      disabled={busy}
    >
      <UploadCloud className="mx-auto mb-1 h-5 w-5" aria-hidden />
      {busy ? "Uploading…" : "Drop files here or click to upload"}
      <input
        ref={inputRef}
        type="file"
        multiple
        accept={accept === "*" ? undefined : accept}
        className="hidden"
        onChange={(e) => {
          if (e.target.files) void upload(e.target.files);
          e.target.value = "";
        }}
      />
    </button>
  );
}
