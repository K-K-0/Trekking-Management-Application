<script setup>

import API from '@/api/axios';
import AdminNavbar from '@/components/AdminNavbar.vue';
import { ref, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';

const route = useRoute()
const router = useRouter()
const id = route.params.id

const form = ref({ name: "", location: "", difficulty: "", duration: "", start_date: "", end_date: "", status: "" })

const fetchTrek = async () => {
    try {
        const response = await API.get(`/api/trek/${id}`)
        form.value = response.data
    } catch (error) {
        console.log(error)
    }
}

const updateTrek = async () => {
    try {
        await API.put(`/api/admin/trek/${id}`, form.value)
        setTimeout(() => router.push('/admin/treks'), 1500)
    } catch (error) {
        console.log(error)
    }
}


onMounted(() => {
    fetchTrek()
})

</script>

<template>
    <div class="admin-layout">
        <AdminNavbar />

        <main class="admin-content">

            <div class="page-header">
                <div>
                    <h3 class="page-title">Edit Trek</h3>
                    <span class="text-muted small">Update the trek details and save your changes</span>
                </div>

                <router-link to="/admin/treks" class="btn-back">← Back to Treks</router-link>
            </div>

            <section class="panel">
                <form @submit.prevent="updateTrek">

                    <div class="row g-3">
                        <div class="col-12 col-md-6">
                            <label class="form-label">Name</label>
                            <input type="text" class="field" placeholder="Name of the trek" v-model="form.name"
                                required />
                        </div>

                        <div class="col-12 col-md-6">
                            <label class="form-label">Location</label>
                            <input type="text" class="field" placeholder="Location" v-model="form.location"
                                required />
                        </div>

                        <div class="col-12 col-md-6">
                            <label class="form-label">Difficulty</label>
                            <input type="text" class="field" placeholder="Difficulty" v-model="form.difficulty"
                                required />
                        </div>

                        <div class="col-12 col-md-6">
                            <label class="form-label">Duration</label>
                            <input type="text" class="field" placeholder="Duration" v-model="form.duration"
                                required />
                        </div>

                        <div class="col-12 col-md-6">
                            <label class="form-label">Start Date</label>
                            <input type="date" class="field" v-model="form.start_date" required />
                        </div>

                        <div class="col-12 col-md-6">
                            <label class="form-label">End Date</label>
                            <input type="date" class="field" v-model="form.end_date" required />
                        </div>

                        <div class="col-12 col-md-6">
                            <label class="form-label">Status</label>
                            <select class="field" v-model="form.status" required>
                                <option value="" disabled>Select status</option>
                                <option value="Open">Open</option>
                                <option value="Closed">Closed</option>
                                <option value="Active">Active</option>
                                <option value="Completed">Completed</option>
                            </select>
                        </div>
                    </div>

                    <div class="form-actions">
                        <router-link to="/admin/treks" class="btn-cancel">Cancel</router-link>
                        <button type="submit" class="btn-save">Save Changes</button>
                    </div>

                </form>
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

.btn-back {
    background: #eef0ff;
    color: #4f46e5;
    font-weight: 600;
    font-size: 0.9rem;
    padding: 9px 16px;
    border-radius: 10px;
    text-decoration: none;
}

.btn-back:hover {
    background: #e0e4ff;
    color: #4f46e5;
}

.panel {
    background: white;
    border-radius: 16px;
    padding: 28px;
    max-width: 860px;
    box-shadow: 0 4px 14px rgba(30, 41, 59, 0.06);
}

.form-label {
    font-size: 0.8rem;
    font-weight: 600;
    color: #475569;
    margin-bottom: 6px;
}

.field {
    width: 100%;
    padding: 10px 14px;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    background: #f8fafc;
    font-size: 0.9rem;
    outline: none;
}

.field:focus {
    border-color: #818cf8;
    background: white;
    box-shadow: 0 0 0 3px rgba(129, 140, 248, 0.2);
}

.form-actions {
    display: flex;
    justify-content: flex-end;
    gap: 10px;
    margin-top: 28px;
    padding-top: 20px;
    border-top: 1px solid #eef1f6;
}

.btn-cancel {
    padding: 10px 20px;
    border-radius: 10px;
    background: #f1f5f9;
    color: #475569;
    font-weight: 600;
    font-size: 0.9rem;
    text-decoration: none;
}

.btn-cancel:hover {
    background: #e2e8f0;
    color: #475569;
}

.btn-save {
    padding: 10px 22px;
    border: 0;
    border-radius: 10px;
    background: linear-gradient(120deg, #4f46e5, #7c3aed);
    color: white;
    font-weight: 600;
    font-size: 0.9rem;
    box-shadow: 0 6px 14px rgba(79, 70, 229, 0.25);
    cursor: pointer;
    transition: transform 0.15s ease;
}

.btn-save:hover {
    transform: translateY(-1px);
}
</style>