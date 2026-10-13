<script setup>
import API from '@/api/axios';
import { ref, onMounted } from 'vue';

const data = ref([])
const fetchdashboard = async () => {
    try {
        const response = await API.get('/api/admin/dashboard')
        data.value = response.data
    } catch (error) {
        console.log(error)
    }
}
console.log(data)
onMounted(() => {
    fetchdashboard()
})
</script>

<template>
    <div>
        <h2>Admin Dashboard</h2>
        <div>
            Total Treks: {{ data.total_treks }}
        </div>
        <div>
            Total Users (Trekkers): {{ data.total_users }}
        </div>
        <div>
            Total Staff: {{ data.total_staff }}
        </div>
        <div>
            Total Bookings: {{ data.total_bookings }}
        </div>
        <div>
            Recent Bookings: {{ data.recent_bookings }}
        </div>
    </div>
</template>