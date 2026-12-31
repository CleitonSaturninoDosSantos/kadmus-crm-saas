# Plano de validação — CRM Kadmus SaaS

**Status:** critérios de aceitação propostos para uma futura implementação. Não há testes de backend executados neste repositório.

## Matriz de isolamento

| ID | Cenário | Resultado esperado |
| --- | --- | --- |
| TEN-01 | Usuário A consulta lead 42 da organização A. | Retornar somente A/42. |
| TEN-02 | Usuário B consulta lead 42 da organização B. | Retornar somente B/42. |
| TEN-03 | Usuário A tenta consultar A/42 usando contexto da organização B. | Negar ou retornar não encontrado, sem revelar existência de registro alheio. |
| TEN-04 | Usuário A tenta alterar, excluir ou exportar lead de B. | Operação negada e evento de segurança registrado. |
| TEN-05 | JWT expirado, assinatura inválida ou audiência incorreta. | Rejeitar autenticação. |
| TEN-06 | Usuário sem membership ativo. | Negar acesso antes de consultar dados. |
| TEN-07 | Membership removido durante a sessão. | Próxima operação protegida deve refletir a revogação conforme política de cache. |
| TEN-08 | Busca, relatório e job assíncrono. | Todos respeitam o tenant de origem. |

## Testes de API necessários

- Testes unitários de resolução de tenant e autorização.
- Testes de integração com duas organizações e IDs de lead coincidentes.
- Testes negativos para leitura, escrita, exclusão, busca e exportação cross-tenant.
- Testes de concorrência para evitar associação de atividade ao tenant errado.
- Testes de auditoria para confirmar que logs não incluem JWT ou payload pessoal.
- Testes de migração e constraints para preservar a chave composta.

## Critérios de aceite

- Nenhum endpoint confia exclusivamente no tenant enviado pelo cliente.
- Todos os caminhos de acesso aos dados aplicam escopo de tenant.
- Os testes cross-tenant passam para leitura e mutações.
- O usuário sem vínculo não consegue inferir registros de outra organização.
- O comportamento de revogação de membership está documentado e testado.

## Evidência disponível e pendências

Além da simulação no portfólio, [testes locais em Python](../test_consulta.py) cobrem leitura e revogação em memória (TEN-01, 02, 03, 06 e 07). A identidade é uma entrada controlada do teste. Autenticação, persistência e isolamento na API permanecem pendentes. Para afirmar isolamento seguro, será necessário implementar a API e demonstrar testes de integração com tenants separados. Até lá, este projeto deve ser apresentado como **arquitetura conceitual**, não como SaaS implementado.
