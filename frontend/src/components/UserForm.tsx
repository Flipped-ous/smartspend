import React, { useState } from 'react';
import { userApi } from '../services/api';

interface UserFormProps {
  onUserCreated: (userId: number, email: string) => void;
}

export const UserForm: React.FC<UserFormProps> = ({ onUserCreated }) => {
  const [email, setEmail] = useState('');
  const [name, setName] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!email || !name) return;
    
    setLoading(true);
    try {
      const user = await userApi.create(email, name);
      onUserCreated(user.id, email);
    } catch (error) {
      console.error('创建用户失败:', error);
      alert('创建用户失败，请重试');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="card">
      <h2>👋 欢迎使用 SmartSpend</h2>
      <p style={{ marginBottom: '20px', color: 'var(--text-secondary)' }}>
        请先创建您的个人账户开始使用
      </p>
      
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label>邮箱地址</label>
          <input
            type="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            placeholder="your@email.com"
            required
          />
        </div>
        
        <div className="form-group">
          <label>姓名</label>
          <input
            type="text"
            value={name}
            onChange={(e) => setName(e.target.value)}
            placeholder="您的姓名"
            required
          />
        </div>
        
        <button type="submit" className="nav-button primary" disabled={loading}>
          {loading ? '创建中...' : '开始使用'}
        </button>
      </form>
    </div>
  );
};
