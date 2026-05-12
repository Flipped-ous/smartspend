# SQLAlchemy ORM 核心模块，用于数据库操作
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text, ForeignKey
# 声明基类，用于定义数据库模型
from sqlalchemy.ext.declarative import declarative_base
# 会话管理和关系配置
from sqlalchemy.orm import sessionmaker, relationship
# 日期时间模块
from datetime import datetime
# 导入配置文件获取数据库连接字符串
from config import DATABASE_URL

# 数据库连接引擎（SQLite 默认，用于开发环境）
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
# 创建会话工厂类
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# 创建声明基类，所有模型需继承此类
Base = declarative_base()

#-------------------------------------------------------------------------------------------------------------------
# 结构体简介   用户数据模型
# 结构体详情   存储用户基本信息，每个用户可拥有多条账单记录
# 成员说明     
#   - id: 用户唯一标识符（主键）
#   - email: 用户邮箱地址（唯一索引，用于登录和识别）
#   - name: 用户姓名
#   - created_at: 账户创建时间（自动记录）
#   - bills: 关联的账单列表（反向关系）
#-------------------------------------------------------------------------------------------------------------------
class User(Base):
    __tablename__ = "users"  # 数据库表名
    
    id = Column(Integer, primary_key=True, index=True)  # 主键，自增
    email = Column(String, unique=True, index=True)      # 唯一索引的邮箱字段
    name = Column(String)                                # 用户姓名
    created_at = Column(DateTime, default=datetime.utcnow)  # 创建时间，默认当前时间
    
    bills = relationship("Bill", back_populates="user")  # 与 Bill 表的反向关系

#-------------------------------------------------------------------------------------------------------------------
# 结构体简介   账单/消费记录数据模型
# 结构体详情   存储用户每一笔消费记录，包含金额、描述、分类等信息
# 成员说明     
#   - id: 账单唯一标识符（主键）
#   - user_id: 关联用户ID（外键）
#   - date: 消费日期
#   - description: 消费描述/商品说明
#   - amount: 消费金额（正数表示支出）
#   - category: 消费类别（AI 分类结果）
#   - source: 数据来源（手动导入/CSV/支付宝等）
#   - created_at: 记录创建时间
#-------------------------------------------------------------------------------------------------------------------
class Bill(Base):
    __tablename__ = "bills"  # 数据库表名
    
    id = Column(Integer, primary_key=True, index=True)   # 主键，自增
    user_id = Column(Integer, ForeignKey("users.id"))     # 外键，关联用户表
    date = Column(DateTime)                               # 消费日期
    description = Column(Text)                            # 消费描述/商品说明
    amount = Column(Float)                                # 消费金额
    category = Column(String, nullable=True)              # AI 分类结果，允许为空
    source = Column(String)                              # 数据来源
    created_at = Column(DateTime, default=datetime.utcnow)  # 记录创建时间
    
    user = relationship("User", back_populates="bills")  # 与 User 表的关系

#-------------------------------------------------------------------------------------------------------------------
# 结构体简介   月度消费报告数据模型
# 结构体详情   存储 AI 生成的月度消费分析报告
# 成员说明     
#   - id: 报告唯一标识符（主键）
#   - user_id: 关联用户ID（外键）
#   - year_month: 报告所属年月（如 2026-04）
#   - total_amount: 该月总消费金额
#   - summary: AI 生成的月度消费总结
#   - insights: AI 提供的问题和建议
#   - created_at: 报告生成时间
#-------------------------------------------------------------------------------------------------------------------
class MonthlyReport(Base):
    __tablename__ = "monthly_reports"  # 数据库表名
    
    id = Column(Integer, primary_key=True, index=True)    # 主键，自增
    user_id = Column(Integer, ForeignKey("users.id"))     # 外键，关联用户表
    year_month = Column(String)                           # 年月字符串（如 2026-04）
    total_amount = Column(Float)                         # 该月总消费金额
    summary = Column(Text)                               # AI 生成的月度总结
    insights = Column(Text)                              # AI 提供的问题诊断和建议
    created_at = Column(DateTime, default=datetime.utcnow)  # 报告生成时间

# 创建所有表（首次运行时创建数据库结构）
Base.metadata.create_all(bind=engine)

#-------------------------------------------------------------------------------------------------------------------
# 函数简介     获取数据库会话
# 参数说明     无（通过 yield 实现上下文管理）
# 返回参数     Session - 数据库会话对象
# 使用示例     db = Depends(get_db)
# 备注信息     使用生成器模式管理会话，确保使用后正确关闭
#-------------------------------------------------------------------------------------------------------------------
def get_db():
    db = SessionLocal()  # 创建新的数据库会话
    try:
        yield db  # 提供会话给路由处理函数
    finally:
        db.close()  # 请求结束后关闭会话，释放资源
