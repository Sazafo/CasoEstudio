from django.contrib import admin
from django.urls import path
from core import views


urlpatterns = [

    # ==================================================
    # ADMIN
    # ==================================================

    path(
        'admin/',
        admin.site.urls
    ),


    # ==================================================
    # DASHBOARD
    # ==================================================

    path(
        '',
        views.inicio,
        name='inicio'
    ),


    # ==================================================
    # NO CONFORMIDADES
    # ==================================================

    path(
        'no-conformidades/',
        views.no_conformidades,
        name='no_conformidades'
    ),

    path(
        'no-conformidades/nueva/',
        views.nueva_no_conformidad,
        name='nueva_no_conformidad'
    ),

    path(
        'no-conformidades/detalle/',
        views.detalle_no_conformidad,
        name='detalle_no_conformidad'
    ),

    path(
        'no-conformidades/editar/',
        views.editar_no_conformidad,
        name='editar_no_conformidad'
    ),


    # ==================================================
    # ANÁLISIS INTELIGENTE
    # ==================================================

    path(
        'analisis-inteligente/',
        views.analisis_inteligente,
        name='analisis_inteligente'
    ),

    path(
        'analisis-inteligente/configuracion/',
        views.configuracion_ia,
        name='configuracion_ia'
    ),

    path(
        'analisis-inteligente/entrenamiento/',
        views.entrenamiento_ia,
        name='entrenamiento_ia'
    ),

    path(
        'analisis-inteligente/casos-similares/',
        views.casos_similares,
        name='casos_similares'
    ),

    path(
        'analisis-inteligente/agrupacion-recurrencia/',
        views.recurrencia_ia,
        name='recurrencia_ia'
    ),

    path(
        'analisis-inteligente/historial-modelos/',
        views.historial_modelos,
        name='historial_modelos'
    ),


    # ==================================================
    # USUARIOS, ROLES Y PERMISOS
    # ==================================================

    path(
        'usuarios/',
        views.usuarios,
        name='usuarios'
    ),

    path(
        'usuarios/nuevo/',
        views.nuevo_usuario,
        name='nuevo_usuario'
    ),

    path(
        'usuarios/editar/',
        views.editar_usuario,
        name='editar_usuario'
    ),

    path(
        'usuarios/roles-permisos/',
        views.roles_permisos,
        name='roles_permisos'
    ),


    # ==================================================
    # AUDITORÍAS
    # ==================================================

    path(
        'auditorias/',
        views.auditorias,
        name='auditorias'
    ),

    path(
        'auditorias/nueva/',
        views.nueva_auditoria,
        name='nueva_auditoria'
    ),

    path(
        'auditorias/detalle/',
        views.detalle_auditoria,
        name='detalle_auditoria'
    ),

    path(
        'auditorias/editar/',
        views.editar_auditoria,
        name='editar_auditoria'
    ),

    path(
        'auditorias/hallazgos/',
        views.hallazgos_auditoria,
        name='hallazgos_auditoria'
    ),


    # ==================================================
    # INSPECCIONES Y CONTROL DE CALIDAD
    # ==================================================

    path(
        'inspecciones/',
        views.inspecciones,
        name='inspecciones'
    ),

    path(
        'inspecciones/nueva/',
        views.nueva_inspeccion,
        name='nueva_inspeccion'
    ),

    path(
        'inspecciones/detalle/',
        views.detalle_inspeccion,
        name='detalle_inspeccion'
    ),

    path(
        'inspecciones/editar/',
        views.editar_inspeccion,
        name='editar_inspeccion'
    ),

    path(
        'inspecciones/resultado/',
        views.resultado_inspeccion,
        name='resultado_inspeccion'
    ),


    # ==================================================
    # EQUIPOS DE MEDICIÓN Y CALIBRACIÓN
    # ==================================================

    path(
        'equipos/',
        views.equipos,
        name='equipos'
    ),

    path(
        'equipos/nuevo/',
        views.nuevo_equipo,
        name='nuevo_equipo'
    ),

    path(
        'equipos/detalle/',
        views.detalle_equipo,
        name='detalle_equipo'
    ),

    path(
        'equipos/calibracion/',
        views.registrar_calibracion,
        name='registrar_calibracion'
    ),

    path(
        'equipos/historial/',
        views.historial_equipo,
        name='historial_equipo'
    ),


    # ==================================================
    # CAPACITACIONES Y COMPETENCIAS
    # ==================================================

    path(
        'capacitaciones/',
        views.capacitaciones,
        name='capacitaciones'
    ),

    path(
        'capacitaciones/nueva/',
        views.nueva_capacitacion,
        name='nueva_capacitacion'
    ),

    path(
        'capacitaciones/asignar/',
        views.asignar_capacitacion,
        name='asignar_capacitacion'
    ),

    path(
        'capacitaciones/completar/',
        views.completar_capacitacion,
        name='completar_capacitacion'
    ),

    path(
        'capacitaciones/competencias/',
        views.competencias,
        name='competencias'
    ),

    path(
        'capacitaciones/perfil-competencias/',
        views.perfil_competencias,
        name='perfil_competencias'
    ),

]