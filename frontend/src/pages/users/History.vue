<script setup>
import API from '@/api/axios'
import UserNavbar from '@/components/UserNavbar.vue'
import { ref, onMounted } from 'vue'

const bookings = ref([])

const fetchHistory = async () => {
    try {
        const response = await API.get('/api/user/history')
        bookings.value = Array.isArray(response.data) ? response.data : []
    } catch (error) {
        console.log(error)
    }
}

onMounted(() => {
    fetchHistory()
})
</script>

<template>
    <div class="admin-layout">
        <UserNavbar />

        <main class="admin-content p-4">

            <div class="header-banner text-white p-4 mb-4">
                <h3 class="fw-bold mb-1">Booking History</h3>
                <span class="small">All the treks you have booked so far</span>
            </div>

            <div class="table-card bg-white p-3 shadow-sm">
                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead>
                            <tr>
                                <th>#</th>
                                <th>Trek</th>
                                <th>Booking Date</th>
                                <th>Status</th>
                            </tr>
                        </thead>

                        <tbody>
                            <tr v-if="!bookings.length">
                                <td colspan="4" class="text-center text-muted py-4">No bookings yet.</td>
                            </tr>

                            <tr v-for="(booking, index) in bookings" :key="booking.id">
                                <td class="text-muted">{{ index + 1 }}</td>
                                <td>
                                    <div class="fw-semibold">{{ booking.trek_name }}</div>
                                    <div class="text-muted small">{{ booking.trek_location }}</div>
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

.table-card {
    border-radius: 14px;
}

.table thead th {
    font-size: 0.75rem;
    text-transform: uppercase;
    color: #94a3b8;
}
</style>