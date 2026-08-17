# Day 11 – Integration Architecture

## Overall Architecture

```text
┌──────────────────────┐
│        User          │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Website / Web App /  │
│ Mobile Application   │
└──────────┬───────────┘
           │
           │ Transaction JSON
           ▼
┌──────────────────────┐
│      Backend API     │
└──────────┬───────────┘
           │
           │ Validated Request
           ▼
┌──────────────────────┐
│     AI Service       │
│       FastAPI        │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   TF-IDF Processing  │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Logistic Regression  │
│       Model          │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Category + Confidence│
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│      Backend API     │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Application / User   │
└──────────────────────┘