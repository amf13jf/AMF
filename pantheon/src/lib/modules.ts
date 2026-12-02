import {
  BarChart3,
  Clock,
  Handshake,
  Landmark,
  ListChecks,
  MessageCircle,
  PenLine,
  type LucideIcon,
} from "lucide-react";

export type Modulo = {
  /** Caminho da URL, sem barra. "" é o Conselho (tela inicial). */
  slug: string;
  /** Nome da figura histórica (nome da sala na agência). */
  nome: string;
  /** O que o módulo faz, em linguagem do dia a dia. */
  funcao: string;
  /** Por que essa figura cuida dessa área. */
  homenagem: string;
  /** Fase do roadmap em que o módulo é construído (docs/ROADMAP.md). */
  fase: number;
  icone: LucideIcon;
};

export const CONSELHO: Modulo = {
  slug: "",
  nome: "Mariano Procópio",
  funcao: "Conselho · visão geral",
  homenagem:
    "Construiu a União e Indústria, a primeira estrada pavimentada do Brasil, saindo de Juiz de Fora. É a estrada que liga todos os módulos.",
  fase: 0,
  icone: Landmark,
};

export const MODULOS: Modulo[] = [
  {
    slug: "tarefas",
    nome: "André Rebouças",
    funcao: "Tarefas e projetos",
    homenagem: "Engenheiro que planejava e executava grandes obras.",
    fase: 1,
    icone: ListChecks,
  },
  {
    slug: "clientes",
    nome: "Barão de Mauá",
    funcao: "CRM e clientes",
    homenagem: "O maior empreendedor do Império: negócios e relacionamento.",
    fase: 2,
    icone: Handshake,
  },
  {
    slug: "ponto",
    nome: "Santos Dumont",
    funcao: "Ponto e banco de horas",
    homenagem: "Popularizou o relógio de pulso, feito para ele pela Cartier em 1904.",
    fase: 3,
    icone: Clock,
  },
  {
    slug: "conteudo",
    nome: "Clarice Lispector",
    funcao: "Ideias, roteiros e calendário",
    homenagem: "A escrita.",
    fase: 4,
    icone: PenLine,
  },
  {
    slug: "whatsapp",
    nome: "Luiz Gama",
    funcao: "Robô do WhatsApp",
    homenagem: "Jornalista e orador: a voz que leva e traz a mensagem.",
    fase: 5,
    icone: MessageCircle,
  },
  {
    slug: "analises",
    nome: "Zico",
    funcao: "Análises do Instagram e tráfego pago",
    homenagem: "Arthur Antunes Coimbra, o camisa 10: desempenho, placar e resultado.",
    fase: 6,
    icone: BarChart3,
  },
];

export function findModulo(slug: string) {
  return MODULOS.find((m) => m.slug === slug);
}
