import React from 'react';
import { Routes, Route, Navigate, useSearchParams } from 'react-router-dom';
import Login from './Components/Auth/Login';
import FileManager from './App';

export const AppRoutes = () => {
  const [search] = useSearchParams();
  const token = localStorage.getItem('access_token');
  const folder = search.get('folder') ? Number(search.get('folder')) : null;
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route path="/" element={token ? <FileManager currentFolder={folder} /> : <Navigate to="/login" />} />
    </Routes>
  );
};
