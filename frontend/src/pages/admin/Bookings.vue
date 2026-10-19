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

const Search = async (event) => {
    const query = event.target.value.trim()
    if (!query) {
        fetchBookings()
        return
    }
    try {
        const users = await API.get(`/api/admin/search/user?q=${query}`)
        const names = users.data.map(u => u.name)

        const all = await API.get("/api/admin/bookings")
        bookings.value = all.data.filter(b => names.includes(b.user_name))
    } catch (error) {
        console.log(error)
        bookings.value = []
    }
}

onMounted(() => {
    fetchBookings()
})
</script>

<template>
    <div class="admin-layout">
        <AdminNavbar />

        <main class="admin-content">

            <div class="page-header">
                <div>
                    <h3 class="page-title">Bookings</h3>
                    <span class="text-muted small">All trek bookings made by trekkers</span>
                </div>
                <span class="count-chip">{{ bookings.length }} bookings</span>
            </div>

            <section class="panel">

                <div class="search-box">
                    <span class="search-icon">🔍</span>
                    <input type="text" class="search-input" placeholder="Search bookings by user name or email..."
                        @input="Search">
                </div>

                <div class="table-responsive">
                    <table class="table align-middle mb-0">
                        <thead>
                            <tr>
                                <th>Trekker</th>
                                <th>Trek</th>
                                <th>Booking Date</th>
                                <th>Status</th>
                            </tr>
                        </thead>

                        <tbody>
                            <tr v-if="!bookings.length">
                                <td colspan="4" class="text-center text-muted py-4">No bookings found.</td>
                            </tr>

                            <tr v-for="booking in bookings" :key="booking.id">
                                <td>
                                    <div class="d-flex align-items-center gap-3">
                                        <div class="avatar">{{ booking.user_name ? booking.user_name.charAt(0).toUpperCase() : '?' }}</div>
                                        <div>
                                            <div class="fw-semibold">{{ booking.user_name }}</div>
                                            <div class="text-muted small">Booking #{{ booking.id }}</div>
                                        </div>
                                    </div>
                                </td>

                                <td class="fw-medium">{{ booking.trek_name }}</td>

                                <td class="text-muted">
                                    {{ new Date(booking.booking_date).toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' }) }}
                                </td>

                                <td>
                                    <span class="status" :class="{
                                        'status-booked': booking.status === 'Booked',
                                        'status-completed': booking.status === 'Completed',
                                        'status-cancelled': booking.status === 'Cancelled'
                                    }">
                                        <span class="dot"></span>{{ booking.status }}
                                    </span>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </section>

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
    background: #f4f6fb;
    padding: 28px;
}

.page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 20px;
}

.page-title {
    margin: 0;
    font-weight: 700;
    color: #1e293b;
}

.count-chip {
    background: #eef0ff;
    color: #4f46e5;
    font-size: 0.85rem;
    font-weight: 600;
    padding: 6px 14px;
    border-radius: 20px;
}

.panel {
    background: white;
    border-radius: 16px;
    padding: 22px 24px;
    box-shadow: 0 4px 14px rgba(30, 41, 59, 0.06);
}

.search-box {
    position: relative;
    margin-bottom: 18px;
}

.search-icon {
    position: absolute;
    left: 14px;
    top: 50%;
    transform: translateY(-50%);
    font-size: 0.9rem;
}

.search-input {
    width: 100%;
    padding: 10px 14px 10px 40px;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    background: #f8fafc;
    font-size: 0.9rem;
    outline: none;
}

.search-input:focus {
    border-color: #818cf8;
    background: white;
    box-shadow: 0 0 0 3px rgba(129, 140, 248, 0.2);
}

.table thead th {
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #94a3b8;
    font-weight: 600;
    border-bottom: 1px solid #eef1f6;
    padding-bottom: 12px;
    white-space: nowrap;
}

.table tbody td {
    padding-top: 14px;
    padding-bottom: 14px;
    border-bottom: 1px solid #f1f4f9;
}

.table tbody tr:last-child td {
    border-bottom: 0;
}

.table tbody tr:hover td {
    background: #fafbff;
}

.avatar {
    width: 38px;
    height: 38px;
    flex-shrink: 0;
    border-radius: 50%;
    background: linear-gradient(135deg, #818cf8, #a78bfa);
    color: white;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
}

.status {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 12px;
    border-radius: 20px;
    font-size: 0.78rem;
    font-weight: 600;
}

.dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: currentColor;
}

.status-booked { background: #dcfce7; color: #15803d; }
.status-completed { background: #dbeafe; color: #1d4ed8; }
.status-cancelled { background: #fee2e2; color: #b91c1c; }
</style>