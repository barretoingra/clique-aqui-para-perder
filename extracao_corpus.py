# -*- coding: utf-8 -*-
"""
Clique Aqui Para Perder — Extracção do corpus do Arquivo.pt
============================================================
Método: 200 palavras-chave × 13 anos (2000–2012) = 2.600 consultas
Granularidade: anual uniforme (uma consulta por keyword por ano)
Resultados por consulta: 25 (máximo da API)
Máximo teórico de dados brutos: 65.000 entradas

Executar no Google Colab:
  1. Colar este script numa célula
  2. Correr (play)
  3. O ficheiro arquivo_200kw_anual.csv é descarregado automaticamente no fim
"""

import requests
import csv
import time
import re
from google.colab import files

# ── CONFIGURAÇÃO ──────────────────────────────────────────────────────────────
OUTPUT_FILE   = "arquivo_200kw_anual.csv"
MAX_ITEMS     = 25       # máximo permitido pela API por consulta
DELAY         = 1.2      # segundos entre consultas (evita sobrecarga da API)
ANOS          = list(range(2000, 2013))   # 2000 a 2012 inclusive

# ── 200 PALAVRAS-CHAVE CONFIRMADAS ───────────────────────────────────────────
KEYWORDS = [
    "phishing",
    "pesca de dados",
    "roubo de identidade",
    "roubo de palavra-passe",
    "password roubada",
    "spam correio electrónico",
    "spam e-mail",
    "mensagem não solicitada",
    "phishing banca online",
    "burla cartão crédito internet",
    "vírus informático",
    "cavalo de Tróia",
    "programa espião",
    "piratas informáticos",
    "ciberpirata",
    "eMule vírus",
    "trojan",
    "vírus de computador",
    "vidente internet",
    "magia de amor",
    "alerta falso vírus",
    "burla",
    "fraude 419",
    "scam",
    "burla online",
    "extorsão por e-mail",
    "dinheiro fácil internet",
    "enriquecimento rápido internet",
    "pirâmide de Ponzi",
    "emprego falso internet",
    "burla informática",
    "cartas da Nigéria",
    "fraude online",
    "cibercrime",
    "ciberataque Portugal",
    "ANACOM burla SMS",
    "paypal fraude",
    "burla multibanco internet",
    "ransomware computador bloqueado",
    "worm propagação rede",
    "prémio falso e-mail",
    "burla OLX",
    "burla Custo Justo vendedor falso",
    "SMS valor acrescentado burla",
    "leilão online fraude",
    "cheque falso compra internet",
    "lei cibercrime Portugal",
    "alerta DECO burla internet",
    "fraude informática Portugal",
    "vigarice pela internet",
    "phishing homebanking",
    "phishing banco online",
    "e-mail falso banco",
    "correio electrónico falso banco",
    "confirmação dados bancários email",
    "e-mail suspeito estranho",
    "roubo conta online",
    "roubo conta Hi5",
    "roubaram conta Facebook",
    "roubo conta jogos online",
    "falsificação identidade digital",
    "roubo dados cartão multibanco",
    "clonagem cartão multibanco",
    "phishing Caixa Geral Depósitos",
    "phishing BCP Millennium",
    "phishing BPI banco",
    "phishing BES banco",
    "vírus correio electrónico",
    "vírus e-mail",
    "ficheiro suspeito descarregar",
    "ficheiro suspeito download",
    "ficheiro executável malicioso",
    "programa malicioso instalar",
    "software pirata vírus",
    "adware programa publicidade",
    "vírus partilha ficheiros",
    "Kazaa vírus ficheiro",
    "vírus MSN",
    "vírus IRC",
    "programa executável vírus .exe",
    "programa acesso remoto não autorizado",
    "magias de amor infalíveis",
    "ajuda espiritual urgente",
    "aviso falso programa malicioso",
    "anúncio falso portal SAPO",
    "cadeia mensagens reencaminhar",
    "corrente correio electrónico",
    "pop-up falso ligue número",
    "curandeiro online pagamento",
    "cartomante internet burla",
    "corrente felicidade reencaminhar",
    "boato falso internet Portugal",
    "informação falsa partilhada e-mail",
    "príncipe nigeriano herança",
    "herança milionária e-mail",
    "herança milionária correio electrónico",
    "conto do vigário internet",
    "engenharia social internet",
    "manipulação psicológica burla",
    "falso funcionário banco contacto",
    "falso suporte técnico Microsoft",
    "telefonema falso autoridade",
    "e-mail falso autoridade fiscal",
    "burla Hi5 perfil falso",
    "perfil falso redes sociais",
    "identidade falsa internet burla",
    "extorsão por ligação telefónica",
    "burla confiança internet",
    "esquema em pirâmide financeira",
    "esquema em pirâmide internet",
    "lotaria falsa correio electrónico",
    "lotaria burla",
    "anúncio emprego falso SAPO",
    "rendimentos aliciantes internet",
    "investimento em linha fraude",
    "cobrança indevida registo site",
    "encomenda não entregue loja online",
    "leilão falso internet",
    "produto falso compra internet",
    "loja online falsa Portugal",
    "pagar adiantado receber nunca",
    "número especial SMS cobrado",
    "cheque sem cobertura venda online",
    "desconto falso compra online",
    "afiliação marketing multinível internet",
    "esquema engano internet",
    "burla pela internet denúncia",
    "segurança informática internet",
    "golpe internet portugueses",
    "ataque informático Portugal",
    "alerta segurança informática banco",
    "fórum burla internet Portugal",
    "notícia burla internet jornal",
    "burla electrónica denúncia",
    "proteger computador vírus internet",
    "segurança palavra-passe conta",
    "esquema fraude sítio internet",
    "eMule ficheiro infectado vírus descarregar",
    "computador bloqueado pedido de resgate",
    "keylogger roubo dados",
    "burla com cartões de crédito",
    "prémio telemóvel falso e-mail",
    "ganhou viagem grátis formulário",
    "trabalho casa internet ganhar dinheiro",
    "rendimentos aliciantes trabalho online",
    "concurso falso internet prémio",
    "emprego fictício recrutamento em linha",
    "confirmação dados bancários correio electrónico",
    "sítio falso Millennium BCP",
    "sítio falso Caixa Geral Depósitos",
    "página falsa Millennium BCP",
    "página falsa CGD",
    "recebi e-mail pedir dados banco",
    "ligação falsa banco preencher dados",
    "link falso banco dados pessoais",
    "roubaram a minha password conta",
    "não consigo entrar Hi5 roubaram",
    "acesso indevido conta bancária",
    "transferência bancária não autorizada",
    "dados bancários roubados internet",
    "formulário dados pessoais suspeito",
    "preencher formulário dados suspeito",
    "abri ficheiro computador infectado",
    "descarreguei programa tenho vírus",
    "vigaristas instalam programa roubar dados",
    "roubo conta streaming filmes",
    "crack jogo com vírus embutido",
    "vírus partilha ficheiros peer-to-peer",
    "ajuda espiritual pagamento adiantado",
    "envie a dez pessoas boa sorte",
    "paguei vidente internet foi mentira",
    "promessa solução problemas amorosos dinheiro",
    "vidente grátis depois paga",
    "mensagem boa sorte reenviar",
    "recebi e-mail herança transferência",
    "conheci pessoa internet pediu dinheiro",
    "recebi e-mail PSP cometi crime",
    "fingir ser PSP internet",
    "falsa autoridade judicial e-mail",
    "notificação falsa PSP GNR finanças",
    "namorado online pediu dinheiro",
    "conheci pessoa chat pediu dinheiro",
    "engano correio electrónico institucional",
    "burla contacto inicial internet encontro presencial",
    "vendi OLX recebi cheque sem fundos",
    "esquema cão venda falsa internet",
    "registei sítio estão a cobrar não autorizei",
    "recebi SMS ganhei prémio número desconhecido",
    "como ganhar dinheiro casa internet",
    "comprei sítio internet não recebi encomenda",
    "trabalho digitação casa pago",
    "ganhe dinheiro responder inquéritos",
    "prémio falso SMS resgatar",
    "fui vítima burla internet",
    "como denunciar burla internet autoridades",
    "burla na internet o que fazer",
    "levantamento não autorizado conta banco internet",
    "crime organizado internet Portugal",
    "denúncia burla informática polícia",
    "vítima burla internet como recuperar",
]

assert len(KEYWORDS) == 200, f"Esperadas 200 keywords, encontradas {len(KEYWORDS)}"
print(f"Keywords confirmadas: {len(KEYWORDS)}")
print(f"Anos: {ANOS[0]}–{ANOS[-1]} ({len(ANOS)} anos)")
print(f"Total de consultas previstas: {len(KEYWORDS) * len(ANOS)}")
print(f"Máximo teórico de dados brutos: {len(KEYWORDS) * len(ANOS) * MAX_ITEMS:,}")
print("─" * 60)

# ── FUNÇÕES ───────────────────────────────────────────────────────────────────

def limpar_html(texto):
    """Remove tags HTML e entidades básicas do texto."""
    if not texto:
        return ""
    texto = re.sub(r'<[^>]+>', ' ', texto)
    texto = re.sub(r'&amp;',  '&',  texto)
    texto = re.sub(r'&lt;',   '<',  texto)
    texto = re.sub(r'&gt;',   '>',  texto)
    texto = re.sub(r'&nbsp;', ' ',  texto)
    texto = re.sub(r'&[a-z]+;', '', texto)
    texto = re.sub(r'\s+', ' ', texto)
    return texto.strip()


def consultar_api(keyword, ano):
    """
    Faz uma consulta à API do Arquivo.pt.
    Retorna lista de itens ou lista vazia em caso de erro.
    """
    url = "https://arquivo.pt/textsearch"
    params = {
        "q":          keyword,
        "from":       f"{ano}0101",
        "to":         f"{ano}1231",
        "maxItems":   MAX_ITEMS,
        "prettyPrint": False,
    }
    try:
        r = requests.get(url, params=params, timeout=30)
        r.raise_for_status()
        return r.json().get("response_items", [])
    except Exception as e:
        return []


def processar_item(item, keyword, ano):
    """
    Converte um item da API num dicionário de registo.
    Retorna None se o item não tiver URL válido.
    """
    url_orig = item.get("originalURL", "").strip()
    if not url_orig:
        return None

    url_arq  = item.get("linkToArchive", "").strip()
    titulo   = limpar_html(item.get("title",   ""))[:120]
    excerto  = limpar_html(item.get("snippet", ""))[:400]
    tstamp   = item.get("tstamp", "")
    dominio  = ""
    try:
        dominio = url_orig.split("/")[2]
    except Exception:
        pass

    return {
        "keyword":     keyword,
        "ano":         ano,
        "titulo":      titulo,
        "excerto":     excerto,
        "url_arquivo": url_arq,
        "url_original": url_orig,
        "dominio":     dominio,
        "dominio_pt":  "sim" if dominio.endswith(".pt") else "não",
        "data_captura": tstamp,
    }


# ── EXTRACÇÃO PRINCIPAL ───────────────────────────────────────────────────────

CAMPOS = [
    "keyword", "ano", "titulo", "excerto",
    "url_arquivo", "url_original", "dominio", "dominio_pt", "data_captura"
]

# Abre o CSV imediatamente — grava linha a linha (não perde dados se o Colab cair)
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=CAMPOS, quoting=csv.QUOTE_ALL)
    writer.writeheader()

total_consultas  = 0
total_registos   = 0
total_erros      = 0
urls_vistas      = set()

for kw_idx, keyword in enumerate(KEYWORDS):
    registos_kw = 0

    for ano in ANOS:
        total_consultas += 1
        itens = consultar_api(keyword, ano)

        novos = []
        for item in itens:
            reg = processar_item(item, keyword, ano)
            if reg is None:
                continue
            if reg["url_original"] in urls_vistas:
                continue
            urls_vistas.add(reg["url_original"])
            novos.append(reg)

        # Gravar imediatamente no CSV
        if novos:
            with open(OUTPUT_FILE, "a", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=CAMPOS, quoting=csv.QUOTE_ALL)
                writer.writerows(novos)
            total_registos += len(novos)
            registos_kw    += len(novos)

        time.sleep(DELAY)

    # Progresso por keyword
    pct = round((kw_idx + 1) / len(KEYWORDS) * 100)
    print(f"  [{pct:3d}%] {keyword[:45]:<45} → {registos_kw} registos")

# ── SUMÁRIO FINAL ─────────────────────────────────────────────────────────────

print()
print("═" * 60)
print(f"EXTRACÇÃO CONCLUÍDA")
print(f"  Consultas feitas:     {total_consultas}")
print(f"  Registos brutos:      {total_registos}")
print(f"  URLs únicas:          {len(urls_vistas)}")
print(f"  Ficheiro:             {OUTPUT_FILE}")
print("═" * 60)

# ── DOWNLOAD AUTOMÁTICO ───────────────────────────────────────────────────────
files.download(OUTPUT_FILE)