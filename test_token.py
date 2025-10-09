#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
API Token 测试工具
用于验证 Alice EVO Cloud API Token 是否有效
"""

import argparse
import sys
import requests


def test_token(token: str):
    """测试 API Token 是否有效"""
    
    print("🔍 测试 API Token...")
    print(f"Token: {token[:20]}...{token[-10:]}")
    print("="*60)
    
    # 测试不同的认证方式
    base_url = "https://app.alice.ws/cli/v1"
    
    # 方式1: Bearer 认证（原始token）
    print("\n1️⃣ 测试 Bearer 认证（原始token）...")
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.get(f"{base_url}/User/Info", headers=headers, timeout=10)
        print(f"   状态码: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == 200:
                print("   ✅ 认证成功！")
                user_data = data.get("data", {})
                print(f"\n   用户信息:")
                print(f"   - 用户名: {user_data.get('username')}")
                print(f"   - 邮箱: {user_data.get('email')}")
                print(f"   - 余额: {user_data.get('credit')} 积分")
                return True
            else:
                print(f"   ❌ 认证失败: {data.get('message')}")
        else:
            print(f"   ❌ HTTP {response.status_code}: {response.text[:200]}")
            
    except Exception as e:
        print(f"   ❌ 请求失败: {e}")
    
    # 方式2: 尝试 HTTP Basic 认证
    print("\n2️⃣ 测试 HTTP Basic 认证...")
    try:
        parts = token.split(":")
        if len(parts) == 2:
            client_id, client_secret = parts
            response = requests.get(
                f"{base_url}/User/Info",
                auth=(client_id, client_secret),
                timeout=10
            )
            print(f"   状态码: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == 200:
                    print("   ✅ 认证成功！")
                    return True
                else:
                    print(f"   ❌ 认证失败: {data.get('message')}")
            else:
                print(f"   ❌ HTTP {response.status_code}")
        else:
            print("   ⚠️  Token 格式不正确（应该是 client_id:secret）")
            
    except Exception as e:
        print(f"   ❌ 请求失败: {e}")
    
    print("\n" + "="*60)
    print("❌ 所有认证方式都失败了")
    print("\n可能的原因:")
    print("  1. Token 已过期或被撤销")
    print("  2. Token 不是从您的账户生成的")
    print("  3. 账户没有 API 访问权限")
    print("  4. Token 格式不正确")
    print("\n建议:")
    print("  1. 登录 Alice EVO Cloud 控制台")
    print("  2. 重新生成新的 API Token")
    print("  3. 确保账户有 API 访问权限")
    print("  4. 查看文档: GET_API_TOKEN.md")
    print("="*60)
    
    return False


def main():
    parser = argparse.ArgumentParser(
        description="测试 Alice EVO Cloud API Token 是否有效"
    )
    parser.add_argument(
        "--token",
        required=True,
        help="API Token (格式: client_id:secret)"
    )
    
    args = parser.parse_args()
    
    success = test_token(args.token)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
