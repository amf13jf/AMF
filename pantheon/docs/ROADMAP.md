# Roadmap do Pantheon

Legenda: ✅ feito · 🔨 em andamento · ⬜ a fazer

## Fase 0 · Fundação 🔨
- ✅ Projeto Next.js 16 + Tailwind com a identidade da TRIF (preto, cinza metálico, dourado)
- ✅ Layout no estilo ClickUp: barra lateral com as salas, barra superior, abas de visualização
- ✅ Conselho (Mariano Procópio): equipe e as 7 salas
- ✅ Tela de login (e-mail e senha) e saída, protegidas pelo `proxy.ts`
- ✅ Banco: tabela `profiles` com foto e bucket `avatars` (`supabase/migrations/0001_perfis.sql`)
- ⬜ Criar o projeto no Supabase e rodar a migração
- ⬜ Convidar os 7 membros e subir as fotos
- ⬜ Tela "Meu perfil" para trocar nome e foto
- ⬜ Publicar na Vercel e apontar o domínio

## Fase 1 · André Rebouças: tarefas e projetos ⬜
Espaços → Pastas → Listas → Tarefas; status personalizados; responsáveis; prazos;
comentários; visualizações Lista, Quadro (kanban) e Calendário; tarefa abre em painel lateral.

## Fase 2 · Barão de Mauá: CRM ⬜
Clientes e leads, funil em kanban, contatos, histórico. Cliente ligado a tarefas, conteúdo e análises.

## Fase 3 · Santos Dumont: ponto e banco de horas ⬜
Iniciar/encerrar expediente com um toque, cronômetro por tarefa, banco de horas com foto de cada
membro, relatórios por pessoa, cliente e mês. Confirmar com o contador se há CLT (Portaria 671/2021).

## Fase 4 · Clarice Lispector: conteúdo ⬜
Banco de ideias por cliente, perfil e tom de voz de cada cliente, roteiros virais com IA
(gancho, desenvolvimento, CTA), calendário editorial. Reaproveitar o gerador do repositório AMF.

## Fase 5 · Luiz Gama: robô do WhatsApp ⬜
Número dedicado na API oficial da Meta. "entrada"/"saída" registra o ponto;
"ideia <cliente>: …" cai no banco de ideias. Mensagens com modelos aprovados pela Meta.

## Fase 6 · Zico: análises e tráfego pago ⬜
- Instagram Graph API por cliente (conta profissional ligada a uma Página do Facebook).
- Fotos semanais dos números (o Instagram não dá histórico longo) e comparação semana a semana.
- Relatório semanal interno e mensal em PDF com comentários da IA.
- Botão "Enviar para o WhatsApp do cliente" no relatório mensal.
- Dashboards de tráfego pago (Meta Ads e Google Ads) por cliente, para envio.

## Depois
Notificações, busca global, PWA (instalar no celular), modo claro.
