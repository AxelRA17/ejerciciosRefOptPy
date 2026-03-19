for i in lista:
    for j in lista:
        print(i,j)

""" 
Responde:
1. ¿Cuál es su complejidad?
    R= La complejidad temporal de este código es $O(n^2)$ (conocida como complejidad cuadrática), donde $n$ es el número de elementos en lista.Esto ocurre porque el bucle externo se ejecuta $n$ veces, y por cada una de esas veces, el bucle interno vuelve a recorrer la lista completa ($n$ veces). Por lo tanto, la operación print(i, j) se ejecutará $n \times n$ veces.
2. ¿Por qué puede ser problemático?
    R= El principal problema de una complejidad $O(n^2)$ es la falta de escalabilidad. Aunque el código funcionará perfectamente rápido si tu lista tiene 10 o 100 elementos, el tiempo de ejecución se dispara drásticamente a medida que la lista crece
3. ¿Cómo podría evitarse en algunos casos?
    R= No sé

    Le pregunte a chat y ni asi entendi
 """        