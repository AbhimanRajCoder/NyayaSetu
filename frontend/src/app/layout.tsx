import type { Metadata, Viewport } from "next";
import { DM_Sans, Newsreader, Noto_Sans_Devanagari } from "next/font/google";
import { SaaSProvider } from "@/components/SaaSProvider";
import "./globals.css";

const newsreader = Newsreader({
  subsets: ["latin"],
  weight: ["300", "400", "500"],
  style: ["normal", "italic"],
  variable: "--font-newsreader",
  display: "swap",
});

const dmSans = DM_Sans({
  subsets: ["latin"],
  weight: ["400", "500", "600"],
  variable: "--font-dm-sans",
  display: "swap",
});

const notoDevanagari = Noto_Sans_Devanagari({
  subsets: ["devanagari"],
  weight: ["400", "500", "600"],
  variable: "--font-devanagari",
  display: "swap",
});

export const metadata: Metadata = {
  title: "NyayaSetu — Find the Exact Indian Law for Your Everyday Problem",
  description:
    "Describe your wage, consumer, cyber, police, RTI, family, or Maharashtra rent issue in English, Hindi, or Hinglish. Powered solely by BharatGen Param 2 Embedding.",
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  themeColor: "#f5f4f0",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className={`${newsreader.variable} ${dmSans.variable} ${notoDevanagari.variable}`}
    >
      <body className="bg-bone text-ink font-sans antialiased selection:bg-chartreuse selection:text-ink">
        <SaaSProvider>{children}</SaaSProvider>
      </body>
    </html>
  );
}
