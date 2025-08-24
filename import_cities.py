# Fluxo Completo Passo a Passo:
# Prepara as ferramentas (importa bibliotecas)

# Configura o Django (diz onde estão as configurações)

# Abre o arquivo CSV de forma segura

# Lê cada linha convertendo em dicionário

# Para cada linha:

# Tenta converter os dados

# Adiciona na lista de espera

# A cada 1000, insere no banco

# Se der erro: Mostra qual linha falhou, mas continua

# No final: Insere as cidades restantes

# Mostra resultado: Total de cidades importadas

import csv
import os
import django


# 1. CONFIGURAÇÃO DO DJANGO
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')
django.setup()

from meteo.models import WorldCity

def check_database():
    """Verifica se a tabela existe"""
    try:
        # Tenta contar os registros (testa se a tabela existe)
        count = WorldCity.objects.count()
        print(f"✅ Tabela encontrada! Registros existentes: {count}")
        return True
    except Exception as e:
        print(f"❌ Tabela não encontrada: {e}")
        print("Execute primeiro: python manage.py migrate")
        return False


def import_cities(csv_file_path):

    if not check_database():
        return
    
    try:
    # 2. ABERTURA DO ARQUIVO CSV
        with open(csv_file_path, 'r', encoding='utf-8') as file:

            # 3. LEITURA DO CSV
            reader = csv.DictReader(file)
            cities_to_create = []

            for i, row in enumerate(reader, 1):
                try:
                    # 5. CONVERSÃO E TRATAMENTO DOS DADOS
                    city = WorldCity(
                        city=row['city'],
                        city_ascii=row['city_ascii'],
                        lat=float(row['lat']),
                        lng=float(row['lng']),
                        country=row['country'],
                        iso2=row['iso2'],
                        iso3=row['iso3'],
                        admin_name=row['admin_name'],
                        capital=row['capital'],
                        population=int(float(row['population'])) if row['population'] else 0,
                        id=int(float(row['id']))
                    )
                    cities_to_create.append(city)

                    # 6. INSERÇÃO EM LOTES (para performance)
                    if len(cities_to_create) >= 10:
                        WorldCity.objects.bulk_create(cities_to_create)
                        cities_to_create = []
                        print(f"✅ {i} linhas processadas")

                except Exception as e:
                    # 7. TRATAMENTO DE ERROS
                    print(f"❌ Erro na linha {i}: {e}")
                    print(f"   Dados: {row}")

            # 8. INSERÇÃO FINAL
            if cities_to_create:
                WorldCity.objects.bulk_create(cities_to_create)

            print(print(f"🎉 Importação concluída! Total: {i} cidades"))

    except FileNotFoundError:
        print("❌ Arquivo CSV não encontrado!")
    except Exception as e:
        print(f"❌ Erro geral: {e}")
    

if __name__ == '__main__':
    import_cities('worldcities.csv')