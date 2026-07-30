import boto3
import json

#This lambda function should be configured as a proxy integration in the API gateway with ANY method.
def lambda_handler(event, context):
    query_params = event.get('queryStringParameters', {})
    city = query_params.get('city', 'No city provided')
    print('city=', city)
    dynamodb_client = boto3.client('dynamodb', region_name="ap-south-1")
    response = dynamodb_client.get_item(TableName='weather', Key={ 'city' : { 'S': city }})
    print(response)
    if 'Item' not in response.keys():
        r='Sorry, temperature information not found for this city'
    else:
        r=response['Item']['temperature']['N']
    return {
        'statusCode': 200,
        'headers': { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' },
        'body': json.dumps({'temperature': r }),
        "isBase64Encoded": False
    }