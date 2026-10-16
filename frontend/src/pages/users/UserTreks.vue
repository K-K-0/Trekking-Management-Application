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
            <h3 class="fw-bold mb-3">Available Treks</h3>

            <div class="table-responsive">
                <table class="table table-bordered table-hover align-middle text-center">
                    <thead class="table-light">
                        <tr>
                            <th>Trek Name</th>
                            <th>Location</th>
                            <th>Difficulty</th>
                            <th>Duration</th>
                            <th>Slots Left</th>
                            <th>Status</th>
                            <th>Action</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-if="!treks.length">
                            <td colspan="7" class="text-muted">No treks available right now.</td>
                        </tr>

                        <tr v-for="trek in treks" :key="trek.id">
                            <td class="fw-semibold">{{ trek.name }}</td>
                            <td>{{ trek.location }}</td>
                            <td>{{ trek.difficulty }}</td>
                            <td>{{ trek.duration }} Days</td>
                            <td>{{ trek.available_slots }}</td>
                            <td>
                                <span :class="trek.status == 'Open' ? 'badge bg-success' : 'badge bg-secondary'">
                                    {{ trek.status }}
                                </span>
                            </td>
                            <td>
                                <button class="btn btn-sm btn-primary" @click="bookTrek(trek.id)"
                                    :disabled="trek.available_slots <= 0">
                                    {{ trek.available_slots <= 0 ? 'Fully Booked' : 'Book Trek' }}
                                </button>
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