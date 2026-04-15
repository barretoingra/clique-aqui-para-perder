# Clique Aqui Para Perder

**Arquivo digital de burlas, esquemas e fraudes que circularam na internet portuguesa entre 2000 e 2012.**

Candidatura ao Prémio Arquivo.pt 2026 · Autora: Ingra Barreto

🌐 [cliqueaquiparaperder.pt](https://cliqueaquiparaperder.pt)

---

## O que é

*Clique Aqui Para Perder* recupera os vestígios de um Portugal em transição para o digital, as burlas, os esquemas e as fraudes que circularam na internet portuguesa entre 2000 e 2012, quando ninguém as catalogou. O projeto divide-se em duas componentes:

- **Bestiário** — 100 casos documentados individualmente, com excerto real do Arquivo.pt, classificação taxonómica própria e contexto histórico. Cada caso tem uma identidade narrativa inspirada na tradição dos RPGs (Role-Playing Games) de mesa.

- **Observatório** — painel de dados construído a partir de 23.498 registos em domínios .pt, o universo de páginas portuguesas do corpus bruto de 32.245 registos extraídos da API pública do Arquivo.pt. Permite explorar tendências e ver como a linguagem da fraude evoluiu ao longo de 13 anos.

---

## Estrutura do repositório

```
clique-aqui-para-perder/
│
├── README.md
├── LICENSE
├── metodologia_bestiario.md        # Método detalhado de seleção dos 100 casos
│
├── dados/
│   ├── corpus_bruto_32245.csv           # Corpus bruto extraído da API (32.245 registos)
│   ├── corpus_sem_duplicados_18638.csv  # Após remoção de duplicados (18.638 registos)
│   ├── corpus_analise_1578.csv          # Após filtros e balanceamento (1.578 registos)
│   └── bestiario_100_casos.csv          # Os 100 casos validados do Bestiário
│
└── scripts/
    └── extracao_corpus.py          # Script de extração da API do Arquivo.pt
```

---

## Método de extração

| Passo | Descrição | Número |
|---|---|---|
| 1 | Palavras-chave construídas | 200 |
| 2 | Anos analisados | 13 (2000–2012) |
| 3 | Consultas à API | 2.600 |
| 4 | Máximo teórico (2.600 × 25) | 65.000 |
| 5 | Dados brutos obtidos | 32.245 |
| 6 | Remoção de duplicados (Claude Sonnet 4.6) | −13.606 |
| **7** | **Após remoção de duplicados** | **18.638** |
| 8 | Filtragem (Claude Sonnet 4.6): títulos vazios (−1.134) + excertos < 50 chars (−27) | −1.161 |
| **9** | **Após filtros de qualidade** | **17.478** |
| 10 | Balanceamento por keyword — máx. 8 (Claude Sonnet 4.6) | −15.900 |
| **11** | **Corpus para análise manual** | **1.578** |
| **12** | **100 casos validados — Bestiário** | **100** |

O método detalhado de seleção dos 100 casos, incluindo as três estratégias de validação e a justificação da amostragem intencional, está documentado em [`metodologia_bestiario.md`](metodologia_bestiario.md).

---

## Reproduzir a extração

**Requisitos:** conta Google (para Google Colab) e ligação à internet. Sem dependências locais.

1. Acede a [Google Colab](https://colab.research.google.com)
2. Cria um novo notebook
3. Cola o conteúdo de `scripts/extracao_corpus.py` numa célula
4. Executa a célula
5. O ficheiro `arquivo_200kw_anual.csv` é descarregado automaticamente no fim

O script faz 2.600 consultas à [API pública do Arquivo.pt](https://arquivo.pt/api) com um intervalo de 1,2 segundos entre consultas. Tempo estimado: 55–70 minutos.

---

## Taxonomia

### Classes (5) — ordem alfabética

| # | Classe | Promessa falsa |
|---|--------|----------------|
| 1 | Construtores | "Este ficheiro é o que parece." |
| 2 | Mercadores | "Há um ganho real à sua espera." |
| 3 | Oráculos | "Sei o que o futuro reserva. Por um preço." |
| 4 | Pescadores | "É quem diz ser. Confirme aqui." |
| 5 | Príncipes | "Existe uma relação entre nós. Confie em mim." |

### Espécies (9) — ordem alfabética

Armadilha de recrutamento · Burla transacional · Charlatanismo · Esquema de investimento · Extorsão · Falso prémio · Malware · Phishing · Vishing

---

## Fonte de dados

Todos os excertos e capturas de ecrã provêm da [API pública do Arquivo.pt](https://arquivo.pt/api). O Arquivo.pt é a infraestrutura de memória da web portuguesa, mantida pela Fundação para a Ciência e a Tecnologia (FCT).

---

## Licença

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt) — uso livre com atribuição.

© 2026 Ingra Barreto · [info@cliqueaquiparaperder.pt](mailto:info@cliqueaquiparaperder.pt)
