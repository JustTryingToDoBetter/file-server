import React, { useState } from 'react';
import { Breadcrumbs} from './Components/File/Breadcrumbs';
import { FileList } from './Components/File/FileList';
import { Upload } from './Components/Upload/Upload';
import { useFiles } from './hooks/useFiles';
import { LogOut } from 'lucide-react';

export default function FileManager({ currentFolder }: { currentFolder: number | null }) {
  const { files, folders, loading, refresh } = useFiles(currentFolder);
  const [path, setPath] = useState<{id:number,name:string}[]>([]);
  return (
    <div className="p-8 max-w-5xl mx-auto">
      <div className="flex justify-between mb-6">
        <h1 className="text-4xl font-bold text-purple-600">FamilyCloud</h1>
        <button onClick={() => { localStorage.clear(); window.location.reload(); }}>
          <LogOut />
        </button>
      </div>
      <Breadcrumbs path={[{id:0,name:'Home'}, ...path]} />
      <Upload onComplete={refresh} />
      {loading ? <div>Loading...</div> : <FileList files={files} folders={folders} />}
    </div>
  );
}
