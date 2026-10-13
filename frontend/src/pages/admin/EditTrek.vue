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

        <main class="admin-content p-4">
            <form @submit.prevent="updateTrek">
                <div class="mb-3">
                    <label class="form-label fw-semibold small">Name</label>
                    <input type="text" class="form-control" placeholder="Name of the treks" v-model="form.name"
                        required />
                </div>
                <div class="mb-3">
                    <label class="form-label fw-semibold small">Location</label>
                    <input type="text" class="form-control" placeholder="Location" v-model="form.location" required />
                </div>
                <div class="mb-3">
                    <label class="form-label fw-semibold small">Difficulty</label>
                    <input type="text" class="form-control" placeholder="difficulty" v-model="form.difficulty"
                        required />
                </div>
                <div class="mb-3">
                    <label class="form-label fw-semibold small">Duration</label>
                    <input type="text" class="form-control" placeholder="Duration" v-model="form.duration" required />
                </div>
                <div class="mb-3">
                    <label class="form-label fw-semibold small">Start Date</label>
                    <input type="date" class="form-control" placeholder="start date" v-model="form.start_date"
                        required />
                </div>
                <div class="mb-3">
                    <label class="form-label fw-semibold small">End Date</label>
                    <input type="date" class="form-control" placeholder="end date" v-model="form.end_date" required />
                </div>
                <div class="mb-3">
                    <label class="form-label fw-semibold small">Status</label>
                    <select class="form-select" v-model="form.status" required>
                        <option value="" disabled>Select status</option>
                        <option value="Open">Open</option>
                        <option value="Closed">Closed</option>
                        <option value="Active">Active</option>
                        <option value="Completed">Completed</option>
                    </select>
                </div>
                <button type="submit" class="btn btn-primary"> Edit Trek </button>
            </form>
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

form {
    max-width: 800px;
}
</style>