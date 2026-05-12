# FastAPI 框架核心模块，用于构建高性能 API 应用
from fastapi import FastAPI, Depends, HTTPException, UploadFile, File
# CORS 中间件，允许跨域请求
from fastapi.middleware.cors import CORSMiddleware
# SQLAlchemy ORM 会话管理
from sqlalchemy.orm import Session
# 类型注解支持
from typing import List
# Pandas 数据处理库，用于解析 CSV 文件
import pandas as pd
# IO 流处理，用于字符串与文件流转换
from io import StringIO
# 日期时间处理
from datetime import datetime

# 导入数据库模型和依赖
from models import get_db, User, Bill, MonthlyReport
# 导入 Pydantic 数据验证模型
from schemas import (
    BillCreate, BillResponse, CategoryRequest, CategoryResponse,
    ReportRequest, ReportResponse, BillImportRequest, UserCreate, UserResponse
)
# 导入智谱 AI 服务模块
from zhipu_service import classify_expense, generate_monthly_summary, generate_budget_tip

#-------------------------------------------------------------------------------------------------------------------
# 函数简介     创建并配置 FastAPI 应用实例
# 参数说明     无
# 返回参数     FastAPI 应用实例
# 使用示例     app = create_app()
# 备注信息     配置了 CORS 中间件，允许所有来源的跨域请求
#-------------------------------------------------------------------------------------------------------------------
app = FastAPI(title="SmartSpend API", version="1.0.0")

# CORS 中间件配置，允许前端应用跨域访问 API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],                      # 允许所有来源
    allow_credentials=True,                    # 允许携带凭证
    allow_methods=["*"],                       # 允许所有 HTTP 方法
    allow_headers=["*"],                       # 允许所有请求头
)

#-------------------------------------------------------------------------------------------------------------------
# 函数简介     根路径路由，用于健康检查
# 参数说明     无
# 返回参数     dict - 包含服务状态和版本信息
# 使用示例     GET /
# 备注信息     用于验证服务是否正常运行
#-------------------------------------------------------------------------------------------------------------------
@app.get("/")
async def root():
    return {"message": "SmartSpend API is running", "version": "1.0.0"}

#-------------------------------------------------------------------------------------------------------------------
# 函数简介     创建新用户或获取已存在用户
# 参数说明     user: UserCreate - 用户创建数据模型（包含邮箱和姓名）
#              db: Session - 数据库会话（由 Depends 注入）
# 返回参数     UserResponse - 用户响应模型
# 使用示例     POST /users/  body: {"email": "test@example.com", "name": "张三"}
# 备注信息     使用邮箱唯一标识，支持幂等操作
#-------------------------------------------------------------------------------------------------------------------
@app.post("/users/", response_model=UserResponse)
async def create_user(user: UserCreate, db: Session = Depends(get_db)):
    # 根据邮箱查询用户是否已存在
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        return db_user
    
    # 创建新用户记录
    new_user = User(email=user.email, name=user.name)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

#-------------------------------------------------------------------------------------------------------------------
# 函数简介     根据用户ID获取用户信息
# 参数说明     user_id: int - 用户ID
#              db: Session - 数据库会话
# 返回参数     UserResponse - 用户响应模型
# 使用示例     GET /users/1
# 备注信息     用户不存在时抛出 404 错误
#-------------------------------------------------------------------------------------------------------------------
@app.get("/users/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

#-------------------------------------------------------------------------------------------------------------------
# 函数简介     批量导入消费记录，并使用 AI 自动分类
# 参数说明     request: BillImportRequest - 包含用户ID和账单列表
#              db: Session - 数据库会话
# 返回参数     dict - 导入数量和账单列表
# 使用示例     POST /bills/import  body: {"user_id": 1, "bills": [...]}
# 备注信息     每条账单会自动调用 MiMo API 进行消费分类
#-------------------------------------------------------------------------------------------------------------------
@app.post("/bills/import")
async def import_bills(request: BillImportRequest, db: Session = Depends(get_db)):
    # 验证用户是否存在
    user = db.query(User).filter(User.id == request.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # 存储导入成功的账单对象
    imported_bills = []
    
    # 遍历每条账单数据进行 AI 分类
    for bill_data in request.bills:
        # 调用智谱 API 进行消费分类
        category = await classify_expense(bill_data.description)
        
        # 创建账单数据库记录
        bill = Bill(
            user_id=request.user_id,
            date=bill_data.date,
            description=bill_data.description,
            amount=bill_data.amount,
            category=category,                  # AI 分类结果
            source=bill_data.source
        )
        db.add(bill)
        imported_bills.append(bill)
    
    # 批量提交到数据库
    db.commit()
    # 刷新获取数据库生成的主键ID
    for bill in imported_bills:
        db.refresh(bill)
    
    return {"imported": len(imported_bills), "bills": imported_bills}

#-------------------------------------------------------------------------------------------------------------------
# 函数简介     对单条消费记录进行 AI 分类
# 参数说明     request: CategoryRequest - 包含消费描述
# 返回参数     CategoryResponse - 分类结果和置信度
# 使用示例     POST /bills/classify  body: {"description": "麦当劳午餐"}
# 备注信息     用于测试分类功能或单独分类某笔消费
#-------------------------------------------------------------------------------------------------------------------
@app.post("/bills/classify")
async def classify_bill(request: CategoryRequest):
    category = await classify_expense(request.description)
    return CategoryResponse(category=category, confidence=0.95)

#-------------------------------------------------------------------------------------------------------------------
# 函数简介     上传并解析 CSV 格式账单文件
# 参数说明     user_id: int - 用户ID（路径参数）
#              file: UploadFile - 上传的 CSV 文件
#              db: Session - 数据库会话
# 返回参数     dict - 导入数量和账单列表
# 使用示例     POST /bills/upload?user_id=1  (multipart/form-data with file)
# 备注信息     支持标准格式：交易时间、商品说明、金额 三列
#-------------------------------------------------------------------------------------------------------------------
@app.post("/bills/upload")
async def upload_bill_file(user_id: int, file: UploadFile = File(...), db: Session = Depends(get_db)):
    # 验证用户存在
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # 读取文件内容并解码为字符串
    content = await file.read()
    # 使用 Pandas 解析 CSV 数据
    df = pd.read_csv(StringIO(content.decode('utf-8')))
    
    bills = []
    # 遍历 CSV 每一行数据
    for _, row in df.iterrows():
        # 检查必要字段是否存在
        if '交易时间' in row.index and '商品说明' in row.index and '金额' in row.index:
            # 调用 AI 进行消费分类
            category = await classify_expense(str(row['商品说明']))
            
            # 创建账单记录
            bill = Bill(
                user_id=user_id,
                date=datetime.strptime(str(row['交易时间']), '%Y-%m-%d'),
                description=str(row['商品说明']),
                amount=float(row['金额']),
                category=category,
                source=file.filename
            )
            db.add(bill)
            bills.append(bill)
    
    # 批量提交
    db.commit()
    for bill in bills:
        db.refresh(bill)
    
    return {"imported": len(bills), "bills": bills}

#-------------------------------------------------------------------------------------------------------------------
# 函数简介     获取指定用户的所有消费记录
# 参数说明     user_id: int - 用户ID
#              db: Session - 数据库会话
# 返回参数     List[BillResponse] - 账单列表，按日期降序排列
# 使用示例     GET /bills/1
# 备注信息     返回用户的所有历史消费记录
#-------------------------------------------------------------------------------------------------------------------
@app.get("/bills/{user_id}", response_model=List[BillResponse])
async def get_user_bills(user_id: int, db: Session = Depends(get_db)):
    bills = db.query(Bill).filter(Bill.user_id == user_id).order_by(Bill.date.desc()).all()
    return bills

#-------------------------------------------------------------------------------------------------------------------
# 函数简介     生成指定月份的消费分析报告
# 参数说明     request: ReportRequest - 包含用户ID和年月（如 2026-04）
#              db: Session - 数据库会话
# 返回参数     ReportResponse - 月度报告，包含总结、建议和分类明细
# 使用示例     POST /reports/generate  body: {"user_id": 1, "year_month": "2026-04"}
# 备注信息     使用 MiMo AI 生成个性化消费分析报告
#-------------------------------------------------------------------------------------------------------------------
@app.post("/reports/generate", response_model=ReportResponse)
async def generate_report(request: ReportRequest, db: Session = Depends(get_db)):
    # 解析年月字符串
    year, month = request.year_month.split('-')
    
    # 查询该月份的用户所有账单
    bills = db.query(Bill).filter(
        Bill.user_id == request.user_id,
        Bill.date >= datetime(int(year), int(month), 1)
    ).all()
    
    # 无账单数据时返回错误
    if not bills:
        raise HTTPException(status_code=404, detail="No bills found for this month")
    
    # 转换为字典列表供 AI 分析
    bills_data = [
        {
            "date": bill.date.strftime("%Y-%m-%d"),
            "description": bill.description,
            "amount": bill.amount,
            "category": bill.category
        }
        for bill in bills
    ]
    
    # 计算月度总消费
    total_amount = sum(b.amount for b in bills)
    # 调用 AI 生成月度总结和分析
    analysis = await generate_monthly_summary(bills_data, request.year_month)
    
    # 检查该月份报告是否已存在
    existing_report = db.query(MonthlyReport).filter(
        MonthlyReport.user_id == request.user_id,
        MonthlyReport.year_month == request.year_month
    ).first()
    
    # 已存在则更新报告
    if existing_report:
        existing_report.total_amount = total_amount
        existing_report.summary = analysis["summary"]
        existing_report.insights = analysis["insights"]
        db.commit()
        db.refresh(existing_report)
        return ReportResponse(
            id=existing_report.id,
            year_month=existing_report.year_month,
            total_amount=existing_report.total_amount,
            summary=existing_report.summary,
            insights=existing_report.insights,
            category_breakdown=analysis["category_breakdown"]
        )
    
    # 创建新报告记录
    report = MonthlyReport(
        user_id=request.user_id,
        year_month=request.year_month,
        total_amount=total_amount,
        summary=analysis["summary"],
        insights=analysis["insights"]
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    
    return ReportResponse(
        id=report.id,
        year_month=report.year_month,
        total_amount=report.total_amount,
        summary=report.summary,
        insights=report.insights,
        category_breakdown=analysis["category_breakdown"]
    )

#-------------------------------------------------------------------------------------------------------------------
# 函数简介     获取指定用户的所有月度报告
# 参数说明     user_id: int - 用户ID
#              db: Session - 数据库会话
# 返回参数     List[ReportResponse] - 报告列表，按月份降序
# 使用示例     GET /reports/1
# 备注信息     返回用户所有历史月度报告
#-------------------------------------------------------------------------------------------------------------------
@app.get("/reports/{user_id}", response_model=List[ReportResponse])
async def get_user_reports(user_id: int, db: Session = Depends(get_db)):
    reports = db.query(MonthlyReport).filter(
        MonthlyReport.user_id == user_id
    ).order_by(MonthlyReport.year_month.desc()).all()
    
    # 转换为响应模型列表
    return [
        ReportResponse(
            id=r.id,
            year_month=r.year_month,
            total_amount=r.total_amount,
            summary=r.summary,
            insights=r.insights,
            category_breakdown={}
        )
        for r in reports
    ]

#-------------------------------------------------------------------------------------------------------------------
# 函数简介     获取特定消费类别的省钱建议
# 参数说明     category: str - 消费类别名称
#              amount: float - 消费金额
# 返回参数     dict - 包含省钱建议文本
# 使用示例     GET /tips/餐饮/500
# 备注信息     基于消费类别和金额提供个性化建议
#-------------------------------------------------------------------------------------------------------------------
@app.get("/tips/{category}/{amount}")
async def get_budget_tip(category: str, amount: float):
    tip = await generate_budget_tip(category, amount)
    return {"tip": tip}

#-------------------------------------------------------------------------------------------------------------------
# 函数简介     应用主入口，用于直接运行服务
# 参数说明     无
# 返回参数     无
# 使用示例     python main.py
# 备注信息     使用 uvicorn ASGI 服务器启动应用
#-------------------------------------------------------------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
