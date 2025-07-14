from fastapi import HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from app import models, utils, schemas


share_router = APIRouter()

@share_router.post("/", response_model=schemas.ShareResponse)
def share_item(
    share_in: schemas.ShareCreate,
    current_user: models.User = Depends(utils.get_current_user),
    db: Session = Depends(utils.get_db)
):
    #check if user exists
    target_user = db.query(models.User).filter(
        models.User.id == share_in.user_id
    ).first()
    ## if user does not exis, raise exception
    if not target_user:
        raise HTTPException(status_code=404, detail="user not found")
    ##make sure user is the owner of a file or folder
    if share_in.file_id:
        item = db.query(models.File).filter(
            models.File.id == share_in.file_id,
            models.File.owner_id == current_user.id
        ).first()
        if not item:
            raise HTTPException(status_code=404, detail="File not found or you do not own it")
        item.shared_with_users.append(target_user)
    elif share_in.folder_id:
        item = db.query(models.Folder).filter(
            models.Folder.id == share_in.folder_id,
            models.Folder.owner_id == current_user.id
        ).first()
        if not item:
            raise HTTPException(status_code=404, detail="Folder not found or you do not own it" )
        item.shared_with_users.append(target_user)
    else:
        raise HTTPException(status_code=400, detail="either file_id or folder_id must be provided")
    db.commit()
    #return the shared item
    return schemas.ShareResponse(
        user_id = share_in.user_id,
        file_id= share_in.file_id,
        folder_id= share_in.folder_id,
        shared_at= item.shared_at if hasattr(item, 'shared_at') else None
    )