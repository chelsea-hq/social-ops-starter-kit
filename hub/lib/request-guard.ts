import type { NextRequest } from "next/server";

const LOCAL_HOSTNAMES = new Set(["localhost", "127.0.0.1", "::1", "[::1]"]);

function hostnameOf(hostHeader: string): string {
  // Strip a trailing :port, tolerating bracketed IPv6 ([::1]:8799).
  const noPort = hostHeader.replace(/:\d+$/, "");
  return noPort.toLowerCase();
}

/** True only for requests that are safe to treat as "the local user".
 *
 * Two checks, guarding two different attacks on a localhost-only tool:
 * - Host must be localhost: defeats DNS rebinding, where a remote page
 *   points its own domain at 127.0.0.1 to reach this server.
 * - Origin (when a browser sends one) must also be localhost: defeats
 *   cross-site requests, where any website you visit fires a POST at
 *   http://localhost:8799 from your own browser.
 *
 * Requests without an Origin header (curl, scripts) are allowed as long
 * as Host is local.
 */
export function isLocalRequest(req: NextRequest): boolean {
  const host = req.headers.get("host");
  if (!host || !LOCAL_HOSTNAMES.has(hostnameOf(host))) return false;
  const origin = req.headers.get("origin");
  if (origin) {
    try {
      if (!LOCAL_HOSTNAMES.has(new URL(origin).hostname.toLowerCase())) {
        return false;
      }
    } catch {
      return false;
    }
  }
  return true;
}
