# Pantheon

Plataforma interna da **TRIF Marketing e Negócios** (agência que cuida de vários
Instagrams). Uso só da equipe; clientes não têm acesso. O dono do projeto não é
desenvolvedor: explique decisões em português simples.

@AGENTS.md

## Conceito

"Pantheon" (com TH) é a casa onde moram as figuras históricas que dão nome às
salas da agência. Cada módulo é uma sala:

| Rota | Sala | Módulo |
|---|---|---|
| `/` | Mariano Procópio | Conselho: visão geral, equipe e as 7 salas |
| `/tarefas` | André Rebouças | Tarefas e projetos (estrutura do ClickUp) |
| `/clientes` | Barão de Mauá | CRM de clientes |
| `/ponto` | Santos Dumont | Ponto e banco de horas, com foto de cada membro |
| `/conteudo` | Clarice Lispector | Banco de ideias, roteiros virais com IA, calendário |
| `/whatsapp` | Luiz Gama | Robô do WhatsApp (ponto e ideias por mensagem) |
| `/analises` | Zico | Relatórios do Instagram (semanal/mensal) e dashboards de tráfego pago |

A lista vive em `src/lib/modules.ts`. Use sempre esses nomes na interface.

Equipe (7): Arthur (dono), Mariana, Giovana, Luísa, Tamires, Alvan (masculino, não "Alvana"), Samara.

## Stack

- Next.js 16 (App Router, TypeScript), Tailwind CSS 4, ícones lucide-react
- Supabase: Postgres, Auth (e-mail e senha), Storage (fotos), RLS em toda tabela
- Hospedagem: Vercel, com domínio próprio
- IA: API da Claude (Anthropic)
- WhatsApp: API oficial da Meta (Cloud API) com número dedicado ao robô
- Instagram: Instagram Graph API (contas profissionais); tráfego pago: Meta Ads e Google Ads

## Decisões

- `cacheComponents` desligado: tudo é autenticado e por usuário, então render sob demanda.
- Autenticação: `src/proxy.ts` (o antigo middleware) renova a sessão e manda quem não está logado
  para `/login`. Dentro do app, use `getUsuarioAtual()` / `getEquipe()` de `src/lib/auth.ts`.
  Use `getClaims()`, nunca `getSession()`, para confirmar identidade no servidor.
- Sem cadastro público: contas são criadas por convite no painel do Supabase.
- Sem variáveis do Supabase o app roda em **modo demonstração** (equipe de exemplo, sem login).
- Cores e fontes só em `src/app/globals.css` (tokens `gold`, `silver`, `surface`…). Tema escuro,
  como o logo. Títulos em Michroma (larga, parecida com o "TRIF"), texto em Inter.
- Mudanças no banco: um arquivo novo em `supabase/migrations/NNNN_nome.sql`, nunca editar os antigos.
- Interface, textos e nomes de domínio em português; código pode misturar quando for natural.

## Comandos

```bash
npm run dev     # http://localhost:3000
npm run build
npm run lint
```

## Roadmap

`docs/ROADMAP.md` guarda o que já foi feito e o que falta. Atualize ao fim de cada sessão.
