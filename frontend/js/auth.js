/**
 * auth.js — Gestión de sesión FANDIC v3
 */

const Auth = (() => {
  const API = 'http://localhost:5000/api';

  function getUser() {
    const data = sessionStorage.getItem('fandic_user');
    return data ? JSON.parse(data) : null;
  }

  function setUser(user) {
    sessionStorage.setItem('fandic_user', JSON.stringify(user));
  }

  function clearUser() {
    sessionStorage.removeItem('fandic_user');
  }

  function isLoggedIn() {
    return getUser() !== null;
  }

  function getRole() {
    const u = getUser();
    return u ? u.rol : null;
  }

  function isAdmin() {
    return getRole() === 'administrador';
  }

  // ===== LOGIN =====

  async function login(correo, contrasena) {
    const res = await fetch(`${API}/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ correo, contrasena })
    });

    const data = await res.json();

    if (!res.ok) {
      throw new Error(data.mensaje || 'Credenciales incorrectas');
    }

    setUser(data.usuario);
    return data.usuario;
  }

  async function registrar(nombre, correo, contrasena) {
    const res = await fetch(`${API}/auth/registrar`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        nombre,
        correo,
        contrasena,
        rol: 'administrador'
      })
    });

    const data = await res.json();

    if (!res.ok) {
      throw new Error(data.mensaje || 'Error al registrarse');
    }

    return data;
  }

  // ===== LOGOUT =====

  function logout() {
    clearUser();
    window.location.href = '../index.html';
  }

  // ===== PERMISOS =====

  function canWrite() {
    return isLoggedIn() && isAdmin();
  }

  function requireWrite() {
    if (!canWrite()) {
      alert('Debe iniciar sesión para acceder a esta opción.');
      return false;
    }
    return true;
  }

  function requireAdmin() {
    if (!isLoggedIn() || !isAdmin()) {
      window.location.href = '../index.html';
      return false;
    }
    return true;
  }

  function showLoginRequired() {
    alert('Debe iniciar sesión como administrador para continuar.');
  }

  // ===== NAVBAR =====

  function updateNavbar() {
    const user = getUser();

    const loginLink = document.getElementById('nav-login');
    const logoutLink = document.getElementById('nav-logout');
    const userName = document.getElementById('nav-user-name');

    if (loginLink) {
      loginLink.classList.toggle('hidden', isLoggedIn());
    }

    if (logoutLink) {
      logoutLink.classList.toggle('hidden', !isLoggedIn());
    }

    if (userName) {
      if (user) {
        userName.textContent = '👤 ' + user.nombre.split(' ')[0];
        userName.classList.remove('hidden');
      } else {
        userName.classList.add('hidden');
      }
    }
  }

  return {
    getUser,
    setUser,
    isLoggedIn,
    getRole,
    isAdmin,
    canWrite,
    requireWrite,
    requireAdmin,
    showLoginRequired,
    login,
    registrar,
    logout,
    updateNavbar
  };
})();

document.addEventListener('DOMContentLoaded', () => {
  Auth.updateNavbar();
});