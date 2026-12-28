# Arquitetura conceitual — CRM Kadmus SaaS

**Status:** desenho de arquitetura e simulação com dados fictícios. O backend, o banco de dados e os testes de isolamento multi-tenant não estão implementados neste repositório.

## Objetivo

Permitir que várias organizações usem a mesma aplicação CRM sem compartilhar suas carteiras de leads, atividades ou informações comerciais.

## Componentes

~~~mermaid
flowchart TD
    UI[Interface JavaScript] --> API[API REST · Java / Spring Boot]
    API --> AUTH[Validar JWT]
    AUTH --> MEMBER[Resolver vínculo usuário-organização]
    MEMBER --> POLICY{Acesso permitido?}
    POLICY -->|Não| DENY[Negar sem revelar dados]
    POLICY -->|Sim| SERVICE[Serviços de aplicação]
    SERVICE --> REPO[Repositórios com escopo tenant]
    REPO --> DB[(Banco de dados · tecnologia a definir)]
    API --> AUDIT[Auditoria sem dados pessoais desnecessários]
~~~

## Invariantes de isolamento

1. A API valida assinatura, emissor, audiência e expiração do JWT.
2. A organização ativa é resolvida a partir de vínculo confiável do usuário autenticado; não se confia em um tenant_id enviado livremente pelo navegador.
3. Toda leitura, alteração, exclusão e exportação aplica o escopo da organização.
4. A mesma chave numérica pode existir em duas organizações sem identificar o mesmo registro. A identidade lógica inclui o tenant.
5. Usuário sem vínculo válido não recebe dados de nenhuma carteira.
6. A interface pode ocultar ações, mas a autorização efetiva acontece no backend.

## Modelo lógico de dados

| Entidade | Relação / regra |
| --- | --- |
| Organization | Raiz do isolamento. |
| User | Identidade autenticada; pode ter vínculo com uma ou mais organizações conforme política futura. |
| Membership | Liga usuário, organização e papel. |
| Lead | Sempre pertence a uma organização. |
| Activity | Pertence a um lead e à mesma organização. |
| Role / Permission | Define operações autorizadas dentro do tenant. |

Uma restrição única composta, como (organization_id, lead_id), e filtros de tenant no repositório ajudam a manter consistência. A escolha entre isolamento lógico por coluna, Row-Level Security ou banco/schema por tenant ainda precisa de ADR e avaliação de custo, operação e requisitos regulatórios.

## Fluxo de autorização

- Validar o JWT antes de acessar serviços de negócio.
- Resolver membership ativo e papel para a organização solicitada.
- Rejeitar a operação se o vínculo estiver ausente, suspenso ou sem permissão.
- Injetar o contexto de tenant no serviço/repositório; não propagar tenant confiado apenas no payload do cliente.
- Aplicar o mesmo controle a endpoints de exportação, busca, relatórios e tarefas assíncronas.

## Segurança operacional

- Não registrar JWTs, tokens de refresh ou dados pessoais em logs.
- Usar HTTPS, rotação de chaves e validação de claims.
- Aplicar rate limiting e validação de entrada na API.
- Registrar ator, tenant, ação e resultado sem incluir payloads sensíveis.
- Testar explicitamente tentativas de acesso cruzado entre organizações.

## Limitações e decisões em aberto

- O repositório não contém backend Spring Boot, frontend funcional ou banco de dados.
- O provedor de identidade, o banco, a estratégia de isolamento físico/lógico e o modelo de papéis ainda não foram selecionados.
- A simulação do portfólio ilustra decisões esperadas; não comprova segurança de uma API real.
