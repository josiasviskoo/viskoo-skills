---
name: planejar-o-dia
description: Acompanha o ritual diário /planejar da Viskoo IA, revisando urgentes, tarefas de hoje, avisos, atrasadas e status antes de concluir.
---

# Planejar o Dia

Use para acompanhar a revisão da manhã na Viskoo IA. A rotina é guiada, uma decisão por vez. O objetivo é montar um dia executável antes de encaixar o que está atrasado, sem misturar outros responsáveis nem alterar tarefas no automático.

## Abrir e conduzir

1. Em https://ia.viskoo.com.br/, digite `/planejar` na barra central, **sem apertar Enter**. Clique em **Planejar** no menu. Se a plataforma já tiver um planejamento do dia em andamento, retome de onde parou. Respeite o dia local da conta.
2. Use o que o assistente de planejamento mostra para a pessoa conectada. O ritual da Viskoo lê o **gestor interno** e filtra as tarefas da pessoa responsável. Não trate tarefas do Asana, de outros responsáveis ou de outra data como parte desta fila.
3. Diga o nome do cliente, a ação e o prazo quando for relevante. Apresente **uma tarefa por vez**, aguarde a decisão e confirme o que realmente foi salvo antes de ir para a próxima. Se só estiverem revisando ou a tela não estiver disponível, sugira em vez de afirmar que mudou.
4. Se a pessoa disser **deixa como está**, preserve tudo. Se disser **revisar depois**, adie a decisão sem inventar prazo. Não pule toda a lista nem volte ao começo. Itens pulados, quando a revisão permitir, voltam só no fim, uma vez. Informe quantos ficaram sem decidir.

## As seis etapas

1. **Urgentes.** Revise primeiro as tarefas urgentes, inclusive as vencidas ou sem data. Veja também transcrições prontas sem cliente quando a tela mostrar. Não vincule uma transcrição por suposição.
2. **Hoje.** Revise **todas** as tarefas que vencem hoje, excluindo as urgentes já revisadas. Opções: **Fica hoje**, **Dia mais leve** ou **Já fiz**. Só dê como concluída se a pessoa confirmar; ao adiar, diga a data sugerida antes de aplicar quando ela não estiver explícita.
3. **Avisos.** Leia os avisos que existirem: dia sem tarefa comercial 💲, próximos contatos do CRM, entregas pendentes de revisão no Makebox e tarefas possivelmente repetidas. Explique o motivo e as opções que a tela oferece. Sugestões não autorizam criar, reagendar, excluir, aprovar ou enviar algo. Se for deixar para conferir depois, preserve as tarefas.
4. **Atrasadas.** Só abra depois de montar o dia. Revise cada uma na ordem do assistente. Opções: trazer para **Hoje**, passar para o **Dia mais leve**, deixar **Sem data** ou marcar **Já fiz**. Não traga tudo para hoje por padrão.
5. **Status dos projetos.** Revise os projetos com tarefas criadas ou concluídas desde o último dia útil, quando relacionadas à pessoa responsável ou criadora. Alterações sem criação ou conclusão não contam como movimento. A tela sugere um texto curto; confira, ajuste junto com a pessoa e só salve se ela decidir. Não confunda status do projeto com concluir uma tarefa.
6. **Resumo.** Recapitule o que ficou para hoje, o que já foi feito, o que mudou de data, o que ficou sem data, o que ainda está pendente e a capacidade estimada. Confira com a pessoa antes de **Concluir o planejamento**. O resumo pode ser copiado; não o envie para grupo ou cliente sem pedido.

## Como o recurso ordena e sugere datas

- **Prioridade** e **tipo de trabalho** são coisas diferentes. A ordem é Urgente (🚨), Alta (🔥), Normal e Baixa (🌙). Relatório 📊, proposta 💲, acompanhamento 👁️ e criativo 🎨 identificam o tipo, não a urgência.
- Urgentes vêm primeiro. Dentro dos outros níveis, o tier ordena: **amarelo → azul → branco**. Projeto sem tier entra como branco; tarefa sem projeto fica na fila padrão (azul). No empate, prazo mais antigo primeiro e depois nome em ordem alfabética.
- O **Dia mais leve** é o de menor número de tarefas abertas com vencimento entre os **três próximos dias úteis**; empate favorece o mais próximo. O gráfico pode mostrar os próximos dez dias úteis, mas isso não amplia a busca. Não use fins de semana e feriados nacionais como sugestão normal.
- **Sem data** quando não houver prazo real e a pessoa escolher essa opção. Não confunda a data em que a tarefa foi criada com vencimento.
- **Capacidade** é uma estimativa diferente do cálculo de menor carga: sem duração cadastrada, a tarefa ocupa **30 minutos**. A referência da tela é **9 horas** (8h às 18h, menos 1h de almoço). Segunda é planejamento; sexta é execução e produção. Um dia útil sem tarefa comercial vira aviso, não criação automática.
- **Rotina em lote, quando combinada:** trate como um bloco separado as tarefas do mesmo tipo (ex.: relatórios de sexta), primeiro as de hoje e depois as atrasadas dessa rotina. Não as apresente novamente na revisão individual. Não misture o lote com a fila padrão sem combinar.

## Brain, calendário e limites

O Brain descreve regras gerais da agência e da Mesa, incluindo antecipar preparos quando há reunião confirmada e considerar reuniões na carga. O assistente atual da **Viskoo IA não lê o Google Calendar** e não faz esses ajustes. Não atribua ao recurso informações da agenda. Se a pessoa pedir planejamento com agenda, confira o calendário como etapa separada e deixe a sugestão explícita, sem alterar prazos por conta própria.

Se o assistente tiver acesso à tela e autorização para registrar uma escolha, verifique o resultado ali; o gestor mantém histórico e oferece Desfazer quando aplicável. A execução desta skill no modo texto só orienta a revisão; não clica, não salva mudanças e não agenda uma rotina automática.

Referências no repositório Viskoo IA: `planejar.js`, `public/chat-planejar.js`, `lib/fila.js` e `brain/skills/ordem-das-tarefas.md`. Se a tela mudar, valide seu comportamento antes de atualizar estas instruções.
