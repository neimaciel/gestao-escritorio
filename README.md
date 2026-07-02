# 📊 Painel de Gestão do Escritório

> O escritório é uma empresa — mas o sócio raramente sabe a margem por cliente, a taxa de êxito real ou quanto honorário está "contratado e não provisionado". Esta skill fecha o ciclo das outras 23: consolida honorários, produtividade, risco da carteira e pipeline comercial no relatório de 1 página que orienta a sócios-reunião do mês.

**No dia a dia:** *Fim do mês, reunião de sócios. Em vez de "sensação de que foi um mês bom", o painel: faturamento 8% acima da meta, mas 34% concentrado num único cliente (alerta); R$ 1,2 mi de honorários de êxito com probabilidade ponderada de R$ 410 mil (não conte com eles no caixa); o associado X está com 40% mais prazos que a média (redistribuir antes do erro). Três decisões tomadas em vinte minutos — com números, não com impressões.*

## Por que usar

- 💰 **Financeiro de honorários** — faturado × contratado × recebido, inadimplência com régua de cobrança compatível com o CED-OAB
- 🎲 **Êxito ponderado** — a carteira futura de honorários de êxito com probabilidade (integra `acordo-strategist`), não como caixa imaginário
- 👥 **Produtividade e carga** — prazos/semana, audiências e processos por advogado: gargalo aparece antes do erro
- ⚠️ **Risco da carteira** — provisão de perdas (provável/possível/remota — CPC 25) que cliente empresarial e auditor exigem
- 🧲 **Pipeline comercial** — lead → consulta → proposta → contrato, conversão por origem
- 🐍 **Script `carteira_report.py`** — KPIs e alertas a partir de um YAML/CSV simples

## Instalação por modelo de IA

| Plataforma | Como instalar |
|---|---|
| **Claude Code** (recomendado) | `git clone https://github.com/neimaciel/gestao-escritorio ~/.claude/skills/gestao-escritorio` → invocar com `/gestao-escritorio` |
| **Claude.ai / Claude Desktop** | Criar Projeto "Painel de Gestão do Escritório" → colar `SKILL.md` nas instruções → subir `workflows/`, `templates/` e `lib/` como conhecimento |
| **ChatGPT (GPT personalizado)** | Criar GPT → `SKILL.md` em *Instructions* → `workflows/`, `templates/`, `lib/` em *Knowledge* → ativar *Code Interpreter* para cálculos |
| **Gemini (Gem)** | Criar Gem "Painel de Gestão do Escritório" com `SKILL.md` nas instruções + arquivos anexados |
| **Gemini CLI** | Clonar o repo e referenciar o caminho no `GEMINI.md` do projeto |
| **Cursor / Windsurf / Codex CLI** | Clonar no repo do escritório e apontar `.cursor/rules` / `AGENTS.md` para `SKILL.md` |

> Regra de ouro: `SKILL.md` é sempre a **instrução de sistema**; `workflows/`, `templates/` e `lib/`
> são a **base de conhecimento**; `scripts/` (quando houver) só executa em plataformas com runtime.


## Comandos

```
/gestao-escritorio fechamento        # relatório mensal de 1 página p/ sócios
/gestao-escritorio honorarios        # faturado x contratado x recebido + cobrança
/gestao-escritorio producao          # carga e produtividade por advogado
/gestao-escritorio risco             # provisões e concentrações da carteira
/gestao-escritorio pipeline          # funil comercial
```

## Aviso — ferramenta de apoio, não substituto

Esta skill instrumenta o advogado; **não** substitui julgamento profissional.
Estratégia processual, decisão de acordo e casos sensíveis são decisão humana —
artefatos que exigem essa decisão saem marcados `STATUS: AGUARDANDO DECISÃO DO ADVOGADO`.
Toda citação legal deve ser conferida na fonte antes do protocolo.

---
**Mantenedor:** [@neimaciel](https://github.com/neimaciel) · Suíte skills-advocacia · MIT
