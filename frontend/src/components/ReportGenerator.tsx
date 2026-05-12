import React, { useState } from 'react';
import { reportApi, Report } from '../services/api';

interface ReportGeneratorProps {
  userId: number;
}

export const ReportGenerator: React.FC<ReportGeneratorProps> = ({ userId }) => {
  const [selectedMonth, setSelectedMonth] = useState(() => {
    const now = new Date();
    return `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}`;
  });
  const [report, setReport] = useState<Report | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleGenerate = async () => {
    setLoading(true);
    setError('');
    setReport(null);
    
    try {
      const newReport = await reportApi.generate(userId, selectedMonth);
      setReport(newReport);
    } catch (err: any) {
      if (err.response?.status === 404) {
        setError('该月份暂无账单数据，请先添加消费记录');
      } else {
        setError('生成报告失败，请稍后重试');
      }
    } finally {
      setLoading(false);
    }
  };

  const getCategoryColor = (category: string): string => {
    const colors: Record<string, string> = {
      '餐饮': '#ff6b35',
      '购物': '#1890ff',
      '交通': '#52c41a',
      '娱乐': '#722ed1',
      '医疗': '#f5222d',
      '教育': '#faad14',
      '居住': '#13c2c2',
      '通讯': '#eb2f96',
      '旅行': '#2f54ed',
      '投资': '#d9d9d9',
    };
    return colors[category] || '#d9d9d9';
  };

  return (
    <div className="card">
      <h3>📈 生成月度报告</h3>
      
      <div style={{ display: 'flex', gap: '12px', marginTop: '16px', marginBottom: '20px' }}>
        <input
          type="month"
          value={selectedMonth}
          onChange={(e) => setSelectedMonth(e.target.value)}
          style={{ flex: 1 }}
        />
        <button 
          onClick={handleGenerate} 
          className="nav-button primary"
          disabled={loading}
        >
          {loading ? '生成中...' : '生成报告'}
        </button>
      </div>

      {error && (
        <div style={{ padding: '12px', background: '#fff2f0', borderRadius: '8px', color: '#f5222d', marginBottom: '16px' }}>
          {error}
        </div>
      )}

      {report && (
        <div className="report-section">
          <h3>{report.year_month} 消费分析报告</h3>
          
          <div style={{ marginBottom: '20px' }}>
            <div style={{ fontSize: '2.5rem', fontWeight: 'bold', marginBottom: '8px' }}>
              ¥{report.total_amount.toFixed(2)}
            </div>
            <div style={{ opacity: 0.9 }}>本月总消费</div>
          </div>

          <div style={{ marginBottom: '20px' }}>
            <h4 style={{ marginBottom: '12px' }}>📝 消费总结</h4>
            <p>{report.summary}</p>
          </div>

          {Object.keys(report.category_breakdown).length > 0 && (
            <div style={{ marginBottom: '20px' }}>
              <h4 style={{ marginBottom: '12px' }}>📊 分类明细</h4>
              {Object.entries(report.category_breakdown).map(([category, amount]) => (
                <div key={category} style={{ 
                  display: 'flex', 
                  justifyContent: 'space-between',
                  padding: '8px 0',
                  borderBottom: '1px solid rgba(255,255,255,0.1)'
                }}>
                  <span>
                    <span style={{ 
                      display: 'inline-block',
                      width: '12px',
                      height: '12px',
                      borderRadius: '50%',
                      backgroundColor: getCategoryColor(category),
                      marginRight: '8px'
                    }}></span>
                    {category}
                  </span>
                  <span style={{ fontWeight: 'bold' }}>¥{amount.toFixed(2)}</span>
                </div>
              ))}
            </div>
          )}

          <div>
            <h4 style={{ marginBottom: '12px' }}>💡 省钱建议</h4>
            <ul className="insights-list">
              <li>{report.insights}</li>
            </ul>
          </div>
        </div>
      )}
    </div>
  );
};
