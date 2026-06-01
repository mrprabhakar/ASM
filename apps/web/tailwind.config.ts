import type { Config } from "tailwindcss";

const config: Config = {
  darkMode: ["class"],
  content: ["./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        asm: {
          background: "#0f1419",
          surface: "#0f1419",
          "surface-lowest": "#0a0f14",
          "surface-low": "#171c22",
          "surface-container": "#1b2026",
          "surface-high": "#262a30",
          "surface-highest": "#30353b",
          outline: "#88919d",
          "outline-variant": "#3f4852",
          primary: "#98cbff",
          "primary-container": "#00a3ff",
          secondary: "#bdf4ff",
          error: "#ffb4ab",
          "error-container": "#93000a",
          text: "#dfe3ea",
          muted: "#bec7d4",
        },
        border: "hsl(var(--border))",
        input: "hsl(var(--input))",
        ring: "hsl(var(--ring))",
        background: "hsl(var(--background))",
        foreground: "hsl(var(--foreground))",
        primary: {
          DEFAULT: "hsl(var(--primary))",
          foreground: "hsl(var(--primary-foreground))",
        },
        muted: {
          DEFAULT: "hsl(var(--muted))",
          foreground: "hsl(var(--muted-foreground))",
        },
        destructive: {
          DEFAULT: "hsl(var(--destructive))",
          foreground: "hsl(var(--destructive-foreground))",
        },
        card: {
          DEFAULT: "hsl(var(--card))",
          foreground: "hsl(var(--card-foreground))",
        },
      },
      borderRadius: {
        lg: "8px",
        md: "4px",
        sm: "2px",
      },
    },
  },
  plugins: [require("tailwindcss-animate")],
};

export default config;
