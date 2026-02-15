"""Tests for S3 service."""
import pytest
from app.services.s3_service import S3Service
from app.core.exceptions import BlogPlatformException


@pytest.mark.asyncio
class TestS3Service:
    """Test suite for S3 service."""
    
    async def test_upload_image_success(self, mock_s3_fixture):
        """Test successful image upload."""
        s3_service = S3Service()
        
        # Create fake image content
        file_content = b"fake image content"
        
        # Upload
        url = await s3_service.upload_image(
            file_content=file_content,
            file_extension="jpg",
            blog_id="test-blog-id",
            image_type="featured"
        )
        
        assert url is not None
        assert "test-blog-id" in url
        assert "featured" in url
        assert ".jpg" in url
    
    async def test_upload_image_invalid_extension(self, mock_s3_fixture):
        """Test upload with invalid file extension."""
        s3_service = S3Service()
        
        with pytest.raises(BlogPlatformException) as exc_info:
            await s3_service.upload_image(
                file_content=b"fake content",
                file_extension="exe",
                blog_id="test-blog-id"
            )
        
        assert "Invalid file extension" in str(exc_info.value.message)
    
    async def test_upload_image_different_formats(self, mock_s3_fixture):
        """Test uploading different image formats."""
        s3_service = S3Service()
        
        formats = ["jpg", "jpeg", "png", "webp"]
        
        for fmt in formats:
            url = await s3_service.upload_image(
                file_content=b"fake content",
                file_extension=fmt,
                blog_id="test-blog"
            )
            assert f".{fmt}" in url or (fmt == "jpeg" and ".jpg" in url)
    
    async def test_delete_image_success(self, mock_s3_fixture):
        """Test successful image deletion."""
        s3_service = S3Service()
        
        # First upload an image
        url = await s3_service.upload_image(
            file_content=b"fake content",
            file_extension="jpg",
            blog_id="test-blog"
        )
        
        # Then delete it
        result = await s3_service.delete_image(url)
        assert result is True
    
    async def test_delete_image_invalid_url(self, mock_s3_fixture):
        """Test deleting with invalid URL."""
        s3_service = S3Service()
        
        with pytest.raises(BlogPlatformException) as exc_info:
            await s3_service.delete_image("https://invalid-url.com/image.jpg")
        
        assert "Invalid S3 URL" in str(exc_info.value.message)
