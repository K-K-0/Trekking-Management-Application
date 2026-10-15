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
    <div class="auth-page">
        <div class="auth-card">

            <div class="text-center mb-4">
                <div class="logo">🏔️</div>
                <h3 class="fw-bold mb-1">Create Account</h3>
                <p class="text-muted small mb-0">Join us and book your next trek</p>
            </div>

            <form @submit.prevent="handleRegistration">
                <div class="mb-3">
                    <label class="form-label fw-semibold small">Name</label>
                    <input type="text" class="form-control" placeholder="Enter your name" v-model="form.name"
                        required />
                </div>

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

                <button type="submit" class="btn btn-success w-100 fw-semibold">Register</button>
            </form>

            <p class="text-center small mt-3 mb-0">
                Already have an account?
                <router-link to="/login" class="fw-semibold">Login</router-link>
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