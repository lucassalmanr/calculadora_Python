import math
from flask import render_template, request




def calcular():
    num1 = float(request.form["num1"])
    operacao = request.form["operacao"]


    if operacao == "sqrt":
        if num1 < 0:
            resultado = "Erro: número negativo"
            etapas = f"Não existe raiz real de {num1}."
        else:
            resultado = math.sqrt(num1)
            etapas = f"√{num1} = {resultado}"

    else:
        num2_valor = request.form.get("num2", "").strip()
        if not num2_valor:
            return render_template(
                "calculadora.html",
                etapas="Informe o segundo número para esta operação.",
                resultados="",
            )
        num2 = float(num2_valor)


        if operacao == "+":
            resultado = num1 + num2
            etapas = f"{num1} + {num2} = {resultado}"
            
        elif operacao == "-":
            resultado = num1 - num2
            etapas = f"{num1} - {num2} = {resultado}"
        
        elif operacao == "*":
            resultado = num1 * num2
            etapas = f"{num1} * {num2} = {resultado}"
        
        elif operacao == "/":
            if num2 == 0:
                resultado = "Erro: divisão por zero"
                etapas = f"Não é possível dividir {num1} por zero."
            else:
                resultado = num1 / num2
                etapas = f"{num1} / {num2} = {resultado}"
                
        elif operacao == "**":
            resultado = num1 ** num2
            etapas = f"{num1} ** {num2} = {resultado}"

        elif operacao == "|":
            num3 = float(request.form.get("num3", "").strip()) 
            delta = (num2 * num2)  - 4*(num1*num3)
            final = 0
            final2= 0
            if delta >= 0:
                final = ((-num2) + math.sqrt(delta)) / (2 * num1)
                final2 = (-(num2) - math.sqrt(delta)) / (2 * num1)
            resultado =f"{final} e {final2} "
            print(resultado)
            etapas = "TESTE"
            print(delta)
            print(final)
            print(final2)

            


        

    return render_template(
                'index.html',
                etapas = etapas,
                resultado = resultado)
            
