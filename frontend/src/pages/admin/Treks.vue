<script setup>

import AdminNavbar from '@/components/AdminNavbar.vue';
import API from '@/api/axios';
import { ref, onMounted } from 'vue';

const staff = ref([])
const statusOptions = ['Active', 'Inactive']

const fetchStaff = async () => {
    try {
        const response = await API.get("/api/admin/staff")
        staff.value = response.data
    } catch (error) {
        console.log(error)
    }
}

const deleteStaff = async (id) => {
    try {
        await API.delete(`/api/admin/staff/${id}`)
        fetchStaff()
    } catch (error) {
        console.log(error)
    }
}

const editStatus = async (id, newStatus) => {
    try {
        await API.post(`/api/admin/staff/${id}/status`, { status: newStatus })
        fetchStaff()
    } catch (error) {
        console.log(error)
    }
}

onMounted(() => {
    fetchStaff()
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
                <h3 class="fw-bold">Staff</h3>

                <router-link to="/admin/staff/add" class="btn btn-primary">
                    + Add New Staff
                </router-link>
            </div>

            <!-- Search -->
            <div class="mb-3">
                <input type="text" class="form-control" placeholder="Search staff...">
            </div>

            <!-- Table -->
            <div class="table-responsive">
                <table class="table table-bordered table-hover align-middle text-center">
                    <thead class="table-light">
                        <tr>
                            <th>ID</th>
                            <th>Name</th>
                            <th>Gmail</th>
                            <th>Status</th>
                            <th>Actions</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-for="member in staff" :key="member.id">
                            <td>{{ member.id }}</td>
                            <td>{{ member.name }}</td>
                            <td>{{ member.email }}</td>
                            <td>
                                <span :class="member.status == 'Active' ? 'badge bg-success' : 'badge bg-danger'">
                                    {{ member.status }}
                                </span>
                            </td>
                            <td>
                                <div class="d-flex justify-content-center align-items-center gap-2">
                                    <select class="form-select form-select-sm w-auto" :value="member.status"
                                        @change="editStatus(member.id, $event.target.value)">
                                        <option v-for="s in statusOptions" :key="s" :value="s">{{ s }}</option>
                                    </select>

                                    <button class="btn btn-sm btn-danger" @click="deleteStaff(member.id)">
                                        Delete
                                    </button>
                                </div>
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