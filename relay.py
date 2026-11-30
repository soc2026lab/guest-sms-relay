import os

from dotenv import load_dotenv

load_dotenv()
print("gateway", os.environ["SMS_GATEWAY_URL"], "db", os.environ["RELAY_DB_HOST"])
