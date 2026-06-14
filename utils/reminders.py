from datetime import datetime
import streamlit as st

def check_reminders(medications):
    """
    Check if any medications are due for a reminder.
    Returns list of medications that should be reminded now.
    """
    current_time = datetime.now().strftime("%H:%M")
    due_medications = []
    
    for med in medications:
        scheduled_time = med['time_scheduled']
        # Simple time comparison: if current time matches scheduled time (within same minute)
        if current_time == scheduled_time:
            due_medications.append(med)
    
    return due_medications

def format_medication_display(medication):
    """Format medication data for display."""
    return {
        'id': medication['id'],
        'name': medication['name'],
        'dosage': medication['dosage'],
        'time': medication['time_scheduled'],
        'created': medication['created_at']
    }

def get_reminder_message(medication):
    """Generate a reminder message for a medication."""
    msg = f"""
    ⏰ **MEDICATION REMINDER** ⏰
    
    **{medication['name']}**
    
    Dosage: {medication['dosage']}
    Time: {medication['time_scheduled']}
    
    Please take your medication now.
    """
    return msg

def validate_time_format(time_str):
    """Validate time format (HH:MM)."""
    try:
        datetime.strptime(time_str, "%H:%M")
        return True
    except ValueError:
        return False

def validate_medication_input(name, dosage, time_scheduled):
    """Validate medication input."""
    if not name or not name.strip():
        return False, "Medication name is required"
    if not dosage or not dosage.strip():
        return False, "Dosage is required"
    if not validate_time_format(time_scheduled):
        return False, "Time must be in HH:MM format (e.g., 08:30)"
    return True, "Valid"
