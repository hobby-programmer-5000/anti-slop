# Anti-Slop

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md)

Uma habilidade que audita falhas na saída de IA antes da entrega: alucinações e citações fabricadas, relatos falsos de conclusão, números não verificados, bajulação (sycophancy), desvio de instruções, conhecimento desatualizado, terminologia inventada, omissão da revisão de dados pessoais e metadados, e slop de baixa qualidade.

## Estrutura

| Arquivo | Função |
|---|---|
| `SKILL.md` | Regras centrais e o ciclo DECODE → GROUND → BUILD → AUDIT → REPORT |
| `references/failure-taxonomy.md` | Mapa dos tipos de falha com links de evidência |
| `references/audit-checklist.md` | Lista A–Z antes da entrega |
| `references/evidence-ledger.md` | Modelos para registrar afirmações, números, citações e dados pessoais |
| `evals/` | Casos de teste A/B |
| `scripts/guard.py` | Verificações determinísticas antes da entrega (só biblioteca padrão) |

## Uso

Copie `SKILL.md` e `references/` para o diretório de habilidades e configure o agente para ler `SKILL.md` antes do trabalho.

Antes de entregar um arquivo, execute `python scripts/guard.py --lang pt <caminho>`. Com `--lang` você indica o idioma em que o texto deve estar, e o script também aponta as linhas que não estão nesse idioma (por exemplo, um parágrafo em inglês em um relatório em português). Copie também `scripts/` para o diretório de habilidades.

## Estado

- Licença: MIT para a habilidade e o código (`LICENSE`), CC BY 4.0 para a documentação (`LICENSE-DOCS`)
- Traduções: cada README localizado é um rascunho assistido por máquina e não foi revisado
