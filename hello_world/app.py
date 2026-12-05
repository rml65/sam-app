# Rocky Lane - This is my equivalent to the index.mjs file

import json

# import requests


def lambda_handler(event, context):

    if True:
        raise Exception("This will cause a deployment rollback")

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "I'm using canary deployments",
            # "location": ip.text.replace("\n", "")
        }),
    }
