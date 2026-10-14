<script setup>
import API from '@/api/axios';

import StaffNavbar from '@/components/StaffNavbar.vue';
import { ref, onMounted } from 'vue';

const data = ref([])
const fetchdashboard = async () => {
    try {
        const response = await API.get('/api/staff/dashboard')
        data.value = response.data

        if (data.value.length > 0) {
            console.log("Total Users:", data.value[0].total_user)
        }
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
        <StaffNavbar />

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
                            <div class="stat-label">Assigned Treks</div>
                            <div class="d-flex justify-content-between align-items-center">
                                <span class="stat-value">{{ data[0]?.assigned_treks }}</span>
                                <span class="stat-icon">🏔️</span>
                            </div>
                        </div>
                    </div>

                    <div class="col-12 col-sm-6 col-xl-3">
                        <div class="stat-card">
                            <div class="stat-label">Total Participents</div>
                            <div class="d-flex justify-content-between align-items-center">
                                <span class="stat-value">{{ data[0]?.total_user }}</span>
                                <span class="stat-icon">🧗</span>
                            </div>
                        </div>
                    </div>

                    <div class="col-12 col-sm-6 col-xl-3">
                        <div class="stat-card">
                            <div class="stat-label">Ongoing Treks</div>
                            <div class="d-flex justify-content-between align-items-center">
                                <span class="stat-value">{{ data[0]?.ongoing_treks }}</span>
                                <span class="stat-icon">👨‍💼</span>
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
                                    <th>Trek Name</th>
                                    <th>Date</th>
                                    <th>Participants</th>
                                    <th>Slots</th>
                                    <th>Status</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr v-for="trek in data" :key="trek.id">
                                    <td>{{ trek.name }}</td>
                                    <td>{{ trek.start_date }} to {{ trek.end_date }}</td>
                                    <td>{{ trek.registered_user }}</td>
                                    <td>{{ trek.total_slots }}</td>
                                    <td>{{ trek.status }}</td>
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