
<template>
  <div v-if="examination" class="details-card">
    <div class="details-header">
      <div>
        <span class="section-label">
          <i class="bi bi-journal-text me-2"></i>
          EXAMINATION DETAILS
        </span>

        <h4 class="fw-bold mt-2 mb-2">
          {{ examination.name }}
        </h4>

        <p class="text-muted small mb-0">
          {{ examination.courseName || 'Course information unavailable' }}
        </p>
      </div>

      <span
        class="status-badge"
        :class="getStatusClass(examination.status)"
      >
        {{ formatStatus(examination.status) }}
      </span>
    </div>

    <div class="details-divider"></div>

    <div class="row g-3">
      <div class="col-md-6">
        <div class="detail-item">
          <div class="detail-icon icon-orange">
            <i class="bi bi-calendar-event"></i>
          </div>

          <div>
            <span>Examination Date</span>
            <strong>{{ formatDate(examination.examDate) }}</strong>
          </div>
        </div>
      </div>

      <div class="col-md-6">
        <div class="detail-item">
          <div class="detail-icon icon-yellow">
            <i class="bi bi-clock"></i>
          </div>

          <div>
            <span>Duration</span>
            <strong>
              {{ examination.duration != null
                ? `${examination.duration} minutes`
                : '—' }}
            </strong>
          </div>
        </div>
      </div>

      <div class="col-md-6">
        <div class="detail-item">
          <div class="detail-icon icon-blue">
            <i class="bi bi-award"></i>
          </div>

          <div>
            <span>Total Marks</span>
            <strong>{{ examination.totalMarks ?? '—' }}</strong>
          </div>
        </div>
      </div>

      <div class="col-md-6">
        <div class="detail-item">
          <div class="detail-icon icon-green">
            <i class="bi bi-people"></i>
          </div>

          <div>
            <span>Assigned Students</span>
            <strong>{{ examination.studentCount ?? '—' }}</strong>
          </div>
        </div>
      </div>
    </div>

    <div class="description-section mt-4">
      <h6 class="fw-bold mb-2">Examination Description</h6>

      <p class="description-text mb-0">
        {{ examination.description || 'No description has been provided.' }}
      </p>
    </div>

    <div v-if="examination.rubricName" class="rubric-section mt-4">
      <h6 class="fw-bold mb-2">Evaluation Rubric</h6>

      <div class="rubric-info">
        <i class="bi bi-clipboard-check"></i>
        <span>{{ examination.rubricName }}</span>
      </div>
    </div>

    <div class="details-footer mt-4">
      <button
        type="button"
        class="btn btn-light rounded-pill px-4"
        @click="$emit('close')"
      >
        Close
      </button>
    </div>
  </div>

  <div v-else class="empty-details">
    <i class="bi bi-journal-x"></i>
    <p>No examination selected.</p>
  </div>
</template>

<script>
export default {
  name: 'ExaminationDetails',

  props: {
    examination: {
      type: Object,
      default: null
    }
  },

  emits: ['close'],

  methods: {
    formatDate(date) {
      if (!date) return '—'

      const parsedDate = new Date(`${date}T00:00:00`)

      if (Number.isNaN(parsedDate.getTime())) return date

      return parsedDate.toLocaleDateString('en-IN', {
        day: '2-digit',
        month: 'long',
        year: 'numeric'
      })
    },

    formatStatus(status) {
      if (!status) return 'Unknown'

      return status.charAt(0).toUpperCase() + status.slice(1)
    },

    getStatusClass(status) {
      const normalizedStatus = (status || '').toLowerCase()

      if (normalizedStatus === 'upcoming') return 'status-upcoming'
      if (normalizedStatus === 'ongoing') return 'status-ongoing'
      if (normalizedStatus === 'completed') return 'status-completed'

      return 'status-default'
    }
  }
}
</script>

<style scoped>
.details-card {
  padding: 28px;
  background: #fff;
  border: 1px solid var(--border-color);
  border-radius: 20px;
  box-shadow: var(--card-shadow);
}

.details-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 15px;
}

.section-label {
  color: var(--primary);
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 1px;
}

.details-header h4 {
  color: var(--text-dark);
  font-size: 21px;
}

.status-badge {
  display: inline-block;
  padding: 7px 12px;
  border-radius: 50px;
  font-size: 11px;
  font-weight: 600;
  white-space: nowrap;
}

.status-upcoming {
  color: #b7791f;
  background: #fff5d8;
}

.status-ongoing {
  color: #2563eb;
  background: #eff6ff;
}

.status-completed {
  color: #198754;
  background: #e8f6ee;
}

.status-default {
  color: #6b7280;
  background: #f1f2f4;
}

.details-divider {
  height: 1px;
  margin: 22px 0;
  background: var(--border-color);
}

.detail-item {
  display: flex;
  align-items: center;
  gap: 13px;
  padding: 16px;
  height: 100%;
  border: 1px solid var(--border-color);
  border-radius: 14px;
  background: #fffaf5;
}

.detail-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 42px;
  height: 42px;
  flex-shrink: 0;
  border-radius: 12px;
  font-size: 18px;
}

.icon-orange {
  color: var(--primary);
  background: #fff0dc;
}

.icon-yellow {
  color: #b7791f;
  background: #fff5d8;
}

.icon-blue {
  color: #2563eb;
  background: #eff6ff;
}

.icon-green {
  color: #198754;
  background: #e8f6ee;
}

.detail-item span {
  display: block;
  margin-bottom: 5px;
  color: var(--text-muted);
  font-size: 11px;
}

.detail-item strong {
  color: var(--text-dark);
  font-size: 13px;
}

.description-section h6,
.rubric-section h6 {
  font-size: 13px;
}

.description-text {
  color: var(--text-muted);
  font-size: 13px;
  line-height: 1.8;
}

.rubric-info {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 13px 15px;
  border-radius: 12px;
  background: #fff8f1;
  color: var(--text-dark);
  font-size: 13px;
}

.rubric-info i {
  color: var(--primary);
  font-size: 18px;
}

.details-footer {
  display: flex;
  justify-content: flex-end;
}

.empty-details {
  padding: 40px;
  text-align: center;
  color: var(--text-muted);
}

.empty-details i {
  display: block;
  margin-bottom: 10px;
  color: var(--primary);
  font-size: 32px;
}

@media (max-width: 576px) {
  .details-card {
    padding: 20px;
  }

  .details-header {
    flex-direction: column;
  }
}
</style>
