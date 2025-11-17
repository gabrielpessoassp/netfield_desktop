# NetField Desktop

Ferramenta de diagnóstico de rede avançada com:

- Coleta de informações do sistema
- Testes de rede (DHCP, DNS, Gateway, Internet)
- Verificação de segurança (UPnP, portas abertas)
- Diagnóstico assistido por IA (OpenAI)
- Exportação de relatório em HTML e PDF

## Estrutura do Projeto

- `scanner/` → módulos responsáveis por testes locais e de rede
- `ai/` → módulo de diagnóstico assistido por IA
- `report/` → geração de HTML e PDF
- `main.py` → ponto de entrada

## Como usar

1. Instale dependências:
pip install -r requirements.txt

2. Configure sua API Key no arquivo `.env`:
OPENAI_API_KEY=sua_chave_aqui

3. Execute o programa:
python src/main.py


4. Os arquivos gerados:
- `relatorio.html`
- `relatorio.pdf`

## Requisitos

- Python 3.10+
- Conexão com a Internet para IA e IP público

## Futuras melhorias

- Interface gráfica (PyQt6)
- Testes VoIP e STUN
- Diagnóstico de bufferbloat
- Logs contínuos
