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

            <div class="header-banner text-white p-4 mb-4">
                <h3 class="fw-bold mb-1">My Profile</h3>
                <span class="small">View and update your personal information</span>
            </div>

            <div class="row g-4">

                <div class="col-12 col-lg-4">
                    <div class="box bg-white p-4 shadow-sm text-center">
                        <div class="avatar bg-primary text-white fw-bold mx-auto mb-3">
                            {{ form.name ? form.name.charAt(0).toUpperCase() : 'U' }}
                        </div>

                        <h5 class="fw-bold mb-1">{{ form.name || '-' }}</h5>
                        <span class="badge rounded-pill bg-primary-subtle text-primary px-3 py-2 mb-3">Trekker</span>

                        <div class="text-start small border-top pt-3">
                            <div class="text-muted">Email</div>
                            <div class="fw-semibold text-break">{{ form.email || '-' }}</div>
                        </div>
                    </div>
                </div>

                <div class="col-12 col-lg-8">
                    <div class="box bg-white p-4 shadow-sm">
                        <h5 class="fw-bold mb-3">Update Information</h5>

                        <form @submit.prevent="updateProfile">
                            <div class="row g-3">
                                <div class="col-12 col-md-6">
                                    <label class="form-label small fw-semibold">Full Name</label>
                                    <input type="text" class="form-control" placeholder="Your full name"
                                        v-model="form.name" />
                                </div>

                                <div class="col-12 col-md-6">
                                    <label class="form-label small fw-semibold">Email Address</label>
                                    <input type="email" class="form-control" placeholder="Your email"
                                        v-model="form.email" />
                                </div>

                                <div class="col-12">
                                    <label class="form-label small fw-semibold">New Password</label>
                                    <input type="password" class="form-control" placeholder="Leave blank if unchanged"
                                        v-model="form.password" />
                                    <div class="form-text">Only fill this if you want to change your password.</div>
                                </div>
                            </div>

                            <div class="d-flex justify-content-end gap-2 border-top pt-3 mt-4">
                                <button type="button" class="btn btn-light border" @click="fetchProfile">Reset</button>
                                <button type="submit" class="btn btn-primary px-4">Save Changes</button>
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
    width: 100%;
    min-height: 100vh;
}

.admin-content {
    flex: 1;
    min-width: 0;
    background: #f4f6fb;
}

.header-banner {
    border-radius: 14px;
    background: linear-gradient(120deg, #4f46e5, #7c3aed);
}

.box {
    border-radius: 14px;
    height: 100%;
}

.avatar {
    width: 80px;
    height: 80px;
    border-radius: 50%;
    font-size: 2rem;
    display: flex;
    align-items: center;
    justify-content: center;
}
</style>