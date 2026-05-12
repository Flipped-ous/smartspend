import React, { useState } from 'react';
import { billApi, BillImport } from '../services/api';

interface BillFormProps {
  userId: number;
  onBillAdded: () => void;
}

export const BillForm: React.FC<BillFormProps> = ({ userId, onBillAdded }) => {
  const [date, setDate] = useState('');
  const [description, setDescription] = useState('');
  const [amount, setAmount] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!date || !description || !amount) return;
    
    setLoading(true);
    try {
      const bills: BillImport[] = [{
        date,
        description,
        amount: parseFloat(amount),
        source: 'manual'
      }];
      
      await billApi.import(userId, bills);
      setDate('');
      setDescription('');
      setAmount('');
      onBillAdded();
    } catch (error) {
      console.error('添加账单失败:', error);
      alert('添加失败，请重试');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="card">
      <h3>➕ 添加消费记录</h3>
      <form onSubmit={handleSubmit} style={{ marginTop: '16px' }}>
        <div className="form-group">
          <label>日期</label>
          <input
            type="date"
            value={date}
            onChange={(e) => setDate(e.target.value)}
            required
          />
        </div>
        
        <div className="form-group">
          <label>消费描述</label>
          <input
            type="text"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            placeholder="例如：午餐外卖"
            required
          />
        </div>
        
        <div className="form-group">
          <label>金额（元）</label>
          <input
            type="number"
            step="0.01"
            value={amount}
            onChange={(e) => setAmount(e.target.value)}
            placeholder="0.00"
            required
          />
        </div>
        
        <button type="submit" className="nav-button primary" disabled={loading}>
          {loading ? '处理中...' : '添加'}
        </button>
      </form>
    </div>
  );
};
