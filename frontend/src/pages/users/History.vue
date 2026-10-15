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
            <h3 class="fw-bold mb-3">Booking History</h3>

            <div class="table-responsive">
                <table class="table table-bordered table-hover align-middle text-center">
                    <thead class="table-light">
                        <tr>
                            <th>#</th>
                            <th>Trek Name</th>
                            <th>Location</th>
                            <th>Booking Date</th>
                            <th>Status</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-if="!bookings.length">
                            <td colspan="5" class="text-muted">No bookings yet.</td>
                        </tr>

                        <tr v-for="(booking, index) in bookings" :key="booking.id">
                            <td>{{ index + 1 }}</td>
                            <td class="fw-semibold">{{ booking.trek_name }}</td>
                            <td>{{ booking.trek_location }}</td>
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

.table {
    background: white;
    border-radius: 8px;
}

h3 {
    margin: 0;
}
</style>