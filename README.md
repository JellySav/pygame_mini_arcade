<div align="center">

# PyGame Mini Arcade Series

**Una colección modular de minijuegos retro desarrollados en Python y Pygame.**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pygame](https://img.shields.io/badge/Pygame-2.5%2B-green.svg?style=for-the-badge&logo=pygame&logoColor=white)](https://www.pygame.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

[Características](#-características) • [Instalación](#-instalación-rápida) • [Catálogo de Juegos](#-catálogo-de-juegos) • [Roadmap](#-roadmap-de-futuros-juegos) • [Arquitectura](#-arquitectura-del-proyecto)

</div>

---

## Descripción General

**PyGame Space Arcade** es un ecosistema de minijuegos diseñados con un enfoque en **Programación Orientada a Objetos (POO)** y **arquitectura modular**. El proyecto cuenta con un **Launcher unificado** que permite navegar entre distintos juegos temáticos sin necesidad de reiniciar la ventana de Pygame.

Ideal tanto para jugar como para aprender cómo estructurar proyectos de videojuegos escalables en Python.

---

## Características

* 🎮 **Launcher Integrado:** Menú principal interactivo con navegación por teclado (`↑`, `↓`, `ENTER`).
* 🔄 **Control de Estado Fluido:** Sal al menú principal en cualquier momento presionando `ESC` sin perder estabilidad en la app.
* 📦 **Estructura Modular:** Cada juego funciona como un módulo independiente dentro del paquete `games/`.
* ⚡ **Arquitectura Sprite-Driven:** Optimización de rendimiento utilizando `pygame.sprite.Group` y detección eficiente de colisiones.

---

## Catálogo de Juegos

### 🐱 1. PyGame CatSpace `[Estado: JUGABLE ✅]`
* **Género:** Space Shooter / Arcade
* **Mecánica:** Pilotas una nave gatuna en el espacio exterior. Dispara ovillos de lana para destruir las oleadas de ratones espaciales y sumar puntos antes de que te colisionen.
* **Controles:**
  * `←` `→` : Mover al gato horizontalmente.
  * `ESPACIO` : Disparar ovillos de lana.
  * `R` : Reiniciar la partida en pantalla de Game Over.
  * `ESC` : Volver al menú principal.

---

## Roadmap de Futuros Juegos (Próximas Actualizaciones)

La serie se expandirá periódicamente con nuevos títulos con mecánicas y física únicas:

```text
 ── 🐱 CatSpace           [✅ Lanzado]
 ── 🐍 SnakeAppleSpace    [🚧 En Desarrollo - Q3 2026]
 ── 🐶 DogSearch          [💡 En Planificación]
 ── 🐟 FishDodge          [💡 En Planificación]
 ── 🛸 AlienStack         [💡 En Planificación]
````

### 🐍 2. PyGame SnakeAppleSpace [Próximamente]
* **Género:** Arcade / Física

* **Concepto:** Una reinvención del Snake clásico en gravedad cero. La serpiente flota con inercia y fricción espacial, haciendo que atrapar manzanas gravitacionales sea un reto de precisión física.

### 🐶 3. PyGame DogSearch [Próximamente]
* **Género:** Puzzle / Rastreo 2D

* **Concepto:** Un perrito astronauta debe usar un sistema de partículas de olor para encontrar huesos ocultos en laberintos espaciales procedurales antes de que se agote su tanque de oxígeno.

### 🐟 4. PyGame FishDodge [En Lista de Espera]
* **Género:** Endless Runner Vertical

* **Concepto:** Un pez robot navega por ríos intergalácticos esquivando anzuelos mecánicos y basura espacial mientras recolecta baterías de plasma.

## Arquitectura del Proyecto
El proyecto está diseñado de forma modular para facilitar la adición de nuevos minijuegos:

````Plaintext
pygame-mini-arcade/
│
├── main.py                  # Launcher principal y gestor de estados
├── requirements.txt         # Dependencias del proyecto
├── README.md                # Documentación principal
│
├── assets/                  # Fuentes, audios y sprites compartidos
│
└── games/                   # Módulos independientes de cada juego
    ├── __init__.py
    ├── cat_space.py         # Módulo de CatSpace
    ├── snake_apple_space.py # Módulo de SnakeAppleSpace (En dev)
    └── dog_search.py        # Módulo de DogSearch (En dev)
````


## Instalación Rápida
Requisitos Previos
Tener instalado Python 3.8 o superior.
Git instalado en tu sistema.

### Pasos

Paso 1 - Clona el repositorio:

````Bash
git clone [https://github.com/TU-USUARIO/pygame-space-arcade.git](https://github.com/TU-USUARIO/pygame-space-arcade.git)
cd pygame-space-arcade
````

Paso 2 - Crea y activa un entorno virtual (opcional pero recomendado):

```Bash
# En Windows:
python -m venv venv
venv\Scripts\activate


# En macOS/Linux:
python3 -m venv venv
source venv/bin/activate
````

Paso 3 - Instala las dependencias:

```Bash
pip install -r requirements.txt
````

Paso 4 - Ejecuta el Arcade:

````Bash
python main.py
````

## Contribuciones y Sugerencias
¡Las contribuciones son bien recibidas! Si quieres agregar un nuevo juego a la serie o mejorar uno existente:

* Haz un Fork del proyecto.

* Crea tu rama de función (git checkout -b feature/NuevoJuego).

* Guarda tus cambios (git commit -m 'feat: Add NuevoJuego').

* Haz Push a la rama (git push origin feature/NuevoJuego).

* Abre un Pull Request.


## Licencia
Este proyecto está bajo la Licencia MIT. Consulta el archivo LICENSE para más detalles.


---

### Tip para subir la actualización a GitHub:

Una vez que guardes los cambios en tu archivo `README.md` local, solo ejecuta estos comandos en tu terminal para actualizar el repo en GitHub:

```bash
git add README.md
git commit -m "docs: update README with full documentation and roadmap"
git push origin main
````
