# Ejemplos de variables globales
nombre="Jero"
echo "$nombre"

# Función con variable local
saludo(){
    local name="Jerónimo"
    echo "Hola $name"
}
saludo
echo $name  # Este echo devolverá una línea vacía debido a que la variable no está definida globalmente.

# Operación de concatenación
nombre="Jerónimo"
apellido="Orozco"
echo "Mi nombre es $nombre $apellido"

# Operación aritmética
base=3
altura=4
area=$(((base*altura)/2))
echo $area