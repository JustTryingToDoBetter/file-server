import React from 'react';
import { FileText, Folder } from 'lucide-react';
import { motion } from 'framer-motion';
import type { FileItem, FolderItem } from '../../types';

export const FileCard: React.FC<{ item: FileItem | FolderItem & Partial<FileItem> }> = ({ item }) => {
  const isFolder = 'name' in item;
  return (
    <motion.div
      className="p-4 bg-white rounded-2xl shadow hover:shadow-lg flex items-center justify-between"
      whileHover={{ scale: 1.02 }} transition={{ type: 'spring', stiffness: 300 }}
    >
      <div className="flex items-center space-x-3">
        {isFolder ? <Folder className="text-yellow-500" /> : <FileText className="text-gray-400" />}
        <span className="font-medium truncate">{isFolder ? (item as FolderItem).name : item.filename}</span>
      </div>
      {!isFolder && (
        <a href={`/api/files/download/${item.id}`} className="text-purple-600 hover:text-purple-800">
          &#8681;
        </a>
      )}
    </motion.div>
  );
};
