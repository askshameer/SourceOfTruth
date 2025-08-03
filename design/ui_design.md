# Streamlit UI Design

## Overview
The user interface will be built using Streamlit, providing a clean and intuitive interface for users to input text or URLs and receive analysis results.

## UI Components

### 1. Header Section
- Application title: "AI Text Detector & Plagiarism Checker"
- Brief description of the tool's functionality
- Author information

### 2. Input Section
- Tabbed interface with two options:
  - "Text Input": Text area for pasting content directly
  - "URL Input": Text field for entering a URL
- "Analyze" button to trigger the analysis

### 3. Results Section
- Human Touch Score (0-100 scale with visual indicator)
- AI Detection Confidence Level
- Plagiarism Score (0-100 scale with visual indicator)
- Detailed breakdown of findings
- Recommendations for improving human touch

### 4. Visualization Components
- Progress bars for scores
- Color-coded indicators (green = good, yellow = moderate, red = poor)
- Expandable sections for detailed analysis

## UI Layout

```mermaid
graph TD
    A[Header] --> B[Input Section]
    B --> C[Text Input Tab]
    B --> D[URL Input Tab]
    C --> E[Analyze Button]
    D --> E
    E --> F[Results Section]
    F --> G[Human Touch Score]
    F --> H[AI Detection Results]
    F --> I[Plagiarism Score]
    F --> J[Detailed Analysis]
```

## User Flow
1. User opens the application
2. User selects input method (text or URL)
3. User provides content
4. User clicks "Analyze"
5. Results are displayed in real-time
6. User can review detailed analysis
7. User can input new content or modify existing input

## Visual Design Elements
- Clean, professional color scheme
- Responsive layout for different screen sizes
- Clear visual hierarchy
- Intuitive navigation
- Loading indicators during analysis
- Error handling for invalid inputs