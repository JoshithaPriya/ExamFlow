
<template>
  <DashboardLayout
    role="examiner"
    title="Assigned Examinations"
    description="View and manage your assigned examinations"
  >
    <div class="page-content">
      <div class="mb-4">
        <h4 class="fw-bold mb-1">My Examinations</h4>
        <p class="text-muted small mb-0">
          View examination schedules, course information, and evaluation details.
        </p>
      </div>

      <!-- Assigned Examinations Table -->
      <ExaminationTable
        :examinations="examinations"
        @view="openDetails"
      />

      <!-- Examination Details Modal -->
      <div
        v-if="selectedExamination"
        class="modal-backdrop-custom"
        @click.self="closeDetails"
      >
        <div class="details-modal">
          <ExaminationDetails
            :examination="selectedExamination"
            @close="closeDetails"
          />
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import ExaminationTable from '@/components/examiner/examinations/ExaminationTable.vue'
import ExaminationDetails from '@/components/examiner/examinations/ExaminationDetails.vue'

export default {
  name: 'ExaminationsView',

  components: {
    DashboardLayout,
    ExaminationTable,
    ExaminationDetails
  },

  data() {
    return {
      examinations: [],
      selectedExamination: null
    }
  },

  methods: {
    openDetails(examination) {
      this.selectedExamination = examination
    },

    closeDetails() {
      this.selectedExamination = null
    }
  }
}
</script>

<style scoped>
.page-content {
  padding: 10px 4px;
}

.modal-backdrop-custom {
  position: fixed;
  inset: 0;
  z-index: 1050;
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 20px;
  background: rgba(25, 20, 15, 0.45);
  backdrop-filter: blur(5px);
  overflow-y: auto;
}

.details-modal {
  width: 100%;
  max-width: 650px;
  max-height: 90vh;
  overflow-y: auto;
  border-radius: 20px;
}

@media (max-width: 576px) {
  .details-modal {
    max-height: 95vh;
  }
}
</style>
