# Colocar imports aqui, se necessário
####### IMPORTS AQUI #######
import unittest


############################

# Para correr este ficheiro, podes usar o comando: pyton3 exercicios.py

# Implementa as funções abaixo de acordo com as descrições fornecidas
# Exercicio 1: Define a função que recebe os graus em Celsius e retorna os graus convertidos para Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (celsius * 1.8) + 32
print(celsius_to_fahrenheit(0))

# Exercicio 2: Define a função que recebe os últimos dois valores da sequência de Fibonacci e retorna o próximo valor da sequência
def next_fibonacci(last, second_last):
    return last + second_last
print(next_fibonacci(89,55))

# Exercicio 3: Define a função que recebe um número inteiro e retorna o fatorial desse número
def factorial(n):
    fact = 1
    for x in list(range(1, n+1)):
        fact *= x
    return fact
print(factorial(0))

# Exercicio 4: Define a função que recebe uma lista de números e retorna a média desses números
def sum_values(numbers):
    sum_numb = 0
    for numb in numbers:
        sum_numb += numb
    return sum_numb

def length_of_numbers(numbers):
    x = 0
    for n in numbers:
        x +=1
    return x

def average(numbers):
    if numbers == []:
        return 0.0
    else:
        return sum_values(numbers)/length_of_numbers(numbers)
print(average([1,2,3,4]))


# Exercicio 5: Define a função que recebe uma lista e retorna o maior elemento dessa lista
def max_element(lst):
    number = lst[0]
    for n in lst:
        if n > number:
            number = n
    return number

print(max_element([-1,-2,-3,-4]))


# Exercicio 6: Define a função que recebe uma string e retorna a mesma string invertida
def reverse_string(s):
    return s[::-1]
print(reverse_string("hello World!"))

# Exercicio 7: Define a função que recebe uma lista de strings e retorna uma nova lista contendo apenas as strings que começam com a letra 'A'
def filter_strings_starting_with_a(a):
    strings = []
    for string in a:
        if string[0] == "A":
           strings += [string]
    return strings


# Exercicio 8: Define a função que receber uma lista de número e retorna uma nova lista com os números ordenado de forma crescente
def sort(numbers):
    length = len(numbers)
    for n in range(length):
        min_idx = n

        for m in range(n+1,length):
            if numbers[m] < numbers[min_idx]:
        
                numbers[min_idx], numbers[m] = numbers[m], numbers[min_idx]
    return numbers


# Exercicio 9: Define a funão que retorna uma string com um padrão de uma pirâmide de asteriscos, onde o número de linhas é definido pelo parâmetro de entrada
# ex: pyramid(3) deve retornar:
#  *
# **
#***
def pyramid(n):
    y =""
    for x in range(1, n+1):
        if x != n:
            y += ((n-x) * ' ' + x * '*') + "\n"
        else:
            y += ((n-x) * ' ' + x * '*')
    return y
    


# Exercicio 10: Define uma função que receber uma string em Inglês e converte numa string em Código Morse
def to_morse_code(s):
    morse_dict = {"A": ".-", "B": "-...", "C": "-.-.", "D": "-..","E": ".", "F": "..-.", "G": "--.", "H": "....", 
                  "I": "..", "J": ".---", "K": "-.-","L": ".-..", "M": "--", "N": "-.", "O" : "---", "P": ".--.", 
                  "Q": "--.-", "R": ".-.", "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-", 
                  "Y": "-.--", "Z": "--..","0": "-----", '1': '.----', '2': '..---', '3': '...--', '4': '....-',
                  '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.', ' ': '/'}
    morse_code = ""
    for char in s.upper():
        if char in morse_dict:
            morse_code += morse_dict[char] + " "
    return morse_code.rstrip()
print(to_morse_code("Hello World"))




#### NÃO FAZER NADA DAQUI PARA BAIXO ####
#########################################
#### São testes que vão correr para verificar se as funções estão corretas, não é necessário modificar nada aqui ####
#########################################
class TestExercicios(unittest.TestCase):
    def test_celsius_to_fahrenheit(self):
        self.assertEqual(celsius_to_fahrenheit(0), 32)
        self.assertEqual(celsius_to_fahrenheit(100), 212)
        self.assertEqual(celsius_to_fahrenheit(-40), -40)

    def test_next_fibonacci(self):
        self.assertEqual(next_fibonacci(1, 0), 1)
        self.assertEqual(next_fibonacci(2, 1), 3)
        self.assertEqual(next_fibonacci(3, 2), 5)

    def test_factorial(self):
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(10), 3628800)

    def test_average(self):
        self.assertEqual(average([1, 2, 3, 4, 5]), 3.0)
        self.assertEqual(average([10, 20, 30]), 20.0)
        self.assertEqual(average([-1, -2, -3]), -2.0)
        self.assertEqual(average([]), 0.0)

    def test_max_element(self):
        self.assertEqual(max_element([1, 2, 3, 4, 5]), 5)
        self.assertEqual(max_element([-10, -20, -30]), -10)
        self.assertEqual(max_element([0]), 0)

    def test_reverse_string(self):
        self.assertEqual(reverse_string("hello"), "olleh")
        self.assertEqual(reverse_string("Python"), "nohtyP")
        self.assertEqual(reverse_string(""), "")

    def test_filter_strings_starting_with_a(self):
        self.assertEqual(filter_strings_starting_with_a(["Apple", "Banana", "Avocado"]), ["Apple", "Avocado"])
        self.assertEqual(filter_strings_starting_with_a(["Cat", "Dog", "Ant"]), ["Ant"])
        self.assertEqual(filter_strings_starting_with_a(["Hello", "World"]), [])
        self.assertEqual(filter_strings_starting_with_a(["Anibal", "AAAA", "Alex"]), ["Anibal", "AAAA", "Alex"])
        self.assertEqual(filter_strings_starting_with_a(["banana", "avocado"]), [])
        self.assertEqual(filter_strings_starting_with_a([]), [])

    def test_sort(self):
        self.assertEqual(sort([5, 2, 9, 1]), [1, 2, 5, 9])
        self.assertEqual(sort([-3, -1, -2]), [-3, -2, -1])
        self.assertEqual(sort([0]), [0])
        self.assertEqual(sort([]), [])

    def test_pyramid(self):
        self.assertEqual(pyramid(3), "  *\n **\n***")
        self.assertEqual(pyramid(5), "    *\n   **\n  ***\n ****\n*****")
        self.assertEqual(pyramid(1), "*")
        self.assertEqual(pyramid(0), "")
        
    def test_to_morse_code(self):
        self.assertEqual(to_morse_code("SOS"), "... --- ...")
        self.assertEqual(to_morse_code("HELLO"), ".... . .-.. .-.. ---")
        self.assertEqual(to_morse_code("PYTHON"), ".--. -.-- - .... --- -.")
        self.assertEqual(to_morse_code(""), "")
        self.assertEqual(to_morse_code("123"), ".---- ..--- ...--")
        self.assertEqual(to_morse_code("You are a machine"), "-.-- --- ..- / .- .-. . / .- / -- .- -.-. .... .. -. .")
    
if __name__ == "__main__":
    unittest.main()