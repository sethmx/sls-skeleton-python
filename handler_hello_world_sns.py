from datetime import datetime
import json
from math import ceil

def handler(event, context):
        
    headers = {}
    status_code = 200
    
    print(event)
    records = event.get('Records',[])

    for i in records:
        sns = i.get('Sns',{})
        message  = json.loads(sns.get('Message','{}')) 
        body = message.get('payload')
    
    try:
        
        response = {
            "object":"hello_world",
            "message": "Hello world "+ body['name'] +"!",
            }

    except Exception as ex:
        status_code = 500
        response = {
            "object": "error",
            "message": str(ex)

        }

    return {"statusCode": status_code, "body": json.dumps(response), 'headers':headers}