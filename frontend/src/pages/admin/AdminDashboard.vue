<script setup>
import API from '@/api/axios';
import AdminNavbar from '@/components/AdminNavbar.vue';
import { ref, onMounted } from 'vue';

const data = ref([])
const fetchdashboard = async () => {
    try {
        const response = await API.get('/api/admin/dashboard')
        data.value = response.data
    } catch (error) {
        console.log(error)
    }
}
console.log(data)
onMounted(() => {
    fetchdashboard()
})
</script>

<template>
    <div class="admin-layout">
        <AdminNavbar />

        <div class="admin-main">

            <!-- Top bar -->
            <div class="topbar d-flex justify-content-between align-items-center px-4 py-3 bg-white border-bottom">
                <span class="fw-semibold small">Trekking Management Application</span>

                <div class="d-flex align-items-center gap-2 small fw-semibold">
                    <span class="fs-5">👤</span>
                    Admin
                    <span class="small">⌄</span>
                </div>
            </div>

            <!-- Content -->
            <div class="admin-content p-4">
                <h3 class="fw-bold mb-4">Dashboard</h3>

                <!-- Stat cards -->
                <div class="row g-3 mb-4">
                    <div class="col-12 col-sm-6 col-xl-3">
                        <div class="stat-card">
                            <div class="stat-label">Total Treks</div>
                            <div class="d-flex justify-content-between align-items-center">
                                <span class="stat-value">{{ data.total_treks }}</span>
                                <span class="stat-icon">🏔️</span>
                            </div>
                        </div>
                    </div>

                    <div class="col-12 col-sm-6 col-xl-3">
                        <div class="stat-card">
                            <div class="stat-label">Total Users (Trekkers)</div>
                            <div class="d-flex justify-content-between align-items-center">
                                <span class="stat-value">{{ data.total_users }}</span>
                                <span class="stat-icon">🧗</span>
                            </div>
                        </div>
                    </div>

                    <div class="col-12 col-sm-6 col-xl-3">
                        <div class="stat-card">
                            <div class="stat-label">Total Trekking Staff</div>
                            <div class="d-flex justify-content-between align-items-center">
                                <span class="stat-value">{{ data.total_staff }}</span>
                                <span class="stat-icon">👨‍💼</span>
                            </div>
                        </div>
                    </div>

                    <div class="col-12 col-sm-6 col-xl-3">
                        <div class="stat-card">
                            <div class="stat-label">Total Bookings</div>
                            <div class="d-flex justify-content-between align-items-center">
                                <span class="stat-value">{{ data.total_bookings }}</span>
                                <span class="stat-icon">📅</span>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Recent bookings -->
                <h6 class="fw-bold mb-3">Recent Bookings</h6>

                <div class="table-card mb-4">
                    <div class="table-responsive">
                        <table class="table align-middle mb-0">
                            <thead class="table-light">
                                <tr>
                                    <th>Booking ID</th>
                                    <th>User (Trekker)</th>
                                    <th>Trek</th>
                                    <th>Booking Date</th>
                                    <th>Status</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr v-for="booking in data.recent_bookings" :key="booking.id">
                                    <td>{{ booking.id }}</td>
                                    <td>{{ booking.user_name }}</td>
                                    <td>{{ booking.trek_name }}</td>
                                    <td>{{ booking.booking_date }}</td>
                                    <td>{{ booking.status }}</td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>

                <div class="text-end">
                    <router-link to="/admin/bookings" class="view-all">
                        View All Bookings →
                    </router-link>
                </div>
            </div>
        </div>
    </div>
</template>


<style scoped>
.admin-layout {
    display: flex;
    min-height: 100vh;
}

.admin-main {
    flex: 1;
    min-width: 0;
    background: #f8f9fa;
    display: flex;
    flex-direction: column;
}

.admin-content {
    flex: 1;
}

.stat-card {
    background: white;
    border: 1px solid #dee2e6;
    border-radius: 10px;
    padding: 16px 18px;
    height: 100%;
}

.stat-label {
    font-size: 0.8rem;
    font-weight: 600;
    color: #212529;
    margin-bottom: 8px;
}

.stat-value {
    font-size: 1.8rem;
    font-weight: 700;
    line-height: 1;
}

.stat-icon {
    font-size: 1.8rem;
}

.table-card {
    background: white;
    border: 1px solid #dee2e6;
    border-radius: 10px;
    overflow: hidden;
}

.view-all {
    color: #0d6efd;
    font-weight: 600;
    text-decoration: none;
}

.view-all:hover {
    text-decoration: underline;
}
</style>