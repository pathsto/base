# Qué tendrías que mostrar

Esta clase cierra el tramo. No hay Python nuevo: vas a usar lo que ya sabés en un problema que no viste, y a ensayar cómo defenderlo.

**Dónde cortar.** Son cuatro sesiones:

1. Desde el principio hasta el tercer chequeo.
2. Las partes 1 y 2 de la práctica.
3. Las partes 3 y 4, con las notas del taller.
4. El ensayo del oral, los casos nuevos y la entrega. Si se hace largo, cortá después del ensayo.

## Cada frase pide su prueba

Antes de defender algo, fijate qué estás diciendo. Cada frase pide algo distinto.

| Lo que decís | Qué alcanza para mostrarlo | Qué no alcanza |
| --- | --- | --- |
| «No cumple» | Un solo caso: la entrada, lo que pide el pedido y lo que salió | Que el código te parezca raro |
| «Cumple en estos casos» | Esos casos, con lo esperado escrito antes de correr | Otros casos parecidos |
| «Cumple siempre» | Una razón que valga para cualquier entrada, o todas las entradas si son pocas | Muchos casos que salieron bien |
| «Es el mínimo» | Dos cosas: **con esto alcanza** y **con uno menos no alcanza** | Que haya alcanzado |

Las tres primeras ya las usaste. La última es la que más se escapa: cuando algo alcanzó, parece que la mitad que falta también está.

## Un caso resuelto

Caso ficticio. Un club viaja en autos de 5 lugares, contando el de quien maneja. Pide: **«Decime cuántos autos hacen falta, como mínimo»**. Van 17 personas.

Los cuatro pasos de la clase 1 siguen sirviendo:

- **Entender.** Entra una cantidad entera de personas, desde 0. Sale una cantidad de autos. No importa quién va en cada uno.
- **Planear.** Empezar con ningún auto. Mientras falten lugares, sumar un auto.
- **Ejecutar.** Antes del código, en papel: con 17 espero 4. Alcanza, porque 4 × 5 = 20. Con 3 hay 15 lugares y 2 personas quedan afuera.
- **Mirar atrás.** ¿Vale para cualquier cantidad?

```python
def autos(personas):
    lugares = 0
    cuantos = 0
    while lugares < personas:
        lugares = lugares + 5
        cuantos = cuantos + 1
    return cuantos
print(autos(17), 4)
print(autos(5), 1)
print(autos(6), 2)
print(autos(0), 0)
```

Cada `print` muestra lo que devuelve la función y lo que espero. Salen `4 4`, `1 1`, `2 2` y `0 0`. Con 17, `lugares` pasa por 5, 10, 15 y 20.

Esas cuatro pruebas hablan de cuatro cantidades. Para hablar de todas, miro la condición del bucle:

- **Alcanza.** El bucle se detiene cuando `lugares < personas` es falso. Al salir hay lugares para todos.
- **Con uno menos no alcanza.** Para sumar el último auto, la condición tuvo que ser verdadera: con un auto menos faltaban lugares. Con menos todavía, también faltan. Si no se sumó ninguno, no hay menos que cero.
- **Termina.** En cada vuelta hay 5 lugares más, así que en algún momento llegan a la cantidad de personas.

Las dos mitades del mínimo salen de la misma línea. No siempre es así de fácil: en la práctica vas a tener que buscarlas.

> **Fuente:** los cuatro pasos son de George Pólya, contados a partir de [Problem Solving Strategies](https://pressbooks.oer.hawaii.edu/mathforelementaryteachers/chapter/problem-solving-strategies/), de Michelle Manes, © 2018, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción y resumen. La tabla, el caso y el programa son propios.
