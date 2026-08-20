import mysql.connector
import random
from datetime import datetime, timedelta


conn = mysql.connector.connect(
    host="localhost",
    user="root",        
    password="PASSWORD YAAD NA AARA ",  
    database="mind_mesh_db"
)
cursor = conn.cursor()

print("🧠 Neural-Link data generated ...")


countries = ['USA', 'Japan', 'Germany', 'India', 'South Korea', 'UK', 'Singapore']
models = ['Neural-X1', 'Cortex-Prime v2', 'Synapse-Link Pro', 'OmniMind-Alpha']
statuses = ['Optimal', 'Optimal', 'Optimal', 'Warning: High Temp', 'Critical: Sync Drop']

user_ids = [f"NX-{1000+i}" for i in range(5000)]
user_data = []

for uid in user_ids:
    codename = f"Agent_{random.randint(100, 999)}"
    country = random.choice(countries)
    model = random.choice(models)
    imp_date = (datetime.now() - timedelta(days=random.randint(30, 365))).strftime('%Y-%m-%d')
    user_data.append((uid, codename, country, model, imp_date))


cursor.executemany(
    "INSERT IGNORE INTO cyber_users (user_id, codename, country, cybernetic_model, implantation_date) VALUES (%s, %s, %s, %s, %s)",
    user_data
)
conn.commit()
print("✅ 5,000 CBN USER REGISTERED")


print("⚡ 2,50,000+ NTS RELEASE")

neural_logs = []
implant_data = []
base_time = datetime.now() - timedelta(days=5) 


for uid in user_ids:
  
    batt = random.randint(15, 100)
    temp = round(random.uniform(36.5, 41.5), 2)
    sync = round(random.uniform(75.0, 100.0), 2)
    status = 'Optimal'
    if temp > 40.0: status = 'Warning: High Temp'
    elif sync < 80.0: status = 'Critical: Sync Drop'
    implant_data.append((uid, batt, temp, sync, status))
    
  
    for j in range(52): 
        log_time = base_time + timedelta(minutes=j * random.randint(10, 15))
        
     
        alpha = round(random.uniform(8.0, 12.0), 2)
        beta = round(random.uniform(12.0, 30.0), 2)
        gamma = round(random.uniform(30.0, 50.0), 2)
        
      
        if random.random() > 0.95:
            cog_load = round(random.uniform(85.0, 100.0), 2)
            focus = round(random.uniform(10.0, 30.0), 2)
        else:
            cog_load = round(random.uniform(20.0, 70.0), 2)
            focus = round(random.uniform(60.0, 98.0), 2)
            
        neural_logs.append((uid, log_time.strftime('%Y-%m-%d %H:%M:%S'), alpha, beta, gamma, cog_load, focus))


cursor.executemany(
    "INSERT INTO neural_logs (user_id, timestamp, alpha_wave, beta_wave, gamma_wave, cognitive_load, focus_score) VALUES (%s, %s, %s, %s, %s, %s, %s)",
    neural_logs
)

cursor.executemany(
    "INSERT IGNORE INTO implant_health (user_id, battery_level, temperature_celsius, sync_rate_percent, hardware_status) VALUES (%s, %s, %s, %s, %s)",
    implant_data
)

conn.commit()
cursor.close()
conn.close()

print("🎉total  2,60,000+  SQL ")
