# INSTALL azure-eventhub before running!
# pip install azure-eventhub

from azure.eventhub import EventHubProducerClient, EventData
from datetime import datetime, timezone
import hashlib
import random
import time
import json

EVENTHUB_NAME = 'xxxx'
CONNECTION_STR = 'xxxx'

MIN_DELAY = 0  # Minimum delay in seconds
MAX_DELAY = 10  # Maximum delay in seconds
