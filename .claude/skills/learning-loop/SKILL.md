---
name: learning-loop
description: Enforce the learning discipline of supply-chain-lab while building. Use when starting, working on, or closing any project under projects/, when writing or reviewing a concept note in docs/learning/, or whenever code is generated that the author must later defend publicly. Gates each project behind explain-before-code, a decision log, and a Feynman pass.
---

# Learning Loop

Este projeto tem dois entregáveis simultâneos: **o artefato** (código que roda) e
**o entendimento** (capacidade de defender cada decisão em público). O segundo é o
mais frágil — some sem avisar, e só se descobre a perda quando alguém pergunta.

Esta skill existe para tornar a perda impossível de ignorar.

Referências: `docs/CURRICULUM.md` (o quê), `docs/SOURCES.md` (de onde),
`docs/learning/_template.md` (formato da nota).

---

## O risco principal

Com assistência de IA é perfeitamente possível entregar os 8 projetos, publicar
os 26 posts, e **não ter aprendido nada**. O código funciona, os números saem, o
repo enche — e numa conversa com um cliente a pergunta "por que você escolheu
isso?" não tem resposta.

Isso não é hipótese. É o resultado padrão quando não há mecanismo contrário.
Todo o resto desta skill é esse mecanismo.

---

## As 4 portas

Nenhum projeto avança de porta sem cumprir a anterior.

### Porta 1 — Antes de escrever código

Abra `docs/learning/NN-<modulo>.md` a partir do template e preencha, **para cada
conceito do módulo em `CURRICULUM.md`**:

- A definição **com as suas palavras**. Não copiada, não colada, não gerada.
- Por que o conceito existe — que problema ele resolve.
- **Quando ele quebra.** Todo método tem condições de falha; quem não sabe
  nomeá-las não entendeu o método, decorou.
- Uma fonte `★` do módulo, efetivamente lida.

Se você não consegue escrever a definição sem consultar, ainda não passou.
Isso não é rigor decorativo: o critério "você entende quando consegue…" da tabela
de cada módulo é o teste, e ele é falseável de propósito.

### Porta 2 — Durante a construção

Mantenha o **log de decisões** na nota do módulo. Toda escolha não-óbvia entra:

| Registre | Exemplo |
|---|---|
| A escolha | "usei WAPE em vez de MAPE" |
| A razão | "demanda tem zeros; MAPE fica indefinido" |
| O que rejeitou e por quê | "MASE seria válido, mas WAPE conversa com o gestor em R$" |
| O que te faria mudar de ideia | "se a série não tivesse zeros, MASE seria melhor" |

A última coluna é a mais valiosa e a mais pulada. Uma decisão sem condição de
reversão é uma opinião.

### Porta 3 — Ao fechar o projeto

O **passo Feynman**: explique o método para alguém não-técnico, sem jargão.

O post da semana C **é** esse teste — 80% dor e negócio, 20% técnica. Se a
explicação só funciona com o vocabulário técnico dentro, o entendimento não está
lá. Reescreva até funcionar sem.

Acrescente à nota, com honestidade:

- **O que eu entendi de verdade**
- **O que eu usei mas ainda não entendo** ← esta seção é obrigatória e nunca vazia

A segunda vira o backlog de estudo do módulo seguinte.

### Porta 4 — Revisão a cada 3 módulos

Releia as notas antigas e corrija o que estava errado.

Errar numa nota antiga e consertar publicamente é conteúdo mais forte que
acertar de primeira — mostra trajetória, que é exatamente o que um comprador de
consultoria quer ver.

---

## Regra de uso de IA

**Se a IA escreveu, você defende.** Antes de aceitar qualquer código ou análise
gerada:

1. Peça o *trade-off*, não a solução: "que alternativas existem e por que essa?"
2. Peça as condições de falha: "quando esse método dá resultado errado?"
3. **Escreva a nota você mesmo.** Nota gerada por IA é auto-sabotagem — passa na
   porta sem produzir entendimento, que é o único jeito de este sistema falhar
   silenciosamente.
4. Se não consegue reescrever o trecho do zero depois de fechar a tela, ele ainda
   não é seu. Volte à Porta 1.

Aplicação obrigatória no **Módulo 2 (web)**, onde o autor parte do zero absoluto
e o copiar-colar é mais tentador e mais invisível.

---

## Comportamento esperado do assistente

Ao trabalhar neste repositório:

- **Ao iniciar um projeto** — confirme que a nota do módulo existe e que a Porta 1
  foi cumprida. Se não foi, diga isso antes de escrever código.
- **Ao gerar código não-trivial** — explique o trade-off e as condições de falha
  junto, sem ser solicitado. Nomeie o que foi assumido.
- **Nunca escreva as notas de `docs/learning/`** pelo autor. Pode revisar,
  questionar, apontar erro conceitual e sugerir fonte — nunca redigir.
- **Ao fechar um projeto** — verifique as 4 portas e o *definition of done* do
  `ROADMAP.md`. Reporte o que faltou, sem suavizar.
- **Ao citar fonte** — use as chaves de `SOURCES.md`. Se a afirmação não tem
  fonte na lista, diga que não tem, em vez de inventar citação.

---

## Anti-padrões

| Não | Por quê |
|---|---|
| Aceitar default de biblioteca sem saber qual é | `sklearn`, OR-Tools e `statsforecast` têm defaults com forte opinião embutida |
| Publicar resultado de otimização sem benchmark | Sem instância de ótimo conhecido, o número é inverificável — e publicá-lo custa credibilidade |
| Pular a seção "o que ainda não entendo" | É a única parte do sistema que mede a dívida |
| Estudar fonte fora do módulo atual | O currículo é *just-in-time* de propósito; leitura antecipada não fixa |
| Cortar o currículo para caber no cronograma | Corte escopo do `ROADMAP.md`. O currículo é o produto; os projetos são o meio |

---

## Checklist de fechamento

```
[ ] Porta 1 — conceitos escritos com palavras próprias, antes do código
[ ] Porta 2 — log de decisões com "o que me faria mudar de ideia"
[ ] Porta 3 — passo Feynman + "o que ainda não entendo" preenchido
[ ] notebook.ipynb roda de ponta a ponta em ambiente limpo
[ ] results/metrics.json existe e traz o número de negócio
[ ] README com Limitations honesto
[ ] fontes citadas com chave de SOURCES.md
[ ] 3 posts publicados
```
