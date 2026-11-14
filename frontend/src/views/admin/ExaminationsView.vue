<template>
  <DashboardLayout page-title="Examination Management" role="admin">
    <div class="examinations-page">
      <div class="page-heading">
        <div>
          <h4>Manage Examinations</h4>
          <p>Create and manage course examinations.</p>
        </div>

        <button class="add-button" @click="openForm">
          <i class="bi bi-plus-lg"></i>
          Create Examination
        </button>
      </div>

      <div v-if="loading" class="text-center py-4">
        Loading examinations...
      </div>

      <div v-else-if="error" class="alert alert-danger">
        {{ error }}
        <button class="btn btn-sm btn-outline-danger ms-2" @click="loadData">
          Retry
        </button>
      </div>

      <ExaminationTable
        v-else
        :examinations="examinations"
        @status-change="handleStatusChange"
      />

      <div v-if="notice" class="alert alert-success mt-3">
        {{ notice }}
      </div>

      <div v-if="showForm" class="modal-overlay" @click.self="closeForm">
        <div class="examination-modal">
          <div class="modal-heading">
            <h5>Create Examination</h5>
            <button class="close-button" @click="closeForm">
              <i class="bi bi-x-lg"></i>
            </button>
          </div>

          <ExaminationForm
            :courses="courses"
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
import ExaminationForm from '@/components/admin/examinations/ExaminationForm.vue'
import ExaminationTable from '@/components/admin/examinations/ExaminationTable.vue'
import {
  getCourses,
  getExaminations,
  createExamination,
  updateExaminationStatus
} from '@/services/adminService'

export default {
  name: 'ExaminationsView',

  components: {
    DashboardLayout,
    ExaminationForm,
    ExaminationTable
  },

  data() {
    return {
      examinations: [],
      courses: [],
      showForm: false,
      loading: false,
      saving: false,
      error: '',
      formError: '',
      notice: '',
      noticeTimer: null
    }
  },

  created() {
    this.loadData()
  },

  beforeUnmount() {
    clearTimeout(this.noticeTimer)
  },

  methods: {
    async loadData() {
      this.loading = true
      this.error = ''

      try {
        const [courseResponse, examResponse] = await Promise.all([
          getCourses(),
          getExaminations()
        ])

        this.courses = Array.isArray(courseResponse)
          ? courseResponse
          : courseResponse.courses || []

        this.examinations = Array.isArray(examResponse)
          ? examResponse
          : examResponse.examinations || []
      } catch (error) {
        this.error = error.message || 'Unable to load examination data.'
      } finally {
        this.loading = false
      }
    },

    async openForm() {
  this.formError = ''
  this.notice = ''

  try {
    const response = await getCourses()

    this.courses = Array.isArray(response)
      ? response
      : response.courses || []

    this.showForm = true
  } catch (error) {
    this.formError = error.message || 'Unable to load courses.'
    this.showForm = true
  }
},

    closeForm() {
      if (this.saving) return
      this.showForm = false
      this.formError = ''
    },

    async handleSave(examination) {
      this.saving = true
      this.formError = ''

      try {
        await createExamination(examination)
        this.showForm = false
        this.showNotice('Examination created successfully.')
        await this.loadData()
      } catch (error) {
        this.formError = error.message || 'Unable to create examination.'
      } finally {
        this.saving = false
      }
    },

    async handleStatusChange(exam, status) {
      const previousStatus = exam.status
      this.error = ''

      try {
        await updateExaminationStatus(exam.exam_id, status)

        // Update the dropdown immediately without fetching cached data.
        exam.status = status

        this.showNotice('Examination status updated successfully.')
      } catch (error) {
        exam.status = previousStatus
        this.error = error.message || 'Unable to update examination status.'
      }
    },

    showNotice(message) {
      clearTimeout(this.noticeTimer)

      this.notice = message

      this.noticeTimer = setTimeout(() => {
        this.notice = ''
      }, 2500)
    }
  }
}
</script>



<style scoped>
.examinations-page {
  width: 100%;
}

.page-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  margin-bottom: 24px;
}

.page-heading h4 {
  font-size: 21px;
  font-weight: 700;
  margin-bottom: 6px;
}

.page-heading p {
  color: var(--text-muted);
  font-size: 12px;
  margin: 0;
}

.add-button {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 11px 20px;
  border: none;
  border-radius: 30px;
  background: var(--primary);
  color: white;
  font-size: 12px;
  font-weight: 600;
}

.add-button:hover {
  background: #cf6120;
}

.modal-overlay {
  position: fixed;
  inset: 0;
  z-index: 1100;
  display: grid;
  place-items: center;
  padding: 20px;
  background: rgba(17, 24, 39, 0.4);
}

.examination-modal,
.delete-modal {
  width: 100%;
  max-width: 550px;
  max-height: 90vh;
  overflow-y: auto;
  padding: 26px;
  background: white;
  border-radius: 22px;
  box-shadow: 0 15px 50px rgba(0, 0, 0, 0.15);
}

.modal-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.modal-heading h5,
.delete-modal h5 {
  font-size: 17px;
  font-weight: 700;
}

.close-button {
  border: none;
  background: transparent;
  font-size: 18px;
}

.delete-modal p {
  color: var(--text-muted);
  font-size: 13px;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 24px;
}

.cancel-button,
.delete-button {
  border: none;
  border-radius: 25px;
  padding: 10px 20px;
  font-size: 12px;
}

.cancel-button {
  background: #f2f2f2;
}

.delete-button {
  background: var(--danger);
  color: white;
}

@media (max-width: 576px) {
  .page-heading {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>