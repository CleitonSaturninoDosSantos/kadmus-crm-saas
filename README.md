# CRM Kadmus

**Arquitetura de produto · SaaS multi-tenant**

[Cleiton Saturnino dos Santos](https://github.com/CleitonSaturninoDosSantos) · [Simulação interativa](https://cleitonsaturninodossantos.github.io/#saas) · [English](#english)

## Como duas operações comerciais podem usar o mesmo CRM sem compartilhar suas carteiras?

Desenhei o CRM para equipes que acompanham contatos, responsáveis e etapas de negociação. Cada organização precisa consultar sua carteira e preservar o histórico dos atendimentos sem misturar registros de outras operações.

### Minha contribuição

Estruturei a arquitetura de um CRM SaaS multi-tenant para gestão de leads. O desenho considera uma interface em JavaScript, uma API REST em Java com Spring Boot e autenticação com JWT. O repositório apresenta a arquitetura conceitual e cenários de validação. O código-fonte completo do produto não faz parte desta publicação.

### Como a solução funciona

```mermaid
flowchart LR
 A[Interface JavaScript] --> B[API REST em Spring Boot]
 B --> C[Validar identidade e organização]
 C --> D{Acesso permitido?}
 D -->|Sim| E[Consultar carteira da organização]
 D -->|Não| F[Recusar operação]
```

O modelo separa a identidade da pessoa, a organização à qual pertence e o responsável pelo lead. A API deve verificar o vínculo do usuário com a organização antes de consultar ou alterar registros. A mesma regra precisa valer para listagens, relatórios e exportações.

### Como eu validaria

Criaria duas organizações fictícias, cada uma com um contato de mesmo número. Ao consultar esse número, cada equipe deve receber apenas o registro da própria carteira. Um usuário sem vínculo deve ter a consulta recusada. A simulação ilustra os resultados esperados e não comprova a segurança de uma implementação.

[Explorar três cenários com dados simulados](https://cleitonsaturninodossantos.github.io/#saas) · [Código da demonstração](https://github.com/CleitonSaturninoDosSantos/cleitonsaturninodossantos.github.io/blob/main/index.html)

## English

**Multi-tenant CRM · Product architecture**

I designed a CRM architecture for separate sales organizations using a shared application. The proposed stack includes JavaScript, Java, Spring Boot, REST and JWT. This case study illustrates tenant boundaries with fictional examples. It does not include a production backend.

[Try the interactive example](https://cleitonsaturninodossantos.github.io/?lang=en#saas) · [All five projects](https://github.com/CleitonSaturninoDosSantos) · [LinkedIn](https://www.linkedin.com/in/cleitonsaturnino/)
