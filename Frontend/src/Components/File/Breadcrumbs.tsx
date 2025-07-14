import React from 'react';
import { Link } from 'react-router-dom';

interface BreadcrumbsProps { path: { id: number; name: string }[]; }
export const Breadcrumbs: React.FC<BreadcrumbsProps> = ({ path }) => (
  <nav className="text-sm mb-4">
    {path.map((p, i) => (
      <span key={p.id}>
        <Link to={`/?folder=${p.id}`} className="text-purple-600 hover:underline">{p.name}</Link>
        {i < path.length - 1 && ' / '}
      </span>
    ))}
  </nav>
);