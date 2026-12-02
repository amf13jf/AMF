"use client";

import Image from "next/image";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { LogOut, Search } from "lucide-react";
import { CONSELHO, MODULOS, type Modulo } from "@/lib/modules";

function ItemModulo({ modulo }: { modulo: Pick<Modulo, "slug" | "nome" | "funcao" | "icone"> }) {
  const pathname = usePathname();
  const href = `/${modulo.slug}`;
  const ativo = modulo.slug === "" ? pathname === "/" : pathname.startsWith(href);
  const Icone = modulo.icone;

  return (
    <Link
      href={href}
      aria-current={ativo ? "page" : undefined}
      className={`group flex items-center gap-3 rounded-md px-2.5 py-2 text-sm transition-colors ${
        ativo ? "bg-gold-soft text-text" : "text-muted hover:bg-surface-2 hover:text-text"
      }`}
    >
      <Icone className={`size-4 shrink-0 ${ativo ? "text-gold" : "text-silver"}`} />
      <span className="min-w-0">
        <span className="block truncate font-medium">{modulo.nome}</span>
        <span className="block truncate text-[11px] text-muted">{modulo.funcao}</span>
      </span>
    </Link>
  );
}

export function Sidebar({ demo }: { demo: boolean }) {
  return (
    <aside className="flex h-full w-64 shrink-0 flex-col border-r border-border bg-surface">
      <div className="flex items-center gap-2.5 px-4 pt-5 pb-4">
        <Image src="/brand/trif-logo.png" alt="TRIF" width={84} height={31} priority />
      </div>
      <p className="px-4 font-display text-[13px] tracking-[0.3em] text-gold">PANTHEON</p>

      <div className="px-3 pt-4">
        <label className="flex items-center gap-2 rounded-md border border-border bg-bg px-2.5 py-1.5 text-sm text-muted">
          <Search className="size-4" />
          <input
            placeholder="Buscar…"
            className="w-full bg-transparent outline-none placeholder:text-muted"
            disabled
          />
        </label>
      </div>

      <nav className="flex-1 space-y-0.5 overflow-y-auto px-2 pt-4">
        <ItemModulo modulo={CONSELHO} />
        <p className="px-2.5 pt-4 pb-1 text-[11px] font-semibold tracking-wider text-muted uppercase">
          Salas
        </p>
        {MODULOS.map((m) => (
          <ItemModulo key={m.slug} modulo={m} />
        ))}
      </nav>

      <div className="border-t border-border p-3">
        {demo ? (
          <p className="rounded-md bg-gold-soft px-2.5 py-2 text-[11px] leading-snug text-gold">
            Modo demonstração: conecte o Supabase para ativar login e dados.
          </p>
        ) : (
          <form action="/auth/sair" method="post">
            <button className="flex w-full items-center gap-2 rounded-md px-2.5 py-2 text-sm text-muted hover:bg-surface-2 hover:text-text">
              <LogOut className="size-4" /> Sair
            </button>
          </form>
        )}
      </div>
    </aside>
  );
}
