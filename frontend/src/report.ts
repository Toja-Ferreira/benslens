import { t } from "./i18n.ts";

// Opens a GitHub issue with the plan and benefit filled in. The reader needs a GitHub account and the issue is public.
export function reportUrl(planId: string, plan: string, benefit: string, source: string) {
  const title = `${t("Erro", "Mistake")}: ${planId} · ${benefit}`;
  const body = t(
    `**Plano:** ${plan} (\`${planId}\`)\n**Benefício:** ${benefit}\n**Documento:** ${source}\n\n**O que está errado?**\n\n\n**O que diz o documento, e em que página?**\n\n\n_Este pedido é público: não escreva dados pessoais nem de saúde._`,
    `**Plan:** ${plan} (\`${planId}\`)\n**Benefit:** ${benefit}\n**Document:** ${source}\n\n**What is wrong?**\n\n\n**What does the document say, and on which page?**\n\n\n_This issue is public: do not include personal or health details._`,
  );
  return `https://github.com/Toja-Ferreira/benslens/issues/new?${new URLSearchParams({ title, body })}`;
}
