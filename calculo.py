def calcular_nota(n1,n2,n3):
    calculo_danota=(n1+n2+n3)/3
    return calculo_danota

n1=float(input('Primeira nota: '))
n2= float(input('Segunda nota: '))
n3= float(input('Terceira nota: '))

nota_final=calcular_nota(n1,n2,n3)
if nota_final>=7:
    print(f'Parabéns sua nota foi: {nota_final} e você passou!!')
else:
    print(f'Sua nota foi: {nota_final}, portanto faça o L')
