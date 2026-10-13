import { createRouter, createWebHistory } from "vue-router";
import Registration from "@/pages/auth/Registration.vue";
import Login from "@/pages/auth/Login.vue";
import AdminDashboard from "@/pages/admin/AdminDashboard.vue";

const routes = [
    { path: '/registration', component: Registration },
    { path: '/login', component: Login },
    { path: '/admin/dashboard', component: AdminDashboard },
]

const router = createRouter({
    history: createWebHistory(),
    routes
})

export default router