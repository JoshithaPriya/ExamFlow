
<template>
  <div class="available-slots-card">
    <div class="section-heading">
      <div>
        <h5>Available Time Slots</h5>
        <p>Select a suitable time slot for your examination.</p>
      </div>

      <span class="slot-count">
        {{ availableSlots.length }} Available
      </span>
    </div>

    <div v-if="availableSlots.length" class="slots-grid">
      <div
        v-for="slot in availableSlots"
        :key="slot.id"
        :class="[
          'slot-card',
          { selected: selectedSlotId === slot.id }
        ]"
      >
        <div class="slot-top">
          <div class="slot-icon">
            <i class="bi bi-calendar-event"></i>
          </div>

          <span
            v-if="selectedSlotId === slot.id"
            class="selected-label"
          >
            <i class="bi bi-check-circle-fill me-1"></i>
            Selected
          </span>
        </div>

        <div class="slot-information">
          <h6>{{ formatDate(slot.date) }}</h6>

          <div class="slot-detail">
            <i class="bi bi-clock"></i>
            <span>
              {{ slot.startTime || '—' }} – {{ slot.endTime || '—' }}
            </span>
          </div>

          <div class="slot-detail">
            <i class="bi bi-person"></i>
            <span>{{ slot.examinerName || 'Examiner not specified' }}</span>
          </div>
        </div>

        <div class="slot-capacity">
          <div>
            <span>Available Seats</span>
            <strong>{{ remainingSeats(slot) }}</strong>
          </div>

          <span class="capacity-label">
            {{ Number(slot.capacity) || 0 }} Total
          </span>
        </div>

        <button
          type="button"
          :class="[
            'select-button',
            { 'selected-button': selectedSlotId === slot.id }
          ]"
          :disabled="remainingSeats(slot) <= 0"
          @click="$emit('select', slot)"
        >
          <template v-if="selectedSlotId === slot.id">
            <i class="bi bi-check2 me-1"></i>
            Selected
          </template>

          <template v-else>
            Select Slot
            <i class="bi bi-arrow-right ms-1"></i>
          </template>
        </button>
      </div>
    </div>

    <div v-else class="empty-state">
      <div class="empty-icon">
        <i class="bi bi-calendar2-x"></i>
      </div>

      <h6>No Available Slots</h6>

      <p>
        There are currently no available slots for this examination.
        Please check again later.
      </p>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AvailableSlots',

  props: {
    slots: {
      type: Array,
      default: () => []
    },

    selectedSlotId: {
      type: [Number, String],
      default: null
    }
  },

  emits: ['select'],

  computed: {
    availableSlots() {
      return this.slots.filter(slot => {
        const capacity = Number(slot.capacity) || 0
        const bookedCount = Number(slot.bookedCount) || 0
        const status = (slot.status || 'available').toLowerCase()

        return (
          status === 'available' &&
          capacity > bookedCount
        )
      })
    }
  },

  methods: {
    remainingSeats(slot) {
      const capacity = Number(slot.capacity) || 0
      const bookedCount = Number(slot.bookedCount) || 0

      return Math.max(0, capacity - bookedCount)
    },

    formatDate(date) {
      if (!date) return 'Date not specified'

      const parsedDate = new Date(`${date}T00:00:00`)

      if (Number.isNaN(parsedDate.getTime())) {
        return date
      }

      return parsedDate.toLocaleDateString('en-IN', {
        weekday: 'short',
        day: '2-digit',
        month: 'short',
        year: 'numeric'
      })
    }
  }
}
</script>

<style scoped>
.available-slots-card {
  padding: 24px;
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: 20px;
  box-shadow: var(--card-shadow);
}

.section-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 15px;
  margin-bottom: 22px;
}

.section-heading h5 {
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 5px;
}

.section-heading p {
  color: var(--text-muted);
  font-size: 11px;
  margin-bottom: 0;
}

.slot-count {
  flex-shrink: 0;
  padding: 7px 12px;
  border-radius: 50px;
  background: #e8f6ed;
  color: #198754;
  font-size: 11px;
  font-weight: 500;
}

.slots-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 17px;
}

.slot-card {
  padding: 19px;
  border: 1px solid var(--border-color);
  border-radius: 17px;
  background: #ffffff;
  transition: 0.2s ease;
}

.slot-card:hover {
  border-color: rgba(232, 116, 42, 0.5);
  transform: translateY(-3px);
  box-shadow: 0 10px 24px rgba(80, 50, 30, 0.08);
}

.slot-card.selected {
  border: 2px solid var(--primary);
  background: #fffaf6;
}

.slot-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  margin-bottom: 17px;
}

.slot-icon {
  width: 42px;
  height: 42px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 13px;
  background: #fff1e7;
  color: var(--primary);
  font-size: 19px;
}

.selected-label {
  color: #198754;
  font-size: 10px;
  font-weight: 500;
}

.slot-information h6 {
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 13px;
}

.slot-detail {
  display: flex;
  align-items: center;
  gap: 9px;
  margin-bottom: 10px;
  color: #777777;
  font-size: 11px;
}

.slot-detail i {
  color: var(--primary);
  font-size: 14px;
}

.slot-capacity {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 8px;
  padding: 14px 0;
  margin-top: 7px;
  border-top: 1px solid #f5eee8;
}

.slot-capacity div {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.slot-capacity div span,
.capacity-label {
  color: var(--text-muted);
  font-size: 10px;
}

.slot-capacity strong {
  color: var(--success);
  font-size: 17px;
}

.select-button {
  width: 100%;
  padding: 10px 12px;
  border: none;
  border-radius: 50px;
  background: var(--primary);
  color: #ffffff;
  font-size: 11px;
  font-weight: 500;
  transition: 0.2s ease;
}

.select-button:hover:not(:disabled) {
  background: #cf6120;
  transform: translateY(-2px);
}

.select-button.selected-button {
  background: #e8f6ed;
  color: #198754;
}

.select-button:disabled {
  background: #eeeeee;
  color: #999999;
  cursor: not-allowed;
}

.empty-state {
  padding: 45px 20px;
  text-align: center;
}

.empty-icon {
  width: 58px;
  height: 58px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 15px;
  border-radius: 18px;
  background: #fff1e7;
  color: var(--primary);
  font-size: 25px;
}

.empty-state h6 {
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 8px;
}

.empty-state p {
  max-width: 350px;
  margin: 0 auto;
  color: var(--text-muted);
  font-size: 11px;
  line-height: 1.7;
}

@media (max-width: 992px) {
  .slots-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 576px) {
  .available-slots-card {
    padding: 17px;
  }

  .section-heading {
    align-items: flex-start;
    flex-direction: column;
  }

  .slots-grid {
    grid-template-columns: 1fr;
  }
}
</style>
