import json

def carregar_historico(caminho_historico:str) -> list[dict]:
    try:
        with open(caminho_historico, 'r', encoding='utf-8') as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def salvar_historico(caminho_historico, historico):
    with open(caminho_historico, 'w', encoding='utf-8') as arquivo:
        json.dump(historico, arquivo, ensure_ascii=False, indent=4)

def registrar_interacao(caminho_historico, pergunta, resposta):
    historico = carregar_historico(caminho_historico)

    interacao = {
        'pergunta' : pergunta,
        'resposta' : resposta,
        'encontrou_resposta' : resposta is not None #teste boleano
    }

    historico.append(interacao)
    salvar_historico(caminho_historico, historico)
