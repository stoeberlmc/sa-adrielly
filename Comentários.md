
# Devolutiva formativa — Atividade 02 da SA

**Estudante:** Adrielly Vitória Bernardo Stoeberl  
**Turma:** Rio Negrinho — Manhã  
**Unidade Curricular:** Programação de Aplicativos  
**Projeto:** FoodExpress — Sistema de Delivery  
**Atividade:** Interface funcional  
**Arquivos analisados:** `codigo/app.py` e `interface/index.html`

## O que você já conseguiu desenvolver

Adrielly, seu projeto apresenta uma interface gráfica desenvolvida com **Python e Tkinter**, integrada a operações de cadastro, consulta e gerenciamento de pedidos.

Pontos positivos identificados:

- Utilizou a classe `FoodExpressApp`, herdando de `tk.Tk`, para organizar a aplicação gráfica.
- Criou métodos específicos para montar as telas de clientes, produtos, cardápio e pedidos.
- Aplicou componentes do Tkinter, incluindo abas, botões, campos de entrada e tabelas.
- Implementou ações para cadastrar, consultar, editar e excluir informações.
- Organizou funcionalidades do carrinho e do gerenciamento de pedidos.
- Utilizou SQLite e comandos SQL parametrizados.
- Incluiu validações, mensagens de confirmação e tratamento de erros em diferentes operações.
- Aplicou comentários e docstrings para identificar responsabilidades.

A utilização de Tkinter é adequada à atividade. **Não é obrigatório desenvolver uma interface HTML para atender aos objetivos desta etapa.**

## Comparação com a atividade anterior

O código original em `codigo/app.py` apresenta um sistema executado pelo terminal.

Na nova etapa, você ampliou essa solução para uma interface gráfica, preservando funcionalidades de clientes, produtos e pedidos.

Essa evolução demonstra a capacidade de transformar regras de negócio em ações acessíveis ao usuário.

## O que precisa ser corrigido

### 1. Corrigir a extensão do arquivo da interface

O arquivo `interface/index.html` contém código Python com Tkinter, e não código HTML.

Isso não invalida a escolha da tecnologia, mas impede que o arquivo seja reconhecido corretamente como um programa Python.

**Como melhorar:** renomear o arquivo para `interface.py` ou `app_gui.py`, preservando o conteúdo Python. Atualizar as instruções de execução.

### 2. Melhorar a separação entre interface e banco de dados

A classe principal concentra a montagem das telas, a validação de informações e várias operações SQL.

**Como melhorar:** criar funções ou módulos de acesso aos dados, deixando os métodos da interface responsáveis principalmente por receber entradas, chamar operações e apresentar resultados.

### 3. Evitar a duplicação das regras do sistema

O projeto possui uma aplicação de terminal e uma aplicação gráfica com funcionalidades semelhantes.

**Como melhorar:** centralizar as operações de clientes, produtos e pedidos em funções compartilhadas. Dessa forma, uma correção poderá beneficiar as duas interfaces.

## Oportunidades de melhoria

### 4. Ampliar a validação dos formulários

As verificações existentes são positivas.

**Como melhorar:** testar também nomes vazios, preços inválidos, quantidades negativas, produtos inexistentes e tentativas de excluir registros relacionados a pedidos.

### 5. Documentar a execução da interface

**Como melhorar:** explicar no README qual arquivo inicia o Tkinter, como o SQLite é criado e quais funcionalidades já podem ser utilizadas.

### 6. Melhorar a organização de um arquivo extenso

A implementação da interface possui muitas linhas.

**Como melhorar:** separar gradualmente os componentes de clientes, cardápio e pedidos em classes ou módulos menores, mantendo nomes claros.

## Testes recomendados

1. Abrir a interface após corrigir a extensão do arquivo.
2. Cadastrar um cliente e conferir sua apresentação na tabela.
3. Cadastrar, editar e excluir produtos.
4. Informar preço inválido e confirmar a mensagem apresentada.
5. Adicionar produtos ao carrinho e conferir o total.
6. Confirmar um pedido e consultar seu registro.
7. Alterar a situação de um pedido.
8. Reiniciar o programa e verificar a persistência dos dados.

## Prioridades para a próxima versão

1. **Renomear corretamente o arquivo Python da interface.**
2. **Documentar o procedimento de execução.**
3. **Separar interface, regras de negócio e operações SQL.**
4. **Reutilizar as funções existentes nas duas versões do sistema.**
5. **Testar todas as operações disponíveis na janela.**

## Mensagem final

Adrielly, você apresentou uma evolução importante ao transformar um sistema de terminal em uma aplicação gráfica com diferentes operações.

Continue priorizando a organização dos módulos e os testes das funcionalidades. Seu próximo desafio é tornar a aplicação mais fácil de executar, compreender e manter.
