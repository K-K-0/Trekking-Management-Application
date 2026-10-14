<script setup>
import API from '@/api/axios';
import AdminNavbar from '@/components/AdminNavbar.vue';
import StaffNavbar from '@/components/StaffNavbar.vue';
import { ref, onMounted } from 'vue';

const data = ref([])
const staff = ref([])

const treks = async () => {
    try {
        const response = await API.get('/api/staff/dashboard')
        data.value = response.data
    } catch (error) {
        console.log(error)
    }
}



onMounted(() => {
    treks()
})
</script>

<template>
    <div class="admin-layout">
        <!-- Sidebar -->
        <StaffNavbar />

        <!-- Main content -->
        <main class="admin-content p-4">

            <!-- Header -->
            <div class="d-flex justify-content-between align-items-center mb-3">
                <h3 class="fw-bold">Treks</h3>
            </div>

            <!-- Table -->
            <div class="table-responsive">
                <table class="table table-bordered table-hover align-middle text-center">
                    <thead class="table-light">
                        <tr>
                            
                            <th>Trek Name</th>
                            <th>Difficulty</th>
                            <th>Duration</th>
                            <th>Start</th>
                            <th>End</th>
                            <th>Status</th>
                            <th>Available Slots</th>
                            <th>Total Slots</th>
                            
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-for="trek in data" :key="trek.id">
                            
                            <td>{{ trek.name }}</td>
                            <td>{{ trek.difficulty }}</td>
                            <td>{{ trek.duration }}</td>
                            <td>{{ trek.start_date }}</td>
                            <td>{{ trek.end_date }}</td>

                            <td>
                                <span :class="trek.status == 'Open' ? 'badge bg-success' : 'badge bg-danger'">
                                    {{ trek.status }}
                                </span>
                            </td>
                            <td>{{ trek.available_slots }}</td>
                            <td> {{ trek.total_slots }}</td>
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
    /* prevents table from overflowing the flex container */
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