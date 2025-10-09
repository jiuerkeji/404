#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Alice EVO Cloud API 管理脚本
用于管理Alice EVO Cloud服务器实例
"""

import argparse
import json
import sys
import time
from typing import Optional, Dict, List
import requests
from datetime import datetime


class AliceEVOManager:
    """Alice EVO Cloud API管理器"""
    
    def __init__(self, api_token: str):
        """
        初始化管理器
        
        Args:
            api_token: API令牌，格式为 "client_id:secret"
        """
        self.base_url = "https://app.alice.ws/cli/v1"
        self.api_token = api_token
        self.headers = {
            "Authorization": f"Bearer {api_token}",
            "Content-Type": "application/json"
        }
    
    def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None) -> Dict:
        """
        发送HTTP请求
        
        Args:
            method: HTTP方法 (GET, POST, DELETE等)
            endpoint: API端点
            data: 请求数据
            
        Returns:
            API响应的JSON数据
        """
        url = f"{self.base_url}/{endpoint}"
        
        try:
            if method.upper() == "GET":
                response = requests.get(url, headers=self.headers, timeout=30)
            elif method.upper() == "POST":
                response = requests.post(url, headers=self.headers, data=data, timeout=30)
            elif method.upper() == "DELETE":
                response = requests.delete(url, headers=self.headers, data=data, timeout=30)
            else:
                raise ValueError(f"不支持的HTTP方法: {method}")
            
            response.raise_for_status()
            return response.json()
            
        except requests.exceptions.RequestException as e:
            print(f"❌ 请求失败: {e}")
            if hasattr(e, 'response') and e.response is not None:
                try:
                    error_data = e.response.json()
                    print(f"错误详情: {json.dumps(error_data, indent=2, ensure_ascii=False)}")
                except:
                    print(f"响应内容: {e.response.text}")
            sys.exit(1)
    
    def get_user_info(self) -> Dict:
        """获取用户信息"""
        return self._make_request("GET", "User/Info")
    
    def list_instances(self) -> List[Dict]:
        """列出所有实例"""
        result = self._make_request("GET", "Evo/Instance")
        return result.get("data", [])
    
    def get_products(self) -> List[Dict]:
        """获取可用的产品计划列表"""
        result = self._make_request("GET", "Evo/Product")
        return result.get("data", [])
    
    def get_os_list(self) -> List[Dict]:
        """获取可用的操作系统列表"""
        result = self._make_request("GET", "Evo/OS")
        return result.get("data", [])
    
    def get_regions(self) -> List[Dict]:
        """获取可用的区域列表"""
        result = self._make_request("GET", "Evo/Region")
        return result.get("data", [])
    
    def create_instance(self, product_id: int, os_id: int, time_hours: int = 1, 
                       ssh_key: Optional[str] = None) -> Dict:
        """
        创建新实例
        
        Args:
            product_id: 产品计划ID
            os_id: 操作系统ID
            time_hours: 运行时长(小时)
            ssh_key: SSH密钥ID (可选)
            
        Returns:
            创建结果
        """
        data = {
            "product_id": str(product_id),
            "os_id": str(os_id),
            "time": str(time_hours)
        }
        
        if ssh_key:
            data["sshKey"] = ssh_key
        
        return self._make_request("POST", "Evo/Deploy", data)
    
    def destroy_instance(self, instance_uid: str) -> Dict:
        """
        销毁实例
        
        Args:
            instance_uid: 实例UID
            
        Returns:
            销毁结果
        """
        data = {"uid": instance_uid}
        return self._make_request("DELETE", "Evo/Destroy", data)
    
    def get_instance_by_id(self, instance_id: int) -> Optional[Dict]:
        """
        根据ID获取实例信息
        
        Args:
            instance_id: 实例ID
            
        Returns:
            实例信息或None
        """
        instances = self.list_instances()
        for instance in instances:
            if instance.get("id") == instance_id:
                return instance
        return None
    
    def get_instance_by_uid(self, instance_uid: str) -> Optional[Dict]:
        """
        根据UID获取实例信息
        
        Args:
            instance_uid: 实例UID
            
        Returns:
            实例信息或None
        """
        instances = self.list_instances()
        for instance in instances:
            if instance.get("uid") == instance_uid:
                return instance
        return None
    
    def wait_for_instance(self, instance_uid: str, timeout: int = 300) -> Optional[Dict]:
        """
        等待实例创建完成
        
        Args:
            instance_uid: 实例UID
            timeout: 超时时间(秒)
            
        Returns:
            实例信息或None
        """
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            instance = self.get_instance_by_uid(instance_uid)
            if instance and instance.get("status") == "active":
                return instance
            
            print("⏳ 等待实例创建中...", end="\r")
            time.sleep(5)
        
        print("\n❌ 等待实例超时")
        return None


def format_instance_info(instance: Dict) -> str:
    """格式化实例信息显示"""
    info = f"""
{'='*60}
实例信息
{'='*60}
ID:           {instance.get('id')}
UID:          {instance.get('uid')}
主机名:       {instance.get('hostname')}
IPv4:         {instance.get('ipv4')}
IPv6:         {instance.get('ipv6')}
用户名:       {instance.get('user')}
密码:         {instance.get('password')}
状态:         {instance.get('status')}
计划:         {instance.get('plan')}
区域:         {instance.get('region')}
操作系统:     {instance.get('os')}
CPU:          {instance.get('cpu')} 核 ({instance.get('cpu_name')})
内存:         {instance.get('memory')} MB
磁盘:         {instance.get('disk')} GB ({instance.get('disk_type')})
带宽:         {instance.get('show_speed')}
创建时间:     {instance.get('creation_at')}
过期时间:     {instance.get('expiration_at')}
{'='*60}
"""
    return info


def cmd_user_info(manager: AliceEVOManager, args):
    """显示用户信息"""
    print("📊 获取用户信息...")
    result = manager.get_user_info()
    
    if result.get("status") == 200:
        data = result.get("data", {})
        print(f"""
{'='*60}
用户信息
{'='*60}
用户名:       {data.get('username')}
邮箱:         {data.get('email')}
余额:         {data.get('credit')} 积分
市场余额:     {data.get('market_credit')} 积分
总消费:       {data.get('total_spent')} 积分
最大实例数:   {data.get('max_instances')}
注册日期:     {data.get('register_date')}
最后登录:     {data.get('lastlogin_date')}
{'='*60}
""")
    else:
        print(f"❌ 获取用户信息失败: {result.get('message')}")


def cmd_list_instances(manager: AliceEVOManager, args):
    """列出所有实例"""
    print("📋 获取实例列表...")
    instances = manager.list_instances()
    
    if not instances:
        print("暂无实例")
        return
    
    print(f"\n找到 {len(instances)} 个实例:\n")
    for instance in instances:
        print(format_instance_info(instance))


def cmd_get_instance(manager: AliceEVOManager, args):
    """获取指定实例信息"""
    if args.uid:
        instance = manager.get_instance_by_uid(args.uid)
    elif args.id:
        instance = manager.get_instance_by_id(args.id)
    else:
        print("❌ 请指定实例UID或ID")
        return
    
    if instance:
        print(format_instance_info(instance))
    else:
        print("❌ 未找到指定的实例")


def cmd_create_instance(manager: AliceEVOManager, args):
    """创建新实例"""
    print("🚀 创建新实例...")
    
    # 如果未指定产品ID，显示可用产品列表
    if args.product_id is None:
        print("\n可用产品列表:")
        products = manager.get_products()
        for product in products:
            print(f"  ID: {product.get('id'):3d} - {product.get('name'):30s} - "
                  f"CPU: {product.get('cpu')}核, 内存: {product.get('memory')}MB, "
                  f"磁盘: {product.get('disk')}GB, 区域: {product.get('region')}")
        print("\n请使用 --product-id 参数指定产品ID")
        return
    
    # 如果未指定操作系统ID，显示可用操作系统列表
    if args.os_id is None:
        print("\n可用操作系统列表:")
        os_list = manager.get_os_list()
        for os in os_list:
            print(f"  ID: {os.get('id'):3d} - {os.get('group'):15s} - {os.get('name')}")
        print("\n请使用 --os-id 参数指定操作系统ID")
        return
    
    # 创建实例
    result = manager.create_instance(
        product_id=args.product_id,
        os_id=args.os_id,
        time_hours=args.hours,
        ssh_key=args.ssh_key
    )
    
    if result.get("status") == 200:
        print("✅ 实例创建请求已提交")
        instance_data = result.get("data", {})
        instance_uid = instance_data.get("uid")
        
        if instance_uid and args.wait:
            print(f"\n等待实例 {instance_uid} 创建完成...")
            instance = manager.wait_for_instance(instance_uid)
            if instance:
                print("\n✅ 实例创建成功!")
                print(format_instance_info(instance))
        else:
            print(f"\n实例UID: {instance_uid}")
            print(f"提示: 使用 'python3 {sys.argv[0]} get --uid {instance_uid}' 查看实例详情")
    else:
        print(f"❌ 创建实例失败: {result.get('message')}")
        if result.get('data'):
            print(f"详细信息: {json.dumps(result.get('data'), indent=2, ensure_ascii=False)}")


def cmd_destroy_instance(manager: AliceEVOManager, args):
    """销毁实例"""
    if not args.uid:
        print("❌ 请指定要销毁的实例UID (使用 --uid 参数)")
        return
    
    # 先获取实例信息
    instance = manager.get_instance_by_uid(args.uid)
    if not instance:
        print(f"❌ 未找到UID为 {args.uid} 的实例")
        return
    
    # 确认销毁
    if not args.force:
        print(f"\n警告: 即将销毁实例:")
        print(f"  UID:      {instance.get('uid')}")
        print(f"  主机名:   {instance.get('hostname')}")
        print(f"  IPv4:     {instance.get('ipv4')}")
        print(f"  计划:     {instance.get('plan')}")
        
        confirm = input("\n确认销毁? (yes/no): ")
        if confirm.lower() not in ['yes', 'y']:
            print("❌ 已取消")
            return
    
    print(f"\n🗑️  销毁实例 {args.uid}...")
    result = manager.destroy_instance(args.uid)
    
    if result.get("status") == 200:
        print("✅ 实例已成功销毁")
    else:
        print(f"❌ 销毁实例失败: {result.get('message')}")


def cmd_list_products(manager: AliceEVOManager, args):
    """列出所有可用产品"""
    print("📦 获取产品列表...")
    products = manager.get_products()
    
    print(f"\n找到 {len(products)} 个可用产品:\n")
    print(f"{'ID':<5} {'名称':<35} {'CPU':<8} {'内存':<10} {'磁盘':<10} {'区域':<20}")
    print("="*100)
    
    for product in products:
        print(f"{product.get('id'):<5} {product.get('name'):<35} "
              f"{product.get('cpu')}核{'':<5} {product.get('memory')}MB{'':<5} "
              f"{product.get('disk')}GB{'':<5} {product.get('region'):<20}")


def cmd_list_os(manager: AliceEVOManager, args):
    """列出所有可用操作系统"""
    print("💿 获取操作系统列表...")
    os_list = manager.get_os_list()
    
    print(f"\n找到 {len(os_list)} 个可用操作系统:\n")
    print(f"{'ID':<5} {'组':<20} {'名称':<50}")
    print("="*80)
    
    for os in os_list:
        print(f"{os.get('id'):<5} {os.get('group'):<20} {os.get('name'):<50}")


def cmd_list_regions(manager: AliceEVOManager, args):
    """列出所有可用区域"""
    print("🌍 获取区域列表...")
    regions = manager.get_regions()
    
    print(f"\n找到 {len(regions)} 个可用区域:\n")
    print(f"{'ID':<5} {'名称':<30} {'代码':<10}")
    print("="*50)
    
    for region in regions:
        print(f"{region.get('id'):<5} {region.get('name'):<30} {region.get('code'):<10}")


def cmd_quick_create(manager: AliceEVOManager, args):
    """快速创建服务器并显示连接信息"""
    print("🚀 快速创建服务器...")
    
    # 使用默认配置或用户指定的配置
    product_id = args.product_id or 38  # 默认使用 SLC.Evo.Micro
    os_id = args.os_id or 1  # 默认使用 Debian 12
    hours = args.hours or 1
    
    print(f"配置: 产品ID={product_id}, 操作系统ID={os_id}, 时长={hours}小时")
    
    # 创建实例
    result = manager.create_instance(
        product_id=product_id,
        os_id=os_id,
        time_hours=hours,
        ssh_key=args.ssh_key
    )
    
    if result.get("status") != 200:
        print(f"❌ 创建实例失败: {result.get('message')}")
        return
    
    instance_data = result.get("data", {})
    instance_uid = instance_data.get("uid")
    print(f"✅ 实例创建请求已提交, UID: {instance_uid}")
    
    # 等待实例创建完成
    print("\n⏳ 等待实例创建完成...")
    instance = manager.wait_for_instance(instance_uid, timeout=300)
    
    if not instance:
        print("❌ 实例创建超时，请稍后使用 list 命令查看")
        return
    
    # 显示连接信息
    print("\n" + "="*60)
    print("🎉 服务器创建成功！")
    print("="*60)
    print(f"\n🔌 SSH连接信息:")
    print(f"   ssh {instance.get('user')}@{instance.get('ipv4')}")
    print(f"\n🔑 登录密码:")
    print(f"   {instance.get('password')}")
    print(f"\n📊 服务器信息:")
    print(f"   主机名: {instance.get('hostname')}")
    print(f"   IPv4:   {instance.get('ipv4')}")
    print(f"   IPv6:   {instance.get('ipv6')}")
    print(f"   配置:   {instance.get('cpu')}核 / {instance.get('memory')}MB / {instance.get('disk')}GB")
    print(f"   系统:   {instance.get('os')}")
    print(f"   区域:   {instance.get('region')}")
    print(f"   过期:   {instance.get('expiration_at')}")
    print(f"\n💡 提示: 复制上面的SSH命令和密码即可连接到服务器")
    print("="*60)


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="Alice EVO Cloud API 管理工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 显示用户信息
  %(prog)s --token "cli_xxx:xxx" user-info
  
  # 列出所有实例
  %(prog)s --token "cli_xxx:xxx" list
  
  # 快速创建服务器 (使用默认配置)
  %(prog)s --token "cli_xxx:xxx" quick-create
  
  # 创建指定配置的服务器
  %(prog)s --token "cli_xxx:xxx" create --product-id 38 --os-id 1 --hours 24
  
  # 获取指定实例信息
  %(prog)s --token "cli_xxx:xxx" get --uid xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
  
  # 销毁实例
  %(prog)s --token "cli_xxx:xxx" destroy --uid xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
  
  # 列出可用产品
  %(prog)s --token "cli_xxx:xxx" list-products
  
  # 列出可用操作系统
  %(prog)s --token "cli_xxx:xxx" list-os
        """
    )
    
    parser.add_argument(
        "--token",
        required=True,
        help="API令牌 (格式: client_id:secret)"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="命令")
    
    # user-info 命令
    parser_user = subparsers.add_parser("user-info", help="显示用户信息")
    
    # list 命令
    parser_list = subparsers.add_parser("list", help="列出所有实例")
    
    # get 命令
    parser_get = subparsers.add_parser("get", help="获取指定实例信息")
    parser_get.add_argument("--uid", help="实例UID")
    parser_get.add_argument("--id", type=int, help="实例ID")
    
    # create 命令
    parser_create = subparsers.add_parser("create", help="创建新实例")
    parser_create.add_argument("--product-id", type=int, help="产品计划ID")
    parser_create.add_argument("--os-id", type=int, help="操作系统ID")
    parser_create.add_argument("--hours", type=int, default=1, help="运行时长(小时), 默认1小时")
    parser_create.add_argument("--ssh-key", help="SSH密钥ID (可选)")
    parser_create.add_argument("--wait", action="store_true", help="等待实例创建完成")
    
    # quick-create 命令
    parser_quick = subparsers.add_parser("quick-create", help="快速创建服务器 (使用默认配置)")
    parser_quick.add_argument("--product-id", type=int, help="产品计划ID (默认: 38)")
    parser_quick.add_argument("--os-id", type=int, help="操作系统ID (默认: 1 - Debian 12)")
    parser_quick.add_argument("--hours", type=int, help="运行时长(小时, 默认: 1)")
    parser_quick.add_argument("--ssh-key", help="SSH密钥ID (可选)")
    
    # destroy 命令
    parser_destroy = subparsers.add_parser("destroy", help="销毁实例")
    parser_destroy.add_argument("--uid", required=True, help="实例UID")
    parser_destroy.add_argument("--force", action="store_true", help="强制销毁，不提示确认")
    
    # list-products 命令
    parser_products = subparsers.add_parser("list-products", help="列出所有可用产品")
    
    # list-os 命令
    parser_os = subparsers.add_parser("list-os", help="列出所有可用操作系统")
    
    # list-regions 命令
    parser_regions = subparsers.add_parser("list-regions", help="列出所有可用区域")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # 创建管理器实例
    manager = AliceEVOManager(args.token)
    
    # 执行命令
    commands = {
        "user-info": cmd_user_info,
        "list": cmd_list_instances,
        "get": cmd_get_instance,
        "create": cmd_create_instance,
        "quick-create": cmd_quick_create,
        "destroy": cmd_destroy_instance,
        "list-products": cmd_list_products,
        "list-os": cmd_list_os,
        "list-regions": cmd_list_regions,
    }
    
    if args.command in commands:
        commands[args.command](manager, args)
    else:
        print(f"❌ 未知命令: {args.command}")
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
