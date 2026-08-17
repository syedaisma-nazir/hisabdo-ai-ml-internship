# Day 12 – Security, Privacy and AI Considerations

## 1. Data Privacy

Expense information can contain sensitive financial information.

A production system should:

- Collect only required information.
- Avoid storing unnecessary personal information.
- Protect financial data during transmission.
- Restrict access to transaction information.
- Follow applicable privacy and data-protection requirements.

---

## 2. API Security

The AI service should not be publicly exposed without protection.

A production implementation should use:

- HTTPS
- Authentication
- Authorization
- API keys or secure tokens where appropriate
- Input validation
- Rate limiting
- Secure logging

---

## 3. API Cost

The current prototype uses a local machine learning model.

Therefore, it does not require payment for an external AI API.

If an external AI API is introduced later, costs may depend on:

- Number of requests
- Input size
- Output size
- Model selected
- Provider pricing

Cost should be monitored before deploying an external service at scale.

---

## 4. Response Latency

The current model is lightweight and suitable for a small proof of concept.

In production, latency can increase because of:

- Network communication
- Database operations
- Large models
- External API calls
- High request volume

The application should monitor response time.

---

## 5. Rate Limits

A production API should use rate limiting to prevent:

- Excessive requests
- Abuse
- Denial-of-service attempts
- Unexpected infrastructure costs

For example, the backend could limit the number of prediction requests made by a user within a specific period.

The exact production limit should be determined after testing expected application traffic.

---

## 6. Error Handling

The system should not assume that every prediction is correct.

Possible problems include:

- Unclear descriptions
- New merchants
- Unseen vocabulary
- Low-confidence predictions
- Incorrect user input
- Model failures

The application can handle low-confidence predictions by asking the user to confirm or select a category.

---

## 7. Hallucination Consideration

The current system is a traditional supervised ML classifier, not a generative AI system.

Therefore, it does not generate free-form answers in the same way that a generative AI model does.

However, the classifier can still make incorrect predictions.

For this reason:

- Predictions should be treated as suggestions.
- Confidence should be returned.
- Users should be able to correct categories.
- Incorrect corrections can later be used as training data.

---

## 8. Database Considerations

The current POC does not require a database.

A production implementation would likely use a database to store:

- Transactions
- Categories
- User corrections
- Prediction history
- Model-related metadata

Financial data should be protected using appropriate access controls.

---

## 9. External AI API

An external AI API is not required for the current implementation.

The current system uses:

```text
Python
+
TF-IDF
+
Logistic Regression