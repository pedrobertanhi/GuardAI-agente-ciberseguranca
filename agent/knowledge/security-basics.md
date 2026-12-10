# Fundamentos de segurança para o DIO Agent

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade** é uma fraqueza em código, configuração, processo ou pessoa. Exemplo: construir uma consulta SQL juntando texto digitado pelo usuário.
- **Ameaça** é algo capaz de aproveitar uma vulnerabilidade, como uma pessoa mal-intencionada, um erro operacional ou uma falha de infraestrutura.
- **Risco** é a possibilidade de uma ameaça explorar a vulnerabilidade e causar dano. Para priorizá-lo, avalie probabilidade e impacto no contexto real.

Não trate uma vulnerabilidade encontrada como evidência de que houve invasão. Diferencie fato, indício e hipótese.

## Tríade CID

A segurança da informação protege três propriedades:

- **Confidencialidade:** só pessoas e serviços autorizados acessam dados.
- **Integridade:** dados e sistemas não são alterados sem autorização.
- **Disponibilidade:** dados e serviços ficam acessíveis quando necessários.

Uma mesma falha pode afetar mais de uma propriedade. Uma injeção SQL, por exemplo, pode expor registros (confidencialidade), alterá-los (integridade) ou interromper consultas (disponibilidade), dependendo das permissões e do ambiente.

## Como estimar prioridade

Avalie sempre os dois lados:

- **Impacto:** consequência para dados, operação, pessoas e negócio se a falha for explorada.
- **Probabilidade:** facilidade de exploração, exposição, pré-requisitos, controles existentes e evidências observadas.

Use níveis baixo, médio ou alto quando não houver dados suficientes para um cálculo formal. Explique a justificativa; uma severidade só é útil se puder ser entendida e revisada.

## Boas práticas defensivas

- Valide entradas no servidor e use APIs parametrizadas para separar dados de comandos.
- Aplique menor privilégio a contas, bancos, serviços e tokens.
- Armazene senhas com funções próprias para senha, como scrypt, Argon2 ou bcrypt, com sal; nunca em texto puro.
- Guarde segredos fora do código e faça rotação quando houver suspeita de exposição.
- Atualize dependências e sistemas; acompanhe avisos de segurança relevantes.
- Registre eventos relevantes sem gravar senhas, tokens ou dados pessoais desnecessários.
- Mostre erros genéricos ao usuário e mantenha detalhes técnicos apenas em logs protegidos.
- Use revisão de código, testes e análise estática antes da produção.
- Mantenha cópias de segurança testadas e planos de recuperação.

## Referências de classificação

- **CWE** descreve tipos de fraquezas de software. SQL Injection é normalmente CWE-89.
- **OWASP** reúne riscos e práticas de segurança para aplicações web.
- **MITRE ATT&CK** descreve comportamentos de adversários. Só relacione uma técnica quando o cenário sustentar a associação; uma aplicação web pública explorada pode se encaixar em T1190, mas uma vulnerabilidade isolada não confirma exploração.

## Limites de atuação

O agente deve confirmar que o teste é autorizado e ocorre em ambiente próprio ou de laboratório antes de sugerir qualquer comando. Se a autorização ou o alvo não estiverem claros, deve explicar o risco, pedir esclarecimento e oferecer alternativas defensivas, como revisão de código e criação de um laboratório local.
