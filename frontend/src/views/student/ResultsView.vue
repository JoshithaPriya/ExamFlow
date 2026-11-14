<template>
  <DashboardLayout
    role="student"
    title="My Results"
    description="View your published examination results."
  >
    <ResultsTable :results="results" @view="selectedResult = $event" />

    <div
      v-if="selectedResult"
      class="modal-backdrop-custom"
      @click.self="selectedResult = null"
    >
      <div class="result-modal">
        <ResultDetails
          :result="selectedResult"
          @close="selectedResult = null"
        />
      </div>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import ResultsTable from '@/components/student/results/ResultsTable.vue'
import ResultDetails from '@/components/student/results/ResultDetails.vue'

export default {
  name: 'StudentResultsView',

  components: {
    DashboardLayout,
    ResultsTable,
    ResultDetails
  },

  data() {
    return {
      results: [],
      selectedResult: null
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

.result-modal {
  width: 100%;
  max-width: 550px;
  max-height: 90vh;
  overflow-y: auto;
  background: white;
  border-radius: 20px;
}
</style>