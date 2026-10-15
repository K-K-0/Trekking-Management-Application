<script setup>
import { ref, onMounted } from "vue"
import API from "@/api/axios"
import UserNavbar from "@/components/UserNavbar.vue"

const form = ref({
    name: "",
    email: "",
    password: ""
})

const fetchProfile = async () => {
    try {
        const response = await API.get("/api/user/profile")
        form.value.name = response.data.user.name
        form.value.email = response.data.user.email
    } catch (error) {
        console.log(error)
    }
}

const updateProfile = async () => {
    try {
        const payload = {
            name: form.value.name,
            email: form.value.email,
        }
        if (form.value.password.trim() !== "") {
            payload.password = form.value.password
        }
        await API.put("/api/user/profile", payload)
        form.value.password = ""
        alert("Profile Updated")
    } catch (error) {
        console.log(error)
    }
}

onMounted(() => fetchProfile())
</script>

<template>
    <div class="admin-layout">
        <UserNavbar />

        <main class="admin-content p-4">
            <h3 class="fw-bold mb-4">My Profile</h3>

            <div class="row g-4">

                <!-- Left side: details -->
                <div class="col-12 col-lg-4">
                    <div class="panel text-center">
                        <div class="avatar mx-auto mb-3">
                            {{ form.name ? form.name.charAt(0).toUpperCase() : 'U' }}
                        </div>
                        <h5 class="fw-bold mb-1">{{ form.name || '-' }}</h5>
                        <p class="text-muted small mb-3">{{ form.email || '-' }}</p>
                        <span class="badge bg-primary">Trekker</span>
                    </div>
                </div>

                <!-- Right side: update form -->
                <div class="col-12 col-lg-8">
                    <div class="panel">
                        <h6 class="fw-bold mb-3">Update Information</h6>

                        <form @submit.prevent="updateProfile">
                            <div class="mb-3">
                                <label class="form-label fw-semibold small">Full Name</label>
                                <input type="text" class="form-control" placeholder="Your full name"
                                    v-model="form.name" />
                            </div>

                            <div class="mb-3">
                                <label class="form-label fw-semibold small">Email Address</label>
                                <input type="email" class="form-control" placeholder="Your email"
                                    v-model="form.email" />
                            </div>

                            <div class="mb-3">
                                <label class="form-label fw-semibold small">New Password</label>
                                <input type="password" class="form-control" placeholder="Leave blank if unchanged"
                                    v-model="form.password" />
                                <div class="form-text">Only fill this if you want to change your password.</div>
                            </div>

                            <div class="d-flex gap-2">
                                <button type="submit" class="btn btn-primary">Save Changes</button>
                                <button type="button" class="btn btn-light border" @click="fetchProfile">Reset</button>
                            </div>
                        </form>
                    </div>
                </div>

            </div>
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

.panel {
    background: white;
    border: 1px solid #dee2e6;
    border-radius: 10px;
    padding: 24px;
    height: 100%;
}

.avatar {
    width: 90px;
    height: 90px;
    border-radius: 50%;
    background: #eaf2ff;
    color: #0d6efd;
    font-size: 2.2rem;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
}

h3 {
    margin: 0;
}
</style>