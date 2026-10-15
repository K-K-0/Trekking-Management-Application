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
    <div class="auth-page">
        <div class="auth-card">

            <div class="text-center mb-4">
                <div class="logo">🏔️</div>
                <h3 class="fw-bold mb-1">Welcome Back</h3>
                <p class="text-muted small mb-0">Login to manage your treks</p>
            </div>

            <form @submit.prevent="handlelogin">
                <div class="mb-3">
                    <label class="form-label fw-semibold small">Email</label>
                    <input type="email" class="form-control" placeholder="you@example.com" v-model="form.email"
                        required />
                </div>

                <div class="mb-4">
                    <label class="form-label fw-semibold small">Password</label>
                    <input type="password" class="form-control" placeholder="********" v-model="form.password"
                        required />
                </div>

                <button type="submit" class="btn btn-success w-100 fw-semibold">Login</button>
            </form>

            <p class="text-center small mt-3 mb-0">
                Don't have an account?
                <router-link to="/registration" class="fw-semibold">Register</router-link>
            </p>

        </div>
    </div>
</template>

<style scoped>
.auth-page {
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 16px;
    background: linear-gradient(135deg, #d9f0e3, #cfe3f7);
}

.auth-card {
    width: 100%;
    max-width: 420px;
    background: white;
    border-radius: 14px;
    padding: 32px 28px;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.1);
}

.logo {
    font-size: 2.5rem;
}
</style>