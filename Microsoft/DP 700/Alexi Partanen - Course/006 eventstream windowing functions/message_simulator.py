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
