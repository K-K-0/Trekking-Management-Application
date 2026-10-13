import { createRouter, createWebHistory } from "vue-router";
import Registration from "@/pages/auth/Registration.vue";
import Login from "@/pages/auth/Login.vue";

const routes = [
    { path: '/registration', component: Registration },
    { path: '/login', component: Login },
]

const router = createRouter({
    history: createWebHistory(),
    routes
})

export default router