# 📘 Sistema de Gerenciamento de Alunos – CRUD em Python

Este projeto implementa um **sistema CRUD completo** (Create, Read, Update, Delete) para gerenciamento de alunos usando Python.  
O sistema funciona pelo terminal e permite cadastrar alunos, registrar notas, atualizar informações, remover registros e gerar relatórios automáticos de aprovação.

---

## 📌 Funcionalidades do Sistema

### **1️⃣ Cadastrar Aluno**
- Registra um novo aluno no sistema.
- Valida:
  - Nome (somente letras)
  - Matrícula (até 5 dígitos)
- Estrutura do aluno cadastrado:

    {'aluno': nome, 'matricula': numero, 'nota': -1}

---

### **2️⃣ Registrar Notas**
Permite registrar a nota de um aluno utilizando:
- Nome, ou  
- Matrícula

O sistema impede sobrescrever uma nota já cadastrada.

---

### **3️⃣ Listar Alunos**
Exibe todos os alunos cadastrados com:
- Nome
- Matrícula
- Nota (ou aviso caso ainda não tenha)

---

### **4️⃣ Buscar Aluno**
Modos de busca:
- Busca por nome  
- Busca por matrícula

---

### **5️⃣ Atualizar Nota**
Atualiza a nota de um aluno já existente.  
Pode ser feita por:
- Nome  
- Matrícula (o sistema identifica automaticamente o aluno correspondente)

---

### **6️⃣ Remover Aluno**
Remove um aluno utilizando sua matrícula.

---

### **7️⃣ Relatório de Aprovação**
Classificação gerada com base na nota:
- Aprovado → nota ≥ 7  
- Reprovado → 0 < nota < 7  
- Sem nota → nota = -1

---

### **0️⃣ Sair**
Finaliza o sistema.

---

## 🧠 Estrutura Interna do Sistema

### ✔ Estrutura de Dados
O sistema utiliza uma lista de dicionários, onde cada aluno possui:

- Nome  
- Matrícula  
- Nota  

Exemplo:

    Alunos = [
      {
        'aluno': 'Maria',
        'matricula': 12345,
        'nota': 9.0
      }
    ]

---

### ✔ Funções Implementadas
- cadastrar  
- listar  
- BuscarNome  
- BuscarMatricula  
- Atualizar  
- Remover  
- Relatorio  

---

## 🧪 Como Executar

1. Execute o programa:

        python Sistema.py

2. O menu será exibido:

        1 - Cadastrar aluno
        2 - Registrar notas
        3 - Listar alunos
        4 - Buscar aluno
        5 - Atualizar nota
        6 - Remover aluno
        7 - Relatorio de aprovados
        0 - Sair

3. Escolha uma opção e siga as instruções.

---

## 📂 Estrutura do Repositório

        📁 projeto-final-python-Emanuel-Rainan
        │
        ├── Sistema.py
        └── README.md

---

## 📝 Exemplos de Uso

### ✔ Cadastro
        Nome do aluno: João
        Matrícula: 12345
        ✔ Aluno cadastrado com sucesso!

### ✔ Registro de Nota
        Nome: João
        Nota: 8.5
        ✔ Nota cadastrada!

### ✔ Relatório
        Aluno: João - APROVADO!!

---


## 🧑‍💻 Autor: Emanuel Cândido e Rainan Araujo
Projeto desenvolvido como trabalho final da disciplina **Programação I – Python**.

