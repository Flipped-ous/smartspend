import React, { useState, useEffect } from 'react';
import { UserForm } from './components/UserForm';
import { BillForm } from './components/BillForm';
import { BillList } from './components/BillList';
import { ReportGenerator } from './components/ReportGenerator';
import { billApi, Bill } from './services/api';

type Tab = 'bills' | 'report';

function App() {
  const [userId, setUserId] = useState<number | null>(() => {
    const saved = localStorage.getItem('smartspend_userId');
    return saved ? parseInt(saved) : null;
  });
  const [userEmail, setUserEmail] = useState<string | null>(() => {
    return localStorage.getItem('smartspend_userEmail');
  });
  const [activeTab, setActiveTab] = useState<Tab>('bills');
  const [bills, setBills] = useState<Bill[]>([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (userId) {
      loadBills();
    }
  }, [userId]);

  const handleUserCreated = (newUserId: number, email: string) => {
    setUserId(newUserId);
    setUserEmail(email);
    localStorage.setItem('smartspend_userId', String(newUserId));
    localStorage.setItem('smartspend_userEmail', email);
  };

  const loadBills = async () => {
    if (!userId) return;
    
    setLoading(true);
    try {
      const data = await billApi.getAll(userId);
      setBills(data);
    } catch (error) {
      console.error('加载账单失败:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    setUserId(null);
    setUserEmail(null);
    setBills([]);
    localStorage.removeItem('smartspend_userId');
    localStorage.removeItem('smartspend_userEmail');
  };

  if (!userId) {
    return (
      <div className="container">
        <div className="header">
          <div className="container">
            <h1>💰 SmartSpend</h1>
            <p>智能消费洞察助手 - 让每一分钱都花的明白</p>
          </div>
        </div>
        <UserForm onUserCreated={handleUserCreated} />
      </div>
    );
  }

  return (
    <div className="container">
      <div className="header">
        <div className="container" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <div>
            <h1>💰 SmartSpend</h1>
            <p>欢迎回来，{userEmail}</p>
          </div>
          <button 
            onClick={handleLogout}
            style={{
              padding: '8px 16px',
              background: 'rgba(255,255,255,0.2)',
              border: '1px solid rgba(255,255,255,0.3)',
              borderRadius: '8px',
              color: 'white',
              cursor: 'pointer'
            }}
          >
            退出
          </button>
        </div>
      </div>

      <div className="stats-grid">
        <div className="stat-card">
          <div className="stat-value">{bills.length}</div>
          <div className="stat-label">消费记录</div>
        </div>
        <div className="stat-card">
          <div className="stat-value">
            ¥{bills.reduce((sum, bill) => sum + bill.amount, 0).toFixed(2)}
          </div>
          <div className="stat-label">总消费</div>
        </div>
        <div className="stat-card">
          <div className="stat-value">
            {new Set(bills.map(b => b.category)).size}
          </div>
          <div className="stat-label">消费类别</div>
        </div>
      </div>

      <div className="nav">
        <button 
          className={`nav-button ${activeTab === 'bills' ? 'primary' : 'secondary'}`}
          onClick={() => setActiveTab('bills')}
        >
          📝 账单管理
        </button>
        <button 
          className={`nav-button ${activeTab === 'report' ? 'primary' : 'secondary'}`}
          onClick={() => setActiveTab('report')}
        >
          📈 月度报告
        </button>
      </div>

      {activeTab === 'bills' && (
        <>
          <BillForm userId={userId} onBillAdded={loadBills} />
          <BillList bills={bills} loading={loading} />
        </>
      )}

      {activeTab === 'report' && (
        <ReportGenerator userId={userId} />
      )}
    </div>
  );
}

export default App;
