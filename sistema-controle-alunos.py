
lista_alunos = []
verificacao_matricula = set()
def menu ():
    print('1 - Cadastrar aluno\n2 - Adicionar nota a um aluno\n3 - Mostrar média de um aluno\n4 - Listar todos os alunos\n5 - Sair')

def cadastrar_aluno():
    info_nome = input('Digite o nome do aluno: ')
    info_matricula = int(input('Digite a matrícula do aluno: '))
    if info_matricula in verificacao_matricula:
        return print('Aluno já cadastrado no sistema')
    verificacao_matricula.add(info_matricula)
    lista_alunos.append({'nome': info_nome, 'matricula': info_matricula, 'notas': []})
    
    
def adicionar_notas(matricula, *notas):
    for i in range (len(lista_alunos)):
        if matricula == lista_alunos[i]['matricula']:
            for nota in notas:
                lista_alunos[i]['notas'].append(nota)
            

def media_aluno():
    matricula = int(input('Digite a matricula do aluno que deseja saber a média: '))
    if matricula not in verificacao_matricula:
        return print('Aluno não registrado no nosso sistema')
    for i in range (len(lista_alunos)):
        if matricula == lista_alunos[i]['matricula']:
            soma = sum(lista_alunos[i]['notas'])
            media = soma / len(lista_alunos[i]['notas'])
            return media 
    
    
def listar_alunos():
    if len(lista_alunos) == 0:
       return print('Nenhum aluno registrado no nosso sistema')
    for i in range(len(lista_alunos)):
        print('-'*20)
        print(f"Nome: {lista_alunos[i]['nome']}\nMatrícula: {lista_alunos[i]['matricula']}\nNotas: {lista_alunos[i]['notas']}")
        print('-'*20)


    
while True:
    menu()
    opcao = int(input('Digite a opção que deseja: '))
    if opcao == 1:
        cadastrar_aluno()
    elif opcao == 2:
        matricula = int(input('Digite a matrícula do aluno que deseja atribuir nota: '))
        if matricula not in verificacao_matricula:
            print("Aluno não registrado no nosso sistema")
            continue
        qtd_notas = int(input('Digite a quantidade de notas que deseja adicionar: '))
        notas= list()
        for i in range(qtd_notas):
            nota = int(input('Digite aqui uma nota de cada vez: '))
            if nota < 0 or nota > 10:
                print("Nota fora dos limites")
                continue
            notas.append(nota)        
        adicionar_notas (matricula, *notas)
    elif opcao == 3:
        media = media_aluno()
        print(f'A média do aluno foi: {media}')
    elif opcao == 4:
        listar_alunos()
    else:
        break
    

    
