"""
Utility functions
وظائف مساعدة للمشروع
"""

from pathlib import Path  # Handle file paths safely
import sys  # Access system path and runtime info


def add_to_path(directory):
    """
    Add directory to Python path
    إضافة مجلد إلى مسار بايثون لتسهيل الاستيراد
    """

    # Convert directory to string and add it to system path
    sys.path.insert(0, str(directory))


def print_system_info():
    """
    Print system information
    عرض معلومات الجهاز
    """

    import platform  # Get OS information
    import psutil    # Get hardware info (CPU/RAM)

    # Print operating system info
    print(f"💻 System: {platform.system()} {platform.release()}")

    # Print number of CPU cores
    print(f"🧠 CPU: {psutil.cpu_count()} cores")

    # Print total RAM in GB
    print(f"💾 RAM: {psutil.virtual_memory().total // (1024**3)} GB")