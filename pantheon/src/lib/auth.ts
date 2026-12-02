import "server-only";
import { redirect } from "next/navigation";
import { createClient } from "./supabase/server";
import { supabaseConfigured } from "./supabase/config";

export type Membro = {
  id: string;
  nome: string;
  fotoUrl: string | null;
};

/** Equipe usada no modo demonstração, antes do Supabase ser configurado. */
const EQUIPE_DEMO: Membro[] = [
  "Arthur",
  "Mariana",
  "Giovana",
  "Luísa",
  "Tamires",
  "Alvan",
  "Samara",
].map((nome) => ({ id: nome.toLowerCase(), nome, fotoUrl: null }));

/** Usuário logado (Data Access Layer). Redireciona para /login se não houver. */
export async function getUsuarioAtual(): Promise<Membro> {
  if (!supabaseConfigured) return EQUIPE_DEMO[0];

  const supabase = await createClient();
  const { data } = await supabase.auth.getClaims();
  const userId = data?.claims?.sub;
  if (!userId) redirect("/login");

  const { data: perfil } = await supabase
    .from("profiles")
    .select("id, full_name, avatar_url")
    .eq("id", userId)
    .single();

  return {
    id: userId,
    nome: perfil?.full_name ?? (data.claims.email as string | undefined) ?? "Membro",
    fotoUrl: perfil?.avatar_url ?? null,
  };
}

/** Todos os membros da equipe, com foto, para o Conselho e o banco de horas. */
export async function getEquipe(): Promise<Membro[]> {
  if (!supabaseConfigured) return EQUIPE_DEMO;

  const supabase = await createClient();
  const { data } = await supabase
    .from("profiles")
    .select("id, full_name, avatar_url")
    .eq("active", true)
    .order("full_name");

  return (data ?? []).map((p) => ({
    id: p.id,
    nome: p.full_name ?? "Membro",
    fotoUrl: p.avatar_url,
  }));
}
