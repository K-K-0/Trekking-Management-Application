<script setup>

import AdminNavbar from '@/components/AdminNavbar.vue';
import API from '@/api/axios';
import { ref, onMounted } from 'vue';

const users = ref([])
const statusOptions = ['Active', 'Deactive', 'Blacklist']

const fetchUser = async () => {
    try {
        const response = await API.get("/api/admin/user")
        users.value = response.data
    } catch (error) {
        console.log(error)
    }
}

const editStatus = async (id, newStatus) => {
    try {
        await API.post(`/api/admin/user/${id}/status`, { status: newStatus })
        fetchUser()
    } catch (error) {
        console.error("Submission failed:", error)
    }
}

const Search = async (event) => {
    const query = event.target.value.trim()
    if (!query) {
        fetchUser()
        return
    }
    try {
        const response = await API.get(`/api/admin/search/user?q=${query}`)
        users.value = response.data
    } catch (error) {
        console.error(error)
        users.value = []
    }
}



onMounted(() => {
    fetchUser()
})
</script>

<template>
    <div class="admin-layout">

        <AdminNavbar />
        <main class="admin-content p-4">

            <div class="d-flex justify-content-between align-items-center mb-3">
                <h3 class="fw-bold">Users</h3>
            </div>


            <div class="mb-3">
                <input type="text" class="form-control" placeholder="Search user by name" @input="Search">
            </div>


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
                        <tr v-for="user in users" :key="user.id">
                            <td>{{ user.id }}</td>
                            <td>{{ user.name }}</td>
                            <td>{{ user.email }}</td>
                            <td>
                                <span :class="user.status == 'Open' ? 'badge bg-success' : 'badge bg-danger'">
                                    {{ user.status }}
                                </span>
                            </td>
                            <td>

                                <select class="form-select form-select-sm w-auto mx-auto" :value="user.status"
                                    @change="editStatus(user.id, $event.target.value)">
                                    <option v-for="s in statusOptions" :key="s" :value="s">{{ s }}</option>
                                </select>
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