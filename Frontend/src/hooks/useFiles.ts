import { useState, useEffect, useCallback } from 'react';
import API from '../api/client';
import type { FileItem, FolderItem } from '../types';

export function useFiles(folderId: number | null) {
  const [files, setFiles] = useState<FileItem[]>([]);
  const [folders, setFolders] = useState<FolderItem[]>([]);
  const [loading, setLoading] = useState(false);
  const fetch = useCallback(async () => {
    setLoading(true);
    const fRes = await API.get<FolderItem[]>(`/folders/${folderId ?? 'root'}/contents`);
    setFolders(fRes.data.filter(item => 'parent_id' in item));
    const fileRes = await API.get<FileItem[]>('/files/list', {
      params: { folder_id: folderId }
    });
    setFiles(fileRes.data);
    setLoading(false);
  }, [folderId]);
  useEffect(() => { fetch(); }, [fetch]);
  return { files, folders, loading, refresh: fetch };
}