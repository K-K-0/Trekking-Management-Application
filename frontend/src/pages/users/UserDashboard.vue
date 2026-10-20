<script setup>
import API from '@/api/axios';
import UserNavbar from '@/components/UserNavbar.vue';
import { ref, onMounted } from 'vue';

const data = ref({
    bookings: [],
    total_bookings: 0,
    active: 0,
    Completed: 0,
    Cancelled: 0
})

const fetchDashboard = async () => {
    try {
        const response = await API.get('/api/user/dashboard')
        data.value = response.data
    } catch (error) {
        console.log(error)
    }
}

onMounted(() => {
    fetchDashboard()
})
</script>

<template>
    <div class="admin-layout">
        <UserNavbar />

        <main class="admin-content p-4">

            <div class="header-banner text-white p-4 mb-4">
                <h3 class="fw-bold mb-1">My Dashboard</h3>
                <span class="small">Track your treks and bookings in one place</span>
            </div>

            <div class="row g-3 mb-4">
                <div class="col-6 col-xl-3">
                    <div class="box bg-white p-3 shadow-sm">
                        <div class="text-muted small">📅 Total Bookings</div>
                        <div class="fs-2 fw-bold">{{ data.total_bookings }}</div>
                    </div>
                </div>

                <div class="col-6 col-xl-3">
                    <div class="box bg-white p-3 shadow-sm">
                        <div class="text-muted small">🎟️ Active</div>
                        <div class="fs-2 fw-bold text-success">{{ data.active }}</div>
                    </div>
                </div>

                <div class="col-6 col-xl-3">
                    <div class="box bg-white p-3 shadow-sm">
                        <div class="text-muted small">✅ Completed</div>
                        <div class="fs-2 fw-bold text-primary">{{ data.Completed }}</div>
                    </div>
                </div>

                <div class="col-6 col-xl-3">
                    <div class="box bg-white p-3 shadow-sm">
                        <div class="text-muted small">❌ Cancelled</div>
                        <div class="fs-2 fw-bold text-danger">{{ data.Cancelled }}</div>
                    </div>
                </div>
            </div>

            <div class="box bg-white p-3 shadow-sm">
                <div class="d-flex justify-content-between align-items-center mb-3">
                    <h5 class="fw-bold mb-0">My Bookings</h5>
                    <router-link to="/user/bookings">View all →</router-link>
                </div>

                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead>
                            <tr>
                                <th>Trek</th>
                                <th>Booking Date</th>
                                <th>Status</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-if="!data.bookings.length">
                                <td colspan="3" class="text-center text-muted py-4">No bookings yet.</td>
                            </tr>

                            <tr v-for="booking in data.bookings" :key="booking.id">
                                <td>
                                    <div class="fw-semibold">{{ booking.trek_name }}</div>
                                    <div class="text-muted small">Booking #{{ booking.id }}</div>
                                </td>
                                <td>
                                    {{ new Date(booking.booking_date).toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' }) }}
                                </td>
                                <td>
                                    <span class="badge rounded-pill px-3 py-2" :class="{
                                        'bg-success-subtle text-success': booking.status === 'Booked',
                                        'bg-primary-subtle text-primary': booking.status === 'Completed',
                                        'bg-danger-subtle text-danger': booking.status === 'Cancelled'
                                    }">
                                        {{ booking.status }}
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
    background: #f4f6fb;
}

.header-banner {
    border-radius: 14px;
    background: linear-gradient(120deg, #4f46e5, #7c3aed);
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
</style>