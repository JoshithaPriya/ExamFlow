
<template>
  <DashboardLayout
    page-title="Results Management"
    role="Admin"
    description="Publish examination results"
  >
    <div class="container-fluid">
      <div v-if="errorMessage" class="alert alert-danger">
        {{ errorMessage }}
      </div>

      <div v-if="successMessage" class="alert alert-success">
        {{ successMessage }}
      </div>

      <div v-if="loading" class="text-center py-4">
        Loading examinations...
      </div>

      <template v-else>
        <ResultPublishControls
          :examinations="examinations"
          :selected-examination-id="selectedExaminationId"
          :publishing="publishing"
          @select="handleSelect"
          @publish="confirmPublish"
        />

        <ResultsTable :examination="selectedExamination" />
      </template>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import ResultPublishControls from '@/components/admin/results/ResultPublishControls.vue'
import ResultsTable from '@/components/admin/results/ResultsTable.vue'
import {
  getExaminations,
  publishResults
} from '@/services/adminService'

export default {
  name: 'ResultsView',

  components: {
    DashboardLayout,
    ResultPublishControls,
    ResultsTable
  },

  data() {
    return {
      examinations: [],
      selectedExaminationId: '',
      loading: false,
      publishing: false,
      errorMessage: '',
      successMessage: ''
    }
  },

  computed: {
    selectedExamination() {
      return this.examinations.find(
        exam => String(exam.exam_id) === String(this.selectedExaminationId)
      ) || null
    }
  },

  async mounted() {
    await this.loadExaminations()
  },

  methods: {
    async loadExaminations() {
      this.loading = true
      this.errorMessage = ''

      try {
        const response = await getExaminations()
        this.examinations = Array.isArray(response)
          ? response
          : response.examinations || []

        if (this.examinations.length > 0) {
          this.selectedExaminationId = String(
            this.examinations[0].exam_id
          )
        }
      } catch (error) {
        this.errorMessage = error.message || 'Failed to load examinations.'
      } finally {
        this.loading = false
      }
    },

    handleSelect(examId) {
      this.selectedExaminationId = String(examId)
      this.successMessage = ''
      this.errorMessage = ''
    },

    async confirmPublish() {
      if (!this.selectedExamination || this.publishing) return

      if (this.selectedExamination.results_published) {
        this.errorMessage = 'Results have already been published.'
        return
      }

      const confirmed = window.confirm(
        `Publish results for ${this.selectedExamination.exam_name}?`
      )

      if (!confirmed) return

      this.publishing = true
      this.errorMessage = ''
      this.successMessage = ''

      try {
        await publishResults(this.selectedExamination.exam_id)

        this.successMessage = 'Examination results published successfully.'
        await this.loadExaminations()
      } catch (error) {
        this.errorMessage = error.message || 'Failed to publish results.'
      } finally {
        this.publishing = false
      }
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

.result-modal,
.confirmation-modal {
  width: 100%;
  max-width: 480px;
  padding: 28px;
  background: #fff;
  border-radius: 22px;
  box-shadow: 0 15px 50px rgba(0, 0, 0, 0.15);
}

.confirmation-modal {
  max-width: 400px;
  text-align: center;
}

.close-button {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 35px;
  height: 35px;
  border: none;
  border-radius: 50%;
  background: #fff4eb;
  color: var(--text-dark);
}

.detail-row {
  display: flex;
  justify-content: space-between;
  gap: 15px;
  padding: 13px 0;
  border-bottom: 1px solid #f4ece5;
  font-size: 13px;
}

.detail-row span {
  color: var(--text-muted);
}

.detail-row strong {
  text-align: right;
  overflow-wrap: anywhere;
}

.confirmation-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 58px;
  height: 58px;
  margin: 0 auto 18px;
  border-radius: 50%;
  background: #fff0dc;
  color: var(--primary);
  font-size: 24px;
}

.primary-button {
  padding: 10px 20px;
  border: none;
  border-radius: 50px;
  background: var(--primary);
  color: #fff;
  font-size: 13px;
}

.primary-button:hover {
  background: #cf6120;
}

@media (max-width: 576px) {
  .result-modal,
  .confirmation-modal {
    padding: 20px;
  }
}
</style>
