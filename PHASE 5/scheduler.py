import os
import subprocess
import time
from apscheduler.schedulers.blocking import BlockingScheduler
from datetime import datetime

# Paths to the processing scripts (Phase 2)
ROOT_DIR = r"c:\Users\Apurva\RAG Chatbot\INDmoney-RAG-Chatbot"
PHASE2_DIR = os.path.join(ROOT_DIR, "PHASE 2")

def run_ingestion_pipeline():
    """
    Automated Data Refresh Workflow (Phase 12).
    Sequentially runs the Phase 2 collection, chunking, and indexing pipeline.
    """
    print(f"[{datetime.now()}] Starting automated ingestion pipeline...")
    
    scripts = [
        "extraction_pipeline.py",
        "cleaning_chunking_pipeline.py",
        "embedding_and_index_pipeline.py"
    ]
    
    for script in scripts:
        script_path = os.path.join(PHASE2_DIR, script)
        print(f"Executing: {script}...")
        try:
            result = subprocess.run(["python", script_path], check=True, capture_output=True, text=True)
            print(f"Success: {script}\n{result.stdout}")
        except subprocess.CalledProcessError as e:
            print(f"Error in {script}:\n{e.stderr}")
            return # Abort pipeline on failure

    print(f"[{datetime.now()}] Ingestion pipeline completed successfully.")

if __name__ == "__main__":
    scheduler = BlockingScheduler()
    
    # Schedule based on Architecture Phase 12 (Weekly refresh)
    # For demonstration, we'll also allow a manual trigger
    print("Scheduler active. Tasks queued:")
    print("- Ingestion Pipeline: Every Monday at 02:00 AM")
    
    scheduler.add_job(run_ingestion_pipeline, 'cron', day_of_week='mon', hour=2)
    
    # Optional: Run immediately for the first setup test
    # run_ingestion_pipeline()
    
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        pass
