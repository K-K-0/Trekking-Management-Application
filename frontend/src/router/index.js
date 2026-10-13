import { createRouter, createWebHistory } from "vue-router";
import Registration from "@/pages/auth/Registration.vue";

const routes = [
    { path: '/registration', component: Registration },
]

const router = createRouter({
    history: createWebHistory(),
    routes
})

export default router