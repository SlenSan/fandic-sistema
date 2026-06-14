/**
 * api.js — Servicio de comunicación con el backend FANDIC v2
 */

const API_BASE = 'http://localhost:5000/api';

const ApiService = {

  // ---- PROYECTOS ----
  async getProyectos(filtro = '') {
    const url = filtro
      ? `${API_BASE}/proyectos?q=${encodeURIComponent(filtro)}`
      : `${API_BASE}/proyectos`;
    const res = await fetch(url);
    if (!res.ok) throw new Error('Error al obtener proyectos');
    return res.json();
  },

  async getProyecto(id) {
    const res = await fetch(`${API_BASE}/proyectos/${id}`);
    if (!res.ok) throw new Error('Proyecto no encontrado');
    return res.json();
  },

  async crearProyecto(datos) {
    const res = await fetch(`${API_BASE}/proyectos`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(datos)
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.mensaje || 'Error al crear proyecto');
    return data;
  },

  async actualizarProyecto(id, datos) {
    const res = await fetch(`${API_BASE}/proyectos/${id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(datos)
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.mensaje || 'Error al actualizar');
    return data;
  },

  async cambiarEstado(id, estado) {
    const res = await fetch(`${API_BASE}/proyectos/${id}/estado`, {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ estado })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.mensaje || 'Error al cambiar estado');
    return data;
  },

  async eliminarProyecto(id) {
    const res = await fetch(`${API_BASE}/proyectos/${id}`, { method: 'DELETE' });
    if (!res.ok) throw new Error('Error al eliminar proyecto');
    return res.json();
  },

  // ---- EVIDENCIAS DE PROYECTOS ----
  async subirEvidencia(formData) {
    const res = await fetch(`${API_BASE}/evidencias`, {
      method: 'POST',
      body: formData
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.mensaje || 'Error al subir evidencia');
    return data;
  },

  async getEvidencias(proyectoId) {
    const res = await fetch(`${API_BASE}/evidencias/${proyectoId}`);
    if (!res.ok) throw new Error('Error al obtener evidencias');
    return res.json();
  },

  // ---- INFORMES ----
  async crearInforme(formData) {
  const res = await fetch(`${API_BASE}/informes`, {
    method: 'POST',
    body: formData
  });
  const data = await res.json();
  if (!res.ok) throw new Error(data.mensaje || 'Error al crear informe');
  return data;
},

async actualizarInforme(id, formData) {
  const res = await fetch(`${API_BASE}/informes/${id}`, {
    method: 'PUT',
    body: formData
  });

  const data = await res.json();

  if (!res.ok) {
    throw new Error(data.mensaje || 'Error al actualizar informe');
  }

  return data;
},



  async getInformes(programa = '', anio = '') {
    let url = `${API_BASE}/informes?`;
    if (programa) url += `programa=${programa}&`;
    if (anio)     url += `anio=${anio}`;
    const res = await fetch(url);
    if (!res.ok) throw new Error('Error al obtener informes');
    return res.json();
  },

  async getInforme(id) {
    const res = await fetch(`${API_BASE}/informes/${id}`);
    if (!res.ok) throw new Error('Informe no encontrado');
    return res.json();
  },

  async eliminarInforme(id) {
    const res = await fetch(`${API_BASE}/informes/${id}`, { method: 'DELETE' });
    if (!res.ok) throw new Error('Error al eliminar informe');
    return res.json();
  },

  async getAniosInforme(programa) {
    const res = await fetch(`${API_BASE}/informes/anios/${programa}`);
    if (!res.ok) throw new Error('Error al obtener años');
    return res.json();
  },

  async agregarEvidenciasInforme(informeId, formData) {
    const res = await fetch(`${API_BASE}/informes/${informeId}/evidencias`, {
      method: 'POST',
      body: formData
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.mensaje || 'Error al subir evidencias');
    return data;
  },

  // ---- ESTUDIANTES ----
  async getEstudiantes() {
    const res = await fetch(`${API_BASE}/estudiantes`);
    if (!res.ok) throw new Error('Error al obtener estudiantes');
    return res.json();
  },

  async crearEstudiante(datos) {
    const res = await fetch(`${API_BASE}/estudiantes`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(datos)
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.mensaje || 'Error al crear estudiante');
    return data;
  },

  // ---- UNIVERSIDADES ----
  async getUniversidades() {
    const res = await fetch(`${API_BASE}/universidades`);
    if (!res.ok) throw new Error('Error al obtener universidades');
    return res.json();
  },

  async crearUniversidad(datos) {
    const res = await fetch(`${API_BASE}/universidades`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(datos)
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.mensaje || 'Error al crear universidad');
    return data;
  }
};
