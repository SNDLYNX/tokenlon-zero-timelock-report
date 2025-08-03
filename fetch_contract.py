#!/usr/bin/env python3
import requests
from bs4 import BeautifulSoup
import re
import time

url = "https://etherscan.io/address/0x03f34bE1BF910116595dB1b11E9d1B2cA5D59659#code"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

print("Fetching contract from Etherscan...")
response = requests.get(url, headers=headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Find the contract source code pre element
    pre_element = soup.find('pre', {'id': 'editor'})
    
    if pre_element:
        # Extract the text content
        contract_code = pre_element.get_text()
        
        # Save to file
        with open('Tokenlon.sol', 'w') as f:
            f.write(contract_code)
        
        print("Contract saved to Tokenlon.sol")
        print(f"Contract size: {len(contract_code)} characters")
    else:
        print("Could not find contract source code in the page")
else:
    print(f"Failed to fetch page: {response.status_code}")