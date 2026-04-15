# Metodologia do Bestiário
## De 32.245 registos brutos a 100 casos paradigmáticos

**Projeto:** Clique Aqui Para Perder  
**Candidatura:** Prémio Arquivo.pt 2026  
**Autora:** Ingra Barreto · [cliqueaquiparaperder.pt](https://cliqueaquiparaperder.pt)

---

## Fase 1 — Extração sistemática via API do Arquivo.pt

A extração foi realizada através da API de texto completo do Arquivo.pt, com os seguintes parâmetros:

| Parâmetro | Valor |
|---|---|
| Palavras-chave | 200 |
| Período | 2000–2012 (13 anos) |
| Consultas totais | 200 × 13 = 2.600 |
| Resultados por consulta | 25 (limite da API) |
| Máximo teórico | 65.000 entradas |
| **Dados brutos obtidos** | **32.245 registos** |

---

## Fase 2 — Filtragem e redução automática (Claude Sonnet 4.6)

A filtragem foi realizada em três etapas sequenciais com recurso ao modelo Claude Sonnet 4.6 (Anthropic):

**2.1 Remoção de duplicados**  
Eliminação de registos com URL idêntica resultante de múltiplas palavras-chave que recuperavam o mesmo documento.  
32.245 → **18.639** (−13.606)

**2.2 Filtros de qualidade**  
Exclusão de registos com título vazio (−1.134) e excertos com menos de 50 caracteres (−27).  
18.639 → **17.478** (−1.161)

**2.3 Balanceamento por palavra-chave**  
Limitação a um máximo de 8 registos por palavra-chave para evitar sobrerrepresentação de termos com maior cobertura no arquivo.  
17.478 → **1.578** (−15.900)

---

## Fase 3 — Seleção manual dos 100 casos paradigmáticos

A redução de 1.578 para 100 obedeceu a critérios explícitos de amostragem intencional, método estabelecido em humanidades digitais quando os critérios de seleção são explícitos e verificáveis.

**Estratégia A — Validação via corpus filtrado (62 casos)**  
Seleção direta a partir dos 1.578 registos com base em quatro critérios: URL verificável no Arquivo.pt com timestamp de captura confirmado; correspondência com uma das 5 classes taxonómicas; diversidade temporal ao longo de 2000–2012; qualidade narrativa com excerto suficiente para análise.

**Estratégia B — Pesquisa avançada manual (37 casos)**  
Durante a análise dos 1.578 registos, foi identificado um problema de cobertura: plataformas dinâmicas; fóruns, blogues, classificados, não foram completamente indexadas pela API de texto completo do Arquivo.pt. As páginas existiam no arquivo com timestamp válido, mas eram inacessíveis por acesso directo devido à natureza dinâmica do seu conteúdo original.

Para colmatar esta lacuna, foi utilizada a ferramenta de pesquisa avançada nativa do Arquivo.pt, que permite buscas por expressões exatas combinadas com filtros de domínio e período temporal. Este método permitiu recuperar 37 casos paradigmáticos invisíveis à API mas legitimamente presentes no arquivo. Cada caso foi validado pelos mesmos quatro critérios da Estratégia A.

**Estratégia C — Excepção paradigmática (1 caso)**  
O Caso #58, *O Thriller de Dados*, é o único registo proveniente de um domínio não-.pt (terra.com.br). A sua inclusão justifica-se pela relevância paradigmática singular: trata-se de um alerta publicado em português sobre o vírus que explorou a morte de Michael Jackson em 2009, fenómeno que circulou pela internet portuguesa e é representativo de uma classe de ataques, malware disseminado via evento mediático. Também colhido por via manual.

---

## Expressão matemática completa

| Passo | Descrição | Número |
|---|---|---|
| 1 | Palavras-chave construídas | 200 |
| 2 | Anos analisados | 13 (2000–2012) |
| 3 | Consultas à API | 2.600 |
| 4 | Máximo teórico (2.600 × 25) | 65.000 |
| 5 | Dados brutos obtidos | 32.245 |
| 6 | Remoção de duplicados | −13.606 |
| **7** | **Após remoção de duplicados** | **18.639** |
| 8 | Filtragem (IA): títulos vazios (−1.134) + excertos < 50 chars (−27) | −1.161 |
| **9** | **Após filtros de qualidade** | **17.478** |
| 10 | Balanceamento por keyword — máx. 8 (Claude Sonnet 4.6) | −15.900 |
| **11** | **Corpus para análise manual** | **1.578** |
| **12** | **100 casos validados — Bestiário** | **100** |

```
32.245  registos brutos (2.600 consultas à API)
  ↓  −13.606  remoção de duplicados
18.639
  ↓  −1.161   filtros de qualidade (títulos vazios + excertos curtos)
17.478
  ↓  −15.900  balanceamento por keyword (máx. 8 — Claude Sonnet 4.6)
 1.578  corpus para análise manual
  ├─    62    validação via corpus filtrado
  ├─    37    pesquisa avançada manual (fóruns/blogues/classificados)
  └─     1    excepção paradigmática
100     casos paradigmáticos — Bestiário
```

**Taxas de redução:**
- Fase 1→2: 32.245 → 1.578 = 4,9% mantido
- Fase 2→3: 1.578 → 100 = 6,3% mantido
- **Total: 32.245 → 100 = 0,31% mantido**

---

## Ficheiros de dados

| Ficheiro | Descrição | Registos |
|---|---|---|
| `corpus_bruto_32245.csv` | Extração directa da API | 32.245 |
| `corpus_sem_duplicados_18638.csv` | Após remoção de duplicados | 18.638 |
| `corpus_analise_1578.csv` | Após filtros e balanceamento | 1.578 |
| `bestiario_100_casos.csv` | Casos validados do Bestiário | 100 |

---

## Licença

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt) — uso livre com atribuição.  
© 2026 Ingra Barreto
