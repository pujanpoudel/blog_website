"""S3 service for file upload and management."""
import uuid
from typing import Optional
import boto3
from botocore.exceptions import ClientError
from app.config import settings
from app.core.exceptions import BlogPlatformException


class S3Service:
    """Service for managing S3 file operations."""
    
    def __init__(self):
        """Initialize S3 client."""
        self.s3_client = boto3.client(
            's3',
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_REGION
        )
        self.bucket_name = settings.S3_BUCKET_NAME
    
    async def upload_image(
        self,
        file_content: bytes,
        file_extension: str,
        blog_id: Optional[str] = None,
        image_type: str = "content"
    ) -> str:
        """
        Upload an image to S3.
        
        Args:
            file_content: Binary file content
            file_extension: File extension (jpg, png, webp)
            blog_id: Optional blog ID for organizing files
            image_type: Type of image (featured, content)
            
        Returns:
            str: Public URL of uploaded image
            
        Raises:
            BlogPlatformException: If upload fails
        """
        # Validate file extension
        allowed_extensions = ['jpg', 'jpeg', 'png', 'webp']
        ext = file_extension.lower().lstrip('.')
        
        if ext not in allowed_extensions:
            raise BlogPlatformException(
                f"Invalid file extension. Allowed: {', '.join(allowed_extensions)}"
            )
        
        # Generate unique filename
        file_id = str(uuid.uuid4())
        
        # Build S3 key
        if blog_id:
            s3_key = f"blogs/{blog_id}/images/{file_id}-{image_type}.{ext}"
        else:
            s3_key = f"blogs/temp/images/{file_id}-{image_type}.{ext}"
        
        # Determine content type
        content_type_map = {
            'jpg': 'image/jpeg',
            'jpeg': 'image/jpeg',
            'png': 'image/png',
            'webp': 'image/webp'
        }
        content_type = content_type_map.get(ext, 'application/octet-stream')
        
        try:
            # Upload to S3
            self.s3_client.put_object(
                Bucket=self.bucket_name,
                Key=s3_key,
                Body=file_content,
                ContentType=content_type,
                ACL='public-read'
            )
            
            # Return public URL
            url = f"https://{self.bucket_name}.s3.{settings.AWS_REGION}.amazonaws.com/{s3_key}"
            return url
            
        except ClientError as e:
            raise BlogPlatformException(f"Failed to upload image: {str(e)}", status_code=500)
    
    async def delete_image(self, image_url: str) -> bool:
        """
        Delete an image from S3.
        
        Args:
            image_url: Full S3 URL of the image
            
        Returns:
            bool: True if deleted successfully
            
        Raises:
            BlogPlatformException: If deletion fails
        """
        try:
            # Extract S3 key from URL
            # URL format: https://bucket-name.s3.region.amazonaws.com/key/path
            if settings.S3_BUCKET_NAME not in image_url:
                raise BlogPlatformException("Invalid S3 URL")
            
            # Extract key from URL
            parts = image_url.split(f"{settings.S3_BUCKET_NAME}.s3.{settings.AWS_REGION}.amazonaws.com/")
            if len(parts) != 2:
                raise BlogPlatformException("Invalid S3 URL format")
            
            s3_key = parts[1]
            
            # Delete from S3
            self.s3_client.delete_object(
                Bucket=self.bucket_name,
                Key=s3_key
            )
            
            return True
            
        except ClientError as e:
            raise BlogPlatformException(f"Failed to delete image: {str(e)}", status_code=500)


# Global S3 service instance
s3_service = S3Service()
