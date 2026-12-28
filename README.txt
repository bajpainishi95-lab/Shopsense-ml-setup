# ShopSense AI - Local ML Setup

Reproducible local setup for Python, Jupyter Notebook, and core ML libraries.

## Prerequisites
- Python 3.x installed
- Git installed

## Setup Instructions

1. **Clone this repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/shopsense-ml-setup.git
   cd shopsense-ml-setup
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install pinned dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch Jupyter Notebook:**
   ```bash
   jupyter notebook
   ```
   Open `setup_check.ipynb` and run all cells to verify imports and library versions.