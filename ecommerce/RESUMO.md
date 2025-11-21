# RESUMO — Estudo e Aplicação de Padrões de Projeto (Parte 2)

Este projeto implementa um mini fluxo de checkout de e-commerce utilizando
múltiplos padrões de projeto clássicos. O objetivo é demonstrar, de forma
prática, como esses padrões ajudam a organizar responsabilidades, reduzir
acoplamento e facilitar a evolução do código.

## 1) Padrões estudados e utilizados

### Strategy
- **Propósito**: encapsular algoritmos de desconto e permitir trocas em tempo
  de execução.
- **Quando usar**: quando existem várias políticas de desconto possíveis e o
  cliente não deve conhecer os detalhes de cada uma.
- **Implementação**: módulo `src/discounts`, com estratégias como
  `PercentageDiscount`, `FixedDiscount`, `ProgressiveDiscount`, `CouponDiscount`
  e `CombinedDiscount`.

### Factory Method
- **Propósito**: delegar a criação de objetos (gateways de pagamento) para um
  ponto central, evitando `if/else` espalhados.
- **Quando usar**: quando o código precisa criar famílias de objetos que
  seguem a mesma interface, mas podem variar em tipo concreto.
- **Implementação**: módulo `src/payments`, em especial a classe
  `PaymentFactory`, que instancia `PixGateway`, `CreditCardGateway` ou
  `BoletoGateway`.

### Decorator
- **Propósito**: adicionar responsabilidades ao cálculo de total (frete,
  imposto, embalagem para presente) de forma flexível e combinável.
- **Implementação**: módulo `src/checkout/totals`, com `BaseTotal` e
  decoradores `ShippingTotal`, `TaxTotal` e `GiftWrapTotal`.

### Observer
- **Propósito**: permitir que diferentes partes do sistema reajam a eventos
  de forma desacoplada, sem que o código de checkout conheça os detalhes de
  cada reação.
- **Implementação**: `EventBus` em `src/order/events.py` e handlers em
  `src/order/observers.py`, como `notify_inventory` e `notify_marketing`,
  que são disparados quando um pedido é confirmado.

### Facade
- **Propósito**: oferecer uma interface simples (`CheckoutFacade`) para um
  fluxo que envolve vários subsistemas (descontos, totais, pagamento,
  eventos).
- **Implementação**: `src/checkout/facade.py`, que coordena a aplicação do
  desconto, a composição de totais, a cobrança via gateway e a publicação de
  eventos de confirmação de pedido.

## 2) Iterações e variações exploradas

- Criação de uma estratégia combinada de desconto (`CombinedDiscount`),
  permitindo somar cupom e desconto progressivo.
- Possibilidade de adicionar novos gateways de pagamento apenas
  registrando-os na `PaymentFactory`.
- Inclusão ou remoção de responsabilidades no total (frete, impostos,
  gift wrap) encadeando ou não os decoradores correspondentes.
- Novos observers podem ser ligados ao evento `order_confirmed` sem alterar
  o código do checkout.

## 3) Comparações entre padrões

- **Strategy x Factory Method**: Strategy controla *como* algo é feito
  (algoritmo), enquanto Factory controla *como* objetos são criados.
- **Decorator x Facade**: Decorator adiciona comportamento incremental a um
  cálculo específico; Facade simplifica o uso de vários componentes juntos.
- **Observer** complementa os demais permitindo reação a eventos sem criar
  dependências fortes entre módulos.

## 4) Como executar e testar

1. Criar e ativar o ambiente virtual.
2. Executar `python main.py` na raiz do projeto.
3. Observar, no console, o fluxo completo de:
   - aplicação do desconto,
   - cálculo do total com frete, imposto e gift wrap,
   - processamento do pagamento via PIX,
   - notificações de estoque e marketing via Observer.

Esse projeto pode servir como base para expandir o domínio de e-commerce,
adicionando catálogo de produtos, múltiplos pedidos ou integração com banco
de dados, mantendo a mesma arquitetura de padrões de projeto.
