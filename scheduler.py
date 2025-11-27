"""
Scheduler module for automated workflow execution.
Uses APScheduler to run the workflow on a defined schedule.
"""
import os
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
from dotenv import load_dotenv
from workflow import ProductAnalysisWorkflow
import logging

load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def scheduled_job():
    """Job function that runs the workflow."""
    logger.info("🔔 Scheduled job triggered - Starting workflow...")
    
    try:
        workflow = ProductAnalysisWorkflow()
        success = workflow.run(limit=20)
        
        if success:
            logger.info("✅ Scheduled job completed successfully")
        else:
            logger.error("❌ Scheduled job failed")
            
    except Exception as e:
        logger.error(f"❌ Scheduled job error: {str(e)}")


def main():
    """Main function to start the scheduler."""
    schedule_enabled = os.getenv('SCHEDULE_ENABLED', 'false').lower() == 'true'
    
    if not schedule_enabled:
        logger.info("⚠️  Scheduling is disabled. Set SCHEDULE_ENABLED=true to enable.")
        logger.info("Running workflow once...")
        scheduled_job()
        return
    
    # Get cron schedule from environment
    cron_schedule = os.getenv('SCHEDULE_CRON', '0 7 5 * *')
    logger.info(f"📅 Scheduler enabled with cron: {cron_schedule}")
    logger.info("   (Default: 0 7 5 * * = 7 AM on the 5th of every month)")
    
    # Create scheduler
    scheduler = BlockingScheduler()
    
    # Parse cron schedule (minute hour day month day_of_week)
    cron_parts = cron_schedule.split()
    if len(cron_parts) != 5:
        logger.error(f"❌ Invalid cron format: {cron_schedule}")
        logger.error("   Expected format: 'minute hour day month day_of_week'")
        return
    
    # Add job with cron trigger
    scheduler.add_job(
        scheduled_job,
        trigger=CronTrigger(
            minute=cron_parts[0],
            hour=cron_parts[1],
            day=cron_parts[2],
            month=cron_parts[3],
            day_of_week=cron_parts[4]
        ),
        id='product_analysis_job',
        name='Product Analysis Workflow',
        replace_existing=True
    )
    
    logger.info("🚀 Scheduler started. Press Ctrl+C to exit.")
    logger.info("📋 Scheduled jobs:")
    for job in scheduler.get_jobs():
        logger.info(f"   - {job.name}: {job.trigger}")
    
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        logger.info("\n👋 Scheduler stopped")


if __name__ == "__main__":
    main()
