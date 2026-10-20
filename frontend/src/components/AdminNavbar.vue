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
  <div class="sidebar d-flex flex-column flex-shrink-0">

    <div class="brand">
      <span class="brand-icon">🏔️</span>
      <div>
        <div class="brand-name">Trekking</div>
        <div class="brand-sub">Admin Panel</div>
      </div>
    </div>

    <div class="nav flex-column px-3 gap-1">
      <router-link to="/admin/dashboard" class="nav-link" active-class="active">
        <span class="link-icon">🏠</span> Dashboard
      </router-link>

      <router-link to="/admin/treks" class="nav-link" active-class="active">
        <span class="link-icon">🥾</span> Treks
      </router-link>

      <router-link to="/admin/staff" class="nav-link" active-class="active">
        <span class="link-icon">🧭</span> Staff
      </router-link>

      <router-link to="/admin/users" class="nav-link" active-class="active">
        <span class="link-icon">👥</span> Users (Trekkers)
      </router-link>

      <router-link to="/admin/bookings" class="nav-link" active-class="active">
        <span class="link-icon">📅</span> Bookings
      </router-link>

      <router-link to="/admin/report" class="nav-link" active-class="active">
        <span class="link-icon">📊</span> Report
      </router-link>
    </div>

    <div class="px-3 pb-3 mt-auto">
      <button class="logout-btn" @click="logout">
        <span class="link-icon">🚪</span> Logout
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
  background: white;
  border-right: 1px solid #eef1f6;
}

.brand {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 20px 22px;
  margin-bottom: 12px;
  border-bottom: 1px solid #eef1f6;
}

.brand-icon {
  width: 42px;
  height: 42px;
  border-radius: 12px;
  background: linear-gradient(135deg, #4f46e5, #7c3aed);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.3rem;
}

.brand-name {
  font-weight: 700;
  color: #1e293b;
  line-height: 1.2;
}

.brand-sub {
  font-size: 0.75rem;
  color: #94a3b8;
}

.sidebar .nav-link {
  display: flex;
  align-items: center;
  padding: 11px 14px;
  color: #475569;
  font-weight: 500;
  font-size: 0.92rem;
  border-radius: 10px;
  text-decoration: none;
  transition: all 0.2s ease;
}

.link-icon {
  width: 32px;
  height: 32px;
  margin-right: 10px;
  border-radius: 9px;
  background: #f1f5f9;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 1rem;
  transition: background 0.2s ease;
}

.sidebar .nav-link:hover {
  background-color: #f8fafc;
  color: #1e293b;
}

.sidebar .nav-link.active {
  background-color: #eef0ff !important;
  color: #4f46e5 !important;
  font-weight: 600;
}

.sidebar .nav-link.active .link-icon {
  background: #dfe3ff;
}

.logout-btn {
  width: 100%;
  display: flex;
  align-items: center;
  padding: 11px 14px;
  border: 0;
  border-radius: 10px;
  background: #fef2f2;
  color: #b91c1c;
  font-weight: 600;
  font-size: 0.92rem;
  cursor: pointer;
  transition: background 0.2s ease;
}

.logout-btn .link-icon {
  background: #fee2e2;
}

.logout-btn:hover {
  background: #fee2e2;
}
</style>