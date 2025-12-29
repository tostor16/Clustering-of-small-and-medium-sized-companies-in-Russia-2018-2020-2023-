import pandas as pd

target_years = [2018, 2020, 2023]

# Читаем файл с правильным разделителем
chunk_size = 100000
csv_reader = pd.read_csv(
    'panel.csv',
    chunksize=chunk_size,
    low_memory=False,
    sep=';',  # разделитель точка с запятой
    quotechar='"',  # кавычки для строк
    on_bad_lines='skip',  # пропускать проблемные строки
    encoding='utf-8-sig'  # может быть UTF-8 с BOM
)

data_by_year = {year: [] for year in target_years}

for i, chunk in enumerate(csv_reader):
    print(f"Обрабатываю чанк {i+1}...")

    # Проверяем, что столбец year существует
    if 'year' in chunk.columns:
        for year in target_years:
            filtered_chunk = chunk[chunk['year'] == year]
            if not filtered_chunk.empty:
                data_by_year[year].append(filtered_chunk)
    else:
        print(f"Предупреждение: в чанке {i+1} нет столбца 'year'")
        print(f"Столбцы в чанке: {chunk.columns.tolist()}")

# Сохраняем результаты
for year, chunks in data_by_year.items():
    if chunks:
        result_df = pd.concat(chunks, ignore_index=True)
        result_df.to_csv(f'panel_{year}.csv', index=False, sep=';')
        print(f'Сохранено {len(result_df)} строк за {year} год.')

print("Готово!")