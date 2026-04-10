
"""" Implementei um sistema de saque utilizando TDD.
Primeiro criei os testes com pytest, depois desenvolvi a função para passar nos testes.
A lógica utiliza algoritmo guloso para garantir a menor quantidade de notas.
Também tratei casos inválidos como valores negativos ou impossíveis de formar. """

def sacar(valor):
    if valor <= 0:
        raise ValueError("Valor inválido")

    notas = [100, 50, 20, 10]
    resultado = {}

    restante = valor

    for nota in notas:
        quantidade = restante // nota

        if quantidade > 0:
            resultado[nota] = quantidade
            restante -= quantidade * nota

    if restante != 0:
        raise ValueError("Valor inválido")

    return resultado
