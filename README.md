

\# Support Knowledge Assistant – Task 02



\## 1. Project Overview

This project demonstrates a simulated support knowledge assistant that retrieves relevant reference records from a supplied CSV knowledge base and provides evidence-based responses.



\## 2. Objective

To retrieve relevant knowledge base records and restrict responses to verified reference information.



\## 3. Technologies Used

\- Python 3

\- CSV

\- Regular Expressions

\- Windows Command Prompt



\## 4. Project Files

\- `main.py` – Main support assistant application.

\- `run\_validation.py` – Automated validation script.

\- `practice-data.csv` – Supplied knowledge base containing 24 records.

\- `data-dictionary (1).csv` – Description of dataset fields.

\- `mock-input (1).json` – Supplied sample input.

\- `validation-template.csv` – Supplied validation template.

\- `validation-results.csv` – Actual validation results.



\## 5. Working Process

1\. Load the supplied practice data.

2\. Accept a question from the user.

3\. Extract meaningful keywords.

4\. Compare the keywords with knowledge base records.

5\. Retrieve the best matching record.

6\. Return the reference answer and expected action.

7\. Abstain when no matching record is found or the input is empty.



\## 6. Assumptions and Decisions

\- The supplied practice data is the source of reference answers.

\- No real customer data or credentials are used.

\- Keyword-based matching is used for retrieval.

\- The first best matching record is selected.

\- Unsupported and empty questions return an abstention response.



\## 7. Validation

Four test cases were executed:



| Test Case | Expected Action | Result |

|---|---|---|

| Password reset | answer | PASS |

| Billing question | route to support | PASS |

| Restricted request | abstain | PASS |

| Empty input | abstain | PASS |



Total Test Cases: 4  

Passed: 4  

Failed: 0



See `validation-results.csv` for observed results and evidence.



\## 8. Setup and Execution



Requirement: Python 3



Run the main application:



```bash

python main.py

```



Run automated validation:



```bash

python run\_validation.py

```



\## 9. Limitations

\- This is a keyword-based retrieval prototype.

\- It does not connect to a generative AI model or external model API.

\- It may not understand every variation of a question.

\- It cannot answer questions outside the supplied knowledge base.

\- The first best matching record is selected when multiple records match.

\## 10. Original-to-Output Workflow



\### Original Input

User question:

"How can I review an invoice?"



\### Knowledge Base Retrieval

The assistant compares the question keywords with the supplied practice data and retrieves the best matching reference record.



Retrieved Record: CASE-0002



\### Evidence-Based Output

Assistant Response:

"Contact billing support for invoice review."



Action:

route to support



\### Result

The assistant returns the answer from the retrieved reference record instead of generating unsupported information.



\## 11. Conclusion

The project demonstrates knowledge base retrieval, evidence-based responses, and abstention handling using supplied practice data. It provides a reproducible local prototype with automated validation evidence.



