import time 
print('Hello!!!')
#---------------------------------------nome
name = input('what your name:')
print('loading...')
time.sleep(3)
#---------------------------------------idade
idade = input('What is your age?:')
time.sleep(2)
print('this is heavy...')
time.sleep(3)
print('loading...')
time.sleep(3)
#---------------------------------------peso
peso = input('what is your weight?:')
time.sleep(3)
print('this is using RAM....')
time.sleep(4)
dados = [name, idade, peso]
#--------------------------------------numeral
numero1 = input('choose a number:')
time.sleep(2)
print('ok...')
numero2 = input('choose another number:')
print('loadins...')
time.sleep(2)
soma = int(numero1) + int(numero2)
#---------------------------------------resultado de tudo
print('the result is:', soma)
time.sleep(2)
print('your data is:')
time.sleep(1)
print(dados)
time.sleep(1)
input('press enter to exit.')