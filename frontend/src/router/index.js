import { createRouter, createWebHistory } from "vue-router";

import Registration from "@/pages/auth/Registration.vue";
import Login from "@/pages/auth/Login.vue";
import AdminDashboard from "@/pages/admin/AdminDashboard.vue";
import Treks from "@/pages/admin/Treks.vue";
import CreateTrek from "@/pages/admin/CreateTrek.vue";
import EditTrek from "@/pages/admin/EditTrek.vue";
import CreateStaff from "@/pages/admin/CreateStaff.vue";
import Staff from "@/pages/admin/Staff.vue";
import Users from "@/pages/admin/Users.vue";
import Bookings from "@/pages/admin/Bookings.vue";
import Report from "@/pages/admin/Report.vue";
import Dashboard from "@/pages/staff/Dashboard.vue";
import StaffTreks from "@/pages/staff/StaffTreks.vue";
import UserDashboard from "@/pages/users/UserDashboard.vue";
import UserTreks from "@/pages/users/UserTreks.vue";
import MyBooking from "@/pages/users/MyBooking.vue";
import Profile from "@/pages/users/Profile.vue";
import History from "@/pages/users/History.vue";
import Home from "@/components/Home.vue";

const routes = [
    { path: '/', component: Home },

    { path: '/registration', component: Registration },
    { path: '/login', component: Login },

    { path: '/admin/dashboard', component: AdminDashboard },
    { path: '/admin/treks', component: Treks },
    { path: '/admin/trek/add', component: CreateTrek },
    { path: '/admin/trek/edit/:id', component: EditTrek },
    { path: '/admin/staff/add', component: CreateStaff },
    { path: '/admin/staff', component: Staff },
    { path: '/admin/users', component: Users },
    { path: '/admin/bookings', component: Bookings },
    { path: '/admin/report', component: Report },

    { path: '/staff/dashboard', component: Dashboard },
    { path: '/staff/treks', component: StaffTreks },

    { path: '/user/dashboard', component: UserDashboard },
    { path: '/user/treks', component: UserTreks },
    { path: '/user/bookings', component: MyBooking },
    { path: '/user/profile', component: Profile },
    { path: '/user/history', component: History },

]

const router = createRouter({
    history: createWebHistory(),
    routes
})

export default router