<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

const logout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('role')
  router.push('/login')
}
</script>

<template>
  <div class="sidebar d-flex flex-column flex-shrink-0 bg-white border-end">

    <div class="brand d-flex align-items-center gap-2 p-3 border-bottom mb-3">
      <span class="brand-icon text-white">🏔️</span>
      <div>
        <div class="fw-bold">Trekking</div>
        <div class="text-muted small">Staff Panel</div>
      </div>
    </div>

    <div class="nav flex-column px-2 gap-1">
      <router-link to="/staff/dashboard" class="nav-link" active-class="active">
        <span class="me-3 fs-5">🏠</span> Dashboard
      </router-link>

      <router-link to="/staff/treks" class="nav-link" active-class="active">
        <span class="me-3 fs-5">🥾</span> My Treks
      </router-link>
    </div>

    <div class="px-2 pb-3 mt-auto border-top pt-2">
      <button class="btn btn-outline-danger w-100 text-start" @click="logout">
        <span class="me-3 fs-5">🚪</span> Logout
      </button>
    </div>
  </div>
</template>

<style scoped>
.sidebar {
  width: 250px;
  height: 100vh;
  position: sticky;
  top: 0;
}

.brand-icon {
  width: 40px;
  height: 40px;
  border-radius: 10px;
  background: linear-gradient(120deg, #0f766e, #14b8a6);
  display: flex;
  align-items: center;
  justify-content: center;
}

.sidebar .nav-link {
  display: flex;
  align-items: center;
  padding: 12px 20px;
  color: #495057;
  font-weight: 500;
  border-radius: 8px;
  text-decoration: none;
}

.sidebar .nav-link:hover {
  background-color: #f2f8f6;
}

.sidebar .nav-link.active {
  background-color: #e6f7f4 !important;
  color: #0f766e !important;
  font-weight: 600;
}
</style>