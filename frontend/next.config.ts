import path from "node:path";
import type { NextConfig } from "next";

const fastapiUrl = (process.env.FASTAPI_URL || "http://127.0.0.1:8000").replace(/\/$/, "");

const nextConfig: NextConfig = {
  outputFileTracingRoot: path.join(__dirname),
  async rewrites() {
    return [
      {
        source: "/api/v1/:path*",
        destination: `${fastapiUrl}/api/v1/:path*`,
      },
      {
        source: "/health",
        destination: `${fastapiUrl}/health`,
      },
    ];
  },
};

export default nextConfig;
