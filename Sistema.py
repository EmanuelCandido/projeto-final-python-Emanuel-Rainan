import re           #Biblioteca usada para validar nomes

sair = 'ficar'
Alunos = [] #Lista que armazena todos os alunos como dicionário

#////Funções

def cadastrar(Aluno,Matricula):
  #dicionário criado para representar o aluno e depois adiciona o mesmo na lista geral
  dicionario = {'aluno':Aluno,'matricula':Matricula,'nota': -1}
  Alunos.append(dicionario)
  return

def listar():
  #função para listar todos os alunos cadastrados
  if not Alunos:
    #verificação de erro e resposts
    print('\n❌ Banco de dados vazio...')
  else:
    for aluno in Alunos:
      #se tiver nota cadastrada
      if aluno['nota'] !=  -1:
        print(f"\nAluno: {aluno['aluno']} | Matricula: {aluno['matricula']} | Nota: {aluno['nota']} ")
      else:
        #se não tiver nota cadastrada
        print(f"\nAluno: {aluno['aluno']} | Matricula: {aluno['matricula']} | Nota não registrada.")

def BuscarNome(Aluno):
  #buscar aluno pelo nome
  if not Alunos:
    print('\n❌ Banco de dados vazio...')
  else:
    aluno_encontrado = False
    for aluno in Alunos:
      if aluno['aluno'] ==  Aluno:
        #verifica se o aluno tem nota registrada
        if aluno['nota'] == -1:
          print(f"\nAluno: {aluno['aluno']} | Matricula: {aluno['matricula']} | Nota não registrada.")
        else:
          print(f"\nAluno: {aluno['aluno']} | Matricula: {aluno['matricula']} | Nota: {aluno['nota']} ")
        aluno_encontrado = True
        break
    #caso o aluno não seja encontrado
    if not aluno_encontrado:
      print("\n❌ Aluno não está no banco de dados!")

def BuscarMatricula(Matricula):
  #busca aluno pela matrícula
  if not Alunos:
    print('\n❌ Banco de dados vazio...')
  else:
    aluno_encontrado = False
    for aluno in Alunos:
      if aluno['matricula'] == Matricula:
        if aluno['nota'] == -1:
          print(f"\nAluno: {aluno['aluno']} | Matricula: {aluno['matricula']} | Nota não registrada.")
        else:
          print(f"\nAluno: {aluno['aluno']} | Matricula: {aluno['matricula']} | Nota: {aluno['nota']} ")
        aluno_encontrado = True
        break
    if not aluno_encontrado:
      print("\n❌ Aluno não está no banco de dados!")

def Atualizar(Aluno,Nota):
  #atualiza nota de aluno em específico
  if not Alunos:
    print('\n❌ Banco de dados vazio...')
  else:
    aluno_encontrado = False
    for aluno in Alunos:
      if aluno['aluno'] == Aluno:
        aluno['nota'] = Nota
        print("\n✅ Nota Atualizada com Sucesso!")
        aluno_encontrado = True
        break
    if not aluno_encontrado:
      print("\n❌ Aluno não está no banco de dados!")


def Remover(Matricula):
  #remove dados do aluno pela matrícula
  if not Alunos:
    print('\n❌ Banco de dados vazio...')
  else:
    aluno_encontrado = False
    for aluno in Alunos:
      if aluno['matricula'] == Matricula:
        Alunos.remove(aluno)
        print("\n✅ Aluno Removido com Sucesso!")
        aluno_encontrado = True
        break
    if not aluno_encontrado:
      print("\n❌ Aluno não está no banco de dados!")

def Relatorio():
  #relatório com base nas notas dos alunos
  if not Alunos:
    print('\n❌ Banco de dados vazio...')
  else:
    for aluno in Alunos:
      #caso o aluno seja aprovado
      if aluno['nota'] >= 7:
        print(f'\nAluno: {aluno['aluno']} - APROVADO!!')
      #caso for reprovado
      elif 0 < aluno['nota'] < 7:
        print(f'\nAluno: {aluno['aluno']} - REPROVADO!!')
      #caso estiver sem nota
      elif aluno['nota'] == -1:
        print(f'Aluno: {aluno['aluno']} - Sem Nota!')


#/////////

while sair == "ficar":
  #menu principal
  print('\n1 - Cadastrar aluno \n2 - Registrar notas \n3 - Listar alunos \n4 - Buscar aluno \n5 - Atualizar nota \n6 - Remover aluno \n7 - Relatorio de aprovados \n0 - Sair')

  try:

    print('\nQual função você deseja realizar?(0-7)')
    usuario = int(input('\n '))


    if usuario == 1:
      #entrada inicial do nome do aluno
      Aluno = input("\nNome do Aluno que sera Cadastrado: ")
      Aluno_validado = False

      #validar o nome do aluno
      while Aluno_validado == False:
        if not re.fullmatch(r'[A-Za-zÀ-ÿ\s]+', Aluno):
          print('\n ⚠Nome invalido!!Use apenas letras!⚠')
          Aluno = input("\nNome do Aluno que sera Cadastrado: ")
        #caso seja o primeiro aluno
        elif not Alunos:
          Aluno_validado = True
        #verifica se nome já existe
        else:
          aluno_existe = False
          for aluno in Alunos:
            if aluno['aluno'] == Aluno:
              print('\n⚠ Esse aluno já foi registrado!')
              Aluno = input("\nDigite o nome de outro aluno: ")
              aluno_existe = True
              break
          if not aluno_existe:
            Aluno_validado = True

      #Entrada da matrícula
      Matricula = int(input("\nMatricula que sera Cadastrado(Apenas numeros): "))
      Matricula_validada = False

      #validar a matrícula
      while Matricula_validada == False:
        if Matricula > 99999 or Matricula < 0:
          print('\n_⚠Matricula de ver ter até 5 numeros no maximo e não deve ser menor que zero!!⚠_')
          Matricula = int(input("\nNova matricula(Apenas numeros): "))
        elif not Alunos:
          Matricula_validada = True
        else:
          matricula_existe = False
          #verifica se a matrícula é duplicada
          for matricula in Alunos:
            if matricula['matricula'] == Matricula:
              print('\n⚠ Essa Matricula já foi registrada!')
              Matricula = int(input("\nNova matricula(Apenas numeros): "))
              matricula_existe = True
              break

          if not matricula_existe:
            Matricula_validada = True

      #chamando a função para registrar o aluno
      cadastrar(Aluno,Matricula)
      print("\n✅ Aluno Cadastrado com Sucesso!")


    #registrar notas
    elif usuario == 2:

      
      print('\n1 - Registrar Nota pelo Nome do Aluno \n2 - Registrar Nota pela Matricula do Aluno')
      registro = int(input('\nUsuario: '))

      if registro > 2 or registro < 0:
        print('\n❌ Valor invalido!')
      #registrar nota via nome
      elif registro == 1:

        Aluno = input("\nNome do Aluno que terá Nota Registrada : ")
        for aluno in Alunos:
          if aluno['aluno'] == Aluno:
            Nota = float(input(f"\nNota que sera registrada: "))
            #só registra se ainda não houver nota
            if aluno['nota'] == -1:
              aluno['nota'] = Nota
              nota_valida = False
              while not nota_valida:
                if 0 <= Nota <= 10:
                  aluno['nota'] = Nota
                  nota_valida = True
                else:
                  print('\n⚠ Nota inválida! Deve ser entre 0 e 10.')
                  Nota = float(input(f"\nDigite uma nova nota que sera registrada: "))
              print("\n✅ Nota Cadastrada com Sucesso!")
            else:
              print('\n⚠Aluno já possui nota!')
            break
        else:
          print("\n❌ Aluno não está no banco de dados!")

      #registrar nota via matrícula
      elif registro == 2:

        Matricula = int(input("\nMatricula do Aluno que terá Nota Registrada: "))
        for aluno in Alunos:
          if aluno['matricula'] == Matricula:
            Nota = float(input(f"\nNota que sera registrada: "))
            if aluno['nota'] == -1:
              aluno['nota'] = Nota
              nota_valida = False
              while not nota_valida:
                if 0 <= Nota <= 10:
                  aluno['nota'] = Nota
                  nota_valida = True
                else:
                  print('\n⚠ Nota inválida! Deve ser entre 0 e 10.')
                  Nota = float(input(f"\nDigite uma nova nota que sera registrada: "))
              print("\n✅ Nota Cadastrada com Sucesso!")
            else:
              print('\n⚠Aluno já possui nota!')
            break
        else:
          print("\n❌ Aluno não está no banco de dados!")


    #listar
    elif usuario == 3:
      listar()


    #buscar
    elif usuario == 4:

      print('\n1 - Buscar pelo nome de aluno \n2 - Buscar pela matricula do aluno')
      registro = int(input('\nUsuario: '))


      if registro > 2 or registro < 0:
        print('\n❌ Valor invalido!')

      elif registro == 1:

        Aluno = input('\nNome do aluno buscado: ')
        BuscarNome(Aluno)



      elif registro == 2:

        Matricula = int(input("\nMatrícula do Aluno Buscado: "))
        BuscarMatricula(Matricula)


    #atualizar nota do aluno
    elif usuario == 5:

      print('\n1 - Atualizar Nota pelo Nome do Aluno \n2 - Atualizar Nota pela Matricula do Aluno')
      registro = int(input('\nUsuario: '))

      if registro > 2 or registro < 0:
        print('\n❌ Valor invalido!')

      elif registro == 1:

        Aluno = input('\nNome do aluno que terá Nota Atualizada: ')
        Nota = float(input('Nova Nota do Aluno: '))
        Atualizar(Aluno,Nota)


      elif registro == 2:

        Matricula = int(input("\nMatrícula do aluno que terá Nota Atualizada: "))
        Nota = float(input('\nNova Nota do Aluno: '))
    
        #recupera nome do aluno que corresponde a matrícula
        aluno_encontrado_para_atualizar = None
        for aluno in Alunos:
            if aluno['matricula'] == Matricula:
                aluno_encontrado_para_atualizar = aluno['aluno']
                break
        if aluno_encontrado_para_atualizar:
            Atualizar(aluno_encontrado_para_atualizar, Nota)
        else:
            print("\n❌ Aluno com esta Matrícula não está no banco de dados!")

    #remover aluno
    elif usuario == 6:

      print('\n Digite a Matricula do Aluno para Removelo')
      Matricula = int(input("\nMatricula do Aluno que será removido: "))
      Remover(Matricula)

    #relatório
    elif usuario == 7:
      Relatorio()

    #sair
    elif usuario == 0:
      sair = "a"
    
    #valor fora do menu
    elif usuario > 7 or usuario < 0:
      print('\n❌ Valor invalido!')

  #Tratamento de valores inválidos
  except ValueError:
    print('\n❌ valor inválido')