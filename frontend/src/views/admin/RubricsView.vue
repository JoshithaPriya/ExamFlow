
<template>
  <DashboardLayout
    role="admin"
    page-title="Rubric Management"
  >
    <div class="page-content">
      <div class="page-heading d-flex justify-content-between align-items-center flex-wrap gap-3 mb-4">
        <div>
          <h4 class="fw-bold mb-1">Evaluation Rubrics</h4>
          <p class="text-muted small mb-0">
            Define evaluation criteria for each examination.
          </p>
        </div>

        <button
          class="primary-button"
          :disabled="!selectedExamId"
          @click="openAddForm"
        >
          <i class="bi bi-plus-lg me-2"></i>
          Add Criterion
        </button>
      </div>

      <div class="mb-4">
        <label class="form-label fw-semibold">Select Examination</label>
        <select
          v-model="selectedExamId"
          class="form-select"
          @change="loadRubrics"
        >
          <option value="">Select an examination</option>
          <option
            v-for="exam in examinations"
            :key="exam.exam_id"
            :value="String(exam.exam_id)"
          >
            {{ exam.exam_name }} - {{ exam.course_name }}
          </option>
        </select>
      </div>

      <div v-if="loading" class="text-center py-4">
        Loading rubrics...
      </div>

      <div v-else-if="errorMessage" class="alert alert-danger">
        {{ errorMessage }}
      </div>

      <RubricTable
        v-else
        :rubrics="rubrics"
      />

      <div
        v-if="notice"
        class="alert alert-success mt-3"
      >
        {{ notice }}
      </div>

      <div
        v-if="showForm"
        class="modal-backdrop-custom"
        @click.self="closeForm"
      >
        <div class="form-modal">
          <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
              <h5 class="fw-bold mb-1">Add Evaluation Criterion</h5>
              <p class="text-muted small mb-0">
                {{ selectedExamName }}
              </p>
            </div>

            <button class="close-button" @click="closeForm">
              <i class="bi bi-x-lg"></i>
            </button>
          </div>

          <RubricForm
            :loading="saving"
            :error="formError"
            @save="handleSave"
            @cancel="closeForm"
          />
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import RubricForm from '@/components/admin/rubrics/RubricForm.vue'
import RubricTable from '@/components/admin/rubrics/RubricTable.vue'
import {
  getExaminations,
  getRubrics,
  createRubric
} from '@/services/adminService'

export default {
  name: 'RubricsView',

  components: {
    DashboardLayout,
    RubricForm,
    RubricTable
  },

  data() {
    return {
      examinations: [],
      selectedExamId: '',
      rubrics: [],
      loading: false,
      saving: false,
      showForm: false,
      errorMessage: '',
      formError: '',
      notice: ''
    }
  },

  computed: {
    selectedExamName() {
      const exam = this.examinations.find(
        item => String(item.exam_id) === String(this.selectedExamId)
      )
      return exam ? exam.exam_name : ''
    }
  },

  async mounted() {
    await this.loadExaminations()
  },

  methods: {
    async loadExaminations() {
      try {
        const response = await getExaminations()
        this.examinations = Array.isArray(response)
          ? response
          : response.examinations || []
      } catch (error) {
        this.errorMessage = error.message
      }
    },

    async loadRubrics() {
      this.notice = ''
      this.errorMessage = ''
      this.rubrics = []

      if (!this.selectedExamId) return

      this.loading = true

      try {
        const response = await getRubrics(this.selectedExamId)
        this.rubrics = Array.isArray(response)
          ? response
          : response.rubrics || []
      } catch (error) {
        this.errorMessage = error.message
      } finally {
        this.loading = false
      }
    },

    openAddForm() {
      this.formError = ''
      this.showForm = true
    },

    closeForm() {
      this.showForm = false
      this.formError = ''
    },

    async handleSave(rubric) {
      this.saving = true
      this.formError = ''

      try {
        await createRubric(this.selectedExamId, rubric)
        this.closeForm()
        await this.loadRubrics()
        this.notice = 'Evaluation criterion created successfully.'

        setTimeout(() => {
          this.notice = ''
        }, 2500)
      } catch (error) {
        this.formError = error.message
      } finally {
        this.saving = false
      }
    }
  }
}
</script>

<style scoped>
.page-content {
  padding: 10px 4px;
}

.primary-button {
  background: var(--primary);
  color: #fff;
  border: none;
  border-radius: 50px;
  padding: 11px 22px;
  font-size: 13px;
  font-weight: 500;
  transition: 0.2s ease;
}

.primary-button:hover {
  background: #cf6120;
  transform: translateY(-2px);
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

.form-modal {
  width: 100%;
  max-width: 620px;
  max-height: 90vh;
  overflow-y: auto;
  padding: 28px;
  background: #fff;
  border-radius: 22px;
  box-shadow: 0 15px 50px rgba(0, 0, 0, 0.15);
}

.close-button {
  border: none;
  background: #fff4eb;
  color: var(--text-dark);
  border-radius: 50%;
  width: 35px;
  height: 35px;
}

.delete-modal {
  width: 100%;
  max-width: 380px;
  padding: 30px;
  text-align: center;
  background: #fff;
  border-radius: 22px;
  box-shadow: 0 15px 50px rgba(0, 0, 0, 0.15);
}

.delete-icon {
  width: 55px;
  height: 55px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 18px;
  color: #dc3545;
  background: #fff0f0;
  border-radius: 50%;
  font-size: 22px;
}

@media (max-width: 576px) {
  .form-modal {
    padding: 20px;
  }
}
</style>
