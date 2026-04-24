#Projeto de sistema de notas

continuar = input('Deseja continuar, diga sim: ').lower()
print('Cada prova valem 8 pontos + 2 pontos com atividade para fechar a nota.')
qt_r = 0
qt_a = 0
while continuar == 'sim':
    curso = input('Digite seu curso e período: ')
    aluno = input('Digite o nome do aluno: ')
    nota1 = float(input('Digite sua primeira nota: '))
    nota2 = float(input('Digite sua segunda nota: '))

    #atividades valem ponto extra:
    print('Atividade 1 e a atividade 2 somam dois pontos na primeira nota')
    print('Atividade 3 e a atividade 4  somam dois pontos na segunda nota')

    atividade1 = input('Você fez a primeira atividade (S/N)? ').upper()
    atividade2 = input('Você fez a segunda ativade (S/N)? ').upper()
    atividade3 = input('Você fez a segunda ativade (S/N)? ').upper()
    atividade4 = input('Você fez a segunda ativade (S/N)? ').upper()

    extra1 = 0
    if atividade1 == 'S':
        extra1 += 1
    if atividade2 == 'S':
        extra1 += 1

    extra2 = 0
    if atividade3 == 'S':
        extra2 += 1
    if atividade4 == 'S':
        extra2 += 1

    total1 = nota1 + extra1
    total2 = nota2 + extra2

    print(f'Sua primeira nota foi {total1} e sua segunda nota foi {total2}. ')

    media = (total1 + total2)/2
    
    if media >= 6:
        print('Você passou! Parabéns por fazer sua obrigação!! ')
        qt_a += 1
    else:
        print('Você não passou por média! Retorne ao seus estudos!! ')
        qt_r +=1

    continuar = input('Deseja continuar, diga sim: ').lower()
print(f'Passaram {qt_a} por média nesse período')