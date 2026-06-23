"""
Fallback: busca metadados do medicamento na API pública da ANVISA
quando não está na base local.
"""
import requests
import urllib.parse


def buscar_info_remedio(nome_remedio: str) -> str:
    try:
        nome_encoded = urllib.parse.quote(nome_remedio)
        url = (
            "https://consultas.anvisa.gov.br/api/bula/fila/"
            f"?count=3&filter%5BnomeProduto%5D={nome_encoded}"
        )
        headers = {"User-Agent": "Mozilla/5.0", "Accept": "application/json"}
        resp = requests.get(url, headers=headers, timeout=8)
        if resp.status_code != 200:
            return ""

        lista = resp.json().get("content", [])
        if not lista:
            return ""

        infos = []
        for item in lista[:2]:
            partes = [
                f"Medicamento: {item.get('nomeProduto', '')}",
                f"Princípio ativo: {item.get('principioAtivo', '')}",
                f"Fabricante: {item.get('nomeDetentor', '')}",
                f"Apresentação: {item.get('descricaoApresentacao', '')}",
            ]
            infos.append("\n".join(p for p in partes if p.split(": ")[1]))

        return "\n\n".join(infos)
    except Exception:
        return ""
