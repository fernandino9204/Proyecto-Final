Calculadora de Índice de Masa Corporal (IMC)
Descripción del programa
Este proyecto consiste en un programa desarrollado en Python que permite calcular el Índice de Masa Corporal (IMC) de una persona a partir de su nombre, apellido, edad, peso y estatura.

El objetivo principal del programa es practicar la creación de un programa capaz de validar correctamente los datos ingresados por el usuario y evitar errores durante su ejecución.

El programa solicita los siguientes datos:

Nombre.
Apellido.
Edad.
Peso en kilogramos.
Estatura en metros.
Antes de realizar el cálculo, el programa verifica que la información ingresada sea válida.

Validaciones implementadas
El programa no permite dejar campos vacíos. Si el usuario presiona Enter sin ingresar información, se muestra un mensaje de error y se vuelve a solicitar el dato.

El nombre y apellido son obligatorios y deben escribirse con el formato correspondiente: la primera letra en mayúscula y las demás en minúscula.

Ejemplos válidos:

Juan
María
Juan Carlos
Pérez
García López
Ejemplos no válidos:

juan
JUAN
jUaN
Juan123
También se valida que la edad, el peso y la estatura sean datos numéricos y que sus valores sean mayores que cero.

De esta manera, el programa evita que se produzca un error o que se cierre inesperadamente cuando el usuario introduce información incorrecta.

Cálculo del IMC
Después de validar todos los datos, el programa calcula el IMC utilizando la siguiente fórmula:

IMC = peso / estatura²



Finalmente, muestra los datos ingresados, el resultado del IMC y una clasificación general:

Menor de 18.5: Bajo peso.
De 18.5 a menos de 25: Peso normal.
De 25 a menos de 30: Sobrepeso.
30 o más: Obesidad.
Nota: La clasificación mostrada por el programa es únicamente informativa y no representa un diagnóstico médico.

Instrucciones de ejecución
Requisitos
Para ejecutar el programa se necesita:

Tener instalado Python 3.
Contar con una terminal o consola de comandos.
Descargar el archivo programa.py.
No es necesario instalar librerías externas.

Ejecución del programa
Descargar o clonar el repositorio desde GitHub.

Abrir una terminal dentro de la carpeta donde se encuentra el proyecto.

Ejecutar el siguiente comando:

python programa.py



En algunos sistemas puede ser necesario utilizar:

python3 programa.py



El programa solicitará los datos del usuario en el siguiente orden:
Ingresa tu nombre:
Ingresa tu apellido:
Ingresa tu edad:
Ingresa tu peso en kilogramos:
Ingresa tu estatura en metros:



Después de ingresar correctamente todos los datos, el programa mostrará el resultado.
Ejemplo de ejecución
=============================================
       CALCULADORA DE ÍNDICE DE MASA CORPORAL
=============================================
Ingresa tu nombre: Juan
Ingresa tu apellido: Pérez
Ingresa tu edad: 25
Ingresa tu peso en kilogramos: 70
Ingresa tu estatura en metros: 1.75

=============================================
RESULTADOS
=============================================
Nombre: Juan Pérez
Edad: 25 años
Peso: 70.00 kg
Estatura: 1.75 m
IMC: 22.86
Clasificación: Peso normal
=============================================



Ejemplo de validación
Si el usuario introduce letras donde se espera un número:

Ingresa tu edad: veinte
Error: la edad debe ser un valor numérico.



El programa no se cierra, sino que vuelve a solicitar el dato.

Si se deja un campo vacío:

Ingresa tu nombre:
Error: el campo el nombre no puede estar vacío.



También se vuelve a solicitar la información.

Estructura del proyecto
El repositorio contiene los siguientes archivos:

proyecto-imc/
│
├── programa.py
└── README.md



programa.py
Contiene el código fuente de la calculadora y todas las funciones necesarias para validar los datos, calcular el IMC y mostrar los resultados.

README.md
Contiene la documentación del proyecto, las instrucciones para ejecutarlo y la reflexión personal sobre los aprendizajes obtenidos durante el bootcamp.

Reflexión personal sobre mi aprendizaje en el bootcamp
Durante el desarrollo de este proyecto pude poner en práctica varios de los conocimientos que aprendí durante el bootcamp.

Uno de los aprendizajes más importantes fue comprender que un programa debe estar preparado no solamente para recibir datos correctos, sino también para manejar los errores que puede cometer el usuario. Al desarrollar este proyecto aprendí a utilizar validaciones para evitar campos vacíos, controlar que los datos numéricos realmente sean números y evitar valores que no sean válidos para realizar el cálculo.

También aprendí a utilizar try y except para controlar errores que pueden aparecer al convertir los datos introducidos por el usuario. Esto me ayudó a entender la importancia de evitar que un programa se cierre inesperadamente cuando recibe una entrada incorrecta.

Otro aspecto que reforcé fue el uso de funciones. Separar el programa en diferentes funciones me permitió organizar mejor el código y hacer que cada parte tuviera una responsabilidad específica. Por ejemplo, una función se encarga de validar los datos numéricos, otra de validar nombres y apellidos, otra realiza el cálculo del IMC y otra determina la clasificación.

Además, aprendí que la presentación y documentación de un proyecto también son importantes. Un código puede funcionar correctamente, pero si no está organizado o documentado puede ser difícil de entender para otra persona. Por esta razón, procuré utilizar nombres de funciones claros, comentarios y documentación que expliquen el propósito de cada parte del programa.

El proyecto también me permitió mejorar mi capacidad para detectar errores y pensar en diferentes situaciones que podrían ocurrir durante la ejecución. Probar casos como dejar campos vacíos, introducir letras en campos numéricos o escribir nombres con un formato incorrecto me ayudó a comprender mejor la importancia de realizar pruebas antes de considerar terminado un programa.

En general, considero que este proyecto representa una buena oportunidad para aplicar lo aprendido durante el bootcamp. No solo aprendí a escribir código que realiza una operación, sino también a crear un programa más completo, organizado y resistente a errores.

Como aprendizaje final, comprendí que programar no consiste únicamente en conseguir que el código funcione, sino en anticiparse a los posibles errores, validar la información, organizar correctamente el código y crear una experiencia clara para el usuario. Estos conocimientos me servirán como base para continuar desarrollando proyectos más completos en el futuro.