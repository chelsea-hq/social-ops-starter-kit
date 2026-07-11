import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // The hub reads kit files (brand/, content/, .env) from the repo root.
  // It is a local-first tool; never deploy it publicly as-is.
  outputFileTracingIncludes: {},
};

export default nextConfig;
