import pandas as pd


def df_mean_prices(df_laptop, values):
    """
    Hitung harga rata-rata untuk setiap kategori
    """
    df = df_laptop[values].value_counts()
    index = df.index
    list_mean = []

    for i in range(len(index)):
        value_mean = round(
            df_laptop[df_laptop[values] == index[i]]["Price_euros"].mean(), 2
        )
        list_mean.append(value_mean)

    list_index = list(index)
    df_final = pd.DataFrame(
        list(zip(list_index, list_mean)), columns=[values, "Price_mean"]
    )
    df_final = df_final.sort_values("Price_mean")
    return df_final
