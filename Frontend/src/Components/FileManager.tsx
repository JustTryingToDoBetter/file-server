import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import API from '../api';
import Upload from './Upload/Upload';
import { FileText, Download } from 'lucide-react';
import { motion } from 'framer-motion';

interface FileInfo { id: number; filename: string; created_at: string; }

const FileManager: React.FC = () => {
  const [files, setFiles] = useState<FileInfo[]>([]);
  const navigate = useNavigate();

  const fetchFiles = async () => {
    try {
      const { data } = await API.get<FileInfo[]>('/files/list');
      setFiles(data);
    } catch {
      localStorage.removeItem('access_token');
      navigate('/login');
    }
  };

  useEffect(() => { fetchFiles(); }, []);

  return (
    <motion.div
      className="p-8 max-w-4xl mx-auto"
      initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.5 }}
    >
      <h1 className="text-4xl font-bold text-purple-600 mb-6">Your Files</h1>
      <Upload onUpload={fetchFiles} />
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {files.map(f => (
          <motion.div
            key={f.id}
            className="p-6 bg-white rounded-2xl shadow-lg flex justify-between items-center"
            whileHover={{ scale: 1.02 }} transition={{ type: 'spring', stiffness: 300 }}
          >
            <div className="flex items-center space-x-3">
              <FileText className="text-gray-400" size={24} />
              <span className="font-medium text-gray-800">{f.filename}</span>
            </div>
            <a
              href={`/api/files/download/${f.id}`}
              className="p-2 bg-purple-100 rounded-full hover:bg-purple-200 transition"
            >
              <Download className="text-purple-600" />
            </a>
          </motion.div>
        ))}
      </div>
    </motion.div>
  );
};

export default FileManager;