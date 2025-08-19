### Blog Generation Using Aws Bedrock

- Project : Postman API (Query) -> API Gateway -> AWS Lambda -> AWS Bedrock (Foundation Models) -> AWS S3
- Entire project is execute in AWS environment.


## Setting Up environment

1. Please make sure from AWS console, AWS Bedrock has access to the model used.

2. Create s3 bucket and update the bucket name in app.py. Note: Bucket name is unique among the region.

3. Create AWS Lambda function. Runtime: Python 3.13 (latest), Timeout Config : 3 mins. (Since we are invoking models) Copy the code from app.py to respective AWS Lambda function created. Please make sure 'AdministratorAccess' permission is added to the AWS Lambda function. ( This make sures AWS Lambda function can access all AWS services)

4. Default AWS Lambda has older version of boto3. Install latest boto3 in a python folder using below command and add the zipped folder (boto3_layer.zip) as a layer to AWS Lambda function. (Layers make sure which version of packages AWS Lambda need to be executed.) This is make sure latest boto3 is installed in AWS Lambda.
```bash
pip install boto3 -t python/   
```

5. Create API Gateway. Create Route (/blog-generation) as POST for the gateway. Integrate API Gateway to AWS Lambda. Create stage (dev) in API Gateway.

## Executing the project

Invoke th API Gateway+Stage+Route (e.g:- 70d9rt45nj.execute-api.us-east-1.amazonaws.com/dev/blog-generation) via postman, which will hit lambda function and make sure S3 bucket has a successful txt file created based on topic provided as request to the model.. Note: Please use AWS Cloudwatch - Log Groups for any issues to fix them.

