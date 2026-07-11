import type { Metadata } from "next";
import { Toaster } from "sonner";
import Sidebar from "@/components/Sidebar";
import { getBrandInfo, getEnvState } from "@/lib/repo";
import "./globals.css";

export const dynamic = "force-dynamic";

export const metadata: Metadata = {
  title: "Marketing Hub",
  description: "Local-first visual hub for your marketing operating system.",
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  const brand = getBrandInfo();
  const env = getEnvState();
  return (
    <html lang="en">
      <body
        className="antialiased"
        style={
          {
            "--hub-accent": brand.accent,
            "--hub-accent-soft": brand.accentSoft,
            "--hub-accent-text": brand.accentText,
          } as React.CSSProperties
        }
      >
        <Sidebar
          brandName={brand.name}
          logoRel={brand.logoRel}
          dryRun={env.dryRun}
        />
        <main className="ml-60 min-h-screen px-8 py-8">{children}</main>
        <Toaster richColors position="bottom-right" />
      </body>
    </html>
  );
}
