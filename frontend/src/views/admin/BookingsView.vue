
<template>
  <DashboardLayout role="admin" page-title="Slots & Bookings">
    <div class="page-content">
      <div class="mb-4">
        <h4 class="fw-bold mb-1">Slots & Bookings</h4>
        <p class="text-muted small mb-0">
          Manage examination slots and student bookings.
        </p>
      </div>

      <div v-if="pageError" class="alert alert-danger">
        {{ pageError }}
      </div>

      <div v-if="notice" class="alert alert-success">
        {{ notice }}
      </div>

      <div class="mb-4">
        <BookingControls
          :examinations="examinations"
          :selected-exam-id="selectedExamId"
          :selected-status="selectedStatus"
          :updating="updatingStatus"
          @select-exam="selectExamination"
          @update-status="changeExaminationStatus"
        />
      </div>

      <div v-if="loading" class="text-center py-4">
        Loading slots and bookings...
      </div>

      <template v-else>
        <div class="mb-4">
          <SlotTable
            :slots="slots"
            @view="openSlotDetails"
          />
        </div>

        <div class="mb-4">
          <BookingTable
            :bookings="bookings"
            @reschedule="openRescheduleModal"
            @reassign="openReassignModal"
          />
        </div>
      </template>

      <!-- Slot Details -->
      <div
        v-if="selectedSlot"
        class="modal-backdrop-custom"
        @click.self="selectedSlot = null"
      >
        <div class="action-modal">
          <div class="d-flex justify-content-between align-items-center mb-4">
            <h5 class="fw-bold mb-0">Slot Details</h5>
            <button class="close-button" @click="selectedSlot = null">
              <i class="bi bi-x-lg"></i>
            </button>
          </div>

          <div class="detail-row">
            <span>Examination</span>
            <strong>{{ selectedSlot.exam_name }}</strong>
          </div>
          <div class="detail-row">
            <span>Examiner</span>
            <strong>{{ selectedSlot.examiner_name }}</strong>
          </div>
          <div class="detail-row">
            <span>Date</span>
            <strong>{{ selectedSlot.exam_date }}</strong>
          </div>
          <div class="detail-row">
            <span>Time</span>
            <strong>{{ selectedSlot.start_time }} – {{ selectedSlot.end_time }}</strong>
          </div>
          <div class="detail-row">
            <span>Capacity</span>
            <strong>{{ selectedSlot.maximum_capacity }}</strong>
          </div>

          <div class="text-end mt-4">
            <button
              class="btn btn-light rounded-pill px-4"
              @click="selectedSlot = null"
            >
              Close
            </button>
          </div>
        </div>
      </div>

      <!-- Reschedule Booking -->
      <div
        v-if="bookingToReschedule"
        class="modal-backdrop-custom"
        @click.self="closeRescheduleModal"
      >
        <div class="action-modal">
          <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
              <h5 class="fw-bold mb-1">Reschedule Booking</h5>
              <p class="text-muted small mb-0">
                Select a different slot for this examination.
              </p>
            </div>
            <button class="close-button" @click="closeRescheduleModal">
              <i class="bi bi-x-lg"></i>
            </button>
          </div>

          <div class="selected-student mb-3">
            <span class="text-muted small">Student</span>
            <div class="fw-semibold">
              {{ bookingToReschedule.student_name }}
            </div>
          </div>

          <form @submit.prevent="submitReschedule">
            <div class="mb-3">
              <label class="form-label">Available Slot</label>
              <select
                v-model="rescheduleForm.slotId"
                class="form-select"
                required
              >
                <option value="" disabled>Select a slot</option>
                <option
                  v-for="slot in availableSlots"
                  :key="slot.slot_id"
                  :value="String(slot.slot_id)"
                >
                  {{ slot.exam_date }} |
                  {{ slot.start_time }} – {{ slot.end_time }} |
                  {{ slot.examiner_name }}
                </option>
              </select>

              <p v-if="availableSlots.length === 0" class="text-muted small mt-2">
                No other slots are listed for this examination.
              </p>
            </div>

            <div v-if="actionError" class="alert alert-danger py-2">
              {{ actionError }}
            </div>

            <div class="d-flex justify-content-end gap-2 mt-4">
              <button
                type="button"
                class="btn btn-light rounded-pill px-4"
                @click="closeRescheduleModal"
              >
                Cancel
              </button>
              <button
                type="submit"
                class="primary-button"
                :disabled="!rescheduleForm.slotId || submitting"
              >
                {{ submitting ? 'Saving...' : 'Reschedule' }}
              </button>
            </div>
          </form>
        </div>
      </div>

      <!-- Reassign Examiner -->
      <div
        v-if="bookingToReassign"
        class="modal-backdrop-custom"
        @click.self="closeReassignModal"
      >
        <div class="action-modal">
          <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
              <h5 class="fw-bold mb-1">Reassign Examiner</h5>
              <p class="text-muted small mb-0">
                Assign this booking to another examiner.
              </p>
            </div>
            <button class="close-button" @click="closeReassignModal">
              <i class="bi bi-x-lg"></i>
            </button>
          </div>

          <div class="selected-student mb-3">
            <span class="text-muted small">Student</span>
            <div class="fw-semibold">
              {{ bookingToReassign.student_name }}
            </div>
            <span class="text-muted small mt-2 d-block">Current Examiner</span>
            <div class="fw-semibold">
              {{ bookingToReassign.examiner_name || '—' }}
            </div>
          </div>

          <form @submit.prevent="submitReassignment">
            <div class="mb-3">
              <label class="form-label">Select New Examiner</label>
              <select
                v-model="reassignForm.examinerId"
                class="form-select"
                required
              >
                <option value="" disabled>Select an examiner</option>
                <option
                  v-for="examiner in examiners"
                  :key="examiner.user_id"
                  :value="String(examiner.user_id)"
                >
                  {{ examiner.full_name }}
                </option>
              </select>
            </div>

            <div v-if="actionError" class="alert alert-danger py-2">
              {{ actionError }}
            </div>

            <div class="d-flex justify-content-end gap-2 mt-4">
              <button
                type="button"
                class="btn btn-light rounded-pill px-4"
                @click="closeReassignModal"
              >
                Cancel
              </button>
              <button
                type="submit"
                class="primary-button"
                :disabled="!reassignForm.examinerId || submitting"
              >
                {{ submitting ? 'Saving...' : 'Reassign' }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import BookingControls from '@/components/admin/bookings/BookingControls.vue'
import SlotTable from '@/components/admin/bookings/SlotTable.vue'
import BookingTable from '@/components/admin/bookings/BookingTable.vue'

import {
  getAllSlots,
  getAllBookings,
  getExaminers,
  getExaminations,
  rescheduleBooking,
  reassignExaminer,
  updateExaminationStatus
} from '@/services/adminService'

export default {
  name: 'BookingsView',

  components: {
    DashboardLayout,
    BookingControls,
    SlotTable,
    BookingTable
  },

  data() {
    return {
      examinations: [],
      selectedExamId: '',
      selectedStatus: 'Draft',

      slots: [],
      bookings: [],
      examiners: [],

      selectedSlot: null,
      bookingToReschedule: null,
      bookingToReassign: null,

      rescheduleForm: { slotId: '' },
      reassignForm: { examinerId: '' },

      loading: false,
      updatingStatus: false,
      submitting: false,

      pageError: '',
      actionError: '',
      notice: ''
    }
  },

  computed: {
    availableSlots() {
      if (!this.bookingToReschedule) return []

      return this.slots.filter(slot =>
        String(slot.exam_id) === String(this.bookingToReschedule.exam_id) &&
        String(slot.slot_id) !== String(this.bookingToReschedule.slot_id)
      )
    }
  },

  async mounted() {
    await this.loadData()
  },

  methods: {
    async loadData() {
      this.loading = true
      this.pageError = ''

      try {
        const [
          slotResponse,
          bookingResponse,
          examinerResponse,
          examResponse
        ] = await Promise.all([
          getAllSlots(),
          getAllBookings(),
          getExaminers(),
          getExaminations()
        ])

        this.slots = Array.isArray(slotResponse)
          ? slotResponse
          : slotResponse.slots || []

        this.bookings = Array.isArray(bookingResponse)
          ? bookingResponse
          : bookingResponse.bookings || []

        this.examiners = Array.isArray(examinerResponse)
          ? examinerResponse
          : examinerResponse.examiners || []

        this.examinations = Array.isArray(examResponse)
          ? examResponse
          : examResponse.examinations || []

        if (this.selectedExamId) {
          const selected = this.examinations.find(
            exam => String(exam.exam_id) === String(this.selectedExamId)
          )
          if (selected) this.selectedStatus = selected.status
        }
      } catch (error) {
        this.pageError = error.message
      } finally {
        this.loading = false
      }
    },

    selectExamination(examId) {
      this.selectedExamId = examId

      const exam = this.examinations.find(
        item => String(item.exam_id) === String(examId)
      )

      this.selectedStatus = exam?.status || 'Draft'
      this.notice = ''
    },

    async changeExaminationStatus(status) {
      if (!this.selectedExamId || this.updatingStatus) return

      const previousStatus = this.selectedStatus
      this.selectedStatus = status
      this.updatingStatus = true
      this.pageError = ''
      this.notice = ''

      try {
        await updateExaminationStatus(this.selectedExamId, status)

        const exam = this.examinations.find(
          item => String(item.exam_id) === String(this.selectedExamId)
        )
        if (exam) exam.status = status

        this.notice = 'Examination status updated successfully.'
      } catch (error) {
        this.selectedStatus = previousStatus
        this.pageError = error.message
      } finally {
        this.updatingStatus = false
      }
    },

    openSlotDetails(slot) {
      this.selectedSlot = slot
    },

    openRescheduleModal(booking) {
      this.bookingToReschedule = booking
      this.rescheduleForm.slotId = ''
      this.actionError = ''
    },

    closeRescheduleModal() {
      this.bookingToReschedule = null
      this.rescheduleForm.slotId = ''
      this.actionError = ''
    },

    async submitReschedule() {
      if (!this.bookingToReschedule || !this.rescheduleForm.slotId) return

      this.submitting = true
      this.actionError = ''

      try {
        await rescheduleBooking(
          this.bookingToReschedule.booking_id,
          this.rescheduleForm.slotId
        )

        this.closeRescheduleModal()
        await this.loadData()
        this.notice = 'Booking rescheduled successfully.'
      } catch (error) {
        this.actionError = error.message
      } finally {
        this.submitting = false
      }
    },

    openReassignModal(booking) {
      this.bookingToReassign = booking
      this.reassignForm.examinerId = ''
      this.actionError = ''
    },

    closeReassignModal() {
      this.bookingToReassign = null
      this.reassignForm.examinerId = ''
      this.actionError = ''
    },

    async submitReassignment() {
      if (!this.bookingToReassign || !this.reassignForm.examinerId) return

      this.submitting = true
      this.actionError = ''

      try {
        await reassignExaminer(
          this.bookingToReassign.booking_id,
          this.reassignForm.examinerId
        )

        this.closeReassignModal()
        await this.loadData()
        this.notice = 'Examiner reassigned successfully.'
      } catch (error) {
        this.actionError = error.message
      } finally {
        this.submitting = false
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
  padding: 10px 22px;
  font-size: 13px;
  font-weight: 500;
  transition: 0.2s ease;
}

.primary-button:hover:not(:disabled) {
  background: #cf6120;
  transform: translateY(-2px);
}

.primary-button:disabled {
  opacity: 0.55;
  cursor: not-allowed;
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

.action-modal {
  width: 100%;
  max-width: 500px;
  padding: 28px;
  background: #fff;
  border-radius: 22px;
  box-shadow: 0 15px 50px rgba(0, 0, 0, 0.15);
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

.selected-student {
  padding: 14px;
  background: #fff8f1;
  border: 1px solid var(--border-color);
  border-radius: 12px;
}

.form-label {
  font-size: 13px;
  font-weight: 600;
}

.form-select {
  padding: 11px 13px;
  border-radius: 11px;
  border-color: var(--border-color);
  font-size: 13px;
}

.form-select:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(232, 116, 42, 0.12);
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
  color: var(--text-dark);
}

@media (max-width: 576px) {
  .action-modal {
    padding: 20px;
  }

  .detail-row {
    font-size: 12px;
  }
}
</style>
