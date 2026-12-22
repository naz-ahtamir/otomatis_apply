import os
from pathlib import Path

# Base Paths
BASE_DIR = Path(__file__).resolve().parent
SCREENSHOTS_DIR = BASE_DIR / "screenshots"
DATA_DIR = BASE_DIR / "data"
PROFILE_DIR = BASE_DIR / "browser_profile"
CV_PATH = BASE_DIR / "ATS CV - Nasaruddin.pdf"

# Ensure directories exist
SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
DATA_DIR.mkdir(parents=True, exist_ok=True)
PROFILE_DIR.mkdir(parents=True, exist_ok=True)

# Database
DB_FILE = DATA_DIR / "applied_tracker.json"

# URLs
REVOU_JOB_MATCHING_URL = "https://next.revou.tech/dashboard/quality-application/job-matching"
REVOU_APPLICATION_URL = "https://next.revou.tech/dashboard/quality-application/application"
LINKEDIN_JOBS_URL = "https://www.linkedin.com/jobs/search/"

# Search Target Settings
TARGET_ROLES = [
    "Software Engineer Intern",
    "Junior Software Engineer",
    "Entry Level Software Engineer",
    "Backend Developer Intern",
    "Junior Backend Developer",
    "Full Stack Developer Intern",
    "Junior Full Stack Developer",
    "Software Engineer"
]

TARGET_COUNTRIES = [
    "Australia",
    "United States",
    "United Kingdom",
    "Germany",
    "Netherlands",
    "Japan",
    "United Arab Emirates",
    "Saudi Arabia",
    "Qatar"
]

COUNTRY_GEO_IDS = {
    "Australia": "101452733",
    "United States": "103644278",
    "United Kingdom": "101165590",
    "Germany": "101282230",
    "Netherlands": "102890719",
    "Japan": "101355337",
    "United Arab Emirates": "104305776",
    "Saudi Arabia": "100459316",
    "Qatar": "104170880",
}

# LinkedIn Search query filters
SEARCH_REMOTE = True
SEARCH_EASY_APPLY_ONLY = True  # Can be toggled if user wants external apply
SEARCH_EXPERIENCE_LEVELS = "1,2"  # 1 = Internship, 2 = Entry level
DEFAULT_WEEKLY_LIMIT = 10

# Browser Settings
FIREFOX_SOURCE_PROFILE = Path.home() / ".mozilla" / "firefox" / "uqvbnohk.default-esr"
FIREFOX_WORKING_PROFILE = BASE_DIR / "firefox_working_profile"
HEADLESS = False  # Set False so user can supervise & log in smoothly
PAGE_TIMEOUT = 25  # seconds
HUMAN_DELAY_MIN = 2.0
HUMAN_DELAY_MAX = 5.0
