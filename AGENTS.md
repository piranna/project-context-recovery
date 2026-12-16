# AGENTS.md: project-context-recovery

The complete skill package has not been imported into this seed. Do not recreate `skill/SKILL.md` or its references; import and reconcile the owner's complete package before auditing or modifying the skill.

Mantén el skill existente en `skill/`, siguiendo Agent Skills y sus referencias. No convertir ejemplos de tvDE en reglas genéricas. Lee `skill/SKILL.md`, las referencias necesarias, `docs/spec/SPECIFICATION.md` y `docs/spec/IMPLEMENTATION.md` según la tarea. No cargues `docs/history/` salvo consulta histórica/recovery. Preserva YAML, nombres, enlaces y formato de paquete. No afirmar que se ejecutó una prueba que no se ha hecho. No editar proyectos objetivo sin autorización: recuperar documentación no autoriza modificar código.

Para un cambio de contrato aprobado, archiva la cláusula literal anterior, razón (o no indicada), autorización y sucesor en `docs/history/DECISIONS.md`; retírala de todas las reglas vigentes, incluido SKILL.md y sus referencias, y actualiza pruebas, ejemplos y mapeo. No reintroducir reglas retiradas en prompts. No debilitar invariantes sin autorización explícita. Validar front matter, referencias, ZIP, longitud de bootstrap y pruebas con casos de recuperación parcial, repo existente y cambios contradictorios; distinguir inspección de ejecución end-to-end. No publiques paquetes o repositorios sin petición expresa.

Mantén la descripción breve del repositorio coherente con el README y REQ-SK-09. No la confundas con el campo description del front matter del skill. Los ZIP distributables y prompts de inicialización son artefactos de transporte, no fuentes canónicas ni contexto rutinario. No los incluyas en el árbol versionado por defecto.
