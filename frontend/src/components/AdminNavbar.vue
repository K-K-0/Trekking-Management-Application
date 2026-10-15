<template>
  <div class="sidebar d-flex flex-column bg-white border-end flex-shrink-0"
    style="width: 250px; height: 100vh; position: sticky; top: 0;">

    <!-- Top header -->
    <div class="d-flex align-items-center px-4 py-3 border-bottom mb-2">
      <button class="btn border-0 p-0 me-3">
        <span class="fs-4">☰</span>
      </button>
    </div>

    <!-- Navigation links -->
    <div class="nav flex-column px-2 gap-1">
      <router-link to="/admin/dashboard" class="nav-link" active-class="active">
        <span class="me-3 fs-5">🏠</span> Dashboard
      </router-link>

      <router-link to="/admin/treks" class="nav-link" active-class="active">
        <span class="me-3 fs-5">🥾</span> Treks
      </router-link>

      <router-link to="/admin/staff" class="nav-link" active-class="active">
        <span class="me-3 fs-5">👨‍💼</span> Trekking
      </router-link>

      <router-link to="/admin/users" class="nav-link" active-class="active">
        <span class="me-3 fs-5">👥</span> Users (Trekkers)
      </router-link>

      <router-link to="/admin/bookings" class="nav-link" active-class="active">
        <span class="me-3 fs-5">📅</span> Bookings
      </router-link>

      <router-link to="/admin/report" class="nav-link" active-class="active">
        <span class="me-3 fs-5">📊</span> Report
      </router-link>
    </div>

    <!-- Logout pinned to the bottom -->
    <div class="nav flex-column px-2 pb-3 mt-auto border-top pt-2">
      <router-link to="/logout" class="nav-link text-danger" active-class="active">
        <span class="me-3 fs-5">🚪</span> Logout
      </router-link>
    </div>
  </div>
</template>

<style scoped>
.sidebar .nav-link {
  display: flex;
  align-items: center;
  padding: 12px 20px;
  color: #495057;
  font-weight: 500;
  border-radius: 8px;
  text-decoration: none;
  transition: all 0.2s ease;
}

.sidebar .nav-link:hover {
  background-color: #f8f9fa;
  color: #212529;
}

.sidebar .nav-link.active {
  background-color: #eaf2ff !important;
  color: #0d6efd !important;
  font-weight: 600;
}
</style>