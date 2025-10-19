import boto3
import sys

def create_s3_bucket(bucket_name, region='us-east-1'):
    """
    Creates a new S3 bucket in the specified region.
    Note: Bucket names must be globally unique.
    
    Usage: python s3/create_bucket.py <your-unique-bucket-name>
    """
    try:
        # Create an S3 client
        s3_client = boto3.client('s3', region_name=region)
        
        # Create the bucket
        # For regions other than us-east-1, a LocationConstraint is required
        location_constraint = {'LocationConstraint': region} if region != 'us-east-1' else {}
        
        s3_client.create_bucket(
            Bucket=bucket_name,
            CreateBucketConfiguration=location_constraint
        )
        
        print(f"Successfully created bucket: {bucket_name} in region {region}")

    except Exception as e:
        print(f"Error creating bucket: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Error: Please provide a unique bucket name.")
        print("Usage: python s3/create_bucket.py <your-unique-bucket-name>")
        sys.exit(1)
        
    bucket_name_to_create = sys.argv[1]
    create_s3_bucket(bucket_name_to_create)