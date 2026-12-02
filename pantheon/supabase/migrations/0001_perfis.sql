-- Pantheon · Fase 0: perfis da equipe e fotos
-- Rodar no Supabase: SQL Editor > colar este arquivo > Run.

-- Perfil de cada membro (1:1 com auth.users)
create table public.profiles (
  id          uuid primary key references auth.users (id) on delete cascade,
  full_name   text not null,
  avatar_url  text,
  role        text not null default 'membro' check (role in ('admin', 'membro')),
  active      boolean not null default true,
  created_at  timestamptz not null default now()
);

alter table public.profiles enable row level security;

-- Uso interno: todo membro logado vê a equipe inteira.
create policy "equipe vê perfis"
  on public.profiles for select to authenticated using (true);

-- Cada um edita só o próprio perfil (nome e foto). Papel e status só via admin.
create policy "membro edita o próprio perfil"
  on public.profiles for update to authenticated
  using (id = (select auth.uid()))
  with check (id = (select auth.uid()));

revoke update on public.profiles from authenticated;
grant update (full_name, avatar_url) on public.profiles to authenticated;

-- Cria o perfil automaticamente quando um usuário é convidado no painel.
create function public.handle_new_user()
returns trigger
language plpgsql
security definer set search_path = ''
as $$
begin
  insert into public.profiles (id, full_name)
  values (new.id, coalesce(new.raw_user_meta_data ->> 'full_name', split_part(new.email, '@', 1)));
  return new;
end;
$$;

create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function public.handle_new_user();

-- Fotos da equipe: bucket público de leitura, cada um sobe só na própria pasta
-- (caminho: avatars/<id-do-usuario>/foto.jpg).
insert into storage.buckets (id, name, public)
values ('avatars', 'avatars', true)
on conflict (id) do nothing;

create policy "membro sobe a própria foto"
  on storage.objects for insert to authenticated
  with check (bucket_id = 'avatars' and (storage.foldername(name))[1] = (select auth.uid())::text);

create policy "membro troca a própria foto"
  on storage.objects for update to authenticated
  using (bucket_id = 'avatars' and (storage.foldername(name))[1] = (select auth.uid())::text);
