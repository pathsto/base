# La falla de las bicicletas (20 min)

**Ayuda permitida: sin ayuda.** Todo el caso es **ficticio**.

Un martes falló la app con la que se alquilan las bicicletas públicas de una ciudad. Esto es lo que hay:

- Primer mensaje, 8:10, de una persona del equipo que todavía no había mirado ningún dato: «A ojo, vamos a perder 50 viajes. Va a durar dos horas, como la falla de abril».
- *Log* de la app, es decir, lo que el programa anota solo: sin servicio de 8:00 a 10:00.
- Viajes entre las 8 y las 10, según el *log*. Los tres martes anteriores: 310, 290 y 300. Este martes: 60, de gente que ya tenía la bicicleta o la sacó con tarjeta.
- Ninguno de los cuatro martes llovió ni fue feriado.
- Presupuesto del arreglo, hecho por la técnica después de revisar el equipo: 400.000 pesos. Factura final: 410.000.
- Teléfono de atención: 22 llamados por la falla.
- La página decía que el servicio tenía 9.000 usuarios. Al revisar, vieron que muchas personas tenían dos cuentas. Sin las repetidas son 4.100, y corrigieron la página.

El informe final tiene siete frases. **Dos tienen un error.**

1. La app estuvo sin servicio dos horas, de 8 a 10, lo mismo que había calculado el primer mensaje.
2. En un martes sin falla se hacen unos 300 viajes entre las 8 y las 10, según los tres anteriores.
3. Este martes se hicieron 60, así que se perdieron unos 80 viajes, más que los 50 del principio.
4. El arreglo costó casi lo mismo que el presupuesto, y esa cercanía sola no es señal de anclaje: los 410.000 son los de la factura.
5. Los 50 viajes del primer mensaje no salían de ningún dato de la app.
6. La cifra de usuarios bajó a menos de la mitad, y un cambio tan grande muestra que hubo anclaje.
7. No sabemos a cuántas personas afectó la falla, porque pudo haber gente que no llamó.

Para cada frase, escribí si la aceptás y por qué. En las dos que tienen un error, señalá qué parte está mal, **qué dato del caso lo muestra** y cómo la corregirías. Antes de abrir la solución, anotá cuál te hizo dudar más.
