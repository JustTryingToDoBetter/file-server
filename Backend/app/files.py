## file upload and management

'''
/upload to save file
/download to send file back to owner
/list retuunr all user file metadat

'''

from fastapi import APIRouter, Depends, File, UploadFile, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.responses import FileResponse as ResponseFile
from app import models, schemas, utils
import os
from uuid import uuid4
from app.utils import sanitize_filename
import clamd

cd = clamd.ClamdUnixSocket()
## max size 10MB
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


UPLOAD_DIR = os.getenv("UPLOAD_DIR", "uploads")

##lust of mime types allowed
ALLOWED_MIME_TYPES = [
    "image/jpeg",
    "image/png",
    "application/pdf",
    "text/plain",
    "application/msword",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "application/vnd.ms-excel",
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
]

#upload endpoint
file_router = APIRouter()
@file_router.post("/upload", response_model=schemas.FileResponse)
async def upload(
    file: UploadFile = File(...),
    curent_user: models.User = Depends(utils.get_current_user),
    db : Session = Depends(utils.get_db)

):
    # check if file type is allowed
    content_type = file.content_type
    if content_type not in ALLOWED_MIME_TYPES:
       
        raise HTTPException(
            status_code=415,
            detail=f"Unsupported file type: {content_type}. Allowed types are: {', '.join(ALLOWED_MIME_TYPES)}"
        )
    # clean filename
    safe_name = sanitize_filename(file.filename)
    ## user directory
    user_dir = os.path.join(UPLOAD_DIR, str(curent_user.id))
    os.makedirs(user_dir, exist_ok=True)
    path = os.path.join(user_dir, safe_name)
    ##enforce size limit
    total = 0
    content = await file.read()
    with open(path, "wb") as out:
        while chunk := await file.read(1024 * 1024):  # read in chunks of 1MB
            total += len(chunk)
            if total > MAX_FILE_SIZE:
                out.close()  # close the file before raising exception
                os.remove(path)  # remove the file if it exceeds size limit
                raise HTTPException(
                    status_code=413,
                    detail="File size exceeds the maximum limit of 10MB"
                )
            out.write(chunk)
    # check for viruses
    try:
        scan_result = cd.scan(path)
    except clamd.ConnectionError:
        os.remove(path)  # remove the file if clamav is not available
        raise HTTPException(
            status_code=503,
            detail="ClamAV service is not available"
        
        )
    ## scan result
    status, virus = scan_result.get(path, ('OK', None))
    if status == 'FOUND':
        os.remove(path)  # remove the file if a virus is found
        raise HTTPException(
            status_code=400,
            detail=f"Virus detected: {virus}. File upload aborted."
        )


    ## record in db
    db_file = models.File(
        owner_id=curent_user.id,
        filename=safe_name,
        filepath=path
    )
    db.add(db_file)
    db.commit()
    db.refresh(db_file)
    return db_file

#list files endpoint
@file_router.get("/list", response_model=list[schemas.FileResponse])
def list_files(
    current_user: models.User = Depends(utils.get_current_user),
    db: Session = Depends(utils.get_db)
):
    # Fetch all files for the current user
    return db.query(models.File).filter(models.File.owner_id == current_user.id).all()


# download file endpoint
@file_router.get("/download/{file_id}")
def download(
    file_id: int,
    current_user: models.User = Depends(utils.get_current_user),
    db: Session = Depends(utils.get_db)
):
    # Fetch the file object from the database
    file_obj = db.query(models.File).filter(
        models.File.id == file_id,
        models.File.owner_id == current_user.id
    ).first()
    # If the file does not exist or does not belong to the user, raise an error
    if not file_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="File not found"
        )
    return ResponseFile(
        path=file_obj.filepath,
        filename=file_obj.filename
    )