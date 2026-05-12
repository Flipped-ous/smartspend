import React from 'react';
import { Bill } from '../services/api';

interface BillListProps {
  bills: Bill[];
  loading: boolean;
}

export const BillList: React.FC<BillListProps> = ({ bills, loading }) => {
  if (loading) {
    return <div className="loading"></div>;
  }

  if (bills.length === 0) {
    return (
      <div className="empty-state">
        <h3>📝 暂无账单记录</h3>
        <p>开始添加您的第一笔消费记录吧！</p>
      </div>
    );
  }

  const formatDate = (dateStr: string) => {
    const date = new Date(dateStr);
    return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')}`;
  };

  const formatAmount = (amount: number) => {
    return amount.toFixed(2);
  };

  return (
    <div className="card">
      <h3>📊 消费记录</h3>
      <div style={{ marginTop: '16px' }}>
        {bills.map((bill) => (
          <div key={bill.id} className="bill-item">
            <div className="bill-info">
              <div className="bill-description">
                {bill.description}
                {bill.category && (
                  <span className="category-badge">{bill.category}</span>
                )}
              </div>
              <div className="bill-meta">
                {formatDate(bill.date)} · {bill.source}
              </div>
            </div>
            <div className={`bill-amount ${bill.amount > 0 ? '' : 'income'}`}>
              {bill.amount > 0 ? '-' : '+'}¥{formatAmount(Math.abs(bill.amount))}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
