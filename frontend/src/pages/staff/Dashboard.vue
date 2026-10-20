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

        <main class="admin-content p-4">

            <div class="header-banner text-white p-4 mb-4 d-flex justify-content-between align-items-center flex-wrap gap-3">
                <div>
                    <p class="small mb-1 opacity-75">Welcome back 👋</p>
                    <h3 class="fw-bold mb-1">{{ data[0]?.staff_name || 'Staff' }}</h3>
                    <span class="small">Here is an overview of your assigned treks</span>
                </div>
                <router-link to="/staff/treks" class="btn btn-light fw-semibold">Manage Treks</router-link>
            </div>

            <div class="row g-3 mb-4">
                <div class="col-12 col-md-4">
                    <div class="box bg-white p-3 shadow-sm border-start border-4 border-success">
                        <div class="text-muted small">🏔️ Assigned Treks</div>
                        <div class="fs-2 fw-bold">{{ data[0]?.assigned_treks ?? 0 }}</div>
                    </div>
                </div>

                <div class="col-12 col-md-4">
                    <div class="box bg-white p-3 shadow-sm border-start border-4 border-info">
                        <div class="text-muted small">🧗 Total Participants</div>
                        <div class="fs-2 fw-bold">{{ data[0]?.total_user ?? 0 }}</div>
                    </div>
                </div>

                <div class="col-12 col-md-4">
                    <div class="box bg-white p-3 shadow-sm border-start border-4 border-warning">
                        <div class="text-muted small">⏳ Ongoing Treks</div>
                        <div class="fs-2 fw-bold">{{ data[0]?.ongoing_treks ?? 0 }}</div>
                    </div>
                </div>
            </div>

            <div class="box bg-white p-3 shadow-sm">
                <div class="d-flex justify-content-between align-items-center mb-3">
                    <h5 class="fw-bold mb-0">My Assigned Treks</h5>
                    <router-link to="/staff/treks" class="view-all">View all →</router-link>
                </div>

                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead>
                            <tr>
                                <th>Trek</th>
                                <th>Dates</th>
                                <th>Participants</th>
                                <th>Slots</th>
                                <th>Status</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-if="!data.length">
                                <td colspan="5" class="text-center text-muted py-4">No treks assigned yet.</td>
                            </tr>

                            <tr v-for="trek in data" :key="trek.id">
                                <td>
                                    <div class="fw-semibold">{{ trek.name }}</div>
                                    <div class="text-muted small">{{ trek.location }}</div>
                                </td>
                                <td>{{ trek.start_date }} to {{ trek.end_date }}</td>
                                <td>{{ trek.registered_user }}</td>
                                <td>{{ trek.total_slots }}</td>
                                <td>
                                    <span class="badge rounded-pill px-3 py-2"
                                        :class="trek.status === 'Open' ? 'bg-success-subtle text-success' : 'bg-secondary-subtle text-secondary'">
                                        {{ trek.status }}
                                    </span>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>

        </main>
    </div>
</template>


<style scoped>
.admin-layout {
    display: flex;
    width: 100%;
    min-height: 100vh;
}

.admin-content {
    flex: 1;
    min-width: 0;
    background: #f2f8f6;
}

.header-banner {
    border-radius: 14px;
    background: linear-gradient(120deg, #0f766e, #14b8a6);
}

.box {
    border-radius: 14px;
    height: 100%;
}

.table thead th {
    font-size: 0.75rem;
    text-transform: uppercase;
    color: #94a3b8;
}

.view-all {
    color: #0f766e;
    font-weight: 600;
    text-decoration: none;
}
</style>