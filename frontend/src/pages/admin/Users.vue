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

        <main class="admin-content">

            <div class="page-header">
                <div>
                    <h3 class="page-title">Users</h3>
                    <span class="text-muted small">Manage trekkers and their account status</span>
                </div>
            </div>

            <section class="panel">

                <div class="search-box">
                    <span class="search-icon">🔍</span>
                    <input type="text" class="search-input" placeholder="Search users by name or email..."
                        @input="Search">
                </div>

                <div class="table-responsive">
                    <table class="table align-middle mb-0">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Trekker</th>
                                <th>Status</th>
                                <th class="text-end">Actions</th>
                            </tr>
                        </thead>

                        <tbody>
                            <tr v-if="!users.length">
                                <td colspan="4" class="text-center text-muted py-4">No users found.</td>
                            </tr>

                            <tr v-for="user in users" :key="user.id">
                                <td class="text-muted">#{{ user.id }}</td>

                                <td>
                                    <div class="d-flex align-items-center gap-3">
                                        <div class="avatar">{{ user.name ? user.name.charAt(0).toUpperCase() : '?' }}</div>
                                        <div>
                                            <div class="fw-semibold">{{ user.name }}</div>
                                            <div class="text-muted small">{{ user.email }}</div>
                                        </div>
                                    </div>
                                </td>

                                <td>
                                    <span class="status" :class="{
                                        'status-active': user.status === 'Active',
                                        'status-deactive': user.status === 'Deactive',
                                        'status-blacklist': user.status === 'Blacklist'
                                    }">
                                        <span class="dot"></span>{{ user.status }}
                                    </span>
                                </td>

                                <td>
                                    <div class="actions">
                                        <select class="status-select" :value="user.status"
                                            @change="editStatus(user.id, $event.target.value)">
                                            <option v-for="s in statusOptions" :key="s" :value="s">{{ s }}</option>
                                        </select>
                                    </div>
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

.status-active { background: #dcfce7; color: #15803d; }
.status-deactive { background: #e2e8f0; color: #475569; }
.status-blacklist { background: #fee2e2; color: #b91c1c; }

.actions {
    display: flex;
    justify-content: flex-end;
    align-items: center;
    gap: 8px;
}

.status-select {
    padding: 6px 10px;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    background: #f8fafc;
    font-size: 0.82rem;
    min-width: 120px;
    outline: none;
}

.status-select:focus {
    border-color: #818cf8;
}
</style>