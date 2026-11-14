
<template>
  <DashboardLayout page-title="Examiner Management" role="admin">
    <div class="page-content">
      <div class="d-flex justify-content-between align-items-center flex-wrap gap-3 mb-4">
        <div>
          <h4 class="fw-bold mb-1">Examiners</h4>
          <p class="text-muted small mb-0">
            Manage examiner accounts and their details.
          </p>
        </div>

        <button class="primary-button" @click="openAddForm">
          <i class="bi bi-plus-lg me-2"></i>
          Add Examiner
        </button>
      </div>

      <p v-if="loading" class="text-muted">Loading examiners...</p>
      <p v-if="error" class="text-danger">{{ error }}</p>
      <p v-if="notice" class="text-success">{{ notice }}</p>

      <ExaminerTable
        :examiners="examiners"
      />

      <div
        v-if="showForm"
        class="modal-backdrop-custom"
        @click.self="closeForm"
      >
        <div class="form-modal">
          <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
              <h5 class="fw-bold mb-1">Add Examiner</h5>
              <p class="text-muted small mb-0">
                Enter the examiner's account details.
              </p>
            </div>

            <button class="close-button" @click="closeForm">
              <i class="bi bi-x-lg"></i>
            </button>
          </div>

          <ExaminerForm
            :key="'new-examiner'"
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
import ExaminerForm from '@/components/admin/examiners/ExaminerForm.vue'
import ExaminerTable from '@/components/admin/examiners/ExaminerTable.vue'
import {
  getExaminers,
  createExaminer
} from '@/services/adminService'

export default {
  name: 'ExaminersView',

  components: {
    DashboardLayout,
    ExaminerForm,
    ExaminerTable
  },

  data() {
    return {
      examiners: [],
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
    this.loadExaminers()
  },

  beforeUnmount() {
    clearTimeout(this.noticeTimer)
  },

  methods: {
    async loadExaminers() {
      this.loading = true
      this.error = ''

      try {
        const response = await getExaminers()

        this.examiners = Array.isArray(response)
          ? response
          : response.examiners || []
      } catch (error) {
        this.error = error.message || 'Could not load examiners.'
      } finally {
        this.loading = false
      }
    },

    openAddForm() {
      this.error = ''
      this.formError = ''
      this.notice = ''
      this.showForm = true
    },

    closeForm() {
      if (this.saving) return
      this.showForm = false
      this.formError = ''
    },

    async handleSave(examiner) {
      this.saving = true
      this.formError = ''

      try {
        await createExaminer(examiner)

        this.showForm = false
        this.showNotice('Examiner account created successfully.')

        await this.loadExaminers()
      } catch (error) {
        this.formError = error.message || 'Could not create examiner account.'
      } finally {
        this.saving = false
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
  max-width: 520px;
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

@media (max-width: 576px) {
  .form-modal {
    padding: 20px;
  }
}
</style>
