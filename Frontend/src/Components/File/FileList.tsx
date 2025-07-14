import React from 'react';
import { FileCard } from './FileCard';
import type { FileItem, FolderItem } from '../../types';

export const FileList: React.FC<{ files: FileItem[]; folders: FolderItem[] }> = ({ files, folders }) => (
  <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
    {folders.map(f => <FileCard key={`f${f.id}`} item={f} />)}
    {files.map(f => <FileCard key={f.id} item={f} />)}
  </div>
);