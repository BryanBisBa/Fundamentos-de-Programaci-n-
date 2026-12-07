Integrantes: 
Bryan Bismarck Bautista Alonso 

## Ejercicio 1. Hola, mundo

Rust: 
![[Captura de pantalla 2026-11-30 173156.png]]

Python: 
![[Captura de pantalla 2026-11-30 180417.png]]

¿Cuántas líneas necesita cada uno?
	- Python una
	- Rust 3
- En Rust, ¿qué crees que significa `fn main()`?
	- Funcion main
- Escribe dos diferencias que veas.
	- Nesesitas corrar el print dentro de main en rust
	- el ln! en rust y punto y coma ";"

## Ejercicio 2. Variables

Rust: 
![[Captura de pantalla 2026-11-30 173939.png]]

Python: 
![[Captura de pantalla 2026-11-30 180636.png]]


¿Qué palabras usa Rust para crear una variable que Python no usa?
	- main y let mut
- Ahora **borra la palabra `mut`** en Rust y vuelve a ejecutar. ¿Qué pasa? Copia la primera línea del mensaje.
	- Exited with status 101 
- ¿Qué crees que significa `mut`?
	- Mutable

## Ejercicio 3. División

Rust: 
![[Captura de pantalla 2026-11-30 174159.png]]

Python: 
![[Captura de pantalla 2026-11-30 181014.png]]

- ¿Los dos lenguajes dan el mismo resultado en la primera línea?
	- No
- ¿Por qué crees que Rust da otro resultado? (pista: tipos de dato `int` y `float`)
	- Al poner el .0 a de definit los numeros a a float y como no los pone en el primero solo pone un int, divide int y saca int
## Ejercicio 4. Condicional `if`

Rust: 
![[Captura de pantalla 2026-11-30 174552.png]]

Python: 
![[Captura de pantalla 2026-11-30 181532.png]]

- Python usa `:` y sangría para marcar el bloque del `if`. ¿Qué usa Rust?
	- usa {}
- ¿Qué símbolo aparece al final de cada instrucción en Rust y no en Python?
	- el punto y coma ";"
- Cambia la edad a 20 en los dos y ejecuta. ¿Funcionan igual?
	- Si, solo que lansa el else "Mayor de edad"

## Ejercicio 5. Ciclo `for`

Rust: 
![[Captura de pantalla 2026-11-30 175212.png]]

Python: 
![[Captura de pantalla 2026-11-30 181833.png]]

- ¿Qué escribe Rust en lugar de `range(1, 4)`?
	- for i in 1..4
- ¿Cuál es el último número que se imprime en cada lenguaje?
	- El 3
- En Rust, ¿para qué sirven las llaves `{}` dentro de `"Vuelta {}"`?
	- indica donde i sera impreso


## Ejercicio 6. Ciclo `while`

Rust: 
![[Captura de pantalla 2026-11-30 175410.png]]

Python: 
![[Captura de pantalla 2026-11-30 182157.png]]

- ¿Por qué aquí la variable lleva `mut`? (relaciónalo con el ejercicio 2)
	- cambia el numero?
- Escribe dos diferencias con la versión de Python.
	- el let mut
	- el ln! en print

## Ejercicio 7. Recorrer una lista

Rust: 
![[Captura de pantalla 2026-11-30 182536.png]]

Python: 
![[Captura de pantalla 2026-11-30 182506.png]]

- ¿Qué tan parecidos son los dos programas? ¿Qué cambia?
	- la manera que declaras alumnos
- Agrega un cuarto nombre en los dos y ejecuta.
	- Imprime el nombre abajo


## Ejercicio 8. Funciones
Rust: 
![[Captura de pantalla 2026-11-30 182653.png]]

Python: 
![[Captura de pantalla 2026-11-30 182803.png]]

- ¿Qué palabra usa cada lenguaje para crear una función?
	- Python usa def y rust usa fn
- En Rust, después de `nombre` aparece `: &str`. ¿Qué crees que indica? (pista: en Python nunca escribimos el tipo de dato)
	- string
## Investigacion:
### I1. ¿Qué es Rust?
- ¿Quién lo creó, en qué organización y en qué año salió su versión 1.0?
	- Graydon Hoare. Mozilla, 2015
- ¿Qué problema querían resolver sus creadores?
	- Querían un sistema como C o C++ pero sin los errores de memoria

### I2. ¿En qué se usa Rust?
- Menciona **tres empresas o proyectos reales** que usan Rust y para qué lo usan.
	- Mozila, Discord, Cloudflare
- ¿En qué tipo de programas se usa más: páginas web, sistemas operativos, videojuegos, inteligencia artificial, otros?
	- Programacion de sistemas

### I3. ¿Rust es más rápido que Python?
- ¿Cuál de los dos ejecuta los programas más rápido?
	- Rust
- ¿Por qué? Relaciónalo con lo que vimos en clase: **compilado contra interpretado**.
	- Rust es copilado entonces se traduce directamente a maquina no como python que se tiene que interpretar linea por linea
- Si Rust es más rápido, ¿por qué Python se usa tanto? Da dos razones.
	- Es mas simple de programar y tiene mas librerias

### I4. Seguridad de memoria
- ¿Por qué se dice que Rust es un lenguaje «seguro con la memoria»? Explícalo en máximo cinco líneas.
	- Se dice que Rust es mas seguro con la memoria porque su compilador revisa estrictamente cómo se usa y se libera la memoria antes de que el programa se ejecute. A través de un sistema de reglas llamado _propiedad_ (_ownership_), evita errores comunes como acceder a datos borrados o desbordamientos de memoria sin necesidad de un recolector de basura (_garbage collector_), garantizando estabilidad y velocidad al mismo tiempo.

### I5. Clasificación
Completa con los cuatro criterios que vimos en clase:

| Criterio                                        | Python         | Rust                     |
| ----------------------------------------------- | -------------- | ------------------------ |
| Nivel de abstracción                            | Alto           | Medio                    |
| Traducción (compilado / interpretado / híbrido) | Interpretado   | copilado                 |
| Paradigma                                       | Multiparadigma | Multiparadigma           |
| Propósito de uso                                | General        | Programacion de sistemas |

---

## Tabla final de diferencias

Con lo que observaste en los 8 ejercicios, completa:

| Aspecto                                    | Python                | Rust                        |
| ------------------------------------------ | --------------------- | --------------------------- |
| Cómo se marca un bloque (if, for, función) | :, def                | {}, fn                      |
| Qué va al final de cada instrucción        | nada                  | ;                           |
| Cómo se crea una variable                  | nombre y dato         | let nombre y dato           |
| Si una variable se puede cambiar           | nombre y dat          | let MUT nombre y dato       |
| Cómo se imprime en pantalla                | print("")             | println!("");               |
| Si se escribe el tipo de dato              | print("dato: ", Dato) | println!("Dato: {}", Dato); |
| Dónde empieza el programa                  | En la linea 1         | en fn main(){}              |
|                                            |                       |                             |

**Conclusión:** en un párrafo, ¿cuál de los dos te pareció más fácil de leer y por qué?

Es mas facil de leer python ya que mucho del trabajo que se tiene que hacer en C o en Rust, python lo hace, al crear las variables, o funciones, es mas facil escribir una variable y despues al hacer código decidir que tipo a es, en cambio en rust o C necesitas saber el como crearla o hasta al usarla con al imprimir con cosas como %d %s etc en ves de solo imprimir el nombre de la variable, en esa parte pyhon es mas facil, pero, Rust es mas facil ya que no llega a ser tan complicado como C pero no omite tantos pasos como python