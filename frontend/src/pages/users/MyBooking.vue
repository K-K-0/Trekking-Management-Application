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

            <div class="header-banner text-white p-4 mb-4 d-flex justify-content-between align-items-center flex-wrap gap-3">
                <div>
                    <h3 class="fw-bold mb-1">My Bookings</h3>
                    <span class="small">View and manage your trek bookings</span>
                </div>

                <div class="d-flex gap-2">
                    <button class="btn btn-light btn-sm fw-semibold" @click="exportHistory">Export</button>
                    <button class="btn btn-outline-light btn-sm fw-semibold" @click="downloadHistory">Download</button>
                </div>
            </div>

            <div class="table-card bg-white p-3 shadow-sm">
                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead>
                            <tr>
                                <th>#</th>
                                <th>Trek</th>
                                <th>Date</th>
                                <th>Status</th>
                                <th class="text-end">Action</th>
                            </tr>
                        </thead>

                        <tbody>
                            <tr v-if="!bookings.length">
                                <td colspan="5" class="text-center text-muted py-4">No bookings yet.</td>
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
                                        'bg-danger-subtle text-danger': booking.status === 'Cancelled',
                                        'bg-primary-subtle text-primary': booking.status === 'Completed'
                                    }">
                                        {{ booking.status }}
                                    </span>
                                </td>
                                <td class="text-end">
                                    <button v-if="booking.status === 'Booked'" class="btn btn-sm btn-outline-danger"
                                        @click="cancelBooking(booking.id)">
                                        Cancel
                                    </button>
                                    <span v-else class="text-muted">-</span>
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