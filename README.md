[![CRM Kadmus SaaS · Cleiton Saturnino](capa.svg)](https://cleitonsaturninodossantos.github.io/#saas)

# Como separei as carteiras no desenho do CRM Kadmus


[Simulação](https://cleitonsaturninodossantos.github.io/#saas) · [Arquitetura](docs/architecture.md) · [Meu perfil](https://github.com/CleitonSaturninoDosSantos) · [English](#english)

Na área comercial, quando eu retomava uma negociação, precisava saber quem tinha atendido a pessoa, o que já havia sido conversado e qual era o próximo passo. Foi dessa rotina que tirei a ideia para o **CRM Kadmus**, um estudo de produto para equipes comerciais que acompanham leads.

Quis entender como atender duas empresas na mesma aplicação sem misturar as carteiras. Para explicar o problema, dei o número **42** a dois contatos fictícios. Um pertence à empresa A e o outro à B. Quando alguém abre a ficha 42, qual delas eu devo mostrar?

## A decisão que orientou meu desenho

Defini que a chave do contato inclui a organização. Também defini que o serviço precisa verificar o vínculo de quem consulta com a empresa escolhida. Assim, consigo usar a mesma regra para uma ficha individual, uma atualização e a exportação de uma lista.

~~~mermaid
flowchart TD
 A[Interface em JavaScript] --> B[API REST em Java e Spring Boot]
 B --> C[Verificar identidade e vínculo]
 C --> D{Operação permitida?}
 D -->|Sim| E[Buscar o contato na organização autorizada]
 D -->|Não| F[Recusar sem devolver dados]
~~~

| Componente que propus | Por que escolhi essa divisão |
| --- | --- |
| Interface em JavaScript | Quero que o vendedor consiga consultar o histórico e registrar a próxima ação na mesma tela. |
| API REST em Java com Spring Boot | Concentrei aqui as regras de leitura, alteração e exportação para aplicá-las também às integrações. |
| Autenticação com JWT e vínculo por organização | Separei a identificação do usuário da decisão sobre a carteira que ele pode consultar. |
| Modelo de dados | Relacionei usuários, organizações, vínculos e leads. Deixei a escolha do banco em aberto. |

## Como confiro o caso do contato 42

Na [simulação do meu portfólio](https://cleitonsaturninodossantos.github.io/#saas), altero apenas o contexto de quem está consultando. Mantive o número do contato igual nas três opções.

| Quem seleciono | Resposta que espero |
| --- | --- |
| Pessoa vinculada à empresa A | Vejo somente A/42. |
| Pessoa vinculada à empresa B | Vejo somente B/42. |
| Pessoa sem vínculo | Recebo 403, sem os dados de contato. |

Implementei [um modelo de consulta em memória](consulta.py) e [testes locais](test_consulta.py) com duas carteiras fictícias. Para reproduzir, execute `python3 -m unittest -v` na raiz deste repositório. A consulta verifica o vínculo antes de procurar o contato. Uma pessoa sem permissão recebe a mesma recusa para um ID existente ou ausente. Ao remover o vínculo, a próxima consulta também é recusada.

O teste que eu faria em seguida é simples de descrever. Atualizaria o telefone de A/42, abriria B/42 e conferiria se o telefone original continuou lá. Depois repetiria a conferência em uma exportação.

## Até onde avancei

Entreguei o desenho da arquitetura, as regras e uma demonstração em JavaScript com dados fictícios. No [plano de validação](docs/validation-plan.md), detalhei os testes que quero fazer quando tiver a API e o banco implementados. Ainda não executei testes de isolamento em um servidor Spring Boot.

[Código da demonstração](https://github.com/CleitonSaturninoDosSantos/cleitonsaturninodossantos.github.io/blob/main/index.html) · [LinkedIn](https://www.linkedin.com/in/cleitonsaturnino/)

## English

I designed a shared CRM for sales teams based on my own experience following up with customers. I used the same contact number in two companies to explain why I would check membership in the API. I documented a proposed JavaScript interface, a Spring Boot REST API and JWT authentication. My [browser demo](https://cleitonsaturninodossantos.github.io/?lang=en#saas) illustrates the access rules with fictional records. A local Python model tests access to the two sample records. The Spring Boot backend is still a proposal.

---

[← INPLANTA AI SDR](https://github.com/CleitonSaturninoDosSantos/inplanta-ai-sdr) · [Meu perfil](https://github.com/CleitonSaturninoDosSantos) · [AWS Cloud Labs →](https://github.com/CleitonSaturninoDosSantos/aws-cloud-labs)
