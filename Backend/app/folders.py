from fastapi import HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from app import models, utils, schemas


folder_router = APIRouter()

@folder_router.post("/", response_model=schemas.FolderResponse)
def create_folder(
    folder_in:schemas.FolderCreate,
    currrent_user: models.User = Depends(utils.get_current_user),
    db: Session = Depends(utils.get_db)
):
    ## mkae sure parent existsers and user has ownership
    parent = None
    if folder_in.parent_id:
        parent = db.query(models.Folder).filter(
            models.Folder,id == folder_in.parent_id,
            models.Folder.owner_id == currrent_user.id
        ).first()
        if not parent:
            raise HTTPException(
                status_code=404,
                detail="Parent folder not found or you do not have access"
            )
    # create the folder
    folder = models.Folder(
        name = folder_in.name,
        owner_id = currrent_user.id,
        parent_id = folder_in.parent_id
    )
    db.add(folder)
    db.commit()
    db.refresh(folder)
    return folder

@folder_router.get("/{folder_id}/contents", response_model=schemas.FolderResponse)
def get_folder_contents(
    folder_id:int,
    current_user: models.User = Depends(utils.get_current_user),
    db: Session = Depends(utils.get_db)
):
    ##get folder and check ownership
    folder = db.query(models.Folder).filter(
        models.Folder.id == folder_id,
        models.Folder.owner_id == current_user.id
    ).first()
    if not folder:
        raise HTTPException(
            status_code=404,
            detail="Folder not found or you do not have access"
        )
    files = db.query(models.File).filter(
        models.File.folder_id == folder_id).all()
    return files
    