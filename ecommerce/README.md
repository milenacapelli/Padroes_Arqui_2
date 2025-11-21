# Mini E-commerce — Padrões de Projeto (Parte 2)

Aplicação didática em Python que demonstra o uso de **Strategy, Factory Method,
Decorator, Observer e Facade** em um fluxo simples de checkout de e-commerce.

## 🚀 Como executar

```bash
python -m venv venv
# Windows: venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
python main.py
```

> O projeto depende apenas da biblioteca padrão do Python.

## 🧱 Padrões implementados

- **Strategy (Descontos)**: `src/discounts/*`
- **Factory Method (Gateways de pagamento)**: `src/payments/*`
- **Decorator (Cálculo de totais)**: `src/checkout/totals/*`
- **Observer (Eventos de pedido)**: `src/order/events.py`, `src/order/observers.py`
- **Facade (Checkout)**: `src/checkout/facade.py`

Cada padrão foi escolhido para resolver um tipo específico de acoplamento
no código, permitindo que regras de negócio sejam estendidas sem modificar
o fluxo principal do sistema.

Para detalhes conceituais e justificativas, veja o arquivo **RESUMO.md**.
