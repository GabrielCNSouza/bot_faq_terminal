# Bot de FAQ em Terminal

Projeto criado durante a trilha de estudos de IA com Python.

## Objetivo

Criar um bot simples de FAQ que roda no terminal, lê perguntas e respostas de um arquivo JSON e registra o histórico das interações.

## Funcionalidades

- Lê perguntas e respostas de `data/faq.json`
- Responde perguntas cadastradas
- Informa quando não encontra resposta
- Salva histórico em `data/historico.json`
- Usa organização em módulos
- Usa orientação a objetos com `FaqItem` e `FaqRepository`

## Estrutura do projeto

```text
bot_faq_terminal/
├── main.py
├── data/
│   ├── faq.json
│   └── historico.json
├── models/
│   └── faq_item.py
└── services/
    ├── faq_repository.py
    ├── faq_service.py
    └── historico_service.py
```

## Como executar
python main.py

## Tecnologias usadas
Python
JSON
Git
