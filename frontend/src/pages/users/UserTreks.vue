<script setup>
import { ref, onMounted } from 'vue'
import API from '@/api/axios'
import UserNavbar from '@/components/UserNavbar.vue'

const treks = ref([])

const fetchTreks = async () => {
    try {
        const response = await API.get('/api/trek/')
        treks.value = response.data.data || response.data.result  || []
        console.log(response)
    } catch (error) {
        console.log(error)
    }
}

const bookTrek = async (id) => {
    try {
        await API.post(`/api/user/book/${id}`)
        alert('trek booked successfully')
    } catch (error) {
        console.log(error)
    }
}

console.log(treks)

onMounted(() => {
    fetchTreks()
})
</script>

<template>
    <div class="admin-layout">
        <UserNavbar />

        <main class="admin-content p-4">

            <div class="header-banner text-white p-4 mb-4 d-flex justify-content-between align-items-center flex-wrap gap-3">
                <div>
                    <h3 class="fw-bold mb-1">Available Treks</h3>
                    <span class="small">Pick a trek and book your next adventure</span>
                </div>
                <span class="badge bg-light text-dark px-3 py-2">{{ treks.length }} treks</span>
            </div>

            <div class="table-card bg-white p-3 shadow-sm">
                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead>
                            <tr>
                                <th>Trek</th>
                                <th>Difficulty</th>
                                <th>Duration</th>
                                <th>Slots Left</th>
                                <th>Status</th>
                                <th class="text-end">Action</th>
                            </tr>
                        </thead>

                        <tbody>
                            <tr v-if="!treks.length">
                                <td colspan="6" class="text-center text-muted py-4">No treks available right now.</td>
                            </tr>

                            <tr v-for="trek in treks" :key="trek.id">
                                <td>
                                    <div class="fw-semibold">{{ trek.name }}</div>
                                    <div class="text-muted small">{{ trek.location }}</div>
                                </td>
                                <td>
                                    <span class="badge rounded-pill px-3 py-2" :class="{
                                        'bg-success-subtle text-success': trek.difficulty === 'Easy',
                                        'bg-warning-subtle text-warning-emphasis': trek.difficulty === 'Moderate',
                                        'bg-danger-subtle text-danger': trek.difficulty === 'Hard'
                                    }">
                                        {{ trek.difficulty }}
                                    </span>
                                </td>
                                <td>{{ trek.duration }} Days</td>
                                <td>
                                    <span class="fw-semibold" :class="trek.available_slots <= 5 ? 'text-danger' : 'text-success'">
                                        {{ trek.available_slots }}
                                    </span>
                                </td>
                                <td>
                                    <span class="badge rounded-pill px-3 py-2"
                                        :class="trek.status == 'Open' ? 'bg-success-subtle text-success' : 'bg-secondary-subtle text-secondary'">
                                        {{ trek.status }}
                                    </span>
                                </td>
                                <td class="text-end">
                                    <button class="btn btn-sm btn-primary" @click="bookTrek(trek.id)"
                                        :disabled="trek.available_slots <= 0">
                                        {{ trek.available_slots <= 0 ? 'Fully Booked' : 'Book Trek' }}
                                    </button>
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