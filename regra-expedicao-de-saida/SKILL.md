---
name: regra-expedicao-de-saida
description: Regra obrigatória de expedição de saída. Todo arquivo finalizado por um agente (documento, imagem, vídeo, planilha, PDF, roteiro, relatório) vai para a pasta "saida" no Google Drive, organizada por ano, mês e semana (ex.: saida/2026/12 - Dezembro/Semana 08-14). Use sempre que for entregar, salvar, exportar ou publicar um arquivo final, mesmo que o pedido não fale em Drive.
---

# Regra de expedição de saída

Todo arquivo **finalizado** que um agente produzir é expedido para a pasta `saida` no Google Drive, dentro da pasta do
ano, do mês e da semana em que foi finalizado. Esta regra vale para qualquer skill e qualquer agente, e roda no fim do
trabalho, depois que o arquivo está pronto.

## Estrutura

```
saida/
  2026/
    12 - Dezembro/
      Semana 01-07/
      Semana 08-14/
        IBAPLAC [relatório] performance novembro.pdf
        HELDEN [carrossel] promoção de fim de ano.zip
      Semana 15-21/
      Semana 22-28/
      Semana 29-31/
```

- **Ano:** `AAAA` (ex.: `2026`).
- **Mês:** `MM - Nome` com o número na frente para ficar em ordem (ex.: `01 - Janeiro`, `12 - Dezembro`).
- **Semana:** blocos fixos de 7 dias do mês, com dois dígitos:
  `Semana 01-07`, `Semana 08-14`, `Semana 15-21`, `Semana 22-28` e a sobra `Semana 29-31` (ou `29-30`; em fevereiro,
  `29-29` no ano bissexto e nenhuma no ano comum). A semana não segue segunda a domingo: segue o dia do mês.
- **Data que vale:** o dia em que o arquivo foi finalizado, no fuso de São Paulo (America/Sao_Paulo). Não use a data
  da reunião, do post ou do prazo.

Para não errar a conta, rode o script (ele já usa o fuso de São Paulo):

```bash
python3 .claude/skills/regra-expedicao-de-saida/scripts/caminho_saida.py            # hoje
python3 .claude/skills/regra-expedicao-de-saida/scripts/caminho_saida.py 2026-12-11 # uma data
# → saida/2026/12 - Dezembro/Semana 08-14
```

## O que expedir

- **Sim:** o entregável final que a pessoa vai usar, revisar ou mandar ao cliente (Word, PDF, imagens finais, MP4,
  planilhas, roteiros, relatórios, ZIP de carrossel).
- **Não:** rascunhos, versões intermediárias, arquivos de trabalho, prévias de teste, logs, cache, transcrições brutas
  e arquivos de entrada que a pessoa enviou.
- Na dúvida se algo está "finalizado": se é o que você vai apresentar como resultado do pedido, expede.

## Nome do arquivo

- Mantenha o nome que a skill de origem definiu. Se não houver padrão, use `CLIENTE [tipo] descrição` (cliente em
  maiúsculas, sem emoji, sem travessão), com a extensão certa.
- Nunca sobrescreva. Se já existir um arquivo com o mesmo nome na pasta da semana, acrescente ` v2`, ` v3`... antes da
  extensão.
- Vários arquivos de uma mesma entrega (ex.: 10 slides) podem ir numa subpasta com o nome da entrega dentro da pasta
  da semana, ou num `.zip` único.

## Como expedir com o Google Drive

1. **Calcule o caminho** com o script acima.
2. **Ache a pasta `saida`** no Drive: `search_files` com
   `title = 'saida' and mimeType = 'application/vnd.google-apps.folder' and trashed = false`.
   Se houver mais de uma, use a que está na raiz do Meu Drive (`parentId = 'root'`); se continuar ambíguo, pergunte.
   Se não existir, crie na raiz com `create_file` (`title: "saida"`,
   `contentMimeType: "application/vnd.google-apps.folder"`).
3. **Desça nível por nível** (ano → mês → semana): para cada um, procure o filho com
   `parentId = '<id do pai>' and title = '<nome>' and mimeType = 'application/vnd.google-apps.folder' and trashed = false`.
   Se não existir, crie com `create_file` passando `parentId`. Nunca crie uma pasta repetida: sempre procure antes.
4. **Envie o arquivo** com `create_file` e `parentId` = id da pasta da semana:
   - Texto (`.md`, `.txt`, `.csv`, `.json`): `textContent` e o `contentMimeType` certo.
   - Binário (`.docx`, `.pdf`, `.png`, `.jpg`, `.mp4`, `.zip`...): `base64Content` como referência de arquivo
     `sha256:<hash>:<caminho absoluto>` (calcule com `sha256sum`), sem digitar o base64.
   - Use `disableConversionToGoogleType: true` para manter o formato original (Word continua `.docx`, CSV continua
     CSV). Só converta para Google Docs/Planilhas se a pessoa pedir.
5. **Confirme** e informe na resposta final o caminho completo e o link de cada arquivo expedido, por exemplo:
   `saida/2026/12 - Dezembro/Semana 08-14/IBAPLAC [relatório] performance novembro.pdf` + link.

## Sem acesso ao Drive

Se o conector do Google Drive não estiver disponível (ex.: modo agente da plataforma Viskoo, que roda numa caixa
isolada), salve os arquivos finais na pasta local `saida/` **com a mesma estrutura**
(`saida/AAAA/MM - Mês/Semana DD-DD/arquivo`), para que a sincronização leve tudo já organizado. Diga na resposta
que o arquivo ficou na `saida/` local e não foi enviado ao Drive. Nunca diga que expediu se o envio falhou: informe o
erro e onde o arquivo ficou.

## Precedência

O que a pessoa pediu na conversa > regras do cliente > esta regra > a skill de origem. Se a pessoa pedir outro destino
para um arquivo, siga o pedido só para aquele arquivo. Nunca use travessão (—).
