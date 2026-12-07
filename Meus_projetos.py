#11.  O Guardião Simples:  Crie um programa que pergunte "Qual a palavra mágica?". Se a resposta for "Abre-te Sésamo", imprima "A caverna se abriu!". Senão, imprima "A caverna continua fechada

palavra_mágica = input("Qual a palavra mágica? ")
if palavra_mágica == "Abre-te Sesamo":
    print("A caverna se abriu!")
else:
    print("A caverna continua fechada.")

#12.  A Guilda de Robótica (Verificação de Idade):  Pergunte a idade do usuário. Se for maior ou igual a 14, diga "Bem-vindo à equipe avançada!". Senão, diga "Faltam X anos para você entrar na equipe avançada!" (O computador deve calcular e mostrar quantos anos faltam

idade = int(input("Qual é a sua idade? "))
if idade >= 14:
    print("Bem-vindo à equipe avançada!")
else:
    anos_faltantes = 14 - idade
    print(f"Faltam {anos_faltantes} anos para você entrar na equipe avançada!")

#13.  Segurança Dupla (If Aninhado):  Crie um sistema bancário. Primeiro, ele pede a senha de letras. Se acertar, ele pede o PIN de 4 números. Só imprima "Acesso ao Cofre Liberado" se ele acertar as duas coisas (uma dentro da outra)

senha = input("Digite a senha de letras: ")
if senha == "senha123":
    pin = input("Digite o PIN de 4 números: ")
    if pin == "1234":
        print("Acesso ao Cofre Liberado")
    else:
        print("PIN incorreto. Acesso negado.")


#14.  O Clube dos Rebeldes (Validação Inversa):  O clube secreto aceita todo mundo, exceto  quem se chamar "Voldemort". Pergunte o nome e use o operador de diferença ( != ) para barrar o vilão e liberar os outros

nome = input("Qual é o seu nome? ")
if nome != "Voldemort":
    print("Bem-vindo ao clube secreto!")


#15.  A Senha Sensível (Caps Lock):  Peça a senha secreta. Adicione um  elif  para testar se o usuário digitou a senha certa, mas toda em MAIÚSCULAS, e imprima um aviso: "Quase! Mas você gritou a senha (Caps Lock). Tente minúsculas." Tema B: Calculadora de Mesada e Economia

senha = input("Digite a senha secreta: ")
if senha == "senha123":
    print("Senha correta!")
elif senha == "SENHA123":
    print("Quase! Mas você gritou a senha (Caps Lock). Tente minúsculas.")
else:
    print("Senha incorreta.")

#16.  O Jogo Novo:  Pergunte o valor da mesada guardada e o preço de um jogo que o aluno quer. Se o valor for suficiente, calcule e mostre o troco. Senão, diga exatamente quanto dinheiro falta

mesada = float(input("Qual o valor da mesada guardada? "))
preco_jogo = float(input("Qual o preço do jogo que você quer? "))

if mesada >= preco_jogo:
    troco = mesada - preco_jogo
    print(f"Você tem dinheiro suficiente! Seu troco é de R$ {troco:.2f}.")
else:
    falta = preco_jogo - mesada
    print(f"Você não tem dinheiro suficiente. Faltam R$ {falta:.2f}.")

#17.  A Feira de Poções Múltiplos Produtos:  Mostre um menu com 3 poções e preços diferentes. Peça para o usuário digitar 1, 2 ou 3. Use  if/elif/else  para calcular o valor da compra baseado na escolha
 
print("Menu de Poções:")
print("1. Poção de Cura - R$ 10")  
print("2. Poção de Força - R$ 15")  
print("3. Poção de Invisibilidade - R$ 20")
escolha = int(input("Escolha uma poção (1, 2 ou 3): "))

if escolha == 1:
    print("Você comprou a Poção de Cura por R$ 10.")
elif escolha == 2:
    print("Você comprou a Poção de Força por R$ 15.")
elif escolha == 3:
    print("Você comprou a Poção de Invisibilidade por R$ 20.")
else:
    print("Escolha inválida.")

#18.  Imposto do Reino:  Peça o valor do tesouro do herói. Se o tesouro for maior que 1000 moedas, o rei cobra uma taxa de 10% (calcule a matemática e mostre o desconto). Se for menor ou igual a 1000, o herói não paga imposto

tesouro = float(input("Qual é o valor do tesouro do herói? "))
if tesouro > 1000:
    imposto = tesouro * 0.10
    valor_final = tesouro - imposto
    print(f"O rei cobra uma taxa de 10%. Valor do imposto: {imposto:.2f}. Valor final após o imposto: {valor_final:.2f}.")
else:
    print("O herói não paga imposto.")

#19.  Caixa Eletrônico da Mesada:  O pai deu a mesada, mas perguntou: "Você tirou nota A em matemática?". Se a resposta for "sim", a mesada recebe um bônus de 20 moedas. Se for "não", recebe apenas o valor normal. Imprima o total final. 

mesada = float(input("Qual é o valor da mesada? "))
nota = input("Você tirou nota A em matemática? (sim/não) ").lower()
if nota == "sim":
    mesada += 20
    print(f"Parabéns! Você recebeu um bônus de 20 moedas. Total final da mesada: {mesada:.2f}.")
else:
    print(f"Você recebeu o valor normal da mesada: {mesada:.2f}.")

#20.  A Cantina Inflacionada:  Crie um sistema onde o usuário informa o dinheiro que tem e escolhe Lanche (R$ 15), Suco (R$ 8) ou Combo (R$ 20). O sistema deve usar o elif  para identificar a escolha, verificar se o dinheiro dá para pagar, e liberar ou negar a venda

dinheiro = float(input("Quanto dinheiro você tem? "))
print("Escolha um item:")
print("1. Lanche - R$ 15")
print("2. Suco - R$ 8")
print("3. Combo - R$ 20")
escolha = int(input("Digite 1, 2 ou 3 para escolher: "))
if escolha == 1:
    if dinheiro >= 15:
        print("Compra aprovada! Você comprou o Lanche.")
    else:
        print("Dinheiro insuficiente para comprar o Lanche.")
elif escolha == 2:
    if dinheiro >= 8:
        print("Compra aprovada! Você comprou o Suco.")
    else:
        print("Dinheiro insuficiente para comprar o Suco.")
elif escolha == 3:
    if dinheiro >= 20:
        print("Compra aprovada! Você comprou o Combo.")
    else:
        print("Dinheiro insuficiente para comprar o Combo.")
else:
    print("Escolha inválida. Por favor, digite 1, 2 ou 3.")

#21.  O Chapéu Seletor Clássico:  Faça a pergunta: "Você prefere: 1-Livros, 2-Esportes, 3-Natureza, 4-Pegadinhas". Use  if/elif/else  para sortear o aluno em uma das 4 casas da escola de magia (ex: Corvinal, Grifinória, Lufa-Lufa, Sonserina). 

preferencia = input("Você prefere: 1-Livros, 2-Esportes, 3-Natureza, 4-Pegadinhas? ")
if preferencia == "1":
    print("Você foi selecionado para a casa Corvinal!")
elif preferencia == "2":
    print("Você foi selecionado para a casa Grifinória!")
elif preferencia == "3":
    print("Você foi selecionado para a casa Lufa-Lufa!")
elif preferencia == "4":
    print("Você foi selecionado para a casa Sonserina!")


#22.  O Bug do Chapéu:  Melhore o exercício anterior. Adicione um  else  poderoso no final para o caso de o usuário digitar "5" ou qualquer letra errada, fazendo o chapéu responder: "Hmm, escolha inválida. O Chapéu está confuso!". 
preferencia = input("Você prefere: 1-Livros, 2-Esportes, 3-Natureza, 4-Pegadinhas? ")
if preferencia == "1":
    print("Você foi selecionado para a casa Corvinal!")
elif preferencia == "2":
    print("Você foi selecionado para a casa Grifinória!")
elif preferencia == "3":
    print("Você foi selecionado para a casa Lufa-Lufa!")
elif preferencia == "4":
    print("Você foi selecionado para a casa Sonserina!")
else:
    print("Hmm, escolha inválida. O Chapéu está confuso!")



#23.  Seletor de Classes RPG:  Faça duas perguntas. 1: "Prefere atacar de longe (1) ou de perto (2)?". Dentro do primeiro  if  (longe), pergunte "Magia (A) ou Arco (B)?" para definir Mago ou Arqueiro. Dentro do  else  (perto), pergunte "Espada (A) ou Adagas (B)?" para definir Guerreiro ou Assassino. (Lógica de If aninhado)

pergunta1 = input("Prefere atacar de longe (1) ou de perto (2)? ")
if pergunta1 == "1":
    pergunta2 = input("Magia (A) ou Arco (B)? ")
    if pergunta2.upper() == "A":
        print("Você é um Mago!")
    elif pergunta2.upper() == "B":
        print("Você é um Arqueiro!")
    else:
        print("Escolha inválida para ataque de longe.")




#24.  O Termômetro de Humor:  Pergunte ao usuário uma cor (Azul, Amarelo, Vermelho). O sistema deve responder como ele está se sentindo usando  elif  (Ex: Azul = Calmo, Vermelho = Zangado)
cor = input("Escolha uma cor (Azul, Amarelo, Vermelho): ")
if cor == "Azul":
    print("Você está se sentindo calmo.")
elif cor == "Amarelo":
    print("Você está se sentindo animado.")
elif cor == "Vermelho":
    print("Você está se sentindo zangado.")
else:
    print("Cor inválida.") 

#25.  O Guru dos Animais:  Pergunte a idade do aluno  e se ele prefere gatos ou cachorros. Crie 4 respostas possíveis combinando os dados (Ex: "Jovem e prefere gatos", "Adulto e prefere cachorros", etc)
idade = int(input("Qual a sua idade? "))
prefere = input("Prefere gatos (1) ou cachorros (2)? ")

if idade < 18:
    if prefere == "1":
        print("Jovem e prefere gatos.")
    elif prefere == "2":
        print("Jovem e prefere cachorros.")
    else:
        print("Escolha inválida.")
else:
    if prefere == "1":
        print("Adulto e prefere gatos.")
    elif prefere == "2":
        print("Adulto e prefere cachorros.")
    else:
        print("Escolha inválida.")
#26.  O Radar de Velocidade:  Pergunte a velocidade do carro (número). Se for menor 
#ou igual a 80, "Siga em paz". Se for entre 81 e 100, "Multa leve de 50 moedas". Se for 
#maior que 100, "Multa gravíssima de 200 moedas e carro apreendido!"

velocidade = int(input("Qual é a velocidade do carro? "))
if velocidade <= 80:
    print("Siga em paz.")
elif 81 <= velocidade <= 100:
    print("Multa leve de 50 moedas.")
else:
    print("Multa gravíssima de 200 moedas e carro apreendido!")

#27.  O Sistema Escolar (Calculadora de Notas):  Peça as notas de duas provas. 
#Calcule a média. Se a média for  >= 7 , Aprovado. Se for  >= 5  e  < 7 ,  Recuperação. Se 
#for  < 5 , Reprovado. Mostre a média e o veredito. 

nota1 = float(input("Digite a nota da primeira prova: "))
nota2 = float(input("Digite a nota da segunda prova: "))
media = (nota1 + nota2) / 2

if media >= 7:
    print(f"Média: {media:.2f} - Aprovado.")
elif 5 <= media < 7:
    print(f"Média: {media:.2f} - Recuperação.")
else:
    print(f"Média: {media:.2f} - Reprovado.")


#28.  A Máquina do Tempo:  Peça para o usuário digitar um ano.  if  ano for menor que 
#1500: "Você encontrou dinossauros ou cavaleiros!".  elif  ano menor que 2000: "Você 
#está no século passado!".  elif  ano igual a 2026: "Você está no presente!".  else :  "Você está no futuro com os carros voadores!
 
ano = int(input("Digite um ano: "))
if ano < 1500:
    print("Você encontrou dinossauros ou cavaleiros!")
elif ano < 2000:
    print("Você está no século passado!")
elif ano == 2026:
    print("Você está no presente!")
else:
    print("Você está no futuro com os carros voadores!")


#29.  O Enigma da Esfinge:  A Esfinge faz uma conta matemática surpresa (ex: Quanto 
 #é 15 * 3?). Se o usuário usar o  input()  para digitar "45", ele ganha o tesouro. Senão, 
 #ele perde 50 pontos de vida

esfinge_resposta = int(input("A Esfinge pergunta: Quanto é 15 * 3? "))
if esfinge_resposta == 45:
    print("Parabéns! Você ganhou o tesouro!")
else:
    print("Resposta incorreta! Você perdeu 50 pontos de vida.")


#30.  O DESAFIO FINAL - A Taverna do Dragão:  Crie um super-sistema que une todos os temas! - Passo 1: Pede a  Senha Secreta  para entrar na Taverna. (Se errar, o programa acaba ali mesmo). - Passo 2: Se entrar, verifica a  Idade  (Se menor de  13, ganha suco de uva; se maior, ganha Poção Mágica). - Passo 3: O Taverneiro faz uma pergunta de  Personalidade  para escolher qual item te vender. - Passo 4: Usa a  Calculadora de Mesada  para ver se você tem ouro suficiente para comprar o item sorteado no Passo 3
desafio_senha = input("Digite a Senha Secreta para entrar na Taverna: ")
if desafio_senha == "taverna123":
    idade = int(input("Qual é a sua idade? "))
    if idade < 13:
        print("Você ganhou um suco de uva!")
    else:
        print("Você ganhou uma Poção Mágica!")

    personalidade = input("Você prefere: 1-Livros, 2-Esportes, 3-Natureza, 4-Pegadinhas? ")
    if personalidade == "1":
        item = "Poção de Cura"
        preco_item = 10
    elif personalidade == "2":
        item = "Poção de Força"
        preco_item = 15
    elif personalidade == "3":
        item = "Poção de Invisibilidade"
        preco_item = 20
    elif personalidade == "4":
        item = "Poção de Alegria"
        preco_item = 12
    else:
        print("Escolha inválida. O Taverneiro está confuso!")
        exit()

    mesada = float(input("Qual é o valor da sua mesada? "))
    if mesada >= preco_item:
        troco = mesada - preco_item
        print(f"Você comprou {item} por R$ {preco_item}. Seu troco é R$ {troco:.2f}.")
    else:
        falta = preco_item - mesada
        print(f"Dinheiro insuficiente para comprar {item}. Faltam R$ {falta:.2f}.")
else:
    print("Senha incorreta. Você não pode entrar na Taverna.")