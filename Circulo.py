#Dibuja un circulo usando este síbomolo

"""Al ejecutar el código lo que se hace es realizar un plano y con un
rudimentario sistema cartesiano dibujar un circulo"""

#Autor: ERICK ANDRE MARTINEZ DE ANDA

#Version: 1

r = 4
for x in range (-r, r+1):
	for y in range(-r, r+1):

		if x*x + y*y <= r*r:	#Usa la formula del circulo
			print(" # ", end="") #Se evita un salto de linea con end= 
		else:
			print(" . ", end="")
	print()



