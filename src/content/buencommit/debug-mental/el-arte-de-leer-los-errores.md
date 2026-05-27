---
title: El arte de leer los errores
description: "Pasé años ignorando los stack traces. Los leía por encima, buscándome el error conocido. No fue hasta que empecé a leerlos completo que descubrí que la respuesta siempre estaba ahí."
section: debug-mental
date: 2025-05-10
order: 1
---

Pasé años ignorando los stack traces. Los leía por encima, buscándome el error conocido, el que ya había visto. No fue hasta que empecé a leerlos completo que descubrí que la respuesta siempre estaba ahí, solo había que saber seguir el hilo.

Empecé a treat each error como una historia. El error en la línea 42 no es el problema, es el síntoma. El problema está tres llamadas más arriba, donde algo llegó diferente a lo esperado. Casi siempre.

Lo más valioso que aprendí: no busques el error, seguí el flujo. Si entendés cómo llegó la data hasta ahí, el error se explica solo.