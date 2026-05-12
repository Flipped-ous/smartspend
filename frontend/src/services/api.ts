import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export interface User {
  id: number;
  email: string;
  name: string;
  created_at: string;
}

export interface Bill {
  id: number;
  date: string;
  description: string;
  amount: number;
  category: string | null;
  source: string;
  created_at: string;
}

export interface Report {
  id: number;
  year_month: string;
  total_amount: number;
  summary: string;
  insights: string;
  category_breakdown: Record<string, number>;
}

export interface BillImport {
  date: string;
  description: string;
  amount: number;
  source: string;
}

export const userApi = {
  create: async (email: string, name: string): Promise<User> => {
    const response = await api.post('/users/', { email, name });
    return response.data;
  },
  
  get: async (userId: number): Promise<User> => {
    const response = await api.get(`/users/${userId}`);
    return response.data;
  },
};

export const billApi = {
  import: async (userId: number, bills: BillImport[]): Promise<{ imported: number; bills: Bill[] }> => {
    const response = await api.post('/bills/import', { user_id: userId, bills });
    return response.data;
  },
  
  getAll: async (userId: number): Promise<Bill[]> => {
    const response = await api.get(`/bills/${userId}`);
    return response.data;
  },
  
  classify: async (description: string): Promise<{ category: string; confidence: number }> => {
    const response = await api.post('/bills/classify', { description });
    return response.data;
  },
};

export const reportApi = {
  generate: async (userId: number, yearMonth: string): Promise<Report> => {
    const response = await api.post('/reports/generate', {
      user_id: userId,
      year_month: yearMonth,
    });
    return response.data;
  },
  
  getAll: async (userId: number): Promise<Report[]> => {
    const response = await api.get(`/reports/${userId}`);
    return response.data;
  },
};

export const tipApi = {
  getBudgetTip: async (category: string, amount: number): Promise<{ tip: string }> => {
    const response = await api.get(`/tips/${category}/${amount}`);
    return response.data;
  },
};

export default api;
