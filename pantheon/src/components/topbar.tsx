import { Suspense } from "react";
import { getUsuarioAtual } from "@/lib/auth";
import { Avatar } from "./avatar";

async function Usuario() {
  const usuario = await getUsuarioAtual();
  return (
    <div className="flex items-center gap-2.5">
      <span className="hidden text-sm text-muted sm:block">{usuario.nome}</span>
      <Avatar membro={usuario} size="sm" />
    </div>
  );
}

export function Topbar({ titulo, subtitulo }: { titulo: string; subtitulo?: string }) {
  return (
    <header className="flex h-14 shrink-0 items-center justify-between border-b border-border px-6">
      <div className="min-w-0">
        <h1 className="truncate text-sm font-semibold">{titulo}</h1>
        {subtitulo && <p className="truncate text-xs text-muted">{subtitulo}</p>}
      </div>
      <Suspense fallback={<span className="size-7 rounded-full bg-surface-2" />}>
        <Usuario />
      </Suspense>
    </header>
  );
}
