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
            <h3 class="fw-bold mb-4">My Dashboard</h3>

            <!-- Stat cards -->
            <div class="row g-3 mb-4">
                <div class="col-6 col-lg-3">
                    <div class="stat-card">
                        <div class="stat-label">Total Bookings</div>
                        <div class="d-flex justify-content-between align-items-center">
                            <span class="stat-value">{{ data.total_bookings }}</span>
                            <span class="stat-icon">📅</span>
                        </div>
                    </div>
                </div>

                <div class="col-6 col-lg-3">
                    <div class="stat-card">
                        <div class="stat-label">Active</div>
                        <div class="d-flex justify-content-between align-items-center">
                            <span class="stat-value">{{ data.active }}</span>
                            <span class="stat-icon">🎟️</span>
                        </div>
                    </div>
                </div>

                <div class="col-6 col-lg-3">
                    <div class="stat-card">
                        <div class="stat-label">Completed</div>
                        <div class="d-flex justify-content-between align-items-center">
                            <span class="stat-value">{{ data.Completed }}</span>
                            <span class="stat-icon">✅</span>
                        </div>
                    </div>
                </div>

                <div class="col-6 col-lg-3">
                    <div class="stat-card">
                        <div class="stat-label">Cancelled</div>
                        <div class="d-flex justify-content-between align-items-center">
                            <span class="stat-value">{{ data.Cancelled }}</span>
                            <span class="stat-icon">❌</span>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Bookings table -->
            <h6 class="fw-bold mb-3">My Bookings</h6>

            <div class="table-card">
                <div class="table-responsive">
                    <table class="table align-middle mb-0">
                        <thead class="table-light">
                            <tr>
                                <th>Booking ID</th>
                                <th>Trek</th>
                                <th>Booking Date</th>
                                <th>Status</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-if="!data.bookings.length">
                                <td colspan="4" class="text-center text-muted">No bookings yet.</td>
                            </tr>
                            <tr v-for="booking in data.bookings" :key="booking.id">
                                <td>{{ booking.id }}</td>
                                <td>{{ booking.trek_name }}</td>
                                <td>{{ booking.booking_date }}</td>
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
</style>