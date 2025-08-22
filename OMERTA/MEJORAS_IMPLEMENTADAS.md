# MEJORAS IMPLEMENTADAS EN OMERTA

## Resumen de Cambios

Este documento detalla todas las mejoras implementadas en el proyecto OMERTA para expandir las ramas narrativas, mejorar el sistema de estadísticas, añadir más variabilidad en las consecuencias, desarrollar personajes secundarios, crear más puntos de decisión intermedios, mejorar la coherencia entre las diferentes ramas, e implementar un sistema completo de reputación y progresión económica.

## 1. SISTEMA DE ESTADÍSTICAS MEJORADO

### Nuevas Variables de Estadísticas
- **Lealtad**: -100 a +100 (Lealtad a la familia)
- **Respeto**: -100 a +100 (Respeto en las calles)
- **Karma**: -100 a +100 (Bondad vs Maldad)
- **Salud**: 0 a 100 (Salud física)
- **Astucia**: 0 a 100 (Inteligencia y planificación)
- **Influencia**: -50 a +50 (Influencia en la ciudad)
- **Dinero**: 0 a 10000 (Dinero disponible)

### Funciones del Sistema
- `ajustar_estadistica(stat, valor, min_valor, max_valor)`: Ajusta estadísticas dentro de rangos válidos
- `obtener_rango_estadistica(valor)`: Retorna descripción cualitativa de la estadística
- `check_stats()`: Verifica y ajusta todas las estadísticas
- `calculate_reputation()`: Calcula reputación general basada en estadísticas
- `get_status_effects()`: Retorna efectos de estado basados en estadísticas

### Efectos de Estado
- **Herido crítico** (salud < 20)
- **Traidor/Leal** (lealtad < -50 o > 50)
- **Despreciado/Respetado** (respeto < -50 o > 50)
- **Malvado/Bueno** (karma < -50 o > 50)
- **Genio/Ingenuo** (astucia < 20 o > 80)
- **Marginado/Influyente** (influencia < -30 o > 30)

## 2. SISTEMA DE REPUTACIÓN Y PROGRESIÓN

### Escalas de Reputación
- **DESCONOCIDO**: 0-14 puntos de reputación
- **NOVATO**: 15-29 puntos de reputación (requiere $100)
- **MATON**: 30-44 puntos de reputación (requiere $500)
- **JEFE**: 45-59 puntos de reputación (requiere $1,500)
- **COSIGLIERI**: 60-74 puntos de reputación (requiere $3,000)
- **DON**: 75-89 puntos de reputación (requiere $6,000)
- **CAPI DI TUTTI CAPI**: 90+ puntos de reputación (requiere $10,000) - **VICTORIA FINAL**

### Cálculo de Reputación
La reputación total se calcula considerando:
- **Base**: (Respeto + Influencia × 2) ÷ 2
- **Modificadores**:
  - Astucia > 50: +10 puntos
  - Lealtad > 0: +5 puntos
  - Karma < -50: -10 puntos
  - Dinero > 5,000: +15 puntos
  - Dinero > 2,000: +10 puntos
  - Dinero > 500: +5 puntos

### Objetivo del Juego
El juego termina cuando el jugador alcanza el status de **CAPI DI TUTTI CAPI**, convirtiéndose en el jefe de todos los jefes de Buenos Aires.

## 3. SISTEMA ECONÓMICO EXPANDIDO

### Oportunidades de Dinero
- **Trabajos básicos**: 100-500 pesos por entrega
- **Misiones secundarias**: 150-500 pesos por misión
- **Trabajos especializados**: 800-1,500 pesos por trabajo
- **Negocios independientes**: 1,200-1,500 pesos por negocio
- **Inversiones**: Generan ingresos pasivos semanales

### Sistema de Inversiones
- **Bar del barrio**: $1,000 inversión, $100/semana retorno
- **Camión de transporte**: $2,000 inversión, $200/semana retorno
- **Propiedades**: $3,000 inversión, $300/semana retorno
- **Casino clandestino**: $5,000 inversión, $500/semana retorno (alto riesgo)

### Misiones Secundarias
- **Entregar paquete urgente**: $150, +5 respeto, +3 astucia
- **Resolver conflicto entre comerciantes**: $200, +10 respeto, +5 influencia
- **Recuperar deuda perdida**: $300, +8 respeto, +5 astucia
- **Proteger evento del barrio**: $400, +12 respeto, +8 influencia
- **Infiltrarse en reunión rival**: $500, +10 astucia, +15 influencia

## 4. RAMA NARRATIVA EXPANDIDA - ACEPTAR OFERTA

### Nuevas Opciones de Decisión
- **Preguntar por qué confían en mí**: Añade +5 astucia, +3 lealtad
- **Preguntar consecuencias de fallar**: Añade +3 astucia, +2 lealtad
- **Preguntar sobre la familia**: Añade +4 astucia, +2 lealtad
- **Preguntar sobre miembros importantes**: Añade +4 astucia, +2 lealtad
- **Preguntar sobre la historia**: Añade +4 astucia, +3 lealtad

### Nuevas Ramas de Investigación
- **Investigar la escena del asesinato**: Múltiples opciones (tomar evidencias, fotografiar, etc.)
- **Esperar en la escena**: Diferentes estrategias de escape
- **Explicar el asesinato**: Nueva rama narrativa con Don Costello

### Nuevas Consecuencias
- **Tomar evidencias**: +5 astucia, +500 dinero, -3 karma
- **Dejar evidencias**: +2 karma
- **Fotografiar escena**: +4 astucia, -2 karma
- **Huir de la policía**: -5 salud, +3 astucia
- **Fingir inocencia**: +4 astucia, +2 respeto

### Primer Día de Trabajo
- **Nueva sección completa** con El Tano Vittorio
- **Explicación de reglas** y expectativas
- **Opciones de trabajo** y consecuencias

### Oportunidades de Crecimiento
- **Distribución de mercancías**: +800 dinero, +8 lealtad, +5 astucia
- **Cobro de deudas**: +500 dinero, +15 respeto, +10 lealtad, -10 salud
- **Negociación con familias**: +600 dinero, +20 influencia, +8 lealtad, +10 astucia

## 5. RAMA NARRATIVA EXPANDIDA - RECHAZAR OFERTA

### Nuevas Estrategias de Investigación
- **Investigar primero**: +8 astucia, +3 respeto
- **Buscar aliados**: +5 respeto, +3 astucia
- **Acercarse a trabajadores**: +5 respeto, +3 astucia
- **Seguir escuchando**: +4 astucia

### Nuevas Estrategias de Robo
- **Robo diurno**: +4 astucia, -5 salud
- **Robo nocturno**: +5 astucia, -3 salud
- **Distracción de guardias**: +6 astucia, -2 salud
- **Esperar almuerzo**: +4 astucia
- **Distracción con camión**: +5 astucia, -3 salud
- **Infiltración como trabajador**: +6 astucia, +2 respeto

### Nuevas Estrategias de Entrada
- **Esperar distracción**: +4 astucia
- **Crear ruido**: +5 astucia
- **Ataque directo**: -15 salud, +5 respeto

### Nuevas Estrategias de Apertura
- **Forzar cerradura**: +4 astucia, -5 salud
- **Buscar llaves**: +5 astucia
- **Usar explosivos**: +3 astucia, -10 salud

### Nuevas Estrategias de Escape
- **Huir con cargamento**: -10 salud, +3 astucia
- **Esconder cargamento**: +5 astucia
- **Dividir cargamento**: +6 astucia, +30000 dinero

### Consecuencias del Robo
- **Continuar robos**: +10 respeto, +5 influencia, -5 salud
- **Lay bajo**: +5 astucia, +3 salud
- **Buscar aliados**: +5 respeto, +4 astucia

### Alianza con El Flaco Ariel
- **Vender cargamento**: +40000 dinero, +5 respeto
- **Protección**: +8 respeto, +3 lealtad
- **Trabajo conjunto**: +5 lealtad, +3 respeto

### Oportunidades de Crecimiento Independiente
- **Negocio de protección**: +1200 dinero, +25 influencia, +20 respeto, -5 salud
- **Red de información**: +800 dinero, +15 astucia, +15 respeto, +20 influencia
- **Prestamista**: +1500 dinero, +30 influencia, +25 respeto, -10 karma

### Eventos Aleatorios
- **Golpe de suerte**: +1000 dinero, +10 respeto
- **Problema inesperado**: -300 dinero, -10 salud
- **Oportunidad de negocio**: +600 dinero, +5 astucia
- **Amenaza nueva**: -5 respeto, -15 salud
- **Encuentro fortuito**: +800 dinero, +15 influencia

## 6. SISTEMA DE MECÁNICAS EXPANDIDO

### Nuevas Opciones de Resurrección
- **Perder Dinero**: -5000 dinero, salud al 75%
- **Perder Astucia**: -20 astucia, salud al 60%

### Nuevas Funciones de Sistema
- `can_afford_action(action_cost)`: Verifica si el jugador puede permitirse una acción
- `apply_consequences(choice_type)`: Aplica consecuencias automáticas por tipo de elección
- `check_relationship_status()`: Verifica estado de relaciones con facciones
- `combat_check()`: Sistema de combate mejorado
- `dynamic_consequences()`: Consecuencias dinámicas basadas en estado
- `random_event()`: Eventos aleatorios basados en estadísticas

### Tipos de Consecuencias Automáticas
- **Violent**: -5 karma, -5 salud, +3 respeto
- **Stealth**: +3 astucia, +2 karma
- **Loyal**: +5 lealtad, +2 respeto
- **Betrayal**: -10 lealtad, -5 karma, -5 respeto
- **Honest**: +3 karma, +2 respeto
- **Deceptive**: +2 astucia, -2 karma

### Sistema de Relaciones
- **Familia Costello**: Aliado/Amistoso/Neutral/Enemigo
- **Moretti**: Enemigo/Desconfiado/Neutral
- **El Flaco Ariel**: Aliado/Amistoso/Neutral

### Eventos Aleatorios
- **Lucky Encounter**: +100 dinero, +2 karma
- **Unfortunate Event**: -50 dinero, -2 salud
- **Neutral Event**: Sin cambios
- **Opportunity Event**: +3 respeto, +2 influencia
- **Danger Event**: -5 salud, -2 respeto

## 7. SISTEMA DE MUERTE Y CIERRE DE RAMAS

### La Parca - Sistema de Muerte
- **Representación visual**: La Parca aparece cuando la salud llega a 0
- **Opciones de resurrección**: Sacrificar dinero, astucia o lealtad
- **Precio de la vida**: Diferentes niveles de salud según el sacrificio
- **Aceptar la muerte**: Opción de terminar la partida honorablemente

### Cierre Positivo de Ramas
- **Escena de cierre**: Gian Marco sonriendo con fondo de Buenos Aires
- **Narrativa satisfactoria**: Resumen de logros en la rama
- **Transición fluida**: Conecta con el sistema de puntuación final

### Sistema de Estadísticas del Juego
- **Días en la mafia**: Contador de tiempo en el mundo criminal
- **Dinero total obtenido**: Acumulativo de todas las ganancias
- **Asesinatos cometidos**: Contador de muertes causadas
- **Días en prisión**: Tiempo total en prisión
- **Misiones completadas**: Número total de misiones exitosas
- **Aliados ganados**: Personas que se han aliado con el jugador
- **Enemigos creados**: Personas que se han convertido en enemigos
- **Territorio controlado**: Áreas bajo influencia del jugador

### Puntuación Final
- **Cálculo dinámico**: Basado en todas las estadísticas del juego
- **Bonificaciones**: Por dinero, días, misiones, aliados y territorio
- **Penalizaciones**: Por asesinatos, prisión y enemigos
- **Evaluación cualitativa**: Comentarios sobre el legado del jugador

### Opciones Post-Puntuación
- **Continuar en otra rama**: Mantener estadísticas y cambiar narrativa
- **Comenzar nueva vida**: Resetear todo para una partida completamente nueva
- **Salir del juego**: Terminar la experiencia

## 8. PERSONAJES DESARROLLADOS

### Don Costello
- **Más protagonismo** en la rama de lealtad
- **Historia familiar** expandida (origen siciliano)
- **Personalidad más profunda** con filosofías de vida
- **Múltiples interacciones** con diferentes niveles de confianza

### El Flaco Ariel
- **Personaje completamente desarrollado** con múltiples facetas
- **Sistema de alianzas** y trabajo conjunto
- **Historia de fondo** y motivaciones
- **Múltiples tipos de trabajo** (robo, protección, distribución)

### Los Moretti
- **Familia antagonista** completamente desarrollada
- **Sistema de seguridad** y rutinas
- **Múltiples estrategias** para enfrentarlos
- **Consecuencias dinámicas** de las acciones contra ellos

### Personajes Secundarios
- **El Tano Vittorio**: Brazo derecho de Don Costello
- **Carlos**: Amigo de la infancia de Gian Marco
- **Trabajadores del puerto**: Fuente de información
- **Anciano vendedor**: Sabiduría del barrio

## 8. PUNTOS DE DECISIÓN INTERMEDIOS

### Rama de Lealtad
- **15+ nuevos puntos de decisión** antes de la primera misión
- **Múltiples caminos** para obtener información
- **Consecuencias variadas** para cada elección
- **Sistema de confianza** con Don Costello

### Rama Solitaria
- **20+ nuevos puntos de decisión** en la planificación del robo
- **Múltiples estrategias** de investigación
- **Diferentes enfoques** para el robo
- **Sistema de alianzas** con El Flaco Ariel

### Sistema de Consecuencias
- **Cada decisión** afecta múltiples estadísticas
- **Consecuencias a largo plazo** que afectan futuras opciones
- **Sistema de reputación** dinámico
- **Eventos aleatorios** basados en estadísticas

## 9. COHERENCIA ENTRE RAMAS

### Sistema Unificado de Estadísticas
- **Mismas variables** en todas las ramas
- **Consecuencias consistentes** para acciones similares
- **Sistema de relaciones** que afecta todas las interacciones

### Personajes Consistentes
- **Mismos personajes** aparecen en múltiples ramas
- **Personalidades consistentes** a través de toda la historia
- **Historia de fondo** compartida entre ramas

### Mecánicas Unificadas
- **Sistema de combate** consistente
- **Consecuencias de salud** uniformes
- **Sistema de dinero** coherente

## 10. RECURSOS VISUALES UTILIZADOS

### Personajes
- **Gian Marco**: 2 variantes (neutral, sonriendo)
- **El Flaco Ariel**: 2 variantes
- **Moretti**: 3 variantes (1, 2, viejo)
- **Don Costello**: 1 variante
- **Otros personajes**: Cantinero, sombra, parca, etc.

### Fondos
- **bg_street_night2**: Nueva ubicación para el bar
- **bg_warehouse_night**: Almacén de los Moretti
- **bg_room**: Apartamento de Gian Marco
- **bg_luxurious_room**: Estudio de Don Costello

## 11. MEJORAS TÉCNICAS

### Código Python
- **Funciones reutilizables** para estadísticas
- **Sistema de validación** de rangos
- **Cálculos dinámicos** de consecuencias
- **Manejo de errores** mejorado

### Estructura del Proyecto
- **Archivos organizados** por funcionalidad
- **Labels consistentes** entre archivos
- **Sistema de saltos** coherente
- **Documentación** completa

## 12. SISTEMA DE MENÚ Y NAVEGACIÓN

### Menú Principal
- **Continuar historia principal**: Acceso a ramas narrativas
- **Misiones secundarias**: Sistema de misiones para ganar dinero y reputación
- **Sistema de comercio**: Inversiones y negocios
- **Estadísticas detalladas**: Vista completa del progreso del jugador
- **Descanso y recuperación**: Sistema de salud y descanso

### Navegación del Juego
- **Acceso directo** a todas las funcionalidades
- **Sistema de verificación** de victoria en puntos clave
- **Mostrar estado actual** del jugador
- **Requisitos del siguiente nivel** claramente visibles

## 13. PRÓXIMOS PASOS RECOMENDADOS

### Contenido Adicional
- **Más ramas narrativas** para otros personajes
- **Sistema de misiones** más complejas y encadenadas
- **Eventos aleatorios** más elaborados
- **Sistema de logros** y recompensas especiales

### Mejoras Técnicas
- **Sistema de guardado** mejorado con múltiples slots
- **Interfaz de estadísticas** visual con gráficos
- **Sistema de sonido** expandido con música contextual
- **Efectos visuales** adicionales para transiciones

### Balance del Juego
- **Ajuste fino** de las estadísticas y requisitos
- **Pruebas de jugabilidad** extensivas
- **Feedback de usuarios** para ajustes
- **Documentación de balance** detallada

---

## Conclusión

Las mejoras implementadas han transformado OMERTA de un visual novel básico a una experiencia narrativa rica y compleja con un sistema completo de progresión económica, reputación, muerte y cierre de ramas. El sistema de escalas de reputación (NOVATO → MATON → JEFE → COSIGLIERI → DON → CAPI DI TUTTI CAPI) proporciona un objetivo claro y motivador para el jugador.

El proyecto ahora ofrece:
- **Sistema de estadísticas expandido** con 7 variables principales
- **Sistema de reputación** con 7 escalas claras y objetivo final
- **Sistema económico completo** con múltiples formas de ganar dinero
- **Misiones secundarias** para progresión consistente
- **Sistema de inversiones** para ingresos pasivos
- **Múltiples ramas narrativas** con más de 35 nuevos puntos de decisión
- **Personajes desarrollados** con historias de fondo ricas
- **Sistema de consecuencias** dinámico y coherente
- **Menú principal** que permite acceso a todas las funcionalidades
- **Sistema de muerte** con La Parca y opciones de resurrección
- **Cierre positivo de ramas** con Gian Marco sonriendo
- **Puntuación final completa** con estadísticas detalladas del juego
- **Sistema de reinicio** para múltiples partidas

### **Sistema de Muerte y Cierre**
- **La Parca** aparece cuando la salud llega a 0, ofreciendo resurrección a cambio de sacrificios
- **Cierres positivos** de cada rama muestran a Gian Marco sonriendo con el fondo de Buenos Aires
- **Puntuación final** incluye días en la mafia, dinero total, asesinatos, prisión, misiones, aliados, enemigos y territorio
- **Evaluación cualitativa** del legado del jugador basada en su puntuación total

### **Experiencia de Juego Completa**
El juego termina cuando el jugador alcanza el status de **CAPI DI TUTTI CAPI**, convirtiéndose en el jefe de todos los jefes de Buenos Aires. Sin embargo, cada rama narrativa también tiene su propio cierre satisfactorio, creando una experiencia de juego completa donde:

- **Cada decisión** tiene consecuencias significativas
- **La muerte** es una experiencia narrativa rica con La Parca
- **Cada rama** se cierra de manera satisfactoria
- **La puntuación final** refleja toda la experiencia del jugador
- **Múltiples partidas** son posibles con el sistema de reinicio

OMERTA ahora es una experiencia narrativa verdaderamente completa, donde cada final se siente satisfactorio y cada muerte es una oportunidad para reflexionar sobre las decisiones tomadas, creando un juego que puede ser jugado múltiples veces con resultados completamente diferentes.
