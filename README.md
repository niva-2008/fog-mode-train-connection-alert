# 🚆 Fog Mode – Smart Train Connection Risk Alert System

## 1. Problem Statement
Passengers sometimes miss connecting trains because their first train is delayed or platform transfers take longer than expected. Fog Mode helps passengers estimate whether they have enough time to catch their connecting train.

## 2. Solution
Fog Mode calculates the available connection time, subtracts the required platform transfer time, and classifies the connection as SAFE, RISK, or MISSED.

## 3. Features
- Enter first train arrival time.
- Enter connecting train departure time.
- Enter estimated train delay.
- Enter platform transfer time.
- Calculate remaining connection time.
- Display SAFE, RISK, or MISSED alerts.

## 4. Technologies Used
- Python 3.12
- Streamlit
- AWS Lambda-compatible Python handler
- AWS SAM CLI
- Docker

## 5. AWS Integration
The project uses an AWS SAM template to define an AWS Lambda function.

AWS SAM CLI was used to validate and build the project and to invoke the Lambda function locally inside the AWS Lambda Python 3.12 runtime container using Docker.

The Streamlit interface currently calls the Python handler directly. The Lambda handler was also tested separately using AWS SAM local invocation.

**Note:** This is a local prototype. It has not been deployed to AWS Cloud.

## 6. How to Run

Install the required packages:

```bash
pip install streamlit
```

Run the application:

```bash
streamlit run app.py
```

Run the Lambda test:

```bash
python test_lambda.py
```

Build using AWS SAM:

```bash
sam validate --lint
sam build
sam local invoke FogModeFunction --event event.json
```

## 7. Limitations
- Does not use live railway data.
- Passengers manually enter estimated delays.
- Does not connect to an actual railway reservation or train tracking system.
- This is a prototype for demonstrating connection-risk calculation.

## 8. AI Tool Disclosure
ChatGPT was used for learning support, coding guidance, and debugging assistance. The project was implemented and tested by the developer.

## 9. Project
**Name:** Fog Mode  
**Category:** Smart Travel / Transportation  
**Purpose:** Train Connection Risk Alert System
## 🌐 Live Demo

https://fog-mode-alert.streamlit.app/