# Tres notas para corregir

Corregiría **L, N y Q**.

**L es falsa.** El pedido dice «según esos pases», y según esos pases Ana y Leo salieron y queda Tina. Se espera 1 y devuelve 1. Quien cierra contó otra cosa: la gente que había. Alguien pudo entrar sin pasar la tarjeta. Firmaría: «Con los pases del lunes devuelve lo pedido. No coincide con lo que contó quien cierra, y eso hay que averiguarlo en la puerta».

**N es falsa.** Mira una cantidad que no sirve para saber si termina. La que sirve es la de los pases que quedan por recorrer: baja de a uno y la lista no cambia. Firmaría: «El bucle termina, porque da una vuelta por pase».

**Q es falsa.** Con `["Ana", "Ana", "Ana"]` Ana entra, sale y vuelve a entrar: se espera 1. Con el cambio, la tercera vez también resta y devuelve −1. La razón que da la nota es cierta y no alcanza: importa si está adentro **ahora**, no si alguna vez pasó. Firmaría: «Con ese cambio sale lo mismo si nadie pasa la tarjeta más de dos veces».

## Por qué las otras están bien

- **J.** Empieza: no hay nadie y `cuantas` es 0. Sigue: cada vuelta cambia a una sola persona, a `False` con −1 o a `True` con +1.
- **K y O** salen de lo mismo. Cada pase suma o resta 1, así que la cantidad de gente cambia entre par e impar en cada vuelta. Empieza en 0, que es par. Con una cantidad par de pases termina par, y con una impar, impar. Si es impar, no puede ser 0. Son dos frases sobre **todas** las listas, y ninguna prueba suelta las muestra.
- **M.** El lunes nadie pasó más de dos veces. Con el cambio, `cuantas` va 1, 2, 3, 2 y 1, igual que antes.
- **P** se parece a L y llega adonde los datos dejan. Los pases no muestran quién entró sin tarjeta, ni si quien cierra contó mal.
- **R.** Una vuelta por pase. Que haya mucha o poca gente no cambia cuántas veces se repite el cuerpo.

L y P miran la misma diferencia: una la usa para culpar a la función y la otra deja la pregunta abierta. M y Q miran el mismo cambio: una habla de una lista y la otra, de todas. Una frase sobre «cualquier lista» se cae con una sola, y para sostenerla hace falta una razón como la de K y O.

El programa, las tablas y las notas son propios.
