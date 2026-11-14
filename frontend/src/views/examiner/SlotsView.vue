
<template>
  <DashboardLayout
    role="examiner"
    title="My Slots"
    description="Create and manage your examination time slots."
  >
    <div class="slots-page">
      <div class="page-heading">
        <div>
          <h4>Slot Management</h4>
          <p>Manage the time slots available for your assigned examinations.</p>
        </div>

        <button
          type="button"
          class="primary-button"
          @click="openCreateForm"
        >
          <i class="bi bi-plus-lg me-2"></i>
          Create Slot
        </button>
      </div>

      <div class="info-banner">
        <i class="bi bi-info-circle-fill"></i>
        <span>
          Create slots for your assigned examinations. Students can book
          available slots when booking is enabled by the admin.
        </span>
      </div>

      <div v-if="errorMessage" class="alert alert-danger">
        {{ errorMessage }}
      </div>

      <div v-if="successMessage" class="alert alert-success">
        {{ successMessage }}
      </div>

      <div v-if="loading" class="text-center py-3">
        Loading slots...
      </div>

      <SlotTable
        :slots="slots"
        @edit="openEditForm"
        @delete="openDeleteConfirmation"
      />

      <!-- Create / Edit Slot Modal -->
      <div
        v-if="showForm"
        class="modal-backdrop-custom"
        @click.self="closeForm"
      >
        <div class="custom-modal slot-form-modal">
          <div class="modal-heading">
            <div>
              <h5>{{ isEditing ? 'Edit Slot' : 'Create New Slot' }}</h5>
              <p>
                {{
                  isEditing
                    ? 'Update the examination slot details.'
                    : 'Enter the details for your new examination slot.'
                }}
              </p>
            </div>

            <button
              type="button"
              class="close-button"
              aria-label="Close"
              @click="closeForm"
            >
              <i class="bi bi-x-lg"></i>
            </button>
          </div>

          <SlotForm
            :examinations="examinations"
            :initial-slot="selectedSlot"
            :is-editing="isEditing"
            :saving="saving"
            @save="handleSave"
            @cancel="closeForm"
          />
        </div>
      </div>

      <!-- Delete Confirmation Modal -->
      <div
        v-if="showDeleteConfirmation"
        class="modal-backdrop-custom"
        @click.self="closeDeleteConfirmation"
      >
        <div class="custom-modal confirmation-modal">
          <div class="delete-icon">
            <i class="bi bi-trash3"></i>
          </div>

          <h5>Delete Examination Slot?</h5>

          <p>
            Are you sure you want to delete this slot?
            This action cannot be undone.
          </p>

          <div v-if="errorMessage" class="alert alert-danger py-2">
            {{ errorMessage }}
          </div>

          <div class="modal-actions">
            <button
              type="button"
              class="secondary-button"
              @click="closeDeleteConfirmation"
            >
              Cancel
            </button>

            <button
              type="button"
              class="danger-button"
              :disabled="deleting"
              @click="confirmDelete"
            >
              {{ deleting ? 'Deleting...' : 'Delete Slot' }}
            </button>
          </div>
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import SlotForm from '@/components/examiner/slots/SlotForm.vue'
import SlotTable from '@/components/examiner/slots/SlotTable.vue'

import {
  getSlots,
  getAssignedExaminations,
  createSlot,
  updateSlot,
  deleteSlot
} from '@/services/examinerService'

export default {
  name: 'ExaminerSlotsView',

  components: {
    DashboardLayout,
    SlotForm,
    SlotTable
  },

  data() {
    return {
      slots: [],
      examinations: [],
      showForm: false,
      showDeleteConfirmation: false,
      isEditing: false,
      selectedSlot: null,
      slotToDelete: null,
      loading: false,
      saving: false,
      deleting: false,
      errorMessage: '',
      successMessage: ''
    }
  },

  async mounted() {
    await this.loadPageData()
  },

  methods: {
    async loadPageData() {
      this.loading = true
      this.errorMessage = ''

      try {
        const [slotsResponse, examinationsResponse] = await Promise.all([
          getSlots(),
          getAssignedExaminations()
        ])

        this.slots = Array.isArray(slotsResponse) ? slotsResponse : []
        this.examinations = Array.isArray(examinationsResponse)
          ? examinationsResponse
          : []
      } catch (error) {
        this.errorMessage = error.message || 'Failed to load slot information.'
      } finally {
        this.loading = false
      }
    },

    openCreateForm() {
      this.errorMessage = ''
      this.successMessage = ''
      this.isEditing = false
      this.selectedSlot = null
      this.showForm = true
    },

    openEditForm(slot) {
      this.errorMessage = ''
      this.successMessage = ''
      this.isEditing = true
      this.selectedSlot = { ...slot }
      this.showForm = true
    },

    closeForm() {
      this.showForm = false
      this.selectedSlot = null
      this.isEditing = false
    },

    async handleSave(slotData) {
      this.saving = true
      this.errorMessage = ''
      this.successMessage = ''

      try {
        if (this.isEditing && this.selectedSlot) {
          await updateSlot(this.selectedSlot.slot_id, slotData)
          this.successMessage = 'Examination slot updated successfully.'
        } else {
          await createSlot(slotData)
          this.successMessage = 'Examination slot created successfully.'
        }

        this.closeForm()
        await this.loadPageData()
      } catch (error) {
        this.errorMessage = error.message || 'Failed to save examination slot.'
      } finally {
        this.saving = false
      }
    },

    openDeleteConfirmation(slot) {
      this.errorMessage = ''
      this.successMessage = ''
      this.slotToDelete = slot
      this.showDeleteConfirmation = true
    },

    closeDeleteConfirmation() {
      this.showDeleteConfirmation = false
      this.slotToDelete = null
    },

    async confirmDelete() {
      if (!this.slotToDelete) return

      this.deleting = true
      this.errorMessage = ''

      try {
        await deleteSlot(this.slotToDelete.slot_id)

        this.closeDeleteConfirmation()
        this.successMessage = 'Examination slot deleted successfully.'

        await this.loadPageData()
      } catch (error) {
        this.errorMessage = error.message || 'Failed to delete examination slot.'
      } finally {
        this.deleting = false
      }
    }
  }
}
</script>

<style scoped>
.slots-page {
  display: flex;
  flex-direction: column;
  gap: 22px;
}

.page-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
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

.primary-button,
.secondary-button,
.danger-button {
  border: none;
  border-radius: 50px;
  padding: 10px 20px;
  font-size: 13px;
  font-weight: 500;
  transition: 0.2s ease;
}

.primary-button {
  background: var(--primary);
  color: #ffffff;
}

.primary-button:hover {
  background: #cf6120;
  transform: translateY(-2px);
}

.secondary-button {
  background: #f1f1f1;
  color: #444444;
}

.secondary-button:hover {
  background: #e5e5e5;
}

.danger-button {
  background: #dc3545;
  color: #ffffff;
}

.danger-button:hover {
  background: #bb2d3b;
}

.info-banner {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  padding: 16px 18px;
  background: rgba(255, 255, 255, 0.75);
  border: 1px solid rgba(232, 116, 42, 0.15);
  border-radius: 15px;
  color: #72513c;
  font-size: 12px;
  line-height: 1.6;
}

.info-banner i {
  color: var(--primary);
  font-size: 17px;
  margin-top: 1px;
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
  max-width: 620px;
  max-height: calc(100vh - 40px);
  overflow-y: auto;
  padding: 26px;
  background: #ffffff;
  border-radius: 22px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.15);
}

.modal-heading {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 16px;
  margin-bottom: 22px;
}

.modal-heading h5 {
  font-size: 18px;
  font-weight: 700;
  margin-bottom: 6px;
}

.modal-heading p {
  font-size: 12px;
  color: var(--text-muted);
  margin-bottom: 0;
}

.close-button {
  width: 34px;
  height: 34px;
  flex-shrink: 0;
  border: none;
  border-radius: 50%;
  background: #f5f5f5;
  color: #555555;
}

.close-button:hover {
  background: #eeeeee;
}

.confirmation-modal {
  max-width: 420px;
  text-align: center;
}

.delete-icon {
  width: 58px;
  height: 58px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 18px;
  border-radius: 18px;
  background: #fff0f0;
  color: #dc3545;
  font-size: 24px;
}

.confirmation-modal h5 {
  font-size: 18px;
  font-weight: 700;
  margin-bottom: 10px;
}

.confirmation-modal p {
  color: var(--text-muted);
  font-size: 13px;
  line-height: 1.6;
}

.modal-actions {
  display: flex;
  justify-content: center;
  gap: 12px;
  margin-top: 24px;
}

@media (max-width: 576px) {
  .page-heading {
    align-items: flex-start;
    flex-direction: column;
  }

  .custom-modal {
    padding: 20px;
  }

  .modal-actions {
    flex-direction: column-reverse;
  }

  .modal-actions button {
    width: 100%;
  }
}
</style>
