import { notFound } from "next/navigation";
import { Hammer } from "lucide-react";
import { Topbar } from "@/components/topbar";
import { findModulo, MODULOS } from "@/lib/modules";

export function generateStaticParams() {
  return MODULOS.map((m) => ({ modulo: m.slug }));
}

export async function generateMetadata({ params }: PageProps<"/[modulo]">) {
  const modulo = findModulo((await params).modulo);
  return { title: modulo?.nome ?? "Não encontrado" };
}

const VISOES = ["Lista", "Quadro", "Calendário"];

/** Página provisória de cada sala, até a fase dela ser construída. */
export default async function ModuloPage({ params }: PageProps<"/[modulo]">) {
  const modulo = findModulo((await params).modulo);
  if (!modulo) notFound();
  const Icone = modulo.icone;

  return (
    <>
      <Topbar titulo={modulo.nome} subtitulo={modulo.funcao} />
      <div className="flex h-10 shrink-0 items-center gap-1 border-b border-border px-6">
        {VISOES.map((v, i) => (
          <span
            key={v}
            className={`rounded px-2.5 py-1 text-xs ${
              i === 0 ? "bg-surface-2 text-text" : "text-muted"
            }`}
          >
            {v}
          </span>
        ))}
      </div>
      <main className="flex flex-1 items-center justify-center p-6">
        <div className="max-w-md text-center">
          <span className="mx-auto inline-flex size-14 items-center justify-center rounded-xl bg-gold-soft">
            <Icone className="size-6 text-gold" />
          </span>
          <h2 className="mt-5 text-lg font-semibold">{modulo.nome}</h2>
          <p className="text-sm text-silver">{modulo.funcao}</p>
          <p className="mt-3 text-sm text-muted">{modulo.homenagem}</p>
          <p className="mt-6 inline-flex items-center gap-2 rounded-full border border-border px-3 py-1 text-xs text-gold">
            <Hammer className="size-3.5" /> Em construção · fase {modulo.fase}
          </p>
        </div>
      </main>
    </>
  );
}
