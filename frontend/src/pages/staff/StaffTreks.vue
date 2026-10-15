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
            <h3 class="fw-bold mb-3">Treks</h3>

            <!-- Treks table -->
            <div class="table-responsive">
                <table class="table table-bordered table-hover align-middle text-center">
                    <thead class="table-light">
                        <tr>
                            <th>Trek Name</th>
                            <th>Difficulty</th>
                            <th>Duration</th>
                            <th>Start</th>
                            <th>End</th>
                            <th>Status</th>
                            <th>Available Slots</th>
                            <th>Total Slots</th>
                            <th>Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr v-for="trek in data" :key="trek.id">
                            <td class="fw-semibold">{{ trek.name }}</td>
                            <td>{{ trek.difficulty }}</td>
                            <td>{{ trek.duration }} Days</td>
                            <td>{{ trek.start_date }}</td>
                            <td>{{ trek.end_date }}</td>

                            <!-- Status dropdown -->
                            <td>
                                <select class="form-select form-select-sm w-auto mx-auto" :value="trek.status"
                                    @change="updateStatus(trek.id, $event.target.value)">
                                    <option v-for="s in statusOptions" :key="s" :value="s">{{ s }}</option>
                                </select>
                            </td>

                            <!-- Slots input + save -->
                            <td>
                                <div class="d-flex justify-content-center gap-2">
                                    <input type="number" min="0" :max="trek.total_slots"
                                        class="form-control form-control-sm slots-input"
                                        v-model.number="trek.available_slots" />
                                    <button class="btn btn-sm btn-primary" @click="updateSlots(trek)">
                                        Save
                                    </button>
                                </div>
                            </td>

                            <td>{{ trek.total_slots }}</td>

                            <td>
                                <button class="btn btn-sm btn-dark px-3" @click="viewParticipants(trek)">
                                    View Hikers
                                </button>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <!-- Participants (shows below the table) -->
            <div v-if="showParticipants" class="participants-box mt-4">
                <div class="d-flex justify-content-between align-items-center mb-3">
                    <h5 class="fw-bold m-0">Participants: {{ selectedTrekName }}</h5>
                    <button class="btn btn-sm btn-outline-secondary" @click="showParticipants = false">
                        Hide
                    </button>
                </div>

                <table class="table table-bordered mb-0">
                    <thead class="table-light">
                        <tr>
                            <th>#</th>
                            <th>Name</th>
                            <th>Email</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr v-if="!participants.length">
                            <td colspan="3" class="text-center text-muted">No participants found.</td>
                        </tr>
                        <tr v-for="(person, index) in participants" :key="person.id || index">
                            <td>{{ index + 1 }}</td>
                            <td>{{ person.user_name }}</td>
                            <td>{{ person.user_email }}</td>
                        </tr>
                    </tbody>
                </table>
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

.table {
    background: white;
    border-radius: 8px;
}

.slots-input {
    width: 80px;
}

.participants-box {
    background: white;
    border: 1px solid #dee2e6;
    border-radius: 10px;
    padding: 16px 18px;
}

h3 {
    margin: 0;
}
</style>