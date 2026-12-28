# CRM Kadmus

**Arquitetura de produto · SaaS multi-tenant**

[Cleiton Saturnino dos Santos](https://github.com/CleitonSaturninoDosSantos) · [Simulação interativa](https://cleitonsaturninodossantos.github.io/#saas) · [English](#english)

## Como duas operações comerciais podem usar o mesmo CRM sem compartilhar suas carteiras?

Desenhei a arquitetura do CRM Kadmus para equipes de vendas que precisam acompanhar contatos, responsáveis e negociações em uma aplicação compartilhada. Meu principal desafio foi definir como cada organização poderia consultar apenas a própria carteira.

### Minha contribuição

Propus uma interface em JavaScript e uma API REST em Java com Spring Boot. No desenho, uso JWT para autenticação e trato a autorização de acesso a cada carteira como uma decisão separada. Aqui apresento o modelo conceitual e os cenários de validação. O código completo do produto não está publicado neste repositório.

### Como separei as carteiras

```mermaid
flowchart LR
 A[Interface JavaScript] --> B[API REST em Spring Boot]
 B --> C[Validar identidade e organização]
 C --> D{Acesso permitido?}
 D -->|Sim| E[Consultar carteira da organização]
 D -->|Não| F[Recusar operação]
```

Separei três informações no modelo — a identidade do usuário, a organização à qual ele pertence e o responsável pelo contato. Na API, eu verificaria o vínculo com a organização antes de consultar ou alterar um registro. Aplicaria a mesma regra às listagens, aos relatórios e às exportações.

### Como eu validaria

Na demonstração, usei duas carteiras fictícias com um contato de número 42 em cada uma. Espero que a equipe A veja apenas A/42 e a equipe B veja apenas B/42. Para um usuário sem vínculo, espero que a consulta seja recusada. Para validar o isolamento em uma implementação real, eu repetiria esses testes diretamente na API.

[Explorar três cenários com dados simulados](https://cleitonsaturninodossantos.github.io/#saas) · [Código da demonstração](https://github.com/CleitonSaturninoDosSantos/cleitonsaturninodossantos.github.io/blob/main/index.html)

## English

**Multi-tenant CRM · Product architecture**

I designed a shared CRM for sales teams that need separate customer records. I proposed a JavaScript interface and a Java Spring Boot REST API. I use two fictional contacts with the same ID to explain how access should depend on organization membership. This design study does not include a production backend.

[Try the interactive example](https://cleitonsaturninodossantos.github.io/?lang=en#saas) · [All five projects](https://github.com/CleitonSaturninoDosSantos) · [LinkedIn](https://www.linkedin.com/in/cleitonsaturnino/)
