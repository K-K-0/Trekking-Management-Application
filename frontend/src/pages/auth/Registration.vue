<script setup>
import API from '@/api/axios';
import { ref } from 'vue';
import { useRouter } from 'vue-router';

const form = ref({ name: '', email: '', password: '' })
const router = useRouter()

const handleRegistration = async () => {
    try {
        await API.post('/api/auth/register', form.value)
        setTimeout(() => router.push('/login'), 1500)
    } catch (error) {
        console.log(error)
    }
}
</script>
<template>
    <div>
        <form @submit.prevent="handleRegistration"">
            <div class="mb-3">
                <label class="form-label fw-semibold small">Name</label>
                <input type="text" class="form-control" placeholder="Enter Your Name" v-model="form.name" required />
            </div>
            <div class="mb-3">
                <label class="form-label fw-semibold small">email</label>
                <input type="email" class="form-control" placeholder="you@example.com" v-model="form.email" required />
            </div>
            <div class="mb-3">
                <label class="form-label fw-semibold small">password</label>
                <input type="password" class="form-control" placeholder="*********" v-model="form.password" required />
            </div>
            <button type="submit"> Register </button>
        </form>
        
    </div>
</template>