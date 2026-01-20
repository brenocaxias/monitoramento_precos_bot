# 🕵️‍♂️ Monitor de Preços com Alerta no Telegram

Um bot em Python que monitora preços de produtos em e-commerces (Mercado Livre) em tempo real e envia notificações automáticas via Telegram quando uma oferta é detectada.

## 🛠 Tecnologias Utilizadas
- **Python 3.13**
- **BeautifulSoup4** (Web Scraping e Parsing de HTML)
- **Requests** (Requisições HTTP)
- **Telegram Bot API** (Sistema de notificação)
- **Dotenv** (Gerenciamento seguro de credenciais)

## ⚙️ Funcionalidades
- [x] Monitoramento contínuo (Loop automatizado)
- [x] Bypass de User-Agent para evitar bloqueios simples
- [x] Definição de "Preço Alvo" para disparar alertas
- [x] Segurança de tokens via variáveis de ambiente (.env)

## 🚀 Como Rodar

1. Clone o repositório:
   ```bash
   git clone (https://github.com/brenocaxias/monitoramento_precos_bot)
2. Instale as dependências:
   ```bash
   pip install requests beautifulsoup4 python-dotenv
4. Configure as variáveis de ambiente: Crie um arquivo .env na raiz e adicione:
   ```bash
   TELEGRAM_TOKEN="Seu_Token_do_BotFather"
   CHAT_ID="Seu_ID_do_Telegram"
5. Personalize o alvo:
   ```bash
    No arquivo monitor_ml.py, você pode alterar:

    URL: O link do produto que deseja monitorar.

    PRECO_ALVO: O valor máximo que você está disposto a pagar.
7. Execute o bot:
   ```bash
   python monitor_ml.py
   
