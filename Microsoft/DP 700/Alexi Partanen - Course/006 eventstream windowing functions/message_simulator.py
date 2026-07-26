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

STARTERS = [
    "Hey there!", "Guess what!", "Did you know!", "You will not believe this!", 
    "This just happened!", "Breaking news!"
]
SUBJECTS = [
    "My best friend", "The cat next door", "A random pigeon", "My grandma", 
    "An astronaut", "A talking parrot", "My neighbor", "A lost robot"
]
ACTIONS = [
    "is learning to skateboard", "just won a hotdog eating contest", 
    "accidentally joined a dance battle", "is now a social media influencer", 
    "discovered a new planet", "just built a time machine", 
    "is fighting crime with a cape", "tried to order coffee but got a goldfish instead"
]
ENDINGS = [
    "and nobody knows what to do.", "and now we are all confused.", 
    "and I think it might be a superpower.", "but it was all a dream.", 
    "and now it is trending on the internet.", "but it turned out to be a prank.", 
    "and I am still laughing.", "and now they are famous."
]
