# Calculadora financiera en Python

Programa de consola con menú que calcula interés simple, interés compuesto y valor presente.

## Qué hace
- **Interés simple:** calcula cuánto dinero tendrás cuando solo se pagan intereses sobre el capital inicial.
- **Interés compuesto:** calcula cuánto tendrás cuando los intereses se reinvierten.
- **Valor presente:** calcula cuánto vale hoy un dinero que recibirás en el futuro.

## Fórmulas
- Interés simple: `monto = capital * (1 + tasa * años)`
- Interés compuesto: `monto = capital * (1 + tasa) ** años`
- Valor presente: `VP = VF / (1 + tasa) ** años`

## Cómo ejecutarlo
1. Instala Python 3.
2. Descarga el archivo `calculadora_financiera.py`.
3. En una terminal, ejecuta: `python calculadora_financiera.py`

## Ejemplo
Con capital de 1.000.000, tasa de 0.10 (10 %) y 3 años:
- Interés simple: 1.300.000
- Interés compuesto: 1.331.000

## Próximos pasos
- Agregar el rendimiento de una acción.
- Agregar VPN y TIR.
- Guardar los resultados en un archivo.

Hecho por Gabriela Guevara como parte del semillero de Introducción a Python.
