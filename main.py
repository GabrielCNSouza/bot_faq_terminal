from services.faq_repository import FaqRepository
from services.historico_service import registrar_interacao

PREFIXO_USER = 'Você: '
PREFIXO_BOT = 'Bot: '
PREFIXO_SISTEM = 'Sistema: '

def mensagem_inicial() -> None:
    print('------------ FAQ DA EMPRESA ------------')

    print('faça uma pergunta! ou digite "sair" para sair') 

def main_loop() -> None:
    
    faq_repo = FaqRepository('data/faq.json')
    faq_repo.carregar()

    mensagem_inicial()
    
    while True:

        pergunta_user = input(PREFIXO_USER)

        if pergunta_user.strip().lower() == 'sair':
            print(PREFIXO_SISTEM + 'até logo!')
            break

        resposta_faq = faq_repo.localizar_resposta(pergunta_user)

        registrar_interacao(
            caminho_historico='data/historico.json',
            pergunta=pergunta_user,
            resposta=resposta_faq
        )

        if resposta_faq:
            print(PREFIXO_BOT + resposta_faq)
        else:
            print(PREFIXO_SISTEM + 'resposta não existe ainda')
        

if __name__ == '__main__':
    main_loop()

