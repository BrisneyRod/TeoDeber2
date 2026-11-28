# Autómatas y secuencias

Los archivos `.jff` son DFA con estado pozo `X`. Un símbolo representa un evento de negocio:

- Pedido: `c` confirmar, `r` reservar, `p` preparar, `e` empacar, `d` despachar, `t` entregar, `x` cancelar.
- Reserva: `v` validar, `r` reservar, `c` consumir, `x` rechazar.
- Compra: `a` aprobar, `e` emitir, `t` poner en tránsito, `r` recibir, `x` rechazar.

Las secuencias se leen de izquierda a derecha; la cadena se acepta solo si termina en un estado final. El estado pozo hace explícitas las transiciones inválidas y evita que una operación posterior “salte” etapas.

