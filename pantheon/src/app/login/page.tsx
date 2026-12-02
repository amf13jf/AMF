import Image from "next/image";
import { supabaseConfigured } from "@/lib/supabase/config";
import { LoginForm } from "./login-form";

export const metadata = { title: "Entrar" };

export default function LoginPage() {
  return (
    <main className="flex min-h-dvh items-center justify-center bg-[radial-gradient(ellipse_at_top,rgb(203_158_26/0.08),transparent_60%)] px-4">
      <div className="w-full max-w-sm">
        <div className="mb-8 flex flex-col items-center text-center">
          <Image src="/brand/trif-logo.png" alt="TRIF Marketing e Negócios" width={220} height={82} priority />
          <p className="mt-6 font-display text-lg tracking-[0.35em] text-gold">PANTHEON</p>
          <p className="mt-1 text-xs text-muted">Acesso restrito à equipe</p>
        </div>
        <div className="rounded-xl border border-border bg-surface p-6">
          <LoginForm demo={!supabaseConfigured} />
        </div>
        <p className="mt-6 text-center text-[11px] text-muted">
          Esqueceu a senha? Fale com o administrador.
        </p>
      </div>
    </main>
  );
}
