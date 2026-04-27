============================================================
ZERNYX BACKUP TOOL PRO
============================================================

Creado por:
Matias Frutos · ZERNYX

------------------------------------------------------------
DESCRIPCION
------------------------------------------------------------

ZERNYX Backup Tool PRO es una herramienta de escritorio creada
en Python para realizar backups locales de carpetas.

Esta version permite ver el arbol completo de carpetas y archivos
del origen, marcar o desmarcar que elementos copiar y ejecutar el
backup de forma controlada.

Pensado para uso tecnico, pymes, oficinas, talleres, mantenimiento,
administracion y resguardo rapido de informacion importante.

------------------------------------------------------------
FUNCIONES PRINCIPALES
------------------------------------------------------------

- Seleccionar carpeta origen.
- Seleccionar carpeta destino.
- Visualizar arbol de carpetas y archivos.
- Marcar o desmarcar elementos manualmente.
- Marcar todo.
- Desmarcar todo.
- Marcar solo carpetas.
- Marcar solo archivos.
- Expandir arbol.
- Contraer arbol.
- Recargar arbol.
- Crear carpeta de backup con fecha y hora.
- Iniciar backup.
- Pausar backup.
- Reanudar backup.
- Cancelar backup.
- Barra de progreso real.
- Estado del archivo actual.
- Registro de historial en TXT.
- Abrir carpeta destino al finalizar.

------------------------------------------------------------
ESTRUCTURA DEL PROYECTO
------------------------------------------------------------

ZERNYX-Backup-Tool-PRO/
|
|-- zernyx_backup_tool.py
|-- ejecutar.bat
|-- README.txt
|-- backup_historial.txt   Se genera automaticamente

------------------------------------------------------------
REQUISITOS
------------------------------------------------------------

- Windows
- Python 3 instalado
- Tkinter incluido con Python

Para verificar Python:

python --version

Si el comando no funciona, instalar Python desde su sitio oficial
y marcar la opcion:

Add Python to PATH

durante la instalacion.

------------------------------------------------------------
COMO EJECUTAR
------------------------------------------------------------

Opcion recomendada:

1. Abrir la carpeta del proyecto.
2. Hacer doble click en:

ejecutar.bat

O desde CMD:

python zernyx_backup_tool.py

------------------------------------------------------------
COMO USAR
------------------------------------------------------------

1. Abrir la aplicacion.
2. Presionar "Seleccionar origen".
3. Elegir la carpeta que contiene los archivos a copiar.
4. La aplicacion cargara el arbol de carpetas y archivos.
5. Marcar o desmarcar los elementos que se desean copiar.
6. Presionar "Seleccionar destino".
7. Elegir donde se guardara el backup.
8. Opcionalmente activar:
   - Crear carpeta de backup con fecha y hora.
   - Abrir destino al finalizar.
9. Presionar "INICIAR BACKUP".
10. Esperar a que finalice el proceso.

------------------------------------------------------------
HERRAMIENTAS DE SELECCION
------------------------------------------------------------

Marcar todo:
Marca todos los archivos y carpetas del arbol.

Desmarcar todo:
Quita toda la seleccion.

Solo carpetas:
Marca solamente las carpetas.

Solo archivos:
Marca solamente los archivos.

Expandir:
Abre todo el arbol para visualizar el contenido.

Contraer:
Cierra el arbol y deja visible la carpeta principal.

Recargar arbol:
Vuelve a leer la carpeta origen.

------------------------------------------------------------
CONTROLES DE BACKUP
------------------------------------------------------------

INICIAR BACKUP:
Comienza la copia de los archivos seleccionados.

PAUSAR:
Pausa temporalmente la copia.

REANUDAR:
Continua el backup pausado.

CANCELAR:
Cancela el proceso actual.

------------------------------------------------------------
HISTORIAL
------------------------------------------------------------

La aplicacion genera automaticamente un archivo llamado:

backup_historial.txt

En este archivo se registran:

- Fecha y hora.
- Carpeta origen.
- Carpeta destino.
- Resultado del backup.
- Errores detectados.

------------------------------------------------------------
NOTAS IMPORTANTES
------------------------------------------------------------

- La herramienta no elimina archivos originales.
- La carpeta origen no se modifica.
- Solo se copian los archivos seleccionados.
- Si existe una carpeta de backup con el mismo nombre,
  se crea una nueva con numeracion adicional.
- Los errores de copia se registran en el historial.
- La pausa no detiene un archivo a medio copiar; se aplica entre archivos.

------------------------------------------------------------
CASOS DE USO
------------------------------------------------------------

- Backup de documentos administrativos.
- Backup de carpetas de clientes.
- Resguardo de fotos tecnicas.
- Copia de configuraciones.
- Copia de proyectos.
- Respaldo de reportes.
- Backup de archivos importantes antes de formatear una PC.
- Copias internas para pymes y talleres.

------------------------------------------------------------
MEJORAS FUTURAS
------------------------------------------------------------

- Comprimir backup en ZIP.
- Backup incremental.
- Comparar archivos antes de copiar.
- Excluir archivos por extension.
- Programar backups automaticos.
- Crear perfiles de backup.
- Generar reporte PDF.
- Agregar modo oscuro.
- Convertir a ejecutable .exe.
- Agregar notificaciones de Windows.

------------------------------------------------------------
CREDITOS
------------------------------------------------------------

Desarrollo realizado por Matias Frutos · ZERNYX

============================================================