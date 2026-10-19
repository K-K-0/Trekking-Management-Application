<script setup>
import API from '@/api/axios';
import AdminNavbar from '@/components/AdminNavbar.vue';
import { ref, onMounted } from 'vue';

const data = ref([])
const staff = ref([])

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

const fetchStaff = async () => {
    try {
        const response = await API.get('/api/admin/staff')
        staff.value = response.data
    } catch (error) {
        console.error(error)
    }
}

const assignStaff = async (trekId, staffId) => {
    try {
        await API.post(`/api/admin/trek/${trekId}/assign`, { staff_id: staffId })
        treks()
    } catch (error) { console.log(error) }
}

const Search = async (event) => {
    const query = event.target.value.trim()
    if (!query) {
        treks()
        return
    }
    try {
        const response = await API.get(`/api/admin/search/trek?q=${query}`)
        data.value = response.data
    } catch (error) {
        console.error(error)
        data.value = []
    }
}

onMounted(() => {
    treks()
    fetchStaff()
})
</script>

<template>
    <div class="admin-layout">
        <AdminNavbar />

        <main class="admin-content">

            <div class="page-header">
                <div>
                    <h3 class="page-title">Treks</h3>
                    <span class="text-muted small">Manage treks, staff assignments and availability</span>
                </div>

                <router-link to="/admin/trek/add" class="btn-add">
                    + Add New Trek
                </router-link>
            </div>

            <section class="panel">

                <div class="search-box">
                    <span class="search-icon">🔍</span>
                    <input type="text" class="search-input" placeholder="Search treks by name or location..."
                        @input="Search">
                </div>

                <div class="table-responsive">
                    <table class="table align-middle mb-0">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Trek</th>
                                <th>Difficulty</th>
                                <th class="text-center">Slots</th>
                                <th>Status</th>
                                <th class="text-end">Actions</th>
                            </tr>
                        </thead>

                        <tbody>
                            <tr v-if="!data.length">
                                <td colspan="6" class="text-center text-muted py-4">No treks found.</td>
                            </tr>

                            <tr v-for="trek in data" :key="trek.id">
                                <td class="text-muted">#{{ trek.id }}</td>

                                <td>
                                    <div class="fw-semibold">{{ trek.name }}</div>
                                    <div class="text-muted small">📍 {{ trek.location }}</div>
                                </td>

                                <td>
                                    <span class="pill" :class="{
                                        'pill-easy': trek.difficulty === 'Easy',
                                        'pill-moderate': trek.difficulty === 'Moderate',
                                        'pill-hard': trek.difficulty === 'Hard'
                                    }">
                                        {{ trek.difficulty }}
                                    </span>
                                </td>

                                <td class="text-center fw-semibold">{{ trek.total_slots }}</td>

                                <td>
                                    <span class="status" :class="trek.status == 'Open' ? 'status-open' : 'status-closed'">
                                        <span class="dot"></span>{{ trek.status }}
                                    </span>
                                </td>

                                <td>
                                    <div class="actions">
                                        <select class="assign-select" :value="trek.staff_id || ''"
                                            @change="assignStaff(trek.id, Number($event.target.value))">
                                            <option value="">-- Assign Staff --</option>
                                            <option v-for="member in staff" :key="member.id" :value="member.id">
                                                {{ member.name }}
                                            </option>
                                        </select>

                                        <router-link :to="`/admin/trek/edit/${trek.id}`" class="btn-edit">
                                            Edit
                                        </router-link>

                                        <button class="btn-delete" @click="deleteTrek(trek.id)">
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

.status-open { background: #dcfce7; color: #15803d; }
.status-closed { background: #fee2e2; color: #b91c1c; }

.actions {
    display: flex;
    justify-content: flex-end;
    align-items: center;
    gap: 8px;
    flex-wrap: nowrap;
}

.assign-select {
    padding: 6px 10px;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    background: #f8fafc;
    font-size: 0.82rem;
    min-width: 150px;
    outline: none;
}

.assign-select:focus {
    border-color: #818cf8;
}

.btn-edit,
.btn-delete {
    padding: 6px 14px;
    border-radius: 8px;
    font-size: 0.82rem;
    font-weight: 600;
    text-decoration: none;
    border: 0;
    cursor: pointer;
    transition: background 0.15s ease;
}

.btn-edit {
    background: #eef0ff;
    color: #4f46e5;
}

.btn-edit:hover {
    background: #e0e4ff;
}

.btn-delete {
    background: #fee2e2;
    color: #b91c1c;
}

.btn-delete:hover {
    background: #fecaca;
}
</style>