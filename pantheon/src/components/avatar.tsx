import type { Membro } from "@/lib/auth";

const TAMANHOS = { sm: "size-7 text-[11px]", md: "size-9 text-xs", lg: "size-16 text-lg" };

/** Foto do membro; sem foto, mostra as iniciais sobre o dourado. */
export function Avatar({ membro, size = "md" }: { membro: Membro; size?: keyof typeof TAMANHOS }) {
  const iniciais = membro.nome
    .split(" ")
    .map((p) => p[0])
    .slice(0, 2)
    .join("")
    .toUpperCase();

  if (membro.fotoUrl) {
    return (
      // eslint-disable-next-line @next/next/no-img-element -- fotos vêm do Storage do Supabase
      <img
        src={membro.fotoUrl}
        alt={membro.nome}
        className={`${TAMANHOS[size]} shrink-0 rounded-full object-cover ring-1 ring-border`}
      />
    );
  }
  return (
    <span
      aria-label={membro.nome}
      className={`${TAMANHOS[size]} inline-flex shrink-0 items-center justify-center rounded-full bg-gold-soft font-semibold text-gold ring-1 ring-gold/30`}
    >
      {iniciais}
    </span>
  );
}
