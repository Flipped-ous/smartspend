import httpx
from typing import Optional
from config import ZHIPU_API_KEY, ZHIPU_API_URL
import json

CATEGORIES = [
    "餐饮", "购物", "交通", "娱乐", "医疗", "教育",
    "居住", "通讯", "旅行", "投资", "其他"
]

async def call_zhipu_api(prompt: str, system_prompt: Optional[str] = None) -> str:
    headers = {
        "Authorization": f"Bearer {ZHIPU_API_KEY}",
        "Content-Type": "application/json"
    }
    
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})
    
    payload = {
        "model": "glm-4",
        "messages": messages,
        "temperature": 0.3
    }
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(ZHIPU_API_URL, json=payload, headers=headers, timeout=30.0)
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
        except Exception as e:
            print(f"智谱 API Error: {e}")
            return ""

async def classify_expense(description: str) -> str:
    system_prompt = f"""你是一个消费分类助手。根据交易描述，判断它属于哪个类别。
类别列表：{', '.join(CATEGORIES)}
只需要返回类别名称，不要其他内容。"""
    
    prompt = f"交易描述：{description}\n类别："
    result = await call_zhipu_api(prompt, system_prompt)
    
    for cat in CATEGORIES:
        if cat in result:
            return cat
    return "其他"

async def generate_monthly_summary(bills: list, year_month: str) -> dict:
    if not bills:
        return {
            "summary": "本月没有消费记录",
            "insights": "继续保持！",
            "category_breakdown": {}
        }
    
    total = sum(bill["amount"] for bill in bills)
    
    category_totals = {}
    for bill in bills:
        cat = bill.get("category", "其他")
        category_totals[cat] = category_totals.get(cat, 0) + bill["amount"]
    
    system_prompt = """你是一个个人财务顾问。根据用户的月度消费数据，提供简洁的分析和建议。
输出格式（JSON）：
{
  "summary": "本月消费总结（2-3句话）",
  "insights": "1-2条具体建议",
  "highlight": "本月最大支出类别"
}"""
    
    bills_text = "\n".join([f"- {b['date']}: {b['description']}, {b['amount']}元, {b.get('category', '其他')}" for b in bills])
    prompt = f"消费记录：\n{bills_text}\n\n月份：{year_month}\n总消费：{total:.2f}元\n\n请分析："
    
    result = await call_zhipu_api(prompt, system_prompt)
    
    try:
        insights = json.loads(result)
    except:
        insights = {
            "summary": f"本月总消费{total:.2f}元",
            "insights": "注意控制支出",
            "highlight": max(category_totals.items(), key=lambda x: x[1])[0] if category_totals else "其他"
        }
    
    return {
        "summary": insights.get("summary", f"本月总消费{total:.2f}元"),
        "insights": insights.get("insights", "注意控制支出"),
        "category_breakdown": category_totals,
        "highlight": insights.get("highlight", "其他")
    }

async def generate_budget_tip(category: str, amount: float) -> str:
    system_prompt = "你是一个省钱顾问，提供简短实用的建议。"
    prompt = f"我在{category}上花了{amount}元，有什么省钱建议？（1-2句话）"
    
    result = await call_zhipu_api(prompt, system_prompt)
    return result if result else "建议设置预算提醒"
