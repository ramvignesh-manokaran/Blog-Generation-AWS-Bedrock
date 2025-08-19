import boto3
import botocore.config
import json
from datetime import datetime

def blog_generate_using_bedrock(blogtopic:str) -> str:
    prompt = f"""<s>[INST]Human: Write a 200 words blog on the topic {blogtopic}
    Assistant:[/INST]
    """

    payload={
        "prompt":prompt,
        "max_gen_len":512,
        "temperature":0.5,
        "top_p":0.9
    }

    try:
        bedrock_client = boto3.client(
            "bedrock-runtime", 
            region_name="us-east-1",
            config=botocore.config.Config(read_timeout=300,retries={'max_attempts':3}))
        body=json.dumps(payload)
        model_id="meta.llama3-8b-instruct-v1:0"  # Using Llama 3 8B which supports on-demand throughput
        response = bedrock_client.invoke_model(
            modelId=model_id,
            body=body,
            accept="application/json",
            contentType="application/json"
        )
        response_content = response.get("body").read()
        response_body = json.loads(response_content)
        print(response_body)
        blog_details = response_body["generation"]
        return blog_details
    except Exception as e:
        print(f"Error generating blog: {e}")
        return "Error generating blog"

def save_blog_details_s3(s3_key, s3_bucket, blog_content):
    s3 = boto3.client("s3")
    try:
        s3.put_object(Bucket=s3_bucket, Key=s3_key, Body=blog_content)
        print(f"Blog content saved to S3: s3://{s3_bucket}/{s3_key}")
    except Exception as e:
        print(f"Error saving blog content to S3: {e}")

def lambda_handler(event, context):
    event_body = json.loads(event["body"])
    blog_topic = event_body.get("blog_topic", "")
    blog_content = blog_generate_using_bedrock(blog_topic)

    if blog_content:
        current_time = datetime.now().strftime("%H:%M:%S")
        s3_key = f"blog-output/{blog_topic}_{current_time}.txt"
        s3_bucket = 'awsbedrockcoursetest1' ## Make sure bucket name is same as in AWS S3
        save_blog_details_s3(s3_key, s3_bucket, blog_content)
    else:
        print("No blog content generated.")

    return {
        "statusCode": 200,
        "body": json.dumps({"message": "Blog generation completed"})
    }