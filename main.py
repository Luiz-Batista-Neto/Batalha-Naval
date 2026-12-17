inimigos = [(10,20), (40,50), (70,80)]

for x, y in inimigos:
    print(f"a posição de {x} é X, {y} é Y")

x = int(input("Ataque uma posição X: "))
y = int(input("Ataque uma posição Y: "))
vidas = 4

if (x , y) in inimigos:
    print(f"Vocẽ acertou o inimigo na posição {x} {y}")
    inimigos.remove((x, y))
else:
    vidas -= 1
    print(f"Você errou, gostaria de tentar mais uma vez?\nVocê ainda tem {vidas} vidas")

print(inimigos)