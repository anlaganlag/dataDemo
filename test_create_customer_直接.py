#!/usr/bin/env python3
"""
直接测试创建Customer，打印完整错误
"""
import asyncio
import traceback
from app.lean_connect import LeanBankConnector


async def test():
    connector = LeanBankConnector()
    try:
        result = await connector.create_customer("test_user")
        print("✅ 成功:", result)
    except Exception as e:
        print("❌ 错误:", e)
        traceback.print_exc()
    finally:
        await connector.close()


if __name__ == "__main__":
    asyncio.run(test())
