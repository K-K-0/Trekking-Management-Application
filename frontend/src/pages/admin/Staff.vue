<script setup>

import AdminNavbar from '@/components/AdminNavbar.vue';
import API from '@/api/axios';
import { ref, onMounted } from 'vue';

const staff = ref([])
const statusOptions = ['Active', 'Deactive', 'Blacklist']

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
        console.error("Submission failed:", error)
    }
}

const Search = async (event) => {
    const query = event.target.value.trim()
    if(!query) {
        fetchStaff()
        return
    }
    try {
        const response = await API.get(`/api/admin/search/staff?q=${query}`)
        staff.value = response.data
    } catch (error) {
        console.error(error)
        staff.value = []
    }
}

onMounted(() => {
    fetchStaff()
})
</script>

<template>
    <div class="admin-layout">
        <AdminNavbar />

        <main class="admin-content">

            <div class="page-header">
                <div>
                    <h3 class="page-title">Staff</h3>
                    <span class="text-muted small">Manage trekking staff and their account status</span>
                </div>

                <router-link to="/admin/staff/add" class="btn-add">
                    + Add New Staff
                </router-link>
            </div>

            <section class="panel">

                <div class="search-box">
                    <span class="search-icon">🔍</span>
                    <input type="text" class="search-input" placeholder="Search staff by name or email..."
                        @input="Search">
                </div>

                <div class="table-responsive">
                    <table class="table align-middle mb-0">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Staff Member</th>
                                <th>Status</th>
                                <th class="text-end">Actions</th>
                            </tr>
                        </thead>

                        <tbody>
                            <tr v-if="!staff.length">
                                <td colspan="4" class="text-center text-muted py-4">No staff found.</td>
                            </tr>

                            <tr v-for="member in staff" :key="member.id">
                                <td class="text-muted">#{{ member.id }}</td>

                                <td>
                                    <div class="d-flex align-items-center gap-3">
                                        <div class="avatar">{{ member.name ? member.name.charAt(0).toUpperCase() : '?' }}</div>
                                        <div>
                                            <div class="fw-semibold">{{ member.name }}</div>
                                            <div class="text-muted small">{{ member.email }}</div>
                                        </div>
                                    </div>
                                </td>

                                <td>
                                    <span class="status" :class="{
                                        'status-active': member.status === 'Active',
                                        'status-deactive': member.status === 'Deactive',
                                        'status-blacklist': member.status === 'Blacklist'
                                    }">
                                        <span class="dot"></span>{{ member.status }}
                                    </span>
                                </td>

                                <td>
                                    <div class="actions">
                                        <select class="status-select" :value="member.status"
                                            @change="editStatus(member.id, $event.target.value)">
                                            <option v-for="s in statusOptions" :key="s" :value="s">{{ s }}</option>
                                        </select>

                                        <button class="btn-delete" @click="deleteStaff(member.id)">
                                            Delete
                                        </button>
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

.btn-add {
    background: linear-gradient(120deg, #4f46e5, #7c3aed);
    color: white;
    font-weight: 600;
    font-size: 0.9rem;
    padding: 10px 18px;
    border-radius: 10px;
    text-decoration: none;
    box-shadow: 0 6px 14px rgba(79, 70, 229, 0.25);
    transition: transform 0.15s ease;
}

.btn-add:hover {
    color: white;
    transform: translateY(-1px);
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
    flex-wrap: nowrap;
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

.btn-delete {
    padding: 6px 14px;
    border-radius: 8px;
    font-size: 0.82rem;
    font-weight: 600;
    border: 0;
    cursor: pointer;
    background: #fee2e2;
    color: #b91c1c;
    transition: background 0.15s ease;
}

.btn-delete:hover {
    background: #fecaca;
}
</style>