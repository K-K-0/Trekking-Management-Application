<script setup>
import API from '@/api/axios';
import AdminNavbar from '@/components/AdminNavbar.vue';
import { ref, onMounted } from 'vue';

const data = ref([])

const treks = async () => {
    try {
        const response = await API.get('/api/admin/treks')
        data.value = response.data
    } catch (error) {
        console.log(error)
    }
}

const deleteTrek = async (id) => {
    try {
        await API.delete(`/api/admin/trek/${id}`)
        treks()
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
        <AdminNavbar />

        <!-- Main content -->
        <main class="admin-content p-4">

            <!-- Header -->
            <div class="d-flex justify-content-between align-items-center mb-3">
                <h3 class="fw-bold">Treks</h3>

                <router-link to="/admin/trek/add" class="btn btn-primary">
                    + Add New Trek
                </router-link>
            </div>

            <!-- Search -->
            <div class="mb-3">
                <input type="text" class="form-control" placeholder="Search treks...">
            </div>

            <!-- Table -->
            <div class="table-responsive">
                <table class="table table-bordered table-hover align-middle text-center">
                    <thead class="table-light">
                        <tr>
                            <th>ID</th>
                            <th>Trek Name</th>
                            <th>Location</th>
                            <th>Difficulty</th>
                            <th>Slots</th>
                            <th>Status</th>
                            <th>Actions</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-for="trek in data" :key="trek.id">
                            <td>{{ trek.id }}</td>
                            <td>{{ trek.name }}</td>
                            <td>{{ trek.location }}</td>
                            <td>{{ trek.difficulty }}</td>
                            <td>{{ trek.total_slots }}</td>
                            <td>
                                <span :class="trek.status == 'Open' ? 'badge bg-success' : 'badge bg-danger'">
                                    {{ trek.status }}
                                </span>
                            </td>
                            <td>
                                <router-link :to="`/admin/trek/edit/${trek.id}`" class="btn btn-sm btn-warning me-2">
                                    Edit
                                </router-link>
                                <button class="btn btn-sm btn-danger" @click="deleteTrek(trek.id)">
                                    Delete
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