<script setup>
import API from '@/api/axios';
import StaffNavbar from '@/components/StaffNavbar.vue';
import { ref, onMounted } from 'vue';

const data = ref([]);
const participants = ref([]);
const selectedTrekName = ref('');
const showParticipants = ref(false);

const statusOptions = ['Open', 'Closed', 'Active', 'Completed'];

const treks = async () => {
    try {
        const response = await API.get('/api/staff/dashboard');
        data.value = Array.isArray(response.data) ? response.data : [];
    } catch (error) {
        console.error(error);
    }
};

const viewParticipants = async (trek) => {
    selectedTrekName.value = trek.name;
    participants.value = [];
    showParticipants.value = true;

    try {
        const response = await API.get(`/api/staff/treks/${trek.id}/participants`);
        participants.value = response.data.bookings || [];
        console.log(response.data.bookings)
    } catch (error) {
        console.error(error);
    }
};

// Update available slots
const updateSlots = async (trek) => {
    try {
        const res = await API.put(`/api/staff/treks/${trek.id}/slots`, {
            available_slots: trek.available_slots
        });
        // backend sends some errors with status 200, so check for it
        if (res.data.error) alert(res.data.error);
        else alert('Slots updated');
    } catch (error) {
        alert(error.response?.data?.error || 'Could not update slots');
    } finally {
        treks(); // reload so the table shows the real saved value
    }
};

// Update trek status
const updateStatus = async (trekId, newStatus) => {
    try {
        const res = await API.put(`/api/staff/treks/${trekId}/status`, {
            status: newStatus
        });
        if (res.data.error) alert(res.data.error);
    } catch (error) {
        alert(error.response?.data?.error || 'Could not update status');
    } finally {
        treks();
    }
};

onMounted(() => {
    treks();
});
</script>

<template>
    <div class="admin-layout">
        <StaffNavbar />

        <main class="admin-content p-4">

            <div class="header-banner text-white p-4 mb-4">
                <h3 class="fw-bold mb-1">My Treks</h3>
                <span class="small">Update status and slots, and see who has registered</span>
            </div>

            <div class="box bg-white p-3 shadow-sm">
                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead>
                            <tr>
                                <th>Trek</th>
                                <th>Dates</th>
                                <th>Status</th>
                                <th>Available Slots</th>
                                <th>Total</th>
                                <th class="text-end">Actions</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-if="!data.length">
                                <td colspan="6" class="text-center text-muted py-4">No treks assigned yet.</td>
                            </tr>

                            <tr v-for="trek in data" :key="trek.id">
                                <td>
                                    <div class="fw-semibold">{{ trek.name }}</div>
                                    <div class="text-muted small">{{ trek.difficulty }} · {{ trek.duration }} Days</div>
                                </td>

                                <td class="small">{{ trek.start_date }} to {{ trek.end_date }}</td>

                                <td>
                                    <select class="form-select form-select-sm w-auto" :value="trek.status"
                                        @change="updateStatus(trek.id, $event.target.value)">
                                        <option v-for="s in statusOptions" :key="s" :value="s">{{ s }}</option>
                                    </select>
                                </td>

                                <td>
                                    <div class="d-flex gap-2">
                                        <input type="number" min="0" :max="trek.total_slots"
                                            class="form-control form-control-sm slots-input"
                                            v-model.number="trek.available_slots" />
                                        <button class="btn btn-sm btn-success" @click="updateSlots(trek)">
                                            Save
                                        </button>
                                    </div>
                                </td>

                                <td class="fw-semibold">{{ trek.total_slots }}</td>

                                <td class="text-end">
                                    <button class="btn btn-sm btn-outline-success" @click="viewParticipants(trek)">
                                        View Hikers
                                    </button>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>

            <div v-if="showParticipants" class="box bg-white p-3 shadow-sm mt-4">
                <div class="d-flex justify-content-between align-items-center mb-3">
                    <h5 class="fw-bold mb-0">Participants: {{ selectedTrekName }}</h5>
                    <button class="btn btn-sm btn-outline-secondary" @click="showParticipants = false">
                        Hide
                    </button>
                </div>

                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead>
                            <tr>
                                <th>#</th>
                                <th>Name</th>
                                <th>Email</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-if="!participants.length">
                                <td colspan="3" class="text-center text-muted py-4">No participants found.</td>
                            </tr>
                            <tr v-for="(person, index) in participants" :key="person.id || index">
                                <td class="text-muted">{{ index + 1 }}</td>
                                <td class="fw-semibold">{{ person.user_name }}</td>
                                <td>{{ person.user_email }}</td>
                            </tr>
                        </tbody>
                    </table>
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
    background: #f2f8f6;
}

.header-banner {
    border-radius: 14px;
    background: linear-gradient(120deg, #0f766e, #14b8a6);
}

.box {
    border-radius: 14px;
}

.slots-input {
    width: 80px;
}

.table thead th {
    font-size: 0.75rem;
    text-transform: uppercase;
    color: #94a3b8;
}
</style>