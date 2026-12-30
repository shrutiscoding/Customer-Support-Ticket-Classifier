# 🎫 Customer Support Ticket Classifier

An LLM-powered application that automatically classifies customer support tickets, assigns priority levels, routes tickets to the appropriate support team, and generates professional response drafts.

Built using **Python, Google Gemini, LangChain, Streamlit, and Gradio**, with Langfuse for observability and Redis Cloud for caching. The Gradio application is deployed using **Modal**.

## 🚀 Features

- **Ticket Classification:** Categorizes tickets into Billing, Technical, Account, Delivery, and General.
- **Priority Detection:** Assigns High, Medium, or Low priority.
- **Automatic Routing:** Routes tickets to the appropriate support queue.
- **Response Generation:** Generates concise and professional customer response drafts.
- **Two Web Interfaces:** Supports both Streamlit and Gradio.
- **Cloud Deployment:** Deploys the Gradio application using Modal.
- **Structured Output:** Uses Pydantic for structured and validated model responses.
- **Observability:** Uses Langfuse to monitor LLM traces, inputs, outputs, latency, and token usage.
- **Redis Caching:** Caches classification results to reduce repeated API calls and response time.
- **Guardrails:** Validates inputs and outputs, detects suspicious instructions, and prevents unsafe response content.
- **Evaluation:** Measures classification performance using accuracy, precision, recall, F1-score, and confusion matrices.

## 🌐 Live Deployment

The application is deployed using **Modal** with a Gradio interface.

**Live Application:**  
[Customer Support Ticket Classifier](https://shrutiscougale60--customer-support-ticket-classifier-ui.us-east.modal.run)

Open the live application to:
- Enter a customer support ticket.
- Select the ticket channel.
- Classify the ticket.
- View its category, priority, routing queue, and suggested response.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini | LLM for ticket classification |
| LangChain | LLM application framework |
| Pydantic | Structured output validation |
| Streamlit | Web application interface |
| Gradio | Interactive web interface |
| Modal | Cloud deployment |
| Langfuse | LLM observability and tracing |
| Redis Cloud | Response caching |
| Scikit-learn | Evaluation metrics |
| Matplotlib | Confusion matrix visualization |
| Pandas | Evaluation results processing |

## 🏗️ Project Architecture

1. Customer submits a support ticket through the Streamlit or Gradio interface.
2. Input guardrails validate the ticket text and channel.
3. Redis checks whether a classification result is already cached.
4. If a cache hit occurs, the cached result is returned.
5. If a cache miss occurs, the ticket is passed to the LangChain pipeline.
6. Google Gemini classifies the ticket and generates a response draft.
7. Pydantic validates the structured output.
8. Output guardrails validate the routing queue and response safety.
9. Langfuse records the LLM execution trace.
10. The validated result is stored in Redis and displayed to the user.

## 📂 Project Structure

```text
Customer-Support-Ticket-Classifier/
│
├── app.py
├── gradio_app.py
├── modal_app.py
├── classifier.py
├── evaluation.py
├── test_guardrails.py
│
├── data/
│   └── evaluation_tickets.json
│
├── evaluation/
│   ├── category_confusion_matrix.png
│   ├── priority_confusion_matrix.png
│   └── evaluation_results.csv
│
├── notebook/
│   └── Customer_Support_Ticket_Classifier.ipynb
│
├── screenshots/
│   ├── home.png
│   ├── classification_result.png
│   └── ticket_history.PNG
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 📌 Ticket Categories and Routing

| Category | Routing Queue |
|---|---|
| Billing | Billing Support |
| Technical | Technical Support |
| Account | Account Support |
| Delivery | Delivery Support |
| General | General Support |

### Priority Levels

- **High:** Urgent issues requiring prompt attention.
- **Medium:** Issues requiring attention but not immediately urgent.
- **Low:** General queries or less urgent issues.

## 💡 Example

**Input Ticket:**

```text
I was charged twice for my subscription.
Please fix this immediately.
```

**Channel:** Email

**Example Output:**

```json
{
  "category": "Billing",
  "priority": "High",
  "routing_queue": "Billing Support",
  "response_draft": "We are sorry to hear that you were charged twice for your subscription. To help us investigate this issue, please provide your transaction date and transaction reference ID."
}
```

## 🛡️ Guardrails and Safety

The application implements input and output validation to improve reliability and safety.

### Input Guardrails

- Rejects empty ticket text.
- Rejects unsupported channels.
- Limits ticket text to 5,000 characters.
- Detects common suspicious instruction patterns.

### Output Guardrails

- Validates structured model responses using Pydantic.
- Ensures routing queues match the predicted category.
- Checks generated responses for requests for sensitive information.
- Replaces unsafe response drafts with a security-conscious message.

The application treats customer ticket content as untrusted input and avoids following instructions embedded in ticket text.

## ⚡ Redis Caching

Redis Cloud is used to cache classification results.

- Uses a unique cache key based on ticket content and channel.
- Cache expiration is configured to 3,600 seconds (1 hour).
- Returns cached results for repeated requests.
- Continues classification if Redis is temporarily unavailable.

### Example Terminal Output

```text
Redis Cache MISS
Result stored in Redis cache

Redis Cache HIT
```

## 📊 Evaluation

The application was evaluated using a sample dataset of 10 support tickets.

### Category Classification

| Metric | Score |
|---|---:|
| Accuracy | 1.00 |
| Precision (Macro Avg) | 1.00 |
| Recall (Macro Avg) | 1.00 |
| F1-score (Macro Avg) | 1.00 |

### Priority Classification

| Metric | Score |
|---|---:|
| Accuracy | 0.90 |
| Precision (Macro Avg) | 0.92 |
| Recall (Macro Avg) | 0.92 |
| F1-score (Macro Avg) | 0.90 |

### Confusion Matrices

**Category Classification**

![Category Confusion Matrix](evaluation/category_confusion_matrix.png)

**Priority Classification**

![Priority Confusion Matrix](evaluation/priority_confusion_matrix.png)

*Note: These results are based on a small evaluation dataset of 10 tickets and should be considered preliminary, not representative of production performance.*

## 🔍 Langfuse Observability

Langfuse is integrated to monitor the LLM pipeline.

It helps track:

- LLM execution traces.
- Model inputs and outputs.
- Execution latency.
- Token usage.
- Model execution cost.
- LangChain pipeline observations.

This makes it easier to monitor and debug the application.

## 🖥️ Application Screenshots

### Application Interface

![Application Home](screenshots/home.png)

### Classification Result

![Classification Result](screenshots/classification_result.png)

### Ticket History

![Ticket History](screenshots/ticket_history.PNG)

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shrutiscoding/Customer-Support-Ticket-Classifier.git
```

```bash
cd Customer-Support-Ticket-Classifier
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

Configure the required credentials:

```env
GOOGLE_API_KEY=your_google_api_key

LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
LANGFUSE_SECRET_KEY=your_langfuse_secret_key
LANGFUSE_BASE_URL=https://cloud.langfuse.com

REDIS_URL=your_redis_cloud_url
```

Replace the placeholder values with your own credentials.

**Important:** Never upload your `.env` file or expose API keys publicly.

### 5. Run the Application

You can launch either interface.

**Option 1: Streamlit**

```bash
streamlit run app.py
```

**Option 2: Gradio**

```bash
python gradio_app.py
```

## ☁️ Deploy Using Modal

The Gradio application can be deployed to Modal.

### 1. Install Modal

```bash
pip install modal
```

### 2. Authenticate Modal

```bash
modal setup
```

### 3. Configure Modal Secrets

Create a Modal secret using your local `.env` file:

```bash
modal secret create ticket-classifier-secrets --from-dotenv .env
```

The secret supplies the required environment variables to the deployed application.

### 4. Deploy the Application

```bash
modal deploy modal_app.py
```

After deployment, Modal provides a public URL for accessing the Gradio application.

**Live Deployment:**  
[Open Customer Support Ticket Classifier](https://shrutiscougale60--customer-support-ticket-classifier-ui.us-east.modal.run)

## 🧪 Run Guardrail Tests

Execute:

```bash
python test_guardrails.py
```

The tests validate:

- Empty ticket rejection.
- Invalid channel rejection.
- Maximum ticket length.
- Suspicious instruction detection.
- Routing queue correction.
- Unsafe response replacement.

## 📈 Run Evaluation

Execute:

```bash
python evaluation.py
```

The evaluation script generates classification reports, confusion matrices, and evaluation results inside the `evaluation/` directory.

## 🔐 Security Notes

- API keys and credentials are stored in environment variables.
- `.env` is excluded from Git using `.gitignore`.
- The application avoids requesting passwords, OTPs, PINs, and complete payment details.
- Customer ticket content is treated as untrusted input.
- Guardrails validate both incoming requests and generated responses.
- Modal secrets are used to provide credentials to the deployed application.

## 🔮 Future Enhancements

- Support for additional languages.
- Larger and more diverse evaluation datasets.
- Human-in-the-loop ticket review.
- Integration with real customer support platforms.
- Advanced analytics dashboard.
- Improved prompt-injection detection.

## 👩‍💻 Author

**Shruti Chougale**

GitHub: [shrutiscoding](https://github.com/shrutiscoding)

Project Repository: [Customer Support Ticket Classifier](https://github.com/shrutiscoding/Customer-Support-Ticket-Classifier)

---

## ⭐ Acknowledgement

Developed as part of the **LLM Application Engineer – Data Science Internship** at **Innomatics Research Labs**.

This project demonstrates an end-to-end LLM application workflow integrating classification, structured outputs, observability, caching, evaluation, guardrails, and cloud deployment.