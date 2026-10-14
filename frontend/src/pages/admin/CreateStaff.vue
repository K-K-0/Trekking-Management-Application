<script setup>

import AdminNavbar from '@/components/AdminNavbar.vue';
import API from '@/api/axios';
import { ref } from 'vue';
import { useRouter } from 'vue-router';

const router = useRouter()

const form = ref({ name: "", email: "", password: "" })

const AddStaff = async () => {
    try {
        await API.post("/api/admin/staff", form.value)
        setTimeout(() => router.push('/admin/staff'), 1000)
    } catch (error) {
        console.log(error)
    }
}


</script>

<template>
    <div class="admin-layout">
        <AdminNavbar />


        <div class="admin-content p-0">
            <div class="topbar d-flex justify-content-between align-items-center px-4 py-3  bg-white border-bottom">
                <span class="fw-semibold  p-0 me-3">Trekking Management Application</span>

                <div class="d-flex align-items-center gap-2 small fw-semibold">
                    <span class="fs-5">👤</span>
                    Admin
                    <span class="small">⌄</span>
                </div>
            </div>
            <form @submit.prevent="AddStaff" class="p-4">
                <div class="mb-3">
                    <label class="form-label fw-semibold small">Name</label>
                    <input type="text" class="form-control" placeholder="Name of the Staff" v-model="form.name"
                        required />
                </div>
                <div class="mb-3">
                    <label class="form-label fw-semibold small">email</label>
                    <input type="email" class="form-control" placeholder="Email" v-model="form.email" required />
                </div>
                <div class="mb-3">
                    <label class="form-label fw-semibold small">Password</label>
                    <input type="password" class="form-control" placeholder="Password" v-model="form.password"
                        required />
                </div>
                <button type="submit" class="btn btn-primary"> Create Staff </button>
            </form>
        </div>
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