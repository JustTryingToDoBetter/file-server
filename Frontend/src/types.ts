export interface FileItem {
  id: number;
  filename: string;
  folder_id: number | null;
  created_at: string;
}
export interface FolderItem {
  id: number;
  name: string;
  parent_id: number | null;
  created_at: string;
}