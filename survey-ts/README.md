# Survey-TS 📋

A modern, single-page employee survey application built with TypeScript and Vite.

## Features

- **Employee Information Collection**: Name and Employee ID validation
- **Sports Hobbies Selection**: Multi-select checkboxes with a maximum limit of 5 sports
- **Shuttle Bus Preference**: Yes/No radio button selection
- **Form Validation**: Client-side validation for all required fields
- **Success Feedback**: Visual confirmation message upon successful submission
- **Responsive Design**: Clean and modern UI with emoji-enhanced options

## Tech Stack

- **TypeScript 5.3.3** - Type-safe JavaScript
- **Vite 5.0.8** - Fast, modern frontend build tool
- **ES2020** - Modern JavaScript target
- **Strict Mode** - Enhanced type checking and code quality

## Project Structure

```
survey-ts/
├── public/
│   └── style.css          # Application styles
├── src/
│   ├── SurveyApp.ts       # Core survey application logic
│   ├── main.ts            # Application entry point
│   └── types.ts           # TypeScript type definitions
├── index.html             # HTML template
├── package.json           # Project dependencies and scripts
├── tsconfig.json          # TypeScript configuration
└── vite.config.ts         # Vite build configuration
```

## Getting Started

### Prerequisites

- Node.js (v16 or higher recommended)
- npm or yarn package manager

### Installation

1. Clone or navigate to the project directory:
   ```bash
   cd survey-ts
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

### Development

Start the development server with hot module replacement:

```bash
npm run dev
```

The application will be available at `http://localhost:3000`

### Build

Create a production build:

```bash
npm run build
```

The compiled files will be output to the `dist/` directory.

### Preview

Preview the production build locally:

```bash
npm run preview
```

## Usage

1. **Fill in your name** - Enter your full name in the text input
2. **Enter Employee ID** - Provide your unique employee identifier
3. **Select Sports Hobbies** - Choose up to 5 sports from the available options:
   - 🏀 Basketball
   - ⚽ Football
   - 🏊 Swimming
   - 🏃 Running
   - 🏸 Badminton
   - 🎾 Tennis
   - 🚴 Cycling
   - 🏋️ Gym
   - 🧘 Yoga
   - 🏓 Table Tennis
4. **Shuttle Bus Preference** - Select whether you take the shuttle bus (Yes/No)
5. **Submit** - Click the "Submit Survey" button

Upon successful submission, a confirmation message will appear and the form will reset after 3 seconds.

## Survey Data Format

Submitted data follows this TypeScript interface:

```typescript
interface SurveyData {
  name: string;          // Employee name
  employeeId: string;    // Employee ID
  sports: string[];      // Array of selected sports (max 5)
  shuttle: 'Yes' | 'No'; // Shuttle bus preference
}
```

## Available Scripts

| Command | Description |
|---------|-------------|
| `npm run dev` | Start development server on port 3000 |
| `npm run build` | Build for production (TypeScript + Vite) |
| `npm run preview` | Preview production build locally |

## Architecture

This is a pure client-side application with no backend integration. Key architectural points:

- **Class-based Design**: `SurveyApp` class encapsulates all survey logic
- **Type Safety**: Full TypeScript coverage with strict mode enabled
- **DOM Manipulation**: Direct DOM rendering and event handling
- **No External Dependencies**: Built with vanilla TypeScript/JavaScript
- **No State Persistence**: Data is logged to console only (no database or API calls)

## Customization

### Adding New Sports

Edit the `sportsOptions` array in `src/SurveyApp.ts`:

```typescript
private readonly sportsOptions: SportOption[] = [
  { id: 'sport11', name: 'Your Sport', emoji: '🎯' },
  // ... existing options
];
```

### Modifying Validation Rules

- **Maximum sports selection**: Change `MAX_SPORTS` constant in `SurveyApp.ts`
- **Required fields**: Modify HTML validation attributes in the `render()` method

### Styling

Customize the appearance by editing `public/style.css`

## Browser Support

Targets ES2020, compatible with all modern browsers:
- Chrome 91+
- Firefox 89+
- Safari 14+
- Edge 91+

## License

Private project - All rights reserved.
