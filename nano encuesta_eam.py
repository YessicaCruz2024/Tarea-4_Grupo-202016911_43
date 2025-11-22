import happybase
import pandas as pd

try:
    # Conexión con HBase
    connection = happybase.Connection('localhost')
    print(" Conexión establecida con HBase")

    # Definición de la tabla y familias de columnas
    table_name = 'contratos_publicos'
    families = {
        'entidad': dict(),
        'proveedor': dict(),
        'contrato': dict()
    }

    # Eliminar la tabla si ya existe
    if table_name.encode() in connection.tables():
        print(f" Eliminando tabla existente - {table_name}")
        connection.delete_table(table_name, disable=True)

    # Crear la tabla
    connection.create_table(table_name, families)
    table = connection.table(table_name)
    print("Tabla 'contratos_publicos' creada")

    # Leer archivo CSV y limpiar datos vacíos
    df = pd.read_csv('encuesta_eam.csv')
    df = df.fillna('')

    # Insertar registros en HBase
    for i, row in df.head(100).iterrows():
        row_key = f'contrato_{i}'.encode()
        data = {
            b'entidad:nombre': str(row.get('Nombre Entidad', '')).encode(),
            b'entidad:ciudad': str(row.get('Ciudad', '')).encode(),
            b'proveedor:nombre': str(row.get('Proveedor Adjudicado', '')).encode(),
            b'contrato:valor': str(row.get('Valor del Contrato', '')).encode(),
            b'contrato:objeto': str(row.get('Objeto del Contrato', '')).encode()
        }
        table.put(row_key, data)

    print(" Datos cargados exitosamente en 'contratos_publicos'")

    # Visualizar los primeros 5 registros
    print("\n=== Primeros 5 registros cargados ===")
    count = 0
    for key, data in table.scan():
        if count < 5:
            print(f"\nID: {key.decode()}")
            print(f"Entidad: {data.get(b'entidad:nombre', b'N/A').decode()}")
            print(f"Ciudad: {data.get(b'entidad:ciudad', b'N/A').decode()}")
            print(f"Proveedor: {data.get(b'proveedor:nombre', b'N/A').decode()}")
            print(f"Valor: {data.get(b'contrato:valor', b'N/A').decode()}")
            print(f"Objeto: {data.get(b'contrato:objeto', b'N/A').decode()}")
            count += 1

except Exception as e:
    print(f"Error: {str(e)}")

finally:
    connection.close()
