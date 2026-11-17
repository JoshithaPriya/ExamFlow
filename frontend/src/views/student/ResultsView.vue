<template>
  <DashboardLayout
    role="student"
    title="My Results"
    description="View your published examination results."
  >
    <div v-if="errorMessage" class="alert alert-danger">
      {{ errorMessage }}
    </div>

    <ResultsTable
      :results="results"
      @view="selectedResult = $event"
    />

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
import { getStudentResults } from '@/services/studentService'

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
      selectedResult: null,
      errorMessage: ''
    }
  },

  async mounted() {
    await this.loadResults()
  },

  methods: {
    async loadResults() {
      try {
        const response = await getStudentResults()

        this.results = response.map((result, index) => ({
          id: index + 1,
          examinationName: result.exam_name,
          courseName: result.course_name,
          date: result.exam_date,
          marks: result.total_marks,
          examinerName: result.examiner_name,
          evaluationDate: result.evaluation_date,
          feedback: result.remarks,
          published: true
        }))
      } catch (error) {
        this.errorMessage = error.message || 'Unable to load results.'
      }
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