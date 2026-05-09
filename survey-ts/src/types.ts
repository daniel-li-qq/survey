export interface SurveyData {
  name: string;
  employeeId: string;
  sports: string[];
  shuttle: 'Yes' | 'No';
}

export interface SportOption {
  id: string;
  name: string;
  emoji: string;
}
