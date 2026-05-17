import json
from models.faq_item import FaqItem
from services.faq_service import normalizar_texto

class FaqRepository():
    def __init__(self, caminho_arquivo:str):

        self.caminho_arquivo = caminho_arquivo
        self.faq: list[FaqItem] = []

    def carregar(self) -> None:

        self.faq = [] #redefine para não criar itens duplicados

        try:
            with open(self.caminho_arquivo, 'r', encoding='utf-8') as arquivo:
                dados = json.load(arquivo)

                for item in dados:
                    try:
                        faq_item = FaqItem(
                            pergunta=item['pergunta'],
                            resposta=item['resposta']
                        )
                        self.faq.append(faq_item)

                    except KeyError:
                        print('Sistema: existe um item inválido no faq.json.')

        except FileNotFoundError:
            print('Sistema: arquivo faq.json não encontrado.')

        except json.JSONDecodeError:
            print('Sistema: arquivo faq.json formatado errado.')    
    
    def localizar_resposta(self, pergunta_user:str) -> str | None:

        pergunta_user = normalizar_texto(pergunta_user)

        for item in self.faq:
            pergunta_faq = normalizar_texto(item.pergunta)

            if pergunta_user == pergunta_faq:
                return item.resposta
            
        return None
