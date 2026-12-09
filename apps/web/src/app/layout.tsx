import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "CSA Treino · seu treino, no seu ritmo",
  description: "Planejamento e registro de treino com histórico local e biblioteca de exercícios.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="pt-BR"><body>{children}</body></html>;
}
