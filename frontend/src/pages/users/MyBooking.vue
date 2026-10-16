<script setup>
import { ref, onMounted } from 'vue'
import API from '@/api/axios'
import UserNavbar from '@/components/UserNavbar.vue'

const bookings = ref([])

const fetchBooking = async () => {
    try {
        const response = await API.get('/api/user/history')
        bookings.value = response.data
    } catch (error) {
        console.log(error)
    }
}

const cancelBooking = async (id) => {
    try {
        await API.put(`/api/user/cancel/${id}`)
        fetchBooking()
    } catch (error) {
        console.log(error)
    }
}

const exportHistory = async () => {
    try {
        const response = await API.post('/api/user/export-history')
        alert(response.data.message)
    } catch (error) {
        console.log(error)
    }
}

const downloadHistory = async () => {
    try {
        const response = await API.get('/api/user/download-history', { responseType: 'blob' })
        const url = window.URL.createObjectURL(new Blob([response.data]))
        const link = document.createElement('a')
        link.href = url
        link.setAttribute('download', 'booking_history.csv')
        document.body.appendChild(link)
        link.click()
        link.remove()
        window.URL.revokeObjectURL(url)
    } catch (error) {
        console.log('download status:', error.response?.status)
        if (error.response?.data instanceof Blob) {
            console.log('download error body:', await error.response.data.text())
        }
        alert('Download failed, check the console')
    }

}

onMounted(() => fetchBooking())
</script>

<template>
    <div class="admin-layout">
        <UserNavbar />

        <main class="admin-content p-4">

            <!-- Header -->
            <div class="d-flex justify-content-between align-items-center mb-3">
                <h3 class="fw-bold">My Bookings</h3>

                <div class="d-flex gap-2">
                    <button class="btn btn-outline-primary btn-sm" @click="exportHistory">Export</button>
                    <button class="btn btn-outline-success btn-sm" @click="downloadHistory">Download</button>
                </div>
            </div>

            <!-- Table -->
            <div class="table-responsive">
                <table class="table table-bordered table-hover align-middle text-center">
                    <thead class="table-light">
                        <tr>
                            <th>#</th>
                            <th>Trek Name</th>
                            <th>Location</th>
                            <th>Date</th>
                            <th>Status</th>
                            <th>Action</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-if="!bookings.length">
                            <td colspan="6" class="text-muted">No bookings yet.</td>
                        </tr>

                        <tr v-for="(booking, index) in bookings" :key="booking.id">
                            <td>{{ index + 1 }}</td>
                            <td class="fw-semibold">{{ booking.trek_name }}</td>
                            <td>{{ booking.trek_location }}</td>
                            <td>{{ booking.booking_date }}</td>
                            <td>
                                <span class="badge" :class="{
                                    'bg-success': booking.status === 'Booked',
                                    'bg-danger': booking.status === 'Cancelled',
                                    'bg-primary': booking.status === 'Completed'
                                }">
                                    {{ booking.status }}
                                </span>
                            </td>
                            <td>
                                <button v-if="booking.status === 'Booked'" class="btn btn-sm btn-danger"
                                    @click="cancelBooking(booking.id)">
                                    Cancel
                                </button>
                                <span v-else class="text-muted">-</span>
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