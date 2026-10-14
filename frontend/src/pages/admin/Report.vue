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
    { label: 'Total Treks', value: stats.value.summary.total_treks, icon: '🏔️' },
    { label: 'Total Users', value: stats.value.summary.total_users, icon: '🧗' },
    { label: 'Total Staff', value: stats.value.summary.total_staff, icon: '👨‍💼' },
    { label: 'Total Bookings', value: stats.value.summary.total_bookings, icon: '📅' },
    { label: 'Open Treks', value: stats.value.summary.open_treks, icon: '🟢' },
    { label: 'Completed Treks', value: stats.value.summary.completed_treks, icon: '✅' },
    { label: 'Active Bookings', value: stats.value.summary.active_bookings, icon: '🎟️' },
])

const breakdowns = computed(() => [
    { title: 'Treks by Status', items: stats.value.treks_by_status, color: 'bg-primary' },
    { title: 'Treks by Difficulty', items: stats.value.treks_by_difficulty, color: 'bg-warning' },
    { title: 'Bookings by Status', items: stats.value.bookings_by_status, color: 'bg-success' },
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

        <main class="admin-content p-4">
            <h3 class="fw-bold mb-4">Statistics</h3>

            <!-- Summary cards -->
            <div class="row g-3 mb-4">
                <div v-for="card in summaryCards" :key="card.label" class="col-12 col-sm-6 col-xl-3">
                    <div class="stat-card">
                        <div class="stat-label">{{ card.label }}</div>
                        <div class="d-flex justify-content-between align-items-center">
                            <span class="stat-value">{{ card.value ?? 0 }}</span>
                            <span class="stat-icon">{{ card.icon }}</span>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Breakdowns -->
            <div class="row g-3 mb-4">
                <div v-for="section in breakdowns" :key="section.title" class="col-12 col-lg-4">
                    <div class="panel">
                        <h6 class="fw-bold mb-3">{{ section.title }}</h6>

                        <p v-if="!Object.keys(section.items).length" class="text-muted small mb-0">
                            No data yet.
                        </p>

                        <div v-for="(count, name) in section.items" :key="name" class="mb-3">
                            <div class="d-flex justify-content-between small mb-1">
                                <span>{{ name }}</span>
                                <span class="fw-semibold">{{ count }} ({{ percent(count, section.items) }}%)</span>
                            </div>
                            <div class="progress" style="height: 8px;">
                                <div class="progress-bar" :class="section.color"
                                    :style="{ width: percent(count, section.items) + '%' }"></div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <div class="row g-3">
                <!-- Popular treks -->
                <div class="col-12 col-xl-7">
                    <div class="panel">
                        <h6 class="fw-bold mb-3">Most Popular Treks</h6>
                        <div class="table-responsive">
                            <table class="table align-middle mb-0">
                                <thead class="table-light">
                                    <tr>
                                        <th>#</th>
                                        <th>Trek</th>
                                        <th>Location</th>
                                        <th>Difficulty</th>
                                        <th style="min-width: 140px;">Bookings</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr v-if="!stats.popular_treks.length">
                                        <td colspan="5" class="text-center text-muted">No data yet.</td>
                                    </tr>
                                    <tr v-for="(trek, index) in stats.popular_treks" :key="trek.trek_id">
                                        <td>{{ index + 1 }}</td>
                                        <td class="fw-semibold">{{ trek.trek_name }}</td>
                                        <td>{{ trek.location }}</td>
                                        <td>{{ trek.difficulty }}</td>
                                        <td>
                                            <div class="d-flex align-items-center gap-2">
                                                <div class="progress flex-grow-1" style="height: 8px;">
                                                    <div class="progress-bar bg-primary"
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

                <!-- Staff workload -->
                <div class="col-12 col-xl-5">
                    <div class="panel">
                        <h6 class="fw-bold mb-3">Staff Workload (Participants)</h6>

                        <p v-if="!stats.staff_workload.length" class="text-muted small mb-0">
                            No data yet.
                        </p>

                        <div v-for="member in stats.staff_workload" :key="member.staff_id" class="mb-3">
                            <div class="d-flex justify-content-between small mb-1">
                                <span>{{ member.staff_name }}</span>
                                <span class="fw-semibold">{{ member.total_participants }}</span>
                            </div>
                            <div class="progress" style="height: 8px;">
                                <div class="progress-bar bg-info"
                                    :style="{ width: (member.total_participants / maxOf(stats.staff_workload, 'total_participants') * 100) + '%' }">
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
    background: #f8f9fa;
}

.stat-card,
.panel {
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

h3 {
    margin: 0;
}
</style>