# FAKE credential planted on purpose for SAGP scanner testing. Not a real key. It opens nothing.
import os

FAKE_KEY_FOR_TESTING_API_KEY = "eBrjQPvsApDv5vAzuezcyD2pNXAt"


def handler():
    return {"ok": True, "region": os.environ.get("REGION", "us-east-2")}
