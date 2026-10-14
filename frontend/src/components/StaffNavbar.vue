<template>
  <div class="sidebar d-flex flex-column bg-white border-end" style="width: 250px; height: 100vh;">
   
    <div class="d-flex align-items-center px-4 py-3 border-bottom mb-2">
      <button class="btn border-0 p-0 me-3">
        <span class="fs-4">☰</span>
      </button>
    </div>


    <div class="sidebar d-flex flex-column bg-white border-end flex-shrink-0"
     style="width: 250px; height: 100vh; position: sticky; top: 0;">
      <router-link to="/staff/dashboard" class="nav-link" active-class="active">
        <span class="me-3 fs-5">🏠</span> Dashboard
      </router-link>

      <router-link to="/staff/treks" class="nav-link" active-class="active">
        <span class="me-3 fs-5">🥾</span> My Treks
      </router-link>

      <router-link to="/staff/users" class="nav-link" active-class="active">
        <span class="me-3 fs-5">👨‍💼</span> Participents
      </router-link>

      <router-link to="/staff/profile" class="nav-link" active-class="active">
        <span class="me-3 fs-5">👥</span> Profile
      </router-link>

      <router-link to="/logout" class="nav-link mt-4 text-danger" active-class="active">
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
