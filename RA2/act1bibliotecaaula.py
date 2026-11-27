libros = [
    {"titulo": "Python fácil", "autor": "Ana", "paginas": 120},
    {"titulo": "Redes básicas", "autor": "Luis", "paginas": 95},
    {"titulo": "Bases de datos", "autor": "Marta", "paginas": 150},
]
print("Título del primer libro:", libros[0]["titulo"])

print("Autor del segundo libro:", libros[1]["autor"])
libros[1]["paginas"] = 110

libros.append({"titulo": "HTML inicial", "autor": "Eva", "paginas": 80})
print("Listado de libros")
for libro in libros:
    print(f"{libro['titulo']} - {libro['paginas']} páginas")
print("\nNúmero total de libros:", len(libros))