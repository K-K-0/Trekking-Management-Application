<script setup>
import API from '@/api/axios';
import { ref } from 'vue';
import { useRouter } from 'vue-router';

const form = ref({ email: '', password: '' })
const router = useRouter()

const handlelogin = async () => {
    try {
        const response = await API.post('/api/auth/login', form.value)
        const data = response.data

        localStorage.setItem('token', data.token)
        localStorage.setItem('role', data.user.role)
        console.log("login successfull")

        if (data.user.role === 'admin')  router.push('/admin/dashboard')
        if (data.user.role === 'staff')  router.push('/staff/dashboard')
        if (data.user.role === 'user')   router.push('/user/dashboard')
    } catch (error) {
        console.log(error)
    }
}
</script>
<template>
    <div>
        <form @submit.prevent="handlelogin"">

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