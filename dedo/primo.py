
x =int(input("ingresa cualquier numero -- "))

def es_primo(n):
  if n <= 1:
    retun False
  if n == 2:
    return False
  for i in range(3,n**0.5 + 1, 2):
    if n % i == 0:
    return False
  return True

