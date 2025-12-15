import pandas as pd
import streamlit as st


@st.cache_data
def load_and_process_data(file_path):
    """
    Load dan proses data laptop dari CSV
    """
    try:
        df_laptop = pd.read_csv(file_path, encoding="latin-1")
    except FileNotFoundError:
        st.error(f"File tidak ditemukan: {file_path}")
        return None
    except Exception as e:
        st.error(f"Error saat memuat data: {str(e)}")
        return None

    # Fungsi pemrosesan
    def ghz(ghzs):
        last_value = ghzs.split()[-1]
        string_format = "".join(last_value)
        split_ghz = string_format.split("GHz")[0]
        return split_ghz

    def weight(weights):
        kgs = weights.split("kg")
        return kgs[0]

    def GB(gigas):
        split_gb = gigas.split("GB")[0]
        return split_gb

    def MemoryGB(memory):
        if "TB" in memory[0:7]:
            number = memory.split("TB")
            number = float(number[0])
            return number * 1000
        else:
            number = memory.split("GB")
            return number[0]

    def MemoryType(Memory):
        if "+" in Memory:
            if "GB" in Memory:
                TypeM = Memory.split("GB ")
                string_again = "".join(TypeM[1])
                loc_more = string_again.find("+")
                return string_again[0 : loc_more - 1]
            elif "TB" in Memory:
                TypeM = Memory.split("TB ")
                string_again = "".join(TypeM[1])
                loc_more = string_again.find("+")
                return string_again[0 : loc_more - 1]
        else:
            if "GB" in Memory:
                TypeM = Memory.split("GB ")
                return TypeM[1]
            elif "TB" in Memory:
                TypeM = Memory.split("TB ")
                return TypeM[1]

    def ExtraMemory(extra):
        if "+" in extra:
            sum_split = extra.split("+")
            extra_string = "".join(sum_split[1])
            if "TB" in extra_string:
                number = extra_string.split("TB")
                number = float(number[0])
                return number * 1000
            else:
                number = extra_string.split("GB ")
                return number[0][-3:]
        else:
            return 0

    def TypeExtraGB(Extra):
        if "+" in Extra:
            sum_split = Extra.split("+")
            memory_final = "".join(sum_split[1])
            if "GB" in memory_final:
                TypeM = memory_final.split("GB ")
                return TypeM[1]
            elif "TB" in memory_final:
                TypeM = memory_final.split("TB ")
                return TypeM[1]
        else:
            return 0

    def cpu(cpus):
        cpus1 = cpus.split()
        if "Intel Core i" in cpus:
            return cpus1[2]
        elif "AMD A" in cpus:
            barra = " ".join(cpus1)
            barra = barra.find("-")
            return cpus1[1][0 : barra - 4]
        elif "AMD E-Series" in cpus:
            return "E-Series"
        elif "Intel Celeron" in cpus or "Intel Pentium" in cpus:
            celeron = " ".join(cpus1[1:3])
            return celeron
        elif "Intel Core M" in cpus:
            if "Intel Core M M" in cpus or "Intel Core M m":
                return cpus1[1] + " " + cpus1[3][0:2]
            else:
                return "Core M"
        elif "Samsung" in cpus:
            return "Samsung"
        elif "Intel Atom" in cpus or "Intel Xeon" in cpus:
            if "Intel Atom X" in cpus or "Intel Xeon" in cpus:
                return cpus1[1] + " " + cpus1[2][0:2]
            else:
                return "Atom z"
        elif "AMD R" in cpus:
            return "Ryzen"
        elif "AMD FX" in cpus:
            return "FX"
        else:
            return 0

    def cpu_(cpus):
        cpus_ = cpus.split()
        return cpus_[0]

    # Terapkan transformasi
    df_laptop["Touchscreen"] = df_laptop["ScreenResolution"].apply(
        lambda x: 1 if "Touchscreen" in x else 0
    )
    df_laptop["HD"] = df_laptop["ScreenResolution"].apply(
        lambda x: 1 if "HD" in x else 0
    )
    df_laptop["GHZ"] = df_laptop["Cpu"].apply(ghz).astype(float)
    df_laptop["Weight_kg"] = df_laptop["Weight"].apply(weight).astype(float)
    df_laptop["Ram"] = df_laptop["Ram"].apply(GB).astype(int)
    df_laptop["MemoryGB"] = df_laptop["Memory"].apply(MemoryGB).astype(int)
    df_laptop["MemoryType"] = df_laptop["Memory"].apply(MemoryType)
    df_laptop["ExtreGB"] = df_laptop["Memory"].apply(ExtraMemory).astype(int)
    df_laptop["Type_ExtraMemory"] = df_laptop["Memory"].apply(TypeExtraGB)
    df_laptop["Cpu_Mode"] = df_laptop["Cpu"].apply(cpu)
    df_laptop["Cpu"] = df_laptop["Cpu"].apply(cpu_)

    # Hapus kolom yang tidak digunakan
    df_laptop = df_laptop.drop(columns=["Weight", "Memory"])

    # Susun ulang kolom
    df_laptop = df_laptop.reindex(
        columns=[
            "laptop_ID",
            "Company",
            "Product",
            "OpSys",
            "TypeName",
            "Inches",
            "Weight_kg",
            "Touchscreen",
            "HD",
            "ScreenResolution",
            "Cpu",
            "Cpu_Mode",
            "Gpu",
            "GHZ",
            "Ram",
            "MemoryGB",
            "MemoryType",
            "ExtreGB",
            "Type_ExtraMemory",
            "Price_euros",
        ]
    )

    return df_laptop
