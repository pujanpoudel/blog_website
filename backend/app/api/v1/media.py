"""Media API routes for S3 uploads."""
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from app.services.s3_service import s3_service
from app.models.admin_user import AdminUser
from app.api.deps import get_current_user
from app.core.exceptions import BlogPlatformException
from typing import Optional

router = APIRouter(prefix="/media", tags=["Media"])


@router.post("/upload")
async def upload_image(
    file: UploadFile = File(...),
    blog_id: Optional[str] = Form(None),
    image_type: str = Form("content"),
    current_user: AdminUser = Depends(get_current_user)
):
    """
    Upload an image to S3.
    
    Requires authentication.
    """
    try:
        # Validate file type
        if not file.content_type or not file.content_type.startswith("image/"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="File must be an image"
            )
        
        # Get file extension from content type
        extension_map = {
            "image/jpeg": "jpg",
            "image/jpg": "jpg",
            "image/png": "png",
            "image/webp": "webp"
        }
        
        file_extension = extension_map.get(file.content_type)
        if not file_extension:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Unsupported image format. Allowed: JPEG, PNG, WebP"
            )
        
        # Read file content
        file_content = await file.read()
        
        # Check file size (5MB limit)
        max_size = 5 * 1024 * 1024  # 5MB
        if len(file_content) > max_size:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="File size exceeds 5MB limit"
            )
        
        # Upload to S3
        url = await s3_service.upload_image(
            file_content=file_content,
            file_extension=file_extension,
            blog_id=blog_id,
            image_type=image_type
        )
        
        return {"url": url}
        
    except BlogPlatformException as e:
        raise HTTPException(
            status_code=e.status_code,
            detail=str(e.message)
        )


@router.delete("/delete")
async def delete_image(
    image_url: str,
    current_user: AdminUser = Depends(get_current_user)
):
    """
    Delete an image from S3.
    
    Requires authentication.
    """
    try:
        await s3_service.delete_image(image_url)
        return {"message": "Image deleted successfully"}
    except BlogPlatformException as e:
        raise HTTPException(
            status_code=e.status_code,
            detail=str(e.message)
        )
