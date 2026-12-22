import boto3
from pprint import pprint


client = boto3.client(
    "bedrock-runtime",
    region_name="us-east-1",
    endpoint_url="http://127.0.0.1:4566",
    aws_access_key_id="test",
    aws_secret_access_key="test",
)

response = client.converse(
    # modelId="anthropic.claude-3-5-sonnet-20240620-v1:0",
    modelId="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": [{"text": "Say 'Bedrock local is working!' in one short sentence."}],
        }
    ],
)

pprint(response)
# print(response["output"]["message"]["content"][0]["text"])
