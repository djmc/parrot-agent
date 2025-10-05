import boto3
from botocore.config import Config

from pydantic_ai.models.bedrock import BedrockConverseModel
from pydantic_ai.providers.bedrock import BedrockProvider

config = Config(
   retries = {
      'total_max_attempts': 10,
      'mode': 'adaptive'
   }
)

bedrock_client = boto3.client('bedrock-runtime', config=config)

model = BedrockConverseModel(
    'global.anthropic.claude-sonnet-4-5-20250929-v1:0',
    provider=BedrockProvider(bedrock_client=bedrock_client)
)