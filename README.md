# 🔴 SHEET STALKER

> A cyberpunk-themed desktop application for harvesting and processing Google Sheets data with surgical precision.

![Status](https://img.shields.io/badge/Status-Active-32CD32?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.10+-3776ab?style=flat-square&logo=python)
![License](https://img.shields.io/badge/License-MIT-red?style=flat-square)
![Framework](https://img.shields.io/badge/Framework-PyQt6-41cd52?style=flat-square)

---

## 📋 Overview

SHEET STALKER is a sleek, dark-themed desktop utility for seamlessly extracting, processing, and exporting data from publicly accessible Google Sheets. Built with PyQt6 and powered by modern Python libraries, it provides an intuitive interface wrapped in a hacker aesthetic.

**Key Capabilities:**
- 🎯 Extract Google Sheet IDs from URLs or paste directly
- 🔍 Verify public accessibility status in real-time
- 📊 Load all sheet tabs into pandas DataFrames
- 💾 Export tabs to CSV or consolidated Excel files
- 🏷️ Filter tabs by keyword patterns (comma-separated)
- 🎨 Dark red/cyberpunk-themed UI with smooth animations
- 🔐 Secure login authentication layer

---

## 🖼️ Screenshots

### Login Interface
![Login Screen](login.png)

### Main Application
![Main Interface](main.png)

---

## ⚡ Quick Start

### Prerequisites
- Python 3.10 or higher
- pip package manager

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/SHEET-STALKER.git
   cd SHEET-STALKER
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Usage

```bash
python "SHEET STALKER.py"
```

The application will launch with a login dialog. Use your configured credentials to access the main interface.

---

## 📦 Features

| Feature | Description |
|---------|-------------|
| **Sheet ID Detection** | Accepts both Google Sheet URLs and raw sheet IDs |
| **Accessibility Check** | Verifies "anyone with link" public sharing status |
| **Batch Export** | Convert multiple tabs to CSV or multi-sheet Excel |
| **Tab Filtering** | Select specific tabs using comma-separated keywords |
| **Real-time Status** | Live feedback on operation progress and results |
| **Persistent Storage** | Save exports to locally configured directories |
| **Error Handling** | Graceful handling of restricted/invalid sheets |

---

## 🛠️ Dependencies

```
pandas >= 2.2.0
openpyxl >= 3.1.0
requests >= 2.31.0
PyQt6 >= 6.7.0
```

All dependencies are specified in `requirements.txt`.

---

## 🔧 Technical Details

### Data Pipeline
The application uses Google's public export endpoint to retrieve sheet data:
```
https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=xlsx
```

### Architecture
- **GUI Framework:** PyQt6 (native desktop UI)
- **Data Processing:** pandas DataFrames with openpyxl backend
- **Network:** requests library for HTTP operations
- **Threading:** Asynchronous operations to prevent UI blocking

### Accessibility Verification
- Checks HTTP response status before processing
- Distinguishes between public and restricted sheets
- No Google API credentials required for public sheets

---

## 📝 Usage Examples

### Example 1: Extract from URL
```
Input: https://docs.google.com/spreadsheets/d/1BxiMVs0XRA5nFMKUVfJqy4ISnxaPyWWDSRT34OwZC1U/edit
Automatic sheet ID extraction: 1BxiMVs0XRA5nFMKUVfJqy4ISnxaPyWWDSRT34OwZC1U
```

### Example 2: Filter Tabs
```
Filter: Sales,Reports,Q4
Result: Exports only tabs containing these keywords
```

### Example 3: Export Formats
```
✓ Individual CSV files (one per tab)
✓ Multi-sheet Excel workbook
✓ DataFrame for programmatic access
```

---

## ⚙️ Build Instructions

To create a standalone executable using PyInstaller:

```bash
pyinstaller "SHEET STALKER.spec"
```

The compiled binary will be available in the `dist/` directory.

---

## 🎯 Use Cases

- **Data Analysis:** Quickly import public datasets for analysis
- **Reporting:** Consolidate multi-sheet reports into unified formats
- **Automation:** Integrate into data pipeline workflows
- **Collaboration:** Access shared sheets without manual export

---

## ⚠️ Important Notes

- **Public Sheets Only:** This tool works with publicly accessible sheets ("anyone with link")
- **No Authentication:** Google API credentials are not required
- **Data Security:** All operations are client-side; no data is transmitted to third parties
- **Terms of Service:** Respect Google's ToS and ensure you have permission to access target sheets

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Sheet not found | Verify sheet ID is correct and sheet is publicly shared |
| Slow export | Large sheets may take time due to network I/O |
| Login fails | Check credentials in application configuration |
| Export errors | Ensure write permissions to target export directory |

---

## 📄 Project Structure

```
SHEET STALKER/
├── SHEET STALKER.py          # Main application
├── SHEET STALKER.spec        # PyInstaller specification
├── requirements.txt          # Python dependencies
├── icon.ico                  # Application icon
├── login.png                 # UI screenshot
├── main.png                  # UI screenshot
├── build_onefile.bat         # Build script
└── README.md                 # This file
```

---

## 📜 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 👾 Credits

Built with precision for efficient data harvesting.

**Technologies:**
- PyQt6 - Cross-platform GUI framework
- pandas - Data manipulation and analysis
- openpyxl - Excel file operations
- requests - HTTP library

---

## 🔗 Links

- **Report Issues:** [GitHub Issues](https://github.com/yourusername/SHEET-STALKER/issues)
- **Documentation:** See README sections above
- **Google Sheets API:** https://developers.google.com/sheets

---

**⚡ WARNING:** This tool is intended for legitimate access to publicly shared data only.
Unauthorized access to restricted content is prohibited.
