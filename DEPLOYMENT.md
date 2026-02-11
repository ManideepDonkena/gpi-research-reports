
# Deployment Guide: Student Assessment Web App

This guide explains how to host your **Student-Specific GPI Assessment** on the web so students can access it via a URL. The application is a "Static Web App" (HTML/JS/CSS), meaning it can be hosted for **FREE** on many platforms.

## Option 1: Netlify Drop (Fastest)

1.  **Locate the Folder**: Open your File Explorer to `c:\Users\donke\Desktop\IKS_Work\Gunabased Survey\student-assessment`.
2.  **Go to Netlify**: Open [https://app.netlify.com/drop](https://app.netlify.com/drop) in your browser.
3.  **Drag and Drop**: Drag the `student-assessment` folder directly onto the upload area.
4.  **Done**: Netlify will upload the files and give you a live URL (e.g., `https://peaceful-guna-12345.netlify.app`).
5.  **Share**: Send this URL to your students.

## Option 2: GitHub Pages (Best for Persistence)

1.  **Create Repository**: Create a new public repository on GitHub (e.g., `gpi-student-survey`).
2.  **Upload Files**: Upload the contents of `student-assessment` to this repository.
3.  **Enable Pages**:
    *   Go to **Settings** > **Pages**.
    *   Under "Source", select `main` branch.
    *   Click **Save**.
4.  **Done**: Your site will be live at `https://[your-username].github.io/gpi-student-survey/`.

## Testing the Deployment

1.  Open the live URL.
2.  Fill in the Demographics form (Name, Age, etc.).
3.  Complete the **Guna Assessment** (15 items).
4.  Complete the **Big Five Assessment** (10 items).
5.  **Verify Results**:
    *   Make sure the **Analysis Charts** (Donut & Bar chart) appear at the end.
    *   Check your scores (e.g., Sattva: 4.2/5).
    *   Download the JSON file to save your data.

## Note on Data Collection (Firebase Integrated)
Your application is now configured to **automatically save results** to a Google Firebase database.

### Step 1: Set up Firebase (One-time)
1.  Go to [firebase.google.com](https://firebase.google.com) and create a new project.
2.  **Enable Firestore**: Go to "Build" -> "Firestore Database" -> "Create Database" (Start in Test Mode).
3.  **Get Web Config**:
    *   Go to Project Settings (Gear icon) -> General -> "Your apps" -> Add Web App (`</>`).
    *   Copy the `firebaseConfig` object (apiKey, etc.).
    *   Paste it into `student-assessment/src/firebase.js`.

### Step 2: Set up Analysis Scripts
To allow your Python scripts to fetch the data:
1.  Go to Project Settings -> **Service Accounts**.
2.  Click **Generate new private key**.
3.  Save the JSON file as `student-assessment/analysis/firebase_service_account_key.json`.
4.  Run `python extract_firebase_data.py` to download all student responses.
