# ClearFlow 🛡️
> Zero-Knowledge Document & Credential Verification Engine

ClearFlow is a privacy-preserving verification platform built for institutional document validation (Track B — Digital Identity, Trust & ICT). It transforms document clearance by combining edge layout analysis with cryptographic database verification—outputting tamper-proof verdicts without exposing Personal Identifiable Information (PII).

---

## 🚀 Live Demo & Deployment

* **Live Web Application:** [https://clearfloww-kappa.vercel.app](https://clearfloww-kappa.vercel.app)
* **GitHub Repository:** [https://github.com/DanielEromosele/clearfloww](https://github.com/DanielEromosele/clearfloww)

---

## 🛠️ Key Features

* **2-Step Verification Pipeline:** Combines Edge Vision layout scoring ($S_V$) and SHA-256 ledger checking ($S_D$) into a unified composite confidence score ($S_C$).
* **Zero-Knowledge Privacy:** Displays document metadata (type, issue period) while keeping individual identity parameters encrypted.
* **Cryptographic Audit Trail:** Generates non-reversible SHA-256 audit hashes for each verification transaction.
* **Instant Decision Logic:**
  * `VERIFIED` ($\ge 85\%$)
  * `FLAGGED FOR REVIEW` ($50\% - 84\%$)
  * `REJECTED / UNVERIFIED` ($< 50\%$)

---

## 📂 Project Structure

```text
clearfloww/
├── api/
│   └── index.py            # FastAPI Serverless backend engine
├── public/
│   └── index.html          # Interactive verifier dashboard
├── requirements.txt        # Python backend dependencies
├── vercel.json             # Vercel deployment routes
└── README.md               # Project documentation
