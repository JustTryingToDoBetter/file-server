import React, { useRef, useState } from 'react';
import { CloudUpload } from 'lucide-react';
import API from '../../api/client';

export const Upload: React.FC<{ onComplete: () => void }> = ({ onComplete }) => {
  const ref = useRef<HTMLInputElement>(null);
  const [error, setError] = useState('');
  const handle = async () => {
    if (!ref.current?.files?.length) return;
    setError('');
    const file = ref.current.files[0];
    const form = new FormData(); form.append('file', file);
    try { await API.post('/files/upload', form); onComplete(); }
    catch (e: any) { setError(e.response?.data?.detail || 'Upload failed'); }
  };
  return (
    <div className="mb-6">
      <label className="flex items-center space-x-2 p-3 bg-purple-50 rounded-lg cursor-pointer hover:bg-purple-100">
        <CloudUpload className="text-purple-600" />
        <span>Upload File</span>
      </label>
      <input type="file" ref={ref} onChange={handle} className="hidden" />
      {error && <div className="text-red-500 mt-2">{error}</div>}
    </div>
  );
};