
<template>
  <DashboardLayout
    role="examiner"
    title="Evaluations"
    description="Evaluate student examination submissions."
  >
    <div class="evaluations-page">
      <div class="page-heading">
        <div>
          <h4>Student Evaluations</h4>
          <p>Review submissions and award marks using the examination rubric.</p>
        </div>
      </div>

      <div class="summary-grid">
        <div class="summary-card">
          <div class="summary-icon pending-icon">
            <i class="bi bi-hourglass-split"></i>
          </div>
          <div>
            <span>Pending</span>
            <h3>{{ pendingCount }}</h3>
          </div>
        </div>

        <div class="summary-card">
          <div class="summary-icon progress-icon">
            <i class="bi bi-pencil-square"></i>
          </div>
          <div>
            <span>In Progress</span>
            <h3>{{ inProgressCount }}</h3>
          </div>
        </div>

        <div class="summary-card">
          <div class="summary-icon completed-icon">
            <i class="bi bi-check-circle"></i>
          </div>
          <div>
            <span>Completed</span>
            <h3>{{ completedCount }}</h3>
          </div>
        </div>
      </div>

      <div v-if="errorMessage" class="alert alert-danger">
        {{ errorMessage }}
      </div>

      <div v-if="successMessage" class="alert alert-success">
        {{ successMessage }}
      </div>

      <div v-if="loading" class="text-center py-3">
        Loading evaluations...
      </div>

      <EvaluationTable
        :evaluations="evaluations"
        @evaluate="openEvaluation"
      />

      <div
        v-if="showEvaluationForm"
        class="modal-backdrop-custom"
        @click.self="closeEvaluation"
      >
        <div class="custom-modal">
          <EvaluationForm
            :student="selectedEvaluation"
            :rubric="selectedRubric"
            :initial-evaluation="selectedEvaluationResult"
            :is-read-only="isReadOnly"
            :saving="saving"
            @submit="handleEvaluationSubmit"
            @cancel="closeEvaluation"
          />
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import EvaluationTable from '@/components/examiner/evaluations/EvaluationTable.vue'
import EvaluationForm from '@/components/examiner/evaluations/EvaluationForm.vue'

import {
  getEvaluations,
  getPendingEvaluations,
  submitEvaluation
} from '@/services/examinerService'

export default {
  name: 'ExaminerEvaluationsView',

  components: {
    DashboardLayout,
    EvaluationTable,
    EvaluationForm
  },

  data() {
    return {
      evaluations: [],
      selectedEvaluation: null,
      selectedRubric: [],
      selectedEvaluationResult: null,
      showEvaluationForm: false,
      isReadOnly: false,
      loading: false,
      saving: false,
      errorMessage: '',
      successMessage: ''
    }
  },

  computed: {
    pendingCount() {
      return this.evaluations.filter(
        item => item.status === 'Pending'
      ).length
    },

    inProgressCount() {
      return this.evaluations.filter(
        item => item.status === 'In Progress'
      ).length
    },

    completedCount() {
      return this.evaluations.filter(
        item => item.status === 'Completed'
      ).length
    }
  },

  async mounted() {
    await this.loadEvaluations()
  },

  methods: {
    async loadEvaluations() {
      this.loading = true
      this.errorMessage = ''

      try {
        const [pendingResponse, completedResponse] = await Promise.all([
          getPendingEvaluations(),
          getEvaluations()
        ])

        const pending = Array.isArray(pendingResponse)
          ? pendingResponse
          : []

        const completed = Array.isArray(completedResponse)
          ? completedResponse
          : []

        const pendingItems = pending.map(item => ({
          ...item,
          id: item.booking_id,
          studentName: item.student_name,
          studentEmail: item.student_email,
          examinationName: item.exam_name,
          submissionDate: item.exam_date,
          status: 'Pending',
          rubric: (item.rubric || []).map(criterion => ({
            id: criterion.rubric_id,
            name: criterion.criterion_name,
            description: criterion.description,
            maxMarks: Number(criterion.maximum_marks),
            weightage: criterion.weightage
          }))
        }))

        const completedItems = completed.map(item => ({
          ...item,
          id: item.booking_id,
          studentName: item.student_name,
          examinationName: item.exam_name,
          status: 'Completed',
          result: {
            totalMarks: item.total_marks,
            remarks: item.remarks,
            evaluationDate: item.evaluation_date
          }
        }))

        this.evaluations = [
          ...pendingItems,
          ...completedItems
        ]
      } catch (error) {
        this.errorMessage =
          error.message || 'Failed to load evaluations.'
      } finally {
        this.loading = false
      }
    },

    openEvaluation(evaluation) {
      this.selectedEvaluation = { ...evaluation }

      this.isReadOnly = evaluation.status === 'Completed'

      this.selectedRubric = evaluation.rubric || []

      this.selectedEvaluationResult = evaluation.result || null

      this.showEvaluationForm = true
      this.errorMessage = ''
    },

    async handleEvaluationSubmit(formData) {
      this.saving = true
      this.errorMessage = ''
      this.successMessage = ''

      try {
        await submitEvaluation({
          bookingId: this.selectedEvaluation.booking_id,
          criteria: formData.criteria.map(criterion => ({
            rubric_id: criterion.rubric_id,
            marks_obtained: criterion.awardedMarks
          })),
          remarks: formData.remarks
        })

        this.closeEvaluation()
        this.successMessage = 'Evaluation submitted successfully.'

        await this.loadEvaluations()
      } catch (error) {
        this.errorMessage =
          error.message || 'Failed to submit evaluation.'
      } finally {
        this.saving = false
      }
    },

    closeEvaluation() {
      this.showEvaluationForm = false
      this.selectedEvaluation = null
      this.selectedRubric = []
      this.selectedEvaluationResult = null
      this.isReadOnly = false
    }
  }
}
</script>

<style scoped>
.evaluations-page {
  display: flex;
  flex-direction: column;
  gap: 22px;
}

.page-heading h4 {
  font-size: 21px;
  font-weight: 700;
  margin-bottom: 6px;
}

.page-heading p {
  color: var(--text-muted);
  font-size: 13px;
  margin-bottom: 0;
}

.summary-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 18px;
}

.summary-card {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 20px;
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: 18px;
  box-shadow: var(--card-shadow);
}

.summary-icon {
  width: 46px;
  height: 46px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 14px;
  font-size: 20px;
}

.pending-icon {
  background: #fff4df;
  color: #b7791f;
}

.progress-icon {
  background: #e8efff;
  color: #3156a5;
}

.completed-icon {
  background: #e8f6ed;
  color: #198754;
}

.summary-card span {
  color: var(--text-muted);
  font-size: 11px;
}

.summary-card h3 {
  font-size: 22px;
  font-weight: 700;
  margin: 4px 0 0;
}

.modal-backdrop-custom {
  position: fixed;
  inset: 0;
  z-index: 1050;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  background: rgba(17, 24, 39, 0.45);
  backdrop-filter: blur(5px);
  overflow-y: auto;
}

.custom-modal {
  width: 100%;
  max-width: 700px;
  max-height: calc(100vh - 40px);
  overflow-y: auto;
  padding: 26px;
  background: #ffffff;
  border-radius: 22px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.15);
}

@media (max-width: 768px) {
  .summary-grid {
    grid-template-columns: 1fr;
    gap: 12px;
  }
}

@media (max-width: 576px) {
  .custom-modal {
    padding: 18px;
  }
}
</style>
