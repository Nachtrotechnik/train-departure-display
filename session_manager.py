#!/usr/bin/env python3
"""
Session Management System for Learning Protocol
Handles session start/end and progress tracking
"""

import datetime
import json
import os
from pathlib import Path

class LearningSession:
    """Manages learning sessions and progress tracking"""
    
    def __init__(self):
        self.session_file = Path("session_data.json")
        self.protocol_file = Path("LEARNING_PROTOCOL.md")
        self.session_start = None
        self.session_goals = []
        self.session_achievements = []
        
    def start_session(self):
        """Start a new learning session"""
        self.session_start = datetime.datetime.now()
        print("🎓 Starting Learning Session")
        print("=" * 40)
        print(f"📅 Session started: {self.session_start.strftime('%Y-%m-%d %H:%M')}")
        print()
        
        # Load current progress
        self._load_progress()
        self._show_current_status()
        
        # Set session goals
        self._set_session_goals()
        
        print("🚀 Ready to learn! What would you like to work on?")
        
    def end_session(self):
        """End current learning session and update progress"""
        if not self.session_start:
            print("❌ No active session to end")
            return
            
        session_end = datetime.datetime.now()
        duration = session_end - self.session_start
        
        print("\n🎓 Ending Learning Session")
        print("=" * 40)
        print(f"📅 Session ended: {session_end.strftime('%Y-%m-%d %H:%M')}")
        print(f"⏱️  Duration: {duration}")
        print()
        
        # Document achievements
        self._document_achievements()
        
        # Update progress file
        self._update_progress()
        
        # Update protocol file
        self._update_protocol()
        
        print("✅ Session completed and progress saved!")
        print("📋 Check LEARNING_PROTOCOL.md for updated progress")
        
    def check_progress(self):
        """Show current progress without ending session"""
        print("\n📊 Current Progress Check")
        print("=" * 40)
        self._load_progress()
        self._show_current_status()
        
    def _load_progress(self):
        """Load progress from session data file"""
        if self.session_file.exists():
            with open(self.session_file, 'r') as f:
                self.progress_data = json.load(f)
        else:
            self.progress_data = {
                "current_phase": "Phase 1 - Project Setup",
                "completed_tasks": [],
                "session_count": 0,
                "total_learning_time": "0:00:00"
            }
    
    def _show_current_status(self):
        """Display current project status"""
        print(f"🎯 Current Phase: {self.progress_data.get('current_phase', 'Unknown')}")
        print(f"📈 Sessions Completed: {self.progress_data.get('session_count', 0)}")
        print(f"⏱️  Total Learning Time: {self.progress_data.get('total_learning_time', '0:00:00')}")
        print()
        
        # Show next tasks
        print("📋 Next Tasks:")
        phase_tasks = {
            "Phase 1 - Project Setup": [
                "Research train APIs",
                "Create API integration structure", 
                "Write first test case"
            ],
            "Phase 2 - Data Processing": [
                "Implement Pandas data processing",
                "Create data models",
                "Handle API responses"
            ],
            "Phase 3 - Display System": [
                "Create console display",
                "Add real-time updates",
                "Implement data visualization"
            ],
            "Phase 4 - Integration": [
                "Add configuration system",
                "Create home integration",
                "Deploy and test"
            ]
        }
        
        current_phase = self.progress_data.get('current_phase', 'Phase 1 - Project Setup')
        tasks = phase_tasks.get(current_phase, ["Complete current phase"])
        
        for i, task in enumerate(tasks, 1):
            print(f"  {i}. {task}")
        print()
    
    def _set_session_goals(self):
        """Interactive goal setting for the session"""
        print("🎯 What would you like to accomplish this session?")
        print("(Enter goals one per line, empty line to finish)")
        
        self.session_goals = []
        while True:
            goal = input("Goal: ").strip()
            if not goal:
                break
            self.session_goals.append(goal)
        
        if self.session_goals:
            print(f"\n✅ Session Goals Set ({len(self.session_goals)} goals):")
            for i, goal in enumerate(self.session_goals, 1):
                print(f"  {i}. {goal}")
        print()
    
    def _document_achievements(self):
        """Document what was accomplished this session"""
        print("📝 What did you accomplish this session?")
        print("(Enter achievements one per line, empty line to finish)")
        
        self.session_achievements = []
        while True:
            achievement = input("Achievement: ").strip()
            if not achievement:
                break
            self.session_achievements.append(achievement)
    
    def _update_progress(self):
        """Update progress data file"""
        # Calculate session duration
        session_end = datetime.datetime.now()
        duration = session_end - self.session_start
        
        # Update session count
        self.progress_data["session_count"] = self.progress_data.get("session_count", 0) + 1
        
        # Update total learning time (simplified)
        current_time = self.progress_data.get("total_learning_time", "0:00:00")
        # This is a simplified time tracking - in a real app you'd parse and add durations
        
        # Add session record
        session_record = {
            "start": self.session_start.isoformat(),
            "end": session_end.isoformat(),
            "duration": str(duration),
            "goals": self.session_goals,
            "achievements": self.session_achievements
        }
        
        if "sessions" not in self.progress_data:
            self.progress_data["sessions"] = []
        self.progress_data["sessions"].append(session_record)
        
        # Save to file
        with open(self.session_file, 'w') as f:
            json.dump(self.progress_data, f, indent=2)
    
    def _update_protocol(self):
        """Update the LEARNING_PROTOCOL.md file with new session info"""
        # This would update the protocol file with new session information
        # For now, we'll just note that it should be updated manually
        print("📝 Remember to update LEARNING_PROTOCOL.md with new learnings!")

def main():
    """Main session management interface"""
    session = LearningSession()
    
    print("🎓 Learning Session Manager")
    print("=" * 40)
    print("Available commands:")
    print("  start_session  - Begin new learning session")
    print("  end_session    - End current session")
    print("  check_progress - Show current progress")
    print("  quit          - Exit session manager")
    print()
    
    while True:
        command = input("Command: ").strip().lower()
        
        if command == "start_session":
            session.start_session()
        elif command == "end_session":
            session.end_session()
        elif command == "check_progress":
            session.check_progress()
        elif command in ["quit", "exit", "q"]:
            print("👋 Goodbye! Keep learning!")
            break
        else:
            print("❌ Unknown command. Try: start_session, end_session, check_progress, or quit")

if __name__ == "__main__":
    main()
