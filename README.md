# Shuriii Interview Setup

## Prerequisites
- Python 3.10+
- pip
- virtualenv or venv

## Installation

1. Clone this repository:
```bash
git clone https://github.com/shuriii-inc-interviews/interview-setup.git
cd interview-setup
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Verify installation:
```bash
python verify_setup.py
```

You should see: [OK] All checks passed!

## Templates

The `templates/` directory contains reusable code templates for Django projects:
- `base_settings.py.template` - Base Django settings configuration
- `factories.py.template` - Factory Boy factories for test data
- `helpers.py.template` - Common helper functions

These are used by interview task repositories and are provided for reference.

## During Interview

Your interviewer will share specific task repositories with you.
Each task is a standalone project that uses these common dependencies.

## Need Help?

Contact your interviewer if you encounter any setup issues.
