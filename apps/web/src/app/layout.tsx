import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "ASM Intelligence Platform",
  description: "External attack surface intelligence platform",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
