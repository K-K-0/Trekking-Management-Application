<script setup>
import API from '@/api/axios';
import AdminNavbar from '@/components/AdminNavbar.vue';
import { ref, computed, onMounted } from 'vue';

const stats = ref({
    summary: {},
    treks_by_status: {},
    treks_by_difficulty: {},
    bookings_by_status: {},
    popular_treks: [],
    staff_workload: []
})

const fetchStats = async () => {
    try {
        const response = await API.get('/api/admin/stats')
        stats.value = response.data
    } catch (error) {
        console.log(error)
    }
}

const summaryCards = computed(() => [
    { label: 'Total Treks', value: stats.value.summary.total_treks, icon: '🏔️', grad: 'grad-purple' },
    { label: 'Total Users', value: stats.value.summary.total_users, icon: '🧗', grad: 'grad-blue' },
    { label: 'Total Staff', value: stats.value.summary.total_staff, icon: '🧭', grad: 'grad-orange' },
    { label: 'Total Bookings', value: stats.value.summary.total_bookings, icon: '📅', grad: 'grad-green' },
    { label: 'Open Treks', value: stats.value.summary.open_treks, icon: '🟢', grad: 'grad-green' },
    { label: 'Completed Treks', value: stats.value.summary.completed_treks, icon: '✅', grad: 'grad-blue' },
    { label: 'Active Bookings', value: stats.value.summary.active_bookings, icon: '🎟️', grad: 'grad-orange' },
])

const breakdowns = computed(() => [
    { title: 'Treks by Status', items: stats.value.treks_by_status, color: 'bar-indigo' },
    { title: 'Treks by Difficulty', items: stats.value.treks_by_difficulty, color: 'bar-amber' },
    { title: 'Bookings by Status', items: stats.value.bookings_by_status, color: 'bar-green' },
])

const percent = (value, items) => {
    const total = Object.values(items).reduce((sum, n) => sum + n, 0)
    return total ? Math.round((value / total) * 100) : 0
}

const maxOf = (list, key) => Math.max(1, ...list.map(item => item[key]))

onMounted(() => {
    fetchStats()
})
</script>

<template>
    <div class="admin-layout">
        <AdminNavbar />

        <main class="admin-content">

            <div class="page-header">
                <div>
                    <h3 class="page-title">Statistics</h3>
                    <span class="text-muted small">Reports and insights across treks, bookings and staff</span>
                </div>
            </div>

            <div class="row g-3 mb-4">
                <div v-for="card in summaryCards" :key="card.label" class="col-6 col-xl-3">
                    <div class="stat-card">
                        <div class="stat-icon" :class="card.grad">{{ card.icon }}</div>
                        <div class="stat-value">{{ card.value ?? 0 }}</div>
                        <div class="stat-label">{{ card.label }}</div>
                    </div>
                </div>
            </div>

            <div class="row g-3 mb-4">
                <div v-for="section in breakdowns" :key="section.title" class="col-12 col-lg-4">
                    <div class="panel">
                        <h6 class="panel-title">{{ section.title }}</h6>

                        <p v-if="!Object.keys(section.items).length" class="text-muted small mb-0">
                            No data yet.
                        </p>

                        <div v-for="(count, name) in section.items" :key="name" class="mb-3">
                            <div class="d-flex justify-content-between small mb-1">
                                <span>{{ name }}</span>
                                <span class="fw-semibold">{{ count }} ({{ percent(count, section.items) }}%)</span>
                            </div>
                            <div class="track">
                                <div class="fill" :class="section.color"
                                    :style="{ width: percent(count, section.items) + '%' }"></div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <div class="row g-3">
                <div class="col-12 col-xl-7">
                    <div class="panel">
                        <h6 class="panel-title">Most Popular Treks</h6>
                        <div class="table-responsive">
                            <table class="table align-middle mb-0">
                                <thead>
                                    <tr>
                                        <th>#</th>
                                        <th>Trek</th>
                                        <th>Difficulty</th>
                                        <th style="min-width: 150px;">Bookings</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr v-if="!stats.popular_treks.length">
                                        <td colspan="4" class="text-center text-muted py-4">No data yet.</td>
                                    </tr>
                                    <tr v-for="(trek, index) in stats.popular_treks" :key="trek.trek_id">
                                        <td><span class="rank">{{ index + 1 }}</span></td>
                                        <td>
                                            <div class="fw-semibold">{{ trek.trek_name }}</div>
                                            <div class="text-muted small">📍 {{ trek.location }}</div>
                                        </td>
                                        <td>
                                            <span class="pill" :class="{
                                                'pill-easy': trek.difficulty === 'Easy',
                                                'pill-moderate': trek.difficulty === 'Moderate',
                                                'pill-hard': trek.difficulty === 'Hard'
                                            }">{{ trek.difficulty }}</span>
                                        </td>
                                        <td>
                                            <div class="d-flex align-items-center gap-2">
                                                <div class="track flex-grow-1">
                                                    <div class="fill bar-indigo"
                                                        :style="{ width: (trek.booking_count / maxOf(stats.popular_treks, 'booking_count') * 100) + '%' }">
                                                    </div>
                                                </div>
                                                <span class="small fw-semibold">{{ trek.booking_count }}</span>
                                            </div>
                                        </td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>

                <div class="col-12 col-xl-5">
                    <div class="panel">
                        <h6 class="panel-title">Staff Workload (Participants)</h6>

                        <p v-if="!stats.staff_workload.length" class="text-muted small mb-0">
                            No data yet.
                        </p>

                        <div v-for="member in stats.staff_workload" :key="member.staff_id" class="mb-3">
                            <div class="d-flex align-items-center gap-3 mb-2">
                                <div class="avatar">{{ member.staff_name ? member.staff_name.charAt(0).toUpperCase() : '?' }}</div>
                                <div class="flex-grow-1">
                                    <div class="d-flex justify-content-between small">
                                        <span class="fw-semibold">{{ member.staff_name }}</span>
                                        <span class="fw-semibold">{{ member.total_participants }}</span>
                                    </div>
                                    <div class="track mt-1">
                                        <div class="fill bar-teal"
                                            :style="{ width: (member.total_participants / maxOf(stats.staff_workload, 'total_participants') * 100) + '%' }">
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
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
    background: #f4f6fb;
    padding: 28px;
}

.page-header {
    margin-bottom: 20px;
}

.page-title {
    margin: 0;
    font-weight: 700;
    color: #1e293b;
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
    height: 100%;
    box-shadow: 0 4px 14px rgba(30, 41, 59, 0.06);
}

.panel-title {
    font-weight: 700;
    color: #1e293b;
    margin-bottom: 18px;
}

.track {
    height: 8px;
    border-radius: 8px;
    background: #eef1f6;
    overflow: hidden;
}

.fill {
    height: 100%;
    border-radius: 8px;
}

.bar-indigo { background: linear-gradient(90deg, #6366f1, #8b5cf6); }
.bar-amber  { background: linear-gradient(90deg, #fbbf24, #f59e0b); }
.bar-green  { background: linear-gradient(90deg, #4ade80, #22c55e); }
.bar-teal   { background: linear-gradient(90deg, #2dd4bf, #0ea5e9); }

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

.rank {
    width: 28px;
    height: 28px;
    border-radius: 50%;
    background: #eef0ff;
    color: #4f46e5;
    font-size: 0.8rem;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    justify-content: center;
}

.pill {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.78rem;
    font-weight: 600;
}

.pill-easy { background: #dcfce7; color: #15803d; }
.pill-moderate { background: #fef3c7; color: #b45309; }
.pill-hard { background: #fee2e2; color: #b91c1c; }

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
</style>