import type { NextConfig } from "next";

// cacheComponents fica desligado de propósito: o Pantheon é 100% autenticado e
// cada tela depende do usuário logado, então renderizar sob demanda é mais
// simples e seguro. Ver CLAUDE.md > Decisões.
const nextConfig: NextConfig = {
  turbopack: {
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
};

export default nextConfig;
