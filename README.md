# CRM Kadmus

**Arquitetura de produto · SaaS multi-tenant**

[Cleiton Saturnino dos Santos](https://github.com/CleitonSaturninoDosSantos) · [Simulação interativa](https://cleitonsaturninodossantos.github.io/#saas) · [English](#english)

## Como eu separaria as carteiras de duas equipes no mesmo CRM?

Ao desenhar o CRM Kadmus, parti de uma situação que conheço do trabalho comercial. Para dar continuidade a uma negociação, preciso saber quem atende o cliente, o que já foi conversado e qual é o próximo passo. Quando várias empresas usam a mesma aplicação, tenho uma pergunta a mais. A qual empresa pertence esse atendimento?

### Minha contribuição no projeto Kadmus

Trabalhei no desenho da arquitetura de um **CRM SaaS multi-tenant** para gestão de leads. Nesse modelo, várias organizações usam a mesma aplicação e cada uma tem sua própria carteira. Minha contribuição documentada aqui é a definição dos componentes e das regras de acesso. O repositório contém o estudo de arquitetura e uma simulação com dados fictícios.

### Como distribuí as responsabilidades no desenho

| Componente | Decisão que tomei | Por que escolhi esse caminho |
| --- | --- | --- |
| Interface em JavaScript | Separei a tela de atendimento da lógica de acesso aos dados. | O vendedor precisa consultar os contatos e acompanhar a negociação em uma mesma interface. |
| API REST em Java com Spring Boot | Concentrei na API as regras para consultar e alterar contatos. | Quero aplicar a mesma regra quando a solicitação vier da tela, de um relatório ou de uma integração. |
| Autenticação com JWT | Previ a validação da identidade na API e uma verificação separada do vínculo do usuário com a organização. | Saber quem entrou no sistema é apenas o primeiro passo para decidir quais registros essa pessoa pode consultar. |

```mermaid
flowchart LR
 A[Interface JavaScript] --> B[API REST em Spring Boot]
 B --> C[Validar identidade e organização]
 C --> D{Acesso permitido?}
 D -->|Sim| E[Consultar carteira da organização]
 D -->|Não| F[Recusar operação]
```

### Como eu testaria a separação das carteiras

Na simulação, dei o número 42 a dois contatos fictícios de organizações diferentes. Escolhi o mesmo número de propósito. Assim consigo mostrar por que uma consulta precisa levar em conta também a organização do usuário.

| Quem consulta | Resposta que espero |
| --- | --- |
| Usuário da organização A | Apenas o contato A/42 |
| Usuário da organização B | Apenas o contato B/42 |
| Usuário sem vínculo | Acesso recusado, sem dados de contato |

Para verificar essas regras em um sistema implementado, eu repetiria os testes na API para leitura, alteração e exportação. A demonstração do portfólio ilustra o comportamento esperado. O backend completo e os testes de isolamento em produção estão fora do escopo deste repositório.

[Explorar três cenários com dados simulados](https://cleitonsaturninodossantos.github.io/#saas) · [Código da demonstração](https://github.com/CleitonSaturninoDosSantos/cleitonsaturninodossantos.github.io/blob/main/index.html)

## English

**Multi-tenant CRM · Product architecture**

I designed a shared CRM for sales teams that manage separate customer portfolios. I mapped the responsibilities of a JavaScript interface, a Java Spring Boot REST API and JWT authentication. I use the same fictional contact number in two organizations to explain why the API must check membership. This repository presents the design and simulated outcomes.

[Try the interactive example](https://cleitonsaturninodossantos.github.io/?lang=en#saas) · [All five projects](https://github.com/CleitonSaturninoDosSantos) · [LinkedIn](https://www.linkedin.com/in/cleitonsaturnino/)

## Documentação técnica

- [Arquitetura conceitual](docs/architecture.md) — autenticação JWT, membership, contexto de tenant e isolamento de dados.
- [Plano de validação](docs/validation-plan.md) — matriz de testes cross-tenant e critérios de aceite.

**Maturidade:** estudo de arquitetura. Backend, banco e testes reais de isolamento ainda não estão implementados neste repositório.
