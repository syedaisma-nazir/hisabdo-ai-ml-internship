# Day 12 – AI Service Integration Architecture

## Overview

The Smart Expense Categorization feature has been separated into an application-facing API layer and an AI service layer.

This makes the prototype easier to maintain and provides a structure that can later be integrated with the HisabDo Website, Web Application, and Mobile Application.

---

## Architecture Flow

```text
User
  ↓
Website / Web Application / Mobile Application
  ↓
Backend API
  ↓
AI Service
  ↓
TF-IDF
  ↓
Logistic Regression Model
  ↓
Response Validation
  ↓
Backend API
  ↓
Application
  ↓
User