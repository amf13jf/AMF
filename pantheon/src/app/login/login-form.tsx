"use client";

import { useActionState } from "react";
import { entrar } from "./actions";

export function LoginForm({ demo }: { demo: boolean }) {
  const [state, action, pendente] = useActionState(entrar, undefined);

  return (
    <form action={action} className="space-y-4">
      <label className="block space-y-1.5">
        <span className="text-xs text-muted">E-mail</span>
        <input
          name="email"
          type="email"
          autoComplete="email"
          required={!demo}
          className="w-full rounded-md border border-border bg-bg px-3 py-2 text-sm outline-none focus:border-gold"
        />
      </label>
      <label className="block space-y-1.5">
        <span className="text-xs text-muted">Senha</span>
        <input
          name="senha"
          type="password"
          autoComplete="current-password"
          required={!demo}
          className="w-full rounded-md border border-border bg-bg px-3 py-2 text-sm outline-none focus:border-gold"
        />
      </label>
      {state?.erro && (
        <p role="alert" className="text-sm text-red-400">
          {state.erro}
        </p>
      )}
      <button
        disabled={pendente}
        className="w-full rounded-md bg-gold py-2.5 text-sm font-semibold text-black transition-colors hover:bg-gold-strong disabled:opacity-60"
      >
        {pendente ? "Entrando…" : demo ? "Entrar no modo demonstração" : "Entrar"}
      </button>
    </form>
  );
}
