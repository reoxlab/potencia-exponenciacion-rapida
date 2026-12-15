# Piensa recursivo · 03 · Propuesta para revisión

La dirección de GitHub propuesta para YouTube queda pendiente de validación antes de publicar.
## Instagram

¿Cuántas multiplicaciones se necesitan para calcular 2¹⁰⁰⁰?

Si se parte de 1 y se multiplica por 2 en cada paso, se cuentan 1.000. En cambio, al elevar la base al cuadrado se puede dividir el exponente entre dos. Así, 2¹⁰⁰⁰ y 4⁵⁰⁰ representan el mismo número.

¿Y si el exponente es impar? Se guarda un factor para multiplicarlo al regresar de la llamada recursiva. En esta corrida se contaron 10 cuadrados y 6 productos adicionales.

#Python #ReoxLab #Recursividad

## Threads

Para calcular 2¹⁰ se contaron 10 multiplicaciones con la versión lineal y 6 con la rápida. Para 2¹⁰⁰⁰ se contaron 1.000 y 16, respectivamente.

Al pasar de 1.000 a 500 se eleva la base al cuadrado. ¿Qué se hace cuando se llega a 125?

#Python #ReoxLab

## Facebook

Se puede calcular 2¹⁰ multiplicando diez veces por 2 a partir de 1. También se puede calcular 4⁵. En ambos casos se obtiene 1.024.

En el segundo procedimiento se eleva la base al cuadrado y se toma la mitad entera del exponente. Cuando el exponente es impar, se conserva un factor de la base para multiplicarlo al regresar.

Para 2¹⁰⁰ se registraron 100 multiplicaciones con la versión lineal y 10 con la rápida. Para 2¹⁰⁰⁰ se registraron 1.000 y 16. Se contó cada producto ejecutado en Python, incluido el último cuadrado.

#Python #ReoxLab

## YouTube

### Título

¿Cómo se calcula 2¹⁰⁰⁰ con 16 multiplicaciones? | Piensa recursivo 03

### Descripción

Para calcular una potencia con exponente par se eleva la base al cuadrado y se divide el exponente entre dos. Si es impar, se separa un factor antes de dividir.

Se compararon dos funciones recursivas en Python. Para 2¹⁰ se obtuvo 1.024 con 10 y 6 multiplicaciones. Para 2¹⁰⁰ se contaron 100 y 10, mientras que para 2¹⁰⁰⁰ se contaron 1.000 y 16. En cada par se indica primero el conteo lineal.

Se verificó cada resultado con pow de Python. Los contadores muestran productos ejecutados, no segundos de cálculo.

Código de las dos funciones
https://github.com/reoxlab/potencia-exponenciacion-rapida/blob/dev/src/potencia/potencia.py

Música original de Reox Lab, CC0 1.0.

#Python #ReoxLab #Recursividad

## X

Para calcular 2¹⁰⁰⁰ se contaron 1.000 multiplicaciones con la versión lineal y 16 con la rápida. Al elevar la base al cuadrado se toma la mitad entera del exponente. Si es impar, se conserva un factor para el regreso. #Python #ReoxLab
