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

            <div class="bg-primary text-white rounded p-4 mb-4">
                <h3 class="fw-bold mb-1">My Dashboard</h3>
                <p class="mb-0">Track your treks and bookings in one place.</p>
            </div>

            <div class="row g-3 mb-4">
                <div class="col-6 col-xl-3">
                    <div class="card shadow-sm h-100">
                        <div class="card-body">
                            <div class="text-muted small">Total Bookings</div>
                            <h2 class="fw-bold mb-0">📅 {{ data.total_bookings }}</h2>
                        </div>
                    </div>
                </div>

                <div class="col-6 col-xl-3">
                    <div class="card shadow-sm h-100">
                        <div class="card-body">
                            <div class="text-muted small">Active</div>
                            <h2 class="fw-bold mb-0 text-success">🎟️ {{ data.active }}</h2>
                        </div>
                    </div>
                </div>

                <div class="col-6 col-xl-3">
                    <div class="card shadow-sm h-100">
                        <div class="card-body">
                            <div class="text-muted small">Completed</div>
                            <h2 class="fw-bold mb-0 text-primary">✅ {{ data.Completed }}</h2>
                        </div>
                    </div>
                </div>

                <div class="col-6 col-xl-3">
                    <div class="card shadow-sm h-100">
                        <div class="card-body">
                            <div class="text-muted small">Cancelled</div>
                            <h2 class="fw-bold mb-0 text-danger">❌ {{ data.Cancelled }}</h2>
                        </div>
                    </div>
                </div>
            </div>

            <div class="card shadow-sm">
                <div class="card-body">
                    <div class="d-flex justify-content-between align-items-center mb-3">
                        <h5 class="fw-bold mb-0">My Bookings</h5>
                        <router-link to="/user/bookings">View all →</router-link>
                    </div>

                    <div class="table-responsive">
                        <table class="table table-hover align-middle mb-0">
                            <thead class="table-light">
                                <tr>
                                    <th>Trek</th>
                                    <th>Booking Date</th>
                                    <th>Status</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr v-if="!data.bookings.length">
                                    <td colspan="3" class="text-center text-muted">No bookings yet.</td>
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
                                        <span class="badge" :class="{
                                            'bg-success': booking.status === 'Booked',
                                            'bg-primary': booking.status === 'Completed',
                                            'bg-danger': booking.status === 'Cancelled'
                                        }">
                                            {{ booking.status }}
                                        </span>
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>

        </main>
    </div>
</template>

<style scoped>
.admin-layout {
    display: flex;
    min-height: 100vh;
}

.admin-content {
    flex: 1;
    min-width: 0;
    background: #f8f9fa;
}
</style>