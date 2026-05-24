#!/usr/bin/env python3
"""
DeFi Yield Optimizer - Recommend optimal DeFi strategies based on risk tolerance
Analyzes current yields and suggests best allocation

BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9
"""
import json
import urllib.request
import sys
from datetime import datetime

def fetch_yields():
    """Fetch current yields from DefiLlama"""
    url = "https://yields.llama.fi/pools"
    req = urllib.request.Request(url, headers={'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=15) as response:
        data = json.loads(response.read())
        return data.get('data', [])[:50]

def analyze_risk(pool):
    """Analyze risk level of a pool"""
    risk_score = 0
    
    tvl = float(pool.get('tvlUsd', 0))
    if tvl > 100e6:
        risk_score += 0
    elif tvl > 10e6:
        risk_score += 1
    else:
        risk_score += 2
    
    apy = float(pool.get('apy', 0))
    if apy > 50:
        risk_score += 3
    elif apy > 20:
        risk_score += 2
    elif apy > 10:
        risk_score += 1
    
    chain = pool.get('chain', '')
    if chain in ['Ethereum', 'Arbitrum', 'Optimism']:
        risk_score += 0
    elif chain in ['Polygon', 'Avalanche', 'BNB']:
        risk_score += 1
    else:
        risk_score += 2
    
    if risk_score <= 2:
        return "LOW"
    elif risk_score <= 4:
        return "MEDIUM"
    else:
        return "HIGH"

def display_optimizer():
    """Display yield optimization recommendations"""
    print("=" * 70)
    print("DEFI YIELD OPTIMIZER")
    print(f"Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    try:
        pools = fetch_yields()
        
        low_risk = []
        medium_risk = []
        high_risk = []
        
        for pool in pools:
            if float(pool.get('apy', 0)) > 0:
                risk = analyze_risk(pool)
                if risk == "LOW":
                    low_risk.append(pool)
                elif risk == "MEDIUM":
                    medium_risk.append(pool)
                else:
                    high_risk.append(pool)
        
        low_risk.sort(key=lambda x: float(x.get('apy', 0)), reverse=True)
        medium_risk.sort(key=lambda x: float(x.get('apy', 0)), reverse=True)
        high_risk.sort(key=lambda x: float(x.get('apy', 0)), reverse=True)
        
        print(f"\n🟢 LOW RISK YIELDS (Safe, stable returns):")
        for pool in low_risk[:5]:
            name = pool.get('project', 'Unknown')
            apy = float(pool.get('apy', 0))
            tvl = float(pool.get('tvlUsd', 0))
            tvl_str = f"${tvl/1e9:,.2f}B" if tvl >= 1e9 else f"${tvl/1e6:,.1f}M" if tvl >= 1e6 else f"${tvl:,.0f}"
            print(f"  {name:<15} APY: {apy:>6.2f}% | TVL: {tvl_str}")
        
        print(f"\n🟡 MEDIUM RISK YIELDS (Moderate returns, moderate risk):")
        for pool in medium_risk[:5]:
            name = pool.get('project', 'Unknown')
            apy = float(pool.get('apy', 0))
            tvl = float(pool.get('tvlUsd', 0))
            tvl_str = f"${tvl/1e9:,.2f}B" if tvl >= 1e9 else f"${tvl/1e6:,.1f}M" if tvl >= 1e6 else f"${tvl:,.0f}"
            print(f"  {name:<15} APY: {apy:>6.2f}% | TVL: {tvl_str}")
        
        print(f"\n🔴 HIGH RISK YIELDS (High returns, high risk):")
        for pool in high_risk[:5]:
            name = pool.get('project', 'Unknown')
            apy = float(pool.get('apy', 0))
            tvl = float(pool.get('tvlUsd', 0))
            tvl_str = f"${tvl/1e9:,.2f}B" if tvl >= 1e9 else f"${tvl/1e6:,.1f}M" if tvl >= 1e6 else f"${tvl:,.0f}"
            print(f"  {name:<15} APY: {apy:>6.2f}% | TVL: {tvl_str}")
        
    except Exception as e:
        print(f"Error: {e}")
    
    print(f"\nBTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9")

def main():
    display_optimizer()

if __name__ == "__main__":
    main()
