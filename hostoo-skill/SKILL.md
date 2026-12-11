---
name: hostoo-skill
description: Orienta consultas e diagnósticos de hospedagem no painel Hostoo, com verificação do domínio, acesso seguro e confirmação antes de mudanças.
---

# Hostoo: consultar e gerenciar hospedagens

Use quando pedirem para consultar uma hospedagem, investigar site ou e-mail, localizar DNS ou SSL, conferir créditos ou orientar suporte na Hostoo. O painel é https://app.hostoo.io/. Esta skill é um guia de operação: não concede acesso, não guarda credenciais e não fornece automação de login.

## Antes de abrir uma hospedagem

1. Identifique o pedido, o domínio exato e o ambiente (produção ou desenvolvimento). No painel, pesquise em **Hospedagens** pelo domínio. Se aparecerem nomes parecidos, confira a correspondência completa; se ainda houver dúvida, pergunte.
2. Abra o **Resumo** da hospedagem correta. Confira status, plano e indicadores de CPU, RAM e disco. Use os gráficos de consumo quando a pergunta for sobre recursos. Não conclua que um site está fora do ar só por um indicador isolado.
3. Leia apenas o que for necessário. Se estiver orientando sem navegador, diga que não fez a consulta ao vivo. Não use exemplos como se fossem dados da conta.

## Mapa do painel

| O que consultar | Caminho e cuidados |
| --- | --- |
| Status, plano e consumo | **Hospedagens → domínio → Resumo**. Mostra status, plano, recursos e gráficos. |
| DNS e domínio | Dentro da hospedagem, **Domínio → Servidores DNS**. O menu geral **Domínios** lista os domínios gerenciados. Confirme quem hospeda o DNS autoritativo antes de sugerir alterações; não confunda a hospedagem do site com o provedor da zona. |
| HTTPS e PHP | No topo do **Resumo**, use o indicador **HTTPS** para localizar SSL e o indicador de versão do **PHP** para localizar configurações. Ler a versão não autoriza trocá-la. |
| Arquivos | **Arquivos → Gerenciador de Arquivos**. Para diagnóstico, comece pela estrutura e pelos metadados; não abra arquivos com segredos sem necessidade e não edite nem exclua por padrão. |
| Bancos | **Banco de Dados** lista as bases, a versão e a seção de acesso remoto MySQL. Não revele credenciais nem habilite acesso remoto para testar. |
| E-mail | **E-mail → Contas de E-mail / Encaminhadores**. Identifique a caixa ou regra correta sem abrir mensagens. |
| WordPress, migração e suporte | Os atalhos gerais **WordPress**, **Migração** e **Suporte → Tickets de Suporte** são os pontos de entrada. O resumo pode mostrar o estado do acelerador do WordPress. Não acione migração, aceleração nem abra ticket só para verificar. |
| Créditos | Veja **Créditos** ou o saldo e a estimativa no cabeçalho. Registre a data e a hora da consulta. A estimativa é do painel, não uma garantia. Sinalize risco de suspensão quando o painel o exibir; não faça recarga sem autorização específica. |
| Compartilhar acesso | **Acessos → Compartilhamento de Acesso → Adicionar usuário**. Se for necessário delegar, confira as permissões disponíveis e prefira acesso limitado à hospedagem e ao trabalho solicitado. Não envie convite sem autorização. |

As abas **Aplicativos** e **Configurações** foram localizadas, mas não tiveram o conteúdo interno validado. A opção de restaurar hospedagens excluídas apareceu no painel; não foram testados backups, restaurações nem seus prazos de retenção. Confira esses fluxos ao vivo antes de orientar uma execução.

## Sessão e credenciais

- Reuse a sessão autenticada apenas no navegador autorizado. Confirme o domínio do painel e se a conta correta está aberta antes de consultar.
- Se a sessão expirar, use o formulário privado de login, quando disponível. O titular preenche as credenciais ou usa o gerenciador de senhas. Se o formulário oferecer salvar o login, a escolha é dele. Sessão ativa não prova que a senha foi salva.
- Nunca peça senhas pelo chat, copie credenciais, registre tokens ou cookies ou coloque dados de clientes em commits, notas públicas ou capturas compartilhadas. Não contorne verificação nem amplie permissões para concluir uma consulta.

## Mudanças e devolutiva

- Por padrão, opere em consulta. Para mudanças com impacto, confirme escopo, domínio e ação específica antes de alterar DNS, SSL, PHP, arquivos, banco, caixas de e-mail, plano, permissões ou restauração. Não suspenda, exclua, recarregue ou envie comunicações sem autorização específica. Antes de mexer em produção, identifique como verificar o resultado e como voltar atrás.
- Informe o domínio, a tela consultada, o que foi confirmado e o que falta. Em caso de bloqueio, descreva o erro observado e não invente a condição da hospedagem.
