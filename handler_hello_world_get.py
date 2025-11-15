from datetime import datetime
import json
from math import ceil

def handler(event, context):
        
    headers = {}
    status_code = 200
    
    print(event)
    queryParams = event.get('queryStringParameters',{})
    pathParams = event.get('pathParameters',{})
        
    print("ID: "+pathParams.get('id'))

    try:

        response = {
            "object":"hello_world",
            "message": "Hello world "+ queryParams.get('name') +"!",
            }

    except Exception as ex:
        status_code = 500
        response = {
            "object": "error",
            "message": str(ex)

        }

    return {"statusCode": status_code, "body": json.dumps(response), 'headers':headers}