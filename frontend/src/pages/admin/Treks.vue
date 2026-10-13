<script setup>
import API from '@/api/axios';
import { ref, onMounted } from 'vue';

const data = ref([])

const treks = async () => {
    try {
        const response = await API.get('/api/admin/treks')
        data.value = response.data
        console.log(response)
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
// console.log(data)

onMounted(() => {
    treks()
})
</script>

<template>
    <div>
        <div v-for="trek in data" :key="trek.id" class="trek-card" style="margin-bottom: 20px;">
            <div>Name: {{ trek.name }}</div>
            <div>Location: {{ trek.location }}</div>
            <div>Difficulty: {{ trek.difficulty }}</div>
            <div>Total slots: {{ trek.total_slots }}</div>
            <div>Status: {{ trek.status }}</div>
            <button class="btn btn-sm rounded-3 px-2" @click="deleteTrek(trek.id)">
                delete
            </button>
        </div>
    </div>
</template>