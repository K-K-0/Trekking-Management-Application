<script setup>
import API from '@/api/axios';
import AdminNavbar from '@/components/AdminNavbar.vue';
import { ref, onMounted } from 'vue';

const data = ref([])
const fetchdashboard = async () => {
    try {
        const response = await API.get('/api/admin/dashboard')
        data.value = response.data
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
        <AdminNavbar />

        <main class="admin-content">

            <section class="banner">
                <div>
                    <p class="banner-small">Welcome back 👋</p>
                    <h2 class="banner-title">Trekking Dashboard</h2>
                    <p class="banner-text">Here is what is happening with your treks today.</p>
                </div>
                <div class="banner-badge">
                    <span class="banner-number">{{ data.total_bookings ?? 0 }}</span>
                    <span class="banner-label">Total Bookings</span>
                </div>
            </section>

            <section class="row g-3 stats">
                <div class="col-6 col-xl-3">
                    <div class="stat-card">
                        <div class="stat-icon grad-purple">🏔️</div>
                        <div class="stat-value">{{ data.total_treks ?? 0 }}</div>
                        <div class="stat-label">Total Treks</div>
                    </div>
                </div>

                <div class="col-6 col-xl-3">
                    <div class="stat-card">
                        <div class="stat-icon grad-blue">🧗</div>
                        <div class="stat-value">{{ data.total_users ?? 0 }}</div>
                        <div class="stat-label">Trekkers</div>
                    </div>
                </div>

                <div class="col-6 col-xl-3">
                    <div class="stat-card">
                        <div class="stat-icon grad-orange">🧭</div>
                        <div class="stat-value">{{ data.total_staff ?? 0 }}</div>
                        <div class="stat-label">Trekking Staff</div>
                    </div>
                </div>

                <div class="col-6 col-xl-3">
                    <div class="stat-card">
                        <div class="stat-icon grad-green">📅</div>
                        <div class="stat-value">{{ data.total_bookings ?? 0 }}</div>
                        <div class="stat-label">Bookings</div>
                    </div>
                </div>
            </section>

            <section class="panel">
                <div class="d-flex justify-content-between align-items-center mb-3">
                    <h5 class="fw-bold mb-0">Recent Bookings</h5>
                    <router-link to="/admin/bookings" class="view-all">View all →</router-link>
                </div>

                <div class="table-responsive">
                    <table class="table align-middle mb-0">
                        <thead>
                            <tr>
                                <th>Trekker</th>
                                <th>Trek</th>
                                <th>Date</th>
                                <th>Status</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-if="!data.recent_bookings || !data.recent_bookings.length">
                                <td colspan="4" class="text-center text-muted py-4">No bookings yet.</td>
                            </tr>

                            <tr v-for="booking in data.recent_bookings" :key="booking.id">
                                <td>
                                    <div class="d-flex align-items-center gap-3">
                                        <div class="avatar">{{ booking.user_name ? booking.user_name.charAt(0) : '?' }}</div>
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

.banner {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 16px;
    flex-wrap: wrap;
    padding: 28px 32px;
    border-radius: 18px;
    color: white;
    background: linear-gradient(120deg, #4f46e5, #7c3aed 55%, #0ea5e9);
    box-shadow: 0 12px 28px rgba(79, 70, 229, 0.25);
    margin-bottom: 24px;
}

.banner-small {
    margin: 0 0 4px;
    opacity: 0.85;
    font-size: 0.9rem;
}

.banner-title {
    margin: 0 0 6px;
    font-weight: 700;
}

.banner-text {
    margin: 0;
    opacity: 0.85;
    font-size: 0.95rem;
}

.banner-badge {
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 14px 28px;
    border-radius: 14px;
    background: rgba(255, 255, 255, 0.18);
    backdrop-filter: blur(4px);
}

.banner-number {
    font-size: 2rem;
    font-weight: 700;
    line-height: 1;
}

.banner-label {
    font-size: 0.8rem;
    opacity: 0.9;
    margin-top: 4px;
}

.stats {
    margin-bottom: 24px;
}

.stat-card {
    background: white;
    border-radius: 16px;
    padding: 20px;
    height: 100%;
    box-shadow: 0 4px 14px rgba(30, 41, 59, 0.06);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.stat-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 22px rgba(30, 41, 59, 0.1);
}

.stat-icon {
    width: 48px;
    height: 48px;
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.4rem;
    margin-bottom: 16px;
}

.grad-purple { background: linear-gradient(135deg, #c4b5fd, #a78bfa); }
.grad-blue   { background: linear-gradient(135deg, #93c5fd, #60a5fa); }
.grad-orange { background: linear-gradient(135deg, #fdba74, #fb923c); }
.grad-green  { background: linear-gradient(135deg, #86efac, #4ade80); }

.stat-value {
    font-size: 2rem;
    font-weight: 700;
    line-height: 1;
    color: #1e293b;
}

.stat-label {
    margin-top: 6px;
    font-size: 0.85rem;
    color: #64748b;
}

.panel {
    background: white;
    border-radius: 16px;
    padding: 22px 24px;
    box-shadow: 0 4px 14px rgba(30, 41, 59, 0.06);
}

.table thead th {
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #94a3b8;
    font-weight: 600;
    border-bottom: 1px solid #eef1f6;
    padding-bottom: 12px;
}

.table tbody td {
    padding-top: 14px;
    padding-bottom: 14px;
    border-bottom: 1px solid #f1f4f9;
}

.table tbody tr:last-child td {
    border-bottom: 0;
}

.avatar {
    width: 38px;
    height: 38px;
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

.status-booked    { background: #dcfce7; color: #15803d; }
.status-completed { background: #dbeafe; color: #1d4ed8; }
.status-cancelled { background: #fee2e2; color: #b91c1c; }

.view-all {
    color: #4f46e5;
    font-weight: 600;
    font-size: 0.9rem;
    text-decoration: none;
}

.view-all:hover {
    text-decoration: underline;
}
</style>