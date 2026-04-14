# JDSO
precio = input("Introduce el precio del producto con dos decimales  ")
print(precio[:precio.find('.')], 'Quetzales y', precio[precio.find('.')+1], 'centimos')