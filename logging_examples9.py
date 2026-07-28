import logging

logging.basicConfig(
    filename="deployment.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

logging.info("Deployment Started")
logging.info("Docker Image Build Completed")
logging.info("Kubernetes Deployment Success")
