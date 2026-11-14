<template>
  <DashboardLayout
    role="student"
    title="Examination History"
    description="View your completed examinations."
  >
    <HistoryTable :history="history" @view="viewExamination" />

    <div
      v-if="selectedExamination"
      class="modal-backdrop-custom"
      @click.self="selectedExamination = null"
    >
      <div class="history-modal">
        <HistoryDetails
          :examination="selectedExamination"
          @close="selectedExamination = null"
        />
      </div>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import HistoryTable from '@/components/student/history/HistoryTable.vue'
import HistoryDetails from '@/components/student/history/HistoryDetails.vue'

export default {
  name: 'StudentHistoryView',

  components: {
    DashboardLayout,
    HistoryTable,
    HistoryDetails
  },

  data() {
    return {
      history: [],
      selectedExamination: null
    }
  },

  methods: {
    viewExamination(examination) {
      this.selectedExamination = examination
    }
  }
}
</script>

<style scoped>
.modal-backdrop-custom {
  position: fixed;
  inset: 0;
  z-index: 1050;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 16px;
  background: rgba(17, 24, 39, 0.45);
}

.history-modal {
  width: 100%;
  max-width: 550px;
  max-height: 90vh;
  overflow-y: auto;
  border-radius: 20px;
  background: white;
}
</style>