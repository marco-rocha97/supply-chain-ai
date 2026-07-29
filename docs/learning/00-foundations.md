# Módulo 0 — Fundamentos

**Projeto:** nenhum — este módulo precede o P1
**Período:** 28 jul – 10 ago 2026 (Fase 0)
**Fontes ★ do módulo:** `CM` cap. 1–3 · `ASCM-SCOR` · `FPP3` cap. 1

> Esqueleto gerado a partir de `_template.md`. **O conteúdo é seu, e só seu** —
> os campos abaixo estão vazios de propósito. Apague este aviso quando começar.
>
> Ordem sugerida: a planilha de grain e a Porta 2 você fecha com o que já está na
> máquina; os conceitos de SCOR e demanda vs. vendas exigem leitura antes.

---

## Porta 1 — Conceitos (antes de qualquer código)

> Com as suas palavras. Sem copiar, sem colar, sem gerar.

### Vocabulário SCOR (plan / source / make / deliver / return)

**O que é:**

**Que problema resolve:**

**Quando quebra:**
<!-- condições de falha. Se você não consegue nomear nenhuma, não entendeu ainda. -->

**Critério do currículo — "você entende quando consegue…":**
<!-- enquadrar qualquer projeto do backlog como um processo SCOR, e usar as
     palavras que um diretor já usa. Faça isso aqui: pegue os 8 projetos do
     ROADMAP e diga em qual processo cada um cai. -->

**Fonte lida:** `<chave>`, <capítulo/seção>

---

### Demanda vs. vendas

**O que é:**

**Que problema resolve:**

**Quando quebra:**

**Critério do currículo — "você entende quando consegue…":**
<!-- explicar por que dado de venda é demanda *censurada*, e o que isso faz com
     um forecast treinado em cima dele. O M5 é dado de venda — então isso é uma
     limitação do P1, não teoria. -->

**Fonte lida:** `<chave>`, <capítulo/seção>

---

### Leitura de dicionário de dados (grain)

**O que é:**

**Que problema resolve:**

**Quando quebra:**

**Critério do currículo — "você entende quando consegue…":**
<!-- ler o schema de um dataset e dizer qual é o grain de cada tabela ANTES de
     escrever código. A planilha abaixo é onde isso é respondido. -->

**Fonte lida:** `<chave>`, <capítulo/seção>

#### Planilha de grain

Rode antes de preencher:

```bash
uv run python scripts/inspect_schema.py data/olist
uv run python scripts/inspect_schema.py data/m5
```

Para cada tabela: **uma linha aqui representa o quê?** Não é o nome da tabela em
outras palavras — é a combinação de colunas que identifica uma linha, e a decisão
de negócio que essa escolha esconde.

| Tabela | Uma linha é… | Chave (colunas) | Como se liga às outras |
|---|---|---|---|
| `olist_orders_dataset` |  |  |  |
| `olist_order_items_dataset` |  |  |  |
| `olist_order_payments_dataset` |  |  |  |
| `olist_order_reviews_dataset` |  |  |  |
| `olist_customers_dataset` |  |  |  |
| `olist_sellers_dataset` |  |  |  |
| `olist_products_dataset` |  |  |  |
| `olist_geolocation_dataset` |  |  |  |
| `product_category_name_translation` |  |  |  |
| `calendar` (M5) |  |  |  |
| `sales_train_validation` (M5) |  |  |  |
| `sales_train_evaluation` (M5) |  |  |  |
| `sell_prices` (M5) |  |  |  |
| `sample_submission` (M5) |  |  |  |

**O que não fecha:**
<!-- Onde o grain de uma tabela não bate com o da outra, e o que você vai ter que
     decidir por causa disso. Se você não achou nenhum caso, olhe de novo. -->

---

### Reprodutibilidade

**O que é:**

**Que problema resolve:**

**Quando quebra:**

**Critério do currículo — "você entende quando consegue…":**
<!-- explicar por que `data/` é gitignored e o que `data/README.md` precisa
     conter. Você viveu os dois lados disso em 29 jul: a regra do .gitignore que
     quase deixou o README de fora, e a cláusula §7.B do M5. -->

**Fonte lida:** `<chave>`, <capítulo/seção>

---

## Porta 2 — Log de decisões

> As decisões da Fase 0 já estão registradas em `ROADMAP.md` → "Decisions taken".
> Aqui você registra as **suas**, incluindo as que discordam das que já estão lá.

| Escolha | Razão | Rejeitei | O que me faria mudar de ideia |
|---|---|---|---|
|  |  |  |  |

<!-- a última coluna é a que importa. Decisão sem condição de reversão é opinião. -->

---

## Porta 3 — Fechamento

### Passo Feynman

<!-- Explique para alguém não-técnico o que é o "grain" de uma tabela e por que
     errar isso estraga o resto. Sem jargão. Vira rascunho de post. -->

### O que eu entendi de verdade

### O que eu usei mas ainda não entendo

<!-- OBRIGATÓRIO. Nunca vazio. Vira backlog do Módulo 1. -->

---

## Porta 4 — Revisão

> Preencher na revisão a cada 3 módulos — ou seja, junto do Módulo 3 (out 2026).

**Data da revisão:**

**O que eu escrevi aqui e estava errado:**

**Correção:**
