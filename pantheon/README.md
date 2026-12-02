# Pantheon

Plataforma interna da TRIF Marketing e Negócios: tarefas, CRM, ponto, conteúdo,
robô de WhatsApp e análises, tudo num lugar só. Veja `CLAUDE.md` para o conceito
e `docs/ROADMAP.md` para o andamento.

## Rodar no computador

```bash
npm install
cp .env.example .env.local   # sem preencher, roda em modo demonstração
npm run dev
```

## Ligar o Supabase (login e dados)

1. Crie um projeto em supabase.com (região São Paulo).
2. Em **SQL Editor**, rode os arquivos de `supabase/migrations/` em ordem.
3. Em **Authentication > Sign In / Providers**, desligue "Allow new users to sign up".
4. Em **Authentication > Users**, convide cada membro por e-mail.
5. Copie a URL e a *publishable key* (Project Settings > API) para `.env.local`
   e para as variáveis de ambiente da Vercel.
