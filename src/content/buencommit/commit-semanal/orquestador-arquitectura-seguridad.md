---
title: Orquestacion de Arquitectura y Seguridad en Asistentes de IA
description: Flujo completo para asegurar el desarrollo de software usando agentes locales y validaciones OWASP.
section: commit-semanal
date: 2026-05-24
tags: ['Arquitectura', 'Seguridad', 'IA', 'opencode']
order: 2
---

# Orquestacion de Arquitectura y Seguridad en Asistentes de IA

El desarrollo de software asistido por Inteligencia Artificial requiere salvaguardas que aseguren que las soluciones propuestas no solo funcionen, sino que tambien cumplan con estandares de diseño y seguridad robustos. Este articulo describe la implementacion de un sistema de orquestacion de proyectos para asistentes de programacion que implementa un flujo completo: analisis de arquitectura, revision de seguridad OWASP, propuesta de stack tecnologico y validacion profunda mediante un subagente de seguridad.

## Flujo General del Sistema

El flujo opera bajo una regla fundamental: ninguna solucion se construye sin haber superado antes un analisis estructurado. El flujo de trabajo sigue la siguiente secuencia:

1. **Captura del requerimiento:** El usuario solicita la creacion de un componente o aplicacion (por ejemplo, "Crear una nueva API").
2. **OWASP Quick Check (Fase 1):** Evaluacion rapida de riesgos basicos de seguridad como inyecciones y fugas de datos.
3. **Stack Tecnologico (Fase 2):** Seleccion fundamentada de frameworks, lenguaje, plataforma e infraestructura como codigo (IaC).
4. **Analisis Comparativo (Fase 3):** Evaluacion formal y ponderacion de diferentes alternativas tecnologicas.
5. **Recomendacion (Fase 4):** Propuesta formal basada en criterios tecnicos especificos.
6. **Security Deep Dive (Fase 4.5):** Auditoria profunda a cargo de un subagente especializado (security-analyst) que otorga un score numerico.
7. **Offer BUILD (Fase 5):** Solo si la puntuacion de seguridad supera el umbral minimo (score mayor o igual a 15 sobre 30), se ofrece al usuario proceder con la construccion. Si el score es menor, se bloquea la construccion y se exige rediseñar.

## Componentes del Ecosistema

### 1. Directorio de Skills
El sistema se apoya en una serie de directrices de ejecucion modular denominados skills:

* **orchestrator-architect (Local):** Coordinador de las distintas fases del proceso.
* **owasp-top-10:** Catalogo de vulnerabilidades estandar de la industria.
* **agent-development (Anthropic):** Estandar para el diseño de prompts del sistema.
* **skill-creator (Anthropic):** Framework para idear e iterar nuevos modulos de accion.
* **microsoft-foundry:** Modulo de integracion con nubes de IA.

### 2. Agentes de opencode involucrados
* **Architect Agent (Primary):** Es el agente principal. Es la interfaz directa con el usuario, realiza la evaluacion preliminar OWASP, el analisis comparativo de alternativas de stack y determina si es viable avanzar al desarrollo.
* **Security Analyst Agent (Subagent):** Es un subagente especializado que realiza una evaluacion metodologica de vulnerabilidades, emite la puntuacion de seguridad e identifica los riesgos especificos y sus mitigaciones.

## Fases del Proceso en Detalle

### FASE 1: OWASP Quick Check
Antes de estructurar el codigo, se validan los siguientes puntos de control criticos:
* **Path Traversal:** ¿Las rutas de almacenamiento estan protegidas contra manipulaciones?
* **SQL Injection:** ¿El acceso a datos se hace mediante sentencias parametrizadas?
* **XSS:** ¿Se sanitizan inputs y codifican outputs?
* **Hardcoded Secrets:** ¿Se evita guardar contraseñas y llaves de API directas en el codigo?
* **IDOR:** ¿Se aplican controles de autorizacion basados en el propietario del registro?
* **Rate Limiting:** ¿Existen limites frente a ataques de fuerza bruta?

### FASE 2: Eleccion del Stack
Se documentan y definen los componentes clave: Lenguaje/Framework (ej: FastAPI, NestJS), Plataforma (ej: Docker, Serverless), IaC (ej: Terraform, Bicep) y el Patron de diseño (ej: Monolito limpio, Microservicios).

### FASE 3: Matriz de Evaluacion
Se genera una matriz de evaluacion comparando alternativas en base a criterios clave: seguridad, calidad de codigo, funcionalidad, compatibilidad, facilidad de despliegue, mantenibilidad y escalabilidad.

### FASE 4.5: Auditoria y Scoring de Seguridad
El analista de seguridad otorga una calificacion de 0 a 5 en seis categorias clave:
1. **Autenticacion:** Robustez de la identidad.
2. **Autorizacion:** Privilegios minimos.
3. **Proteccion de Datos:** Cifrado en transito y reposo.
4. **Validacion de Inputs:** Proteccion contra inyecciones de codigo.
5. **Dependencias:** Escaneo de vulnerabilidades en librerias externas.
6. **Monitoreo/Auditoria:** Registro de actividad y alertas.

**Interpretacion del Score Total (sobre 30):**
* **Score menor a 15 (Critico):** Rediseño obligatorio. Se prohibe el despliegue u oferta de construccion.
* **Score entre 15 y 22 (Mejorar):** Aprobado con condiciones. Se permiten los siguientes pasos pero agregando tareas especificas para mitigar los riesgos de seguridad detectados.
* **Score mayor a 22 (Seguro):** Aprobado sin observaciones. Se procede a la construccion de manera directa.

### FASE 5: Oferta de Construccion (Offer BUILD)
Cuando el score es satisfactorio, el asistente presenta la propuesta final detallando los entregables de desarrollo: estructura de archivos, codigo fuente con comentarios de seguridad, suites de pruebas e instrucciones de ejecucion.

## Reglas de Oro

* **Validacion de Seguridad Obligatoria:** No se propone codigo sin evaluar primero la lista rapida de OWASP.
* **Bloqueo Automatico por Score Bajo:** Si el subagente de seguridad califica la propuesta con menos de 15 puntos, se bloquea la oferta de desarrollo.
* **Registro de Riesgos Aceptados:** Los riesgos aceptados para scores menores a 22 deben documentarse de forma explicita antes del desarrollo.

## Configuracion e Instalacion del Ecosistema

Si deseas implementar este flujo en tu entorno local, puedes instalar los modulos de skills con el siguiente comando:

```bash
npx skills add anthropics/claude-plugins-official@agent-development -g -y
npx skills add anthropics/claude-plugins-official@skill-creator -g -y
npx skills add microsoft/azure-skills@microsoft-foundry -g -y
npx skills add nickcrew/claude-ctx-plugin@owasp-top-10 -g -y
```

Este esquema de trabajo permite a las organizaciones automatizar la calidad arquitectonica y el cumplimiento de seguridad directamente en el ciclo de vida de desarrollo de software asistido por Inteligencia Artificial.
