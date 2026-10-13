<script setup>

import API from '@/api/axios';
import { ref, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';

const route = useRoute()
const router = useRouter()
const id = route.params.id

const form = ref({name: "", location: "", difficulty: "", duration: "", start_date: "", end_date: "", status: ""})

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
    <div>
        <form @submit.prevent="updateTrek">
            <div class="mb-3">
                <label class="form-label fw-semibold small">Name</label>
                <input type="text" class="form-control" placeholder="Name of the treks" v-model="form.name" required />
            </div>
            <div class="mb-3">
                <label class="form-label fw-semibold small">Location</label>
                <input type="text" class="form-control" placeholder="Location" v-model="form.location" required />
            </div>
            <div class="mb-3">
                <label class="form-label fw-semibold small">Difficulty</label>
                <input type="text" class="form-control" placeholder="difficulty" v-model="form.difficulty" required />
            </div>
            <div class="mb-3">
                <label class="form-label fw-semibold small">Duration</label>
                <input type="text" class="form-control" placeholder="Duration" v-model="form.duration" required />
            </div>
            <div class="mb-3">
                <label class="form-label fw-semibold small">Start Date</label>
                <input type="text" class="form-control" placeholder="start date" v-model="form.start_date" required />
            </div>
            <div class="mb-3">
                <label class="form-label fw-semibold small">End Date</label>
                <input type="text" class="form-control" placeholder="end date" v-model="form.end_date" required />
            </div>
            <div class="mb-3">
                <label class="form-label fw-semibold small">Status</label>
                <input type="text" class="form-control" placeholder="status" v-model="form.status" required />
            </div>
            <button type="submit"> Edit Trek </button>
        </form>
        
    </div>
</template>
