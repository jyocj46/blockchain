import requests
import pandas as pd
import time

API_KEY = "R8N3JQGUTRZBHK5MYMP1GNAKVFEU8DIZD5" 

WALLET_ADDRESSES = [
    "0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2", 
    "0xdAC17F958D2ee523a2206206994597C13D831ec7", 
    "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48", 
    
    "0x742d35Cc6634C0532925a3b844Bc454e4438f44e", 
    "0x4838B106FCe9647Bdf1E7877BF73cE8B0BAD5f97", 
    "0x503828976D22510aad0201ac7EC88293211D23Da", 
    "0xAb5801a7D398351b8bE11C439e05C5B3259aeC9B", 
    "0xBE0eB53F46cd790Cd13851d5EFf43D12404d33E8", 
    "0x28C6c06298d514Db089934071355E5743bf21d60", 
    "0x6B175474E89094C44Da98b954EedeAC495271d0F", 
    "0x66c57bF505A85A74609D2C83E94Aabb26d691E1F", 
    "0x7a250d5630B4cF539739dF2C5dAcb4c659F2488D", 
    "0x06012c8cf97BEaD5deAe237070F9587f8E7A266d", 
    "0x95222290DD7278Aa3Ddd389Cc1E1d165CC4BAfe5", 
    "0xdFd5293D8e347dFe59E90EFD55b2956a1343963d"  
]

TARGET_TRANSACTIONS = 100000
BASE_URL = "https://api.etherscan.io/v2/api"

def get_ethereum_transactions(api_key, wallet_list, target_count):
    all_transactions = []
    
    print(f"🚀 Iniciando la extracción. Objetivo: {target_count} transacciones.")
    
    
    for wallet_address in wallet_list:
        if len(all_transactions) >= target_count:
            print("Objetivo de transacciones alcanzado.")
            break

        print(f"\nConsultando wallet: {wallet_address}...")
        
        # Para cada wallet, solo pedimos la primera página (máximo 10,000 registros)
        params = {
            "chainid": 1,
            "module": "account",
            "action": "txlist",
            "address": wallet_address,
            "page": 1,
            "offset": 10000, # Pedimos el máximo permitido
            "sort": "desc",
            "apikey": api_key
        }

        response = requests.get(BASE_URL, params=params)
        
        if response.status_code == 200:
            data = response.json()
            if data['status'] == '1':
                new_transactions = data['result']
                all_transactions.extend(new_transactions)
                print(f"✔️ Se obtuvieron {len(new_transactions)} transacciones. Total acumulado: {len(all_transactions)}")
            else:
                print(f"❌ API no devolvió datos para esta wallet. Mensaje: {data.get('message')}")
        else:
            print(f"❌ Error en la petición HTTP: {response.status_code}")
            
        time.sleep(0.25) # Pausa para respetar el límite de la API

    print(f"\n✅ Extracción finalizada. Total de transacciones obtenidas: {len(all_transactions)}")
    return all_transactions


raw_transactions = get_ethereum_transactions(API_KEY, WALLET_ADDRESSES, TARGET_TRANSACTIONS)

if raw_transactions:
    df = pd.DataFrame(raw_transactions)
    print("\n📊 Datos crudos cargados en el DataFrame.")
    print("✨ Procesando y limpiando los datos...")

   
    df['value_eth'] = df['value'].astype(float) / 10**18
    
    df['timeStamp_utc'] = pd.to_datetime(df['timeStamp'], unit='s')
    
    columns_of_interest = {
        'hash': 'tx_hash', 'blockNumber': 'block_number', 'timeStamp_utc': 'datetime_utc',
        'from': 'sender_address', 'to': 'receiver_address', 'value_eth': 'value_eth',
        'gasUsed': 'gas_used', 'gasPrice': 'gas_price_wei'
    }
    df_clean = df[columns_of_interest.keys()].rename(columns=columns_of_interest)  
   
    df_clean['gas_used'] = pd.to_numeric(df_clean['gas_used'])
    df_clean['gas_price_wei'] = pd.to_numeric(df_clean['gas_price_wei'])

    file_name = f'ethereum_transactions_dataset.csv'
    df_clean.to_csv(file_name, index=False, encoding='utf-8')
    
    print(f"\n✔️ ¡ÉXITO TOTAL! Se ha creado el archivo '{file_name}' con {len(df_clean)} registros.")
    print("El dataset está listo para ser importado en Power BI.")
else:
    print("\nNo se obtuvieron datos. Revisa tu API Key.")