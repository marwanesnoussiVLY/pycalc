def initialisation_calcul(op1,opm,op2):
	if opm == '+':
		resul_final = addition(op1,op2)
	return resul_final
	if opm == '-':
		resul_final = soustraction(op1,op2)
	return resul_final
	if opm == '*':
		resul_final = multiplication(op1,op2)
	return resul_final
	if opm == '/':
		resul_final = division(op1,op2)
	return resul_final

def addition(op1,op2):
	resul_addition = op1+op2
	return resul_addition


def soustraction(op1,op2):
	resul_soustraction = op1-op2
	return resul_soustraction


def multiplication(op1,op2):
	for x in range(0,op2):
		resul_multiplication = resul_multiplication + op1
	return resul_multiplication

def division(op1,op2):
	if op2 == 0:
		print('Martel ne va pas être content...')
	else:
		resul_division = op1/op2
	return resul_division

