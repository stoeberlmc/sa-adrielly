# Devolutiva formativa — B4 da SA

**Estudante:** Adrielly Vitória Bernardo Stoeberl  
**Turma:** Rio Negrinho — Manhã  
**Unidade Curricular:** Programação de Aplicativos  
**Projeto:** FoodExpress — Sistema de Delivery  
**Atividade:** Implementação de banco de dados e operações CRUD  
**Referência da revisão:** 02/12/2026  
**Arquivos analisados:** `codigo/app.py`, `interface/index.html` e `banco_de_dados/`

## O que você já conseguiu desenvolver

Adrielly, o FoodExpress já apresentava operações de banco de dados antes desta etapa. Na revisão do código de terminal, encontrei quatro tabelas relacionadas em SQLite e um fluxo que permite cadastrar clientes, administrar o cardápio e registrar pedidos.

Os arquivos SQL vazios não significam que você deixou de realizar a atividade, pois os comandos estão implementados diretamente no Python.

Pontos positivos identificados:

- As tabelas `clientes`, `produtos`, `pedidos` e `itens_pedido` separam corretamente as informações do negócio.
- O cadastro de produtos utiliza `INSERT`, a listagem utiliza `SELECT`, e existem comandos `UPDATE` e `DELETE` por identificador.
- O pedido recupera os preços do banco e registra os itens associados ao pedido.
- Os parâmetros `?` evitam concatenar diretamente os valores informados pelo usuário ao SQL.

## Comparação com a devolutiva anterior

### 1. Persistência dos registros — ATENDIDO

O SQLite já está presente no código publicado em 19/11. O CRUD de produtos demonstra as quatro operações solicitadas.

### 2. Separação entre interface e lógica — A DEMONSTRAR

Na devolutiva anterior, a interface Tkinter e o terminal possuíam operações semelhantes.

Mostre que ambas utilizam a mesma base e as mesmas funções, em vez de manter duas implementações independentes.

## O que precisa ser corrigido

### 3. Preservar os pedidos quando um produto for excluído

O cardápio permite excluir produtos. Um produto que já foi vendido não deve comprometer o histórico do pedido.

**Como melhorar:** testar a relação entre produto e item de pedido. Utilize a inativação do produto ou uma restrição de exclusão, conforme o modelo escolhido.

### 4. Organizar a criação das tabelas

Os scripts `estrutura.sql` e `crud.sql` permanecem vazios, embora o Python contenha os comandos.

**Como melhorar:** manter a criação automática no Python, mas documentar o esquema e disponibilizar exemplos de SQL nos arquivos previstos, sem duplicar regras.

### 5. Reaproveitar as funções na interface gráfica

A avaliação anterior identificou código Tkinter em um arquivo com extensão HTML.

**Como melhorar:** renomear o arquivo, caso ainda necessário, e fazer os botões chamarem as funções de acesso aos dados. Não é necessário abandonar o Tkinter.

## Testes recomendados

| Teste | Resultado esperado |
|---|---|
| Cadastrar um produto e alterar seu preço | A listagem apresenta o preço atualizado |
| Registrar um pedido e reiniciar o programa | O pedido e seus itens permanecem disponíveis |
| Excluir um produto já vendido | O histórico é preservado ou a exclusão é impedida |
| Abrir o terminal e a interface gráfica | Ambos apresentam os mesmos registros, caso sejam mantidos |

## Prioridades para a próxima versão

- [ ] Demonstrar o CRUD de produtos.
- [ ] Conferir a integridade dos pedidos.
- [ ] Documentar o banco de dados.
- [ ] Unificar as regras utilizadas pelas interfaces.
- [ ] Atualizar as instruções de execução no README.

## Mensagem final

Adrielly, seu próximo desafio é deixar as duas formas de utilização do FoodExpress coerentes.

O banco já representa bem as necessidades do negócio. Concentre-se em preservar os dados e demonstrar que a interface e o Python trabalham juntos.

Procure compreender principalmente como os pedidos se relacionam com os produtos e por que essas informações precisam permanecer disponíveis mesmo após alterações no cardápio.
