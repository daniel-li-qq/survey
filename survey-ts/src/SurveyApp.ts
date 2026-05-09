import type { SportOption, SurveyData } from './types';

class SurveyApp {
  private form: HTMLFormElement | null = null;
  private successMessage: HTMLDivElement | null = null;
  private selectedSports: Set<string> = new Set();
  private readonly MAX_SPORTS = 5;

  private readonly sportsOptions: SportOption[] = [
    { id: 'sport1', name: 'Basketball', emoji: '🏀' },
    { id: 'sport2', name: 'Football', emoji: '⚽' },
    { id: 'sport3', name: 'Swimming', emoji: '🏊' },
    { id: 'sport4', name: 'Running', emoji: '🏃' },
    { id: 'sport5', name: 'Badminton', emoji: '🏸' },
    { id: 'sport6', name: 'Tennis', emoji: '🎾' },
    { id: 'sport7', name: 'Cycling', emoji: '🚴' },
    { id: 'sport8', name: 'Gym', emoji: '🏋️' },
    { id: 'sport9', name: 'Yoga', emoji: '🧘' },
    { id: 'sport10', name: 'Table Tennis', emoji: '🏓' },
  ];

  constructor() {
    this.init();
  }

  private init(): void {
    this.render();
    this.attachEventListeners();
  }

  private render(): void {
    const app = document.getElementById('app');
    if (!app) return;

    app.innerHTML = `
      <div class="survey-container">
        <h1>📋 Employee Survey</h1>
        <p class="subtitle">Please fill in your information below</p>
        
        <form id="surveyForm">
          <div class="form-group">
            <label for="name">Name<span class="required">*</span></label>
            <input type="text" id="name" name="name" required placeholder="Enter your name">
          </div>

          <div class="form-group">
            <label for="employeeId">Employee ID<span class="required">*</span></label>
            <input type="text" id="employeeId" name="employeeId" required placeholder="Enter your employee ID">
          </div>

          <div class="form-group">
            <label>Sports Hobbies<span class="required">*</span> (Select up to ${this.MAX_SPORTS})</label>
            <div class="sports-group">
              ${this.sportsOptions.map(sport => `
                <div class="sport-item">
                  <input type="checkbox" id="${sport.id}" name="sports" value="${sport.name}">
                  <label for="${sport.id}">${sport.emoji} ${sport.name}</label>
                </div>
              `).join('')}
            </div>
          </div>

          <div class="form-group">
            <label>Do you take the shuttle bus?<span class="required">*</span></label>
            <div class="shuttle-group">
              <div class="shuttle-option">
                <input type="radio" id="shuttleYes" name="shuttle" value="Yes" required>
                <label for="shuttleYes">✅ Yes</label>
              </div>
              <div class="shuttle-option">
                <input type="radio" id="shuttleNo" name="shuttle" value="No">
                <label for="shuttleNo">❌ No</label>
              </div>
            </div>
          </div>

          <button type="submit" class="submit-btn">Submit Survey</button>
          
          <div id="successMessage" class="success-message">
            ✅ Survey submitted successfully! Thank you for your participation.
          </div>
        </form>
      </div>
    `;

    this.form = document.getElementById('surveyForm') as HTMLFormElement;
    this.successMessage = document.getElementById('successMessage') as HTMLDivElement;
  }

  private attachEventListeners(): void {
    if (!this.form) return;

    const sportCheckboxes = this.form.querySelectorAll('input[name="sports"]');
    sportCheckboxes.forEach((checkbox) => {
      checkbox.addEventListener('change', (e) => this.handleSportChange(e));
    });

    this.form.addEventListener('submit', (e) => this.handleSubmit(e));
  }

  private handleSportChange(event: Event): void {
    const checkbox = event.target as HTMLInputElement;
    const value = checkbox.value;

    if (checkbox.checked) {
      if (this.selectedSports.size >= this.MAX_SPORTS) {
        checkbox.checked = false;
        alert(`You can select up to ${this.MAX_SPORTS} sports hobbies only!`);
        return;
      }
      this.selectedSports.add(value);
    } else {
      this.selectedSports.delete(value);
    }
  }

  private handleSubmit(event: Event): void {
    event.preventDefault();

    if (!this.form) return;

    const selectedSports = this.form.querySelectorAll('input[name="sports"]:checked');
    if (selectedSports.length === 0) {
      alert('Please select at least one sport hobby!');
      return;
    }

    const shuttleRadio = this.form.querySelector('input[name="shuttle"]:checked') as HTMLInputElement;
    if (!shuttleRadio) {
      alert('Please select whether you take the shuttle bus!');
      return;
    }

    const formData: SurveyData = {
      name: (this.form.querySelector('#name') as HTMLInputElement).value.trim(),
      employeeId: (this.form.querySelector('#employeeId') as HTMLInputElement).value.trim(),
      sports: Array.from(selectedSports).map((cb) => (cb as HTMLInputElement).value),
      shuttle: shuttleRadio.value as 'Yes' | 'No',
    };

    console.log('Survey Data:', formData);

    if (this.successMessage) {
      this.successMessage.style.display = 'block';
    }

    setTimeout(() => {
      this.form?.reset();
      this.selectedSports.clear();
      if (this.successMessage) {
        this.successMessage.style.display = 'none';
      }
    }, 3000);
  }
}

export default SurveyApp;
