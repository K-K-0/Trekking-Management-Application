<script setup>

import API from '@/api/axios';
import { ref } from 'vue';

const form = ref({name: "", location: "", difficulty: "", duration: "", total_slots: ""})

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
    <div>
        <form @submit.prevent="createTrek"">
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
                <label class="form-label fw-semibold small">Total Slots</label>
                <input type="text" class="form-control" placeholder="Total Slots" v-model="form.total_slots" required />
            </div>
            <button type="submit"> Create Trek </button>
        </form>
        
    </div>
</template>