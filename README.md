<p align="center">
  <img src="assets/banner.gif" width="100%">
</p>

<h1 align="center">📇 Contact Management System</h1>

<p align="center">
  <b>Advanced Python CLI Application</b><br>
  <i>Add • Search • Update • Delete • Persistent Storage</i>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue">
  <img src="https://img.shields.io/badge/Storage-JSON-orange">
  <img src="https://img.shields.io/badge/Mode-CLI-success">
  <img src="https://img.shields.io/badge/Status-Completed-brightgreen">
</p>

---

## ✨ Application Preview (Animated)

<p align="center">
  <img src="assets/app_demo.gif" width="75%">
</p>

> A robust Python-based contact management system that allows users to store, search, update, and delete contacts with persistent JSON storage and strong input validation.

---

## 🚀 Key Features

- ➕ Add new contacts with validation
- 🔍 Search contacts by **full or partial name**
- 📋 Display all contacts (sorted)
- ✏️ Update existing contact details
- 🗑️ Delete contacts with confirmation
- 💾 Persistent storage using JSON
- ⚠️ Strong input validation (phone & email)
- 🔐 Duplicate prevention
- 🧼 Clean, modular code structure

---

## 🧠 How the Application Works

<p align="center">
  <img src="assets/architecture.svg" width="85%">
</p>


---

## ➕ Add Contact (Animated)

<p align="center">
  <img src="assets/add_contact.gif" width="70%">
</p>

- Validates phone numbers
- Validates email format
- Prevents duplicate contacts
- Normalizes names for consistency

---

## 🔍 Search Contact (Animated)

<p align="center">
  <img src="assets/search.gif" width="70%">
</p>

- Case-insensitive search
- Partial name matching
- Displays all matching results

---

## ✏️ Update Contact (Animated)

<p align="center">
  <img src="assets/update.gif" width="70%">
</p>

- Modify phone, email, address
- Optional name change
- Safely updates stored records

---

## 🗑️ Delete Contact (Animated)

<p align="center">
  <img src="assets/delete.gif" width="70%">
</p>

- Confirmation before deletion
- Prevents accidental data loss

---

## 🛠️ Technologies Used

| Component | Technology |
|---------|------------|
| Programming Language | Python 3 |
| Data Storage | JSON |
| Input Validation | Regex |
| File Handling | Built-in I/O |
| Architecture | Modular Functions |

No external libraries required.

---

## 📂 Project Structure
Contact-Management-System/ │ ├── contact_manager.py ├── contacts.json ├── README.md └── assets/ ├── banner.gif ├── app_demo.gif ├── add_contact.gif ├── search.gif ├── update.gif ├── delete.gif └── architecture.svg

---

## ▶️ How to Run the Application

```bash
python contact_manager.py
