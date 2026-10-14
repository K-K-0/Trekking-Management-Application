<script setup>

import AdminNavbar from '@/components/AdminNavbar.vue';
import API from '@/api/axios';
import { ref, onMounted } from 'vue';

const bookings = ref([])

const fetchBookings = async () => {
    try {
        const response = await API.get("/api/admin/bookings")
        bookings.value = response.data
    } catch (error) {
        console.log(error)
    }
}
console.log(bookings)
onMounted(() => {
    fetchBookings()
})
</script>

<template>
    <div class="admin-layout">

        <AdminNavbar />
        <main class="admin-content p-4">

            <div class="d-flex justify-content-between align-items-center mb-3">
                <h3 class="fw-bold">Bookings</h3>
            </div>


            <div class="mb-3">
                <input type="text" class="form-control" placeholder="Search bookings...">
            </div>


            <div class="table-responsive">
                <table class="table table-bordered table-hover align-middle text-center">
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
                        <tr v-for="booking in bookings" :key="booking.id">
                            <td>{{ booking.id }}</td>
                            <td>{{ booking.user_name }}</td>
                            <td>{{ booking.trek_name }}</td>
                            <td>{{ booking.booking_date }}</td>
                            <td>{{ booking.status }}</td>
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