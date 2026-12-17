import { redirect } from "next/navigation";

export default function LegacyBenchmarksRedirect() {
  redirect("/dashboard/benchmarks");
}
