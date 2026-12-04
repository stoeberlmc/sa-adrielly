
# Devolutiva – Atividade 04 | Produto Final

**Aluna:** Adrielly Vitória Bernardo Stoeberl  
**Projeto:** FoodExpress – Delivery de Comida  
**Colega responsável pela avaliação em dupla:** Matheus Henrique Brey

## Evolução do projeto

Adrielly, nesta etapa final do FoodExpress, foi possível identificar melhorias importantes principalmente na maneira como o sistema realiza as operações com o banco de dados.

A revisão realizada pelo Matheus identificou um problema relevante relacionado à integridade referencial. Na versão atual, essa questão foi tratada com a ativação das chaves estrangeiras do SQLite e a implementação de verificações antes da exclusão dos produtos.

Essa correção é importante porque, em um sistema de delivery, excluir um produto que já pertence a um pedido pode comprometer o histórico das vendas realizadas.

Também houve melhorias no gerenciamento das conexões, nas validações das informações e na organização das operações.

## Pontos positivos

- Implementação de quatro tabelas relacionadas no SQLite.
- Utilização de chaves primárias e estrangeiras.
- Integração efetiva entre a interface Tkinter e o banco de dados.
- Implementação das operações CRUD de produtos e clientes na interface gráfica.
- Utilização de consultas SQL parametrizadas.
- Tratamento de exceções e fechamento adequado das conexões.
- Utilização de transações para registrar pedidos e seus respectivos itens.
- Proteção contra a exclusão de produtos vinculados a pedidos.
- Implementação de indicadores no painel inicial.
- Possibilidade de atualizar a situação dos pedidos.
- Aproveitamento das sugestões apresentadas durante a avaliação em dupla.

## Pontos que precisam ser aprimorados

### Organização dos arquivos

Um ponto que precisa ser corrigido é a localização do código da interface gráfica.

O arquivo interface/index.html contém código Python desenvolvido com Tkinter, e não código HTML.

Recomenda-se alterar sua extensão para .py e reorganizar a estrutura do projeto, identificando claramente qual arquivo deve ser executado para iniciar a aplicação gráfica.

Também seria interessante separar as operações do banco de dados da construção das telas, evitando a concentração de muitas responsabilidades em um único arquivo.

### Testes unitários

Não foram identificados testes unitários no repositório.

Considerando as funcionalidades já desenvolvidas, seria possível implementar testes para verificar:

- Cadastro de clientes e produtos.
- Rejeição de preços e quantidades inválidas.
- Atualização de produtos.
- Exclusão de produtos sem vínculos.
- Bloqueio da exclusão de produtos associados a pedidos.
- Cálculo do valor total dos pedidos.
- Registro dos pedidos e seus respectivos itens.
- Atualização da situação dos pedidos.

Além da implementação, é necessário executar os testes e documentar os resultados obtidos.

### Banco de dados

A implementação do SQLite dentro do Python é válida e atende à necessidade de persistência das informações.

Entretanto, os arquivos estrutura.sql e crud.sql permanecem vazios.

Recomenda-se utilizá-los para documentar a criação das tabelas e os comandos SQL correspondentes às operações realizadas pelo aplicativo.

Outro ponto de melhoria é a utilização de valores monetários com float. Para sistemas que trabalham com pagamentos e vendas, é importante considerar alternativas que evitem problemas de precisão nos cálculos.

### Documentação

O README apresenta o objetivo do FoodExpress e suas funcionalidades principais, mas ainda precisa explicar:

- Como executar o aplicativo.
- Qual arquivo inicia a interface gráfica.
- Como o banco de dados é criado.
- Qual versão do Python é necessária.
- Como as tabelas se relacionam.
- Como executar os testes.

Essas informações permitirão que outra pessoa consiga utilizar e compreender o projeto sem depender exclusivamente da explicação da desenvolvedora.

## Avaliação em dupla

A revisão realizada pelo Matheus contribuiu para identificar problemas importantes na estrutura do FoodExpress.

A correção da integridade referencial e a melhoria no gerenciamento das conexões demonstram que parte das sugestões foi compreendida e aplicada.

Algumas recomendações ainda permanecem pendentes, como a implementação de filtros, a revisão dos valores monetários e a ampliação da consulta detalhada dos pedidos na interface gráfica.

## Considerações finais

O FoodExpress apresenta uma proposta coerente com o gerenciamento de um serviço de delivery e possui uma interface gráfica integrada ao banco de dados.

A evolução mais significativa está na preocupação com a integridade das informações e na correção de problemas que poderiam comprometer os registros de clientes, produtos e pedidos.

Para as próximas etapas, é importante concentrar os esforços na organização da estrutura do projeto, na documentação e, principalmente, na implementação de testes automatizados.

Um aplicativo de qualidade não deve apenas apresentar funcionalidades, mas também demonstrar, por meio de testes e evidências, que essas funcionalidades trabalham corretamente em diferentes situações.
