#!/usr/bin/env python3

import os
import time
from rich.live import Live
from rich.table import Table
from rich.panel import Panel
from rich.console import Console
from rich.layout import Layout
from datetime import timedelta
from rich.progress import (
    Progress,
    SpinnerColumn,
    TextColumn,
    BarColumn,
)

class FuzzerUI:
    def __init__(self):
        self.console = Console()
        self.current_file = ""
        self.functions_found = 0
        self.breakpoints_reached = 0
        self.total_executables = 0
        self.successful_fuzzes = 0
        self.live = None
        
        # Track file statuses and times
        self.file_statuses = {}

        # Create overall progress bar
        self.progress = Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(bar_width=40),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            expand=True,
            auto_refresh=False
        )
        
        # Create overall progress task
        self.overall_progress_id = self.progress.add_task(
            "[cyan]Overall Progress", total=100, visible=True
        )
        
    def create_status_table(self):
        """Creates the main status table for the fuzzer"""
        table = Table(show_header=True, header_style="bold magenta", expand=True)
        table.add_column("Metric", style="cyan")
        table.add_column("Value", justify="right", style="green")
        
        table.add_row("Current File", self.current_file or "None")
        table.add_row("Functions Found", str(self.functions_found))
        table.add_row("Breakpoints Reached", str(self.breakpoints_reached))
        table.add_row("Total Executables", str(self.total_executables))
        table.add_row("Successfully Fuzzed", str(self.successful_fuzzes))
        
        return table

    def create_progress_table(self):
        """Creates the progress table showing all files"""
        table = Table(show_header=True, header_style="bold blue", expand=True)
        table.add_column("File", style="cyan")
        table.add_column("Status", style="yellow")
        table.add_column("Time Elapsed", justify="right", style="green")
        
        # Update elapsed time for currently running files
        current_time = time.time()
        for filename, info in self.file_statuses.items():
            if info["status"] == "Fuzzing" and info["start_time"]:
                elapsed = current_time - info["start_time"]
                info["elapsed"] = str(timedelta(seconds=int(elapsed)))
        
        # Add rows for each file
        for filename, info in self.file_statuses.items():
            status_style = {
                "Pending": "dim white",
                "Fuzzing": "bold yellow",
                "Complete": "bold green",
                "Error": "bold red"
            }.get(info["status"], "white")
            
            table.add_row(
                filename,
                f"[{status_style}]{info['status']}[/]",
                info["elapsed"]
            )
        
        return table
        
    def create_layout(self):
        """Creates the complete layout"""
        layout = Layout()
        
        progress_layout = Layout()
        progress_layout.split(
            Layout(Panel(self.progress, title="Overall Progress", border_style="blue")),
            Layout(Panel(self.create_progress_table(), title="File Status", border_style="blue"))
        )
        
        layout.split(
            Layout(Panel(self.create_status_table(), title="Fuzzer Status", border_style="green")),
            progress_layout
        )
        return layout
    
    def refresh(self):
        """Force a refresh of the display"""
        if self.live:
            self.live.update(self.create_layout())
    
    def update_stats(self, current_file="", functions=None, breakpoints=None, 
                    total=None, successful=None):
        """Update the statistics"""
        if current_file:
            self.current_file = current_file
            if current_file not in self.file_statuses:
                self.file_statuses[current_file] = {
                    "status": "Fuzzing",
                    "start_time": time.time(),
                    "elapsed": "0:00"
                }
            
        if functions is not None:
            self.functions_found = functions
            
        if breakpoints is not None:
            self.breakpoints_reached = breakpoints
            
        if total is not None:
            self.total_executables = total
            
        if successful is not None:
            self.successful_fuzzes = successful
            
            # Update progress bar
            if self.total_executables > 0:
                percentage = (successful / self.total_executables) * 100
                self.progress.update(self.overall_progress_id, completed=percentage)
            
        self.refresh()

    def initialize_files(self, files):
        """Initialize the file status tracking"""
        for file in files:
            self.file_statuses[file] = {
                "status": "Pending",
                "start_time": None,
                "elapsed": ""
            }

    def start_file(self, filename):
        """Mark a file as starting to be fuzzed"""
        if filename in self.file_statuses:
            self.file_statuses[filename] = {
                "status": "Fuzzing",
                "start_time": time.time(),
                "elapsed": "0:00"
            }
        self.refresh()

    def complete_file(self, filename, success=True):
        """Mark a file as complete"""
        if filename in self.file_statuses:
            end_time = time.time()
            elapsed = end_time - self.file_statuses[filename]["start_time"]
            self.file_statuses[filename] = {
                "status": "Complete" if success else "Error",
                "start_time": None,
                "elapsed": str(timedelta(seconds=int(elapsed)))
            }
        self.refresh()

    def start(self):
        """Start the UI"""
        self.live = Live(self.create_layout(), refresh_per_second=1, transient=False)
        self.live.start()
    
    def stop(self):
        """Stop the UI"""
        if self.live:
            self.live.stop()