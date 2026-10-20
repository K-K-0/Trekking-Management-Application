<script setup>

import API from '@/api/axios';
import AdminNavbar from '@/components/AdminNavbar.vue';
import { ref } from 'vue';
import { useRouter } from 'vue-router';

const router = useRouter()

const form = ref({ name: "", location: "", difficulty: "", duration: "", total_slots: "" })

const createTrek = async () => {
    try {
        await API.post("/api/admin/trek", form.value)
        setTimeout(() => router.push('/admin/treks'), 1500)

    } catch (error) {
        console.log(error)
    }
}

</script>

<template>
    <div class="admin-layout">
        <AdminNavbar />

        <main class="admin-content">

            <div class="page-header">
                <div>
                    <h3 class="page-title">Add New Trek</h3>
                    <span class="text-muted small">Fill in the details to create a new trek</span>
                </div>

                <router-link to="/admin/treks" class="btn-back">← Back to Treks</router-link>
            </div>

            <section class="panel">
                <form @submit.prevent="createTrek">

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
                            <label class="form-label">Total Slots</label>
                            <input type="text" class="field" placeholder="Total slots" v-model="form.total_slots"
                                required />
                        </div>
                    </div>

                    <div class="form-actions">
                        <router-link to="/admin/treks" class="btn-cancel">Cancel</router-link>
                        <button type="submit" class="btn-save">Create Trek</button>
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