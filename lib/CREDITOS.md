# lib/: la maqueta 3D del boletín

Estos dos ficheros los carga la lámina «recorrido» de un gráfico, y solo cuando esa lámina
entra en pantalla. El código fuente y el modo de regenerarlos están en `_gen/escena/`.

| Fichero | Qué es | Licencia |
|---|---|---|
| `escena.min.js` | La escena, empaquetada con [three.js](https://threejs.org) 0.188.0 | three.js: MIT |
| `modelos.glb` | Nueve modelos de [Kenney](https://kenney.nl) (edificios, garaje, árboles, fuente, camión y bandera), sacados de sus «starter kits» oficiales en GitHub (`KenneyNL`), con el color horneado en los vértices y sin texturas | CC0 1.0 |

La forma de usar three.js sigue las guías «Three.js Skills» de CloudAI-X (MIT), que se usaron como
referencia y no se redistribuyen aquí.
