from django.shortcuts import render


# ==================================================
# DASHBOARD
# ==================================================

def inicio(request):
    return render(request, 'core/inicio.html')


# ==================================================
# NO CONFORMIDADES
# ==================================================

def no_conformidades(request):
    return render(request, 'core/no_conformidades.html')


def nueva_no_conformidad(request):
    return render(request, 'core/nueva_no_conformidad.html')


def detalle_no_conformidad(request):
    return render(request, 'core/detalle_no_conformidad.html')


def editar_no_conformidad(request):
    return render(request, 'core/editar_no_conformidad.html')


# ==================================================
# ANÁLISIS INTELIGENTE
# ==================================================

def analisis_inteligente(request):
    return render(request, 'core/analisis_inteligente.html')


def configuracion_ia(request):
    return render(request, 'core/configuracion_ia.html')


def entrenamiento_ia(request):
    return render(request, 'core/entrenamiento_ia.html')


def casos_similares(request):
    return render(request, 'core/casos_similares.html')


def recurrencia_ia(request):
    return render(request, 'core/recurrencia_ia.html')


def historial_modelos(request):
    return render(request, 'core/historial_modelos.html')


# ==================================================
# USUARIOS, ROLES Y PERMISOS
# ==================================================

def usuarios(request):
    return render(request, 'core/usuarios.html')


def nuevo_usuario(request):
    return render(request, 'core/nuevo_usuario.html')


def editar_usuario(request):
    return render(request, 'core/editar_usuario.html')


def roles_permisos(request):
    return render(request, 'core/roles_permisos.html')


# ==================================================
# AUDITORÍAS
# ==================================================

def auditorias(request):
    return render(request, 'core/auditorias.html')


def nueva_auditoria(request):
    return render(request, 'core/nueva_auditoria.html')


def detalle_auditoria(request):
    return render(request, 'core/detalle_auditoria.html')


def editar_auditoria(request):
    return render(request, 'core/editar_auditoria.html')


def hallazgos_auditoria(request):
    return render(request, 'core/hallazgos_auditoria.html')


# ==================================================
# INSPECCIONES Y CONTROL DE CALIDAD
# ==================================================

def inspecciones(request):
    return render(request, 'core/inspecciones.html')


def nueva_inspeccion(request):
    return render(request, 'core/nueva_inspeccion.html')


def detalle_inspeccion(request):
    return render(request, 'core/detalle_inspeccion.html')


def editar_inspeccion(request):
    return render(request, 'core/editar_inspeccion.html')


def resultado_inspeccion(request):
    return render(request, 'core/resultado_inspeccion.html')


# ==================================================
# EQUIPOS DE MEDICIÓN Y CALIBRACIÓN
# ==================================================

def equipos(request):
    return render(request, 'core/equipos.html')


def nuevo_equipo(request):
    return render(request, 'core/nuevo_equipo.html')


def detalle_equipo(request):
    return render(request, 'core/detalle_equipo.html')


def registrar_calibracion(request):
    return render(request, 'core/registrar_calibracion.html')


def historial_equipo(request):
    return render(request, 'core/historial_equipo.html')


# ==================================================
# CAPACITACIONES Y COMPETENCIAS
# ==================================================

def capacitaciones(request):
    return render(request, 'core/capacitaciones.html')


def nueva_capacitacion(request):
    return render(request, 'core/nueva_capacitacion.html')


def asignar_capacitacion(request):
    return render(request, 'core/asignar_capacitacion.html')


def completar_capacitacion(request):
    return render(request, 'core/completar_capacitacion.html')


def competencias(request):
    return render(request, 'core/competencias.html')


def perfil_competencias(request):
    return render(request, 'core/perfil_competencias.html')