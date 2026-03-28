# CertChain: Secure Blockchain Degree Issuance System

**Course:** CSC232 - Information Security  
**Institution:** COMSATS University Islamabad (CUI)  
**Authors:** Uswa Jamil & Nisha Shakoor  
**Semester:** Fall 2025  

---

## 📌 Project Overview
**CertChain** is an enterprise-grade blockchain registry designed to issue, verify, and manage academic credentials securely. 

Unlike basic blockchain implementations, CertChain integrates a full **Public Key Infrastructure (PKI)** with **Hybrid Encryption** (AES + Salsa20) and a **Key Distribution Center (KDC)** simulation. It ensures that every degree issued is immutable, cryptographically verifiable, and linked to a physical PDF certificate via QR code.

## 🚀 Key Features
### 🔐 Advanced Cryptography
* **Hybrid Encryption:** Uses **AES-256 (CBC)** for sensitive Degree Titles and **Salsa20** (Stream Cipher) for high-speed Transcript encryption.
* **Digital Signatures:** Implements **ECDSA (SECP384R1)** for military-grade non-repudiation (better than RSA).
* **Integrity:** Blocks are linked using **SHA-512** hashing and secured via **Proof-of-Work (PoW)** mining.

### 🛡️ Enterprise Security Protocols
* **Key Distribution Center (KDC):** Simulates a Kerberos-style ticket exchange to authenticate nodes before the network starts.
* **Key Lifecycle Management:** Includes automatic key rotation, expiration timers, and **Forward Secrecy** logic.
* **Forensic Verification:** A public portal to verify certificates using their cryptographic hash.
* **Tamper Detection:** Built-in "Hacker Mode" to simulate 51% attacks and demonstrate the blockchain's immutability.

### 📄 Real-World Usability
* **Professional PDF Certificates:** Generates an official-looking PDF with a Gold/Navy border and a scannable **QR Code**.
* **Cyberpunk GUI:** A dark-mode Dashboard built with **Streamlit** for easy management.
* **Persistence:** Automatically saves the ledger to `ledger.json`, ensuring data survives system restarts.

---

## 🛠️ Technology Stack
* **Language:** Python 3.12+
* **Core Libraries:** `cryptography`, `pycryptodome`, `hashlib`
* **Interface:** `streamlit` (Web GUI), Terminal (CLI)
* **Document Handling:** `fpdf` (PDF Generation), `qrcode`

---

## ⚙️ Installation & Setup

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/CS-CUI/finaltermproject-uswa-nisha.git](https://github.com/CS-CUI/finaltermproject-uswa-nisha.git)
    cd finaltermproject-uswa-nisha
    ```

2.  **Create a Virtual Environment (Recommended)**
    ```bash
    # Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

---

## 🖥️ How to Run

### Option 1: The Cyber Dashboard (GUI) - **Recommended**
This launches the web-based "Hacker Style" interface.
```bash
python -m streamlit run app.py
```

### Option 2: CLI Control Panel
This runs the terminal-based registrar control panel.
```bash
python main.py
```

---

## Free Deployment

For recruiter-facing public hosting, follow:

- `DEPLOY_FREE.md` for full free-hosting instructions
- `.streamlit/config.toml` for cloud-friendly Streamlit defaults
- `deploy/oracle/` for Oracle Always Free VM deployment assets
