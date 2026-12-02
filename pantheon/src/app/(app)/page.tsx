import Link from "next/link";
import { ArrowUpRight } from "lucide-react";
import { Avatar } from "@/components/avatar";
import { Topbar } from "@/components/topbar";
import { getEquipe, getUsuarioAtual } from "@/lib/auth";
import { CONSELHO, MODULOS } from "@/lib/modules";

export const metadata = { title: "Conselho" };

export default async function ConselhoPage() {
  const [usuario, equipe] = await Promise.all([getUsuarioAtual(), getEquipe()]);
  const primeiroNome = usuario.nome.split(" ")[0];

  return (
    <>
      <Topbar titulo="Conselho" subtitulo={`${CONSELHO.nome} · visão geral`} />
      <main className="flex-1 overflow-y-auto px-6 py-8">
        <div className="mx-auto max-w-6xl space-y-10">
          <section>
            <p className="font-display text-xs tracking-[0.3em] text-gold">PANTHEON</p>
            <h2 className="mt-2 text-2xl font-semibold">Olá, {primeiroNome}.</h2>
            <p className="mt-1 max-w-2xl text-sm text-muted">{CONSELHO.homenagem}</p>
          </section>

          <section>
            <h3 className="mb-3 text-xs font-semibold tracking-wider text-muted uppercase">
              Equipe
            </h3>
            <ul className="flex flex-wrap gap-3">
              {equipe.map((m) => (
                <li
                  key={m.id}
                  className="flex items-center gap-2.5 rounded-full border border-border bg-surface py-1 pr-4 pl-1"
                >
                  <Avatar membro={m} size="sm" />
                  <span className="text-sm">{m.nome}</span>
                </li>
              ))}
            </ul>
          </section>

          <section>
            <h3 className="mb-3 text-xs font-semibold tracking-wider text-muted uppercase">
              As salas
            </h3>
            <ul className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
              {MODULOS.map((m) => {
                const Icone = m.icone;
                return (
                  <li key={m.slug}>
                    <Link
                      href={`/${m.slug}`}
                      className="group flex h-full flex-col rounded-lg border border-border bg-surface p-5 transition-colors hover:border-gold/50"
                    >
                      <div className="flex items-center justify-between">
                        <span className="inline-flex size-9 items-center justify-center rounded-md bg-gold-soft">
                          <Icone className="size-4 text-gold" />
                        </span>
                        <ArrowUpRight className="size-4 text-muted transition-colors group-hover:text-gold" />
                      </div>
                      <p className="mt-4 font-semibold">{m.nome}</p>
                      <p className="text-sm text-silver">{m.funcao}</p>
                      <p className="mt-3 text-xs leading-relaxed text-muted">{m.homenagem}</p>
                      <p className="mt-auto pt-4 text-[11px] text-gold">Fase {m.fase} do roadmap</p>
                    </Link>
                  </li>
                );
              })}
            </ul>
          </section>
        </div>
      </main>
    </>
  );
}
