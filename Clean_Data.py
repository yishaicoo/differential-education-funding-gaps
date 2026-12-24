import pandas as pd
import numpy as np
from sklearn.cluster import KMeans

year_map = {
    "תשע": 2010,
    "תשעא": 2011,
    "תשעב": 2012,
    "תשעג": 2013,
    "תשעד": 2014,
    "תשעה": 2015,
    "תשעו": 2016,
    "תשעז": 2017,
    "תשעח": 2018,
    "תשעט": 2019,
    "תשפ": 2020,
    "תשפא": 2021,
    "תשפב": 2022,
    "תשפג": 2023,
    "תשפד": 2024,
    "תשפה": 2025,
    "תשפו": 2026,
    "תשפז": 2027,
}


def education_picture():
    df_pictuere = pd.read_excel(
        "./data/תמונה חינוכית - רשותי(GHZgjQ).xlsx", engine="calamine"
    )
    df_pictuere = df_pictuere.replace("-", 0)
    df_pictuere = df_pictuere.replace("לא רלוונטי", np.nan)
    df_pictuere.columns = df_pictuere.columns.str.replace('"', "", regex=False)
    df_pictuere["שנה"] = df_pictuere["שנהל"].map(year_map)
    idx = [0, 67, 1, 2, 3, 6, 8, 14, 15, 16, 32, 40, 42, 52, 53, 54, 47, 45, 38, 36]
    df_pictuere = df_pictuere.iloc[:, idx]
    col_name = df_pictuere.columns[4:]
    df_pictuere[col_name] = df_pictuere[col_name].apply(pd.to_numeric)

    # clean priferial index
    df_priferial = pd.read_excel("./data/‎⁨מדד_פריפריה⁩.xlsx")
    name_map = {
        "אל - בטוף": "אל בטוף",
        "בוסתן אל -מרג": "בוסתאן אל מרג",
        "בועיינה-נוגידאת": "בועיינה נוגידאת",
        "בוקעאתא": "בוקעאתה",
        "בית אריה-עופרים": "בית אריה",
        "בנימינה-גבעת עדה": "בנימינה גבעת עדה",
        "גולס": "גוליס",
        "גש (גוש חלב)": "גוש חלב",
        "דבורייה": "דבוריה",
        "דייר חנא": "דיר חנא",
        "הר אדר": "הר-אדר",
        "הרצלייה": "הרצליה",
        "טובא-זנגרייה": "טובא-זנגריה",
        "יאנוח-גת": "ינוח-גת",
        "יהוד-מונוסון": "יהוד נווה אפרים",
        "כפר כמא": "כפר קמא",
        "מודיעין-מכבים-רעות": "מודיעין מכבים רעות",
        "נהרייה": "נהריה",
        "עיילבון": "עילבון",
        "עין קנייא": "עין קניה",
        "ערערה-בנגב": "ערערה בנגב",
        "פקיעין (בוקייעה)": "פקיעין - בוקייעה",
        "פרדסייה": "פרדסיה",
        "פתח תקווה": "פתח תקוה",
        "קדימה-צורן": "צורן קדימה",
        "קריית אונו": "קרית אונו",
        "קריית ארבע": "קרית ארבע",
        "קריית אתא": "קרית אתא",
        "קריית ביאליק": "קרית ביאליק",
        "קריית גת": "קרית גת",
        "קריית טבעון": "קרית טבעון",
        "קריית ים": "קרית ים",
        "קריית יערים": "קרית יערים",
        "קריית מוצקין": "קרית מוצקין",
        "קריית מלאכי": "קרית מלאכי",
        "קריית עקרון": "קרית עקרון",
        "קריית שמונה": "קרית שמונה",
        "שבלי - אום אל-גנם": "שבלי-אום אל-גנם",
        "שגב-שלום": "שגב שלום",
        "תל אביב -יפו": "תל אביב-יפו",
    }
    df_priferial["name"] = df_priferial["name"].replace(name_map)

    # clean education badget
    idx = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 37, 29, 30]

    df_badget = pd.read_excel(
        './data/‎⁨דו"ח תקציב - רשויות(PssJb)⁩.xlsx', engine="calamine"
    )
    df_badget.columns = df_badget.columns.str.replace('"', "", regex=False)
    df_badget = df_badget.iloc[:, idx]
    df_badget["שנה"] = df_badget["שנת לימודים"].map(year_map)
    df_badget["cost_per"] = df_badget["סהכ תקציב שכר ותשלומים"] / (
        df_badget["מספר תלמידים בפועל בית הספר"] + df_badget["מספר ילדים בגני ילדים"]
    )
    col_name = df_badget.columns[4:]
    df_badget["אשכול למס"].replace("מוטבים ללא רשות", 0, inplace=True)
    df_badget.replace("-", 0, inplace=True)
    df_badget[col_name] = df_badget[col_name].apply(pd.to_numeric)

    # mearge to one
    df = pd.merge(
        df_pictuere,
        df_badget,
        left_on=["שנהל", "סמל רשות"],
        right_on=["שנת לימודים", "סמל רשות"],
    )
    df = df[
        [
            "שנהל",
            "שם רשות_x",
            "שנה_x",
            "סמל רשות",
            "אשכול סוציו-אקונומי",
            "מספר תלמידים גרים ברשות",
            "מספר בתי ספר",
            "תלמידי יב במוסדות המגישים לבגרות",
            "שיעור המורים בעלי תואר שני ומעלה  חטע",
            "שיעור המורים בעלי תואר שני ומעלה",
            "אחוז נשירה מגרים",
            "אחוז זכאות 4 יחידות אנגלית",
            "אחוז זכאות 5 יחידות אנגלית",
            "גודל כיתה רשותי יסודי",
            "גודל כיתה רשותי חטב",
            "גודל כיתה רשותי חטע",
            "אחוז זכאות 5 יחידות מתמטיקה-  חינוך רגיל",
            "אחוז זכאות 4 יחידות מתמטיקה-  חינוך רגיל",
            "אחוז זכאות לבגרות  מצטיינת מהלומדים",
            "אחוז זכאים לבגרות  מהלומדים",
            "שם מחוז גיאוגרפי",
            "אשכול למס",
            "מספר מוסדות / גני ילדים פעילים",
            "מספר מוסדות באופק חדש",
            "מספר מוסדות ביוחא",
            " שעות הוראה",
            "עלות  שעות הוראה",
            "שעות פרטניות",
            " שעות שהיה",
            "שעות הדרכה",
            "עלות תיקצוב שעות הדרכה",
            "שעות איחוד משכורת ",
            "סהכ תקציב שכר ותשלומים",
            "מספר תלמידים בפועל בית הספר",
            "מספר ילדים בגני ילדים",
            "cost_per",
        ]
    ]
    df = df.rename(columns={"שם רשות_x": "שם רשות"})
    df = df.rename(columns={"שנה_x": "שנה"})
    df_priferial = df_priferial[["name", "periphrailty_class"]]
    df = pd.merge(df, df_priferial, left_on="שם רשות", right_on="name")
    df = df.drop(columns=["name"])
    return df


def clean_viroment():
    df_sviva = pd.read_excel(
        './data/תמונה חינוכית - רשותי - אקלים ראמ"ה(jJJJzDN).xlsx', engine="calamine"
    )
    df_sviva.columns = df_sviva.columns.str.replace('"', "", regex=False)
    base_cols = [c for c in df_sviva.columns if "ארצי" not in c]
    df_sviva = df_sviva[base_cols]
    df_sviva.replace("-", "", inplace=True)
    num_col = base_cols[4:]
    df_sviva[num_col] = df_sviva[num_col].apply(pd.to_numeric)
    df_sviva["שנה"] = df_sviva["שנהל"].map(year_map)

    return df_sviva


def clean_mizav():
    df_mizav = pd.read_excel(
        './data/דו"ח תמונה חינוכית - רשותי - הישגים מיצ"ב(3).xlsx', engine="calamine"
    )
    df_mizav["שנה"] = df_mizav['שנה"ל'].map(year_map)
    df_mizav = df_mizav[
        ["שנה", "שם רשות", "כיתה", "קוד מבחן", "ציון בסולם רב שנתי ברשות"]
    ]
    df_mizav = df_mizav.rename(columns={"ציון בסולם רב שנתי ברשות": "ציון"})

    df_mosadot = pd.read_csv("./data/mosadot.csv", on_bad_lines="skip")
    map = df_mosadot.groupby("סמל מוסד")["שם רשות"].first().to_dict()
    df_2 = pd.read_csv("../T063/data/mizav2008-17-.csv")
    df_2.columns = df_2.columns.str.strip()
    df_2 = (
        df_2.groupby(["year", "semel_mosad", "shichva", "subject_id"])["score"]
        .mean()
        .reset_index()
    )
    df_2["rashot"] = df_2["semel_mosad"].map(map)
    df_2 = df_2.rename(
        columns={
            "year": "שנה",
            "shichva": "כיתה",
            "subject_id": "קוד מבחן",
            "score": "ציון",
            "rashot": "שם רשות",
        }
    )
    df_2 = df_2[["שנה", "שם רשות", "כיתה", "קוד מבחן", "ציון"]]

    df_mizav = pd.concat([df_mizav, df_2])
    df_mizav["ציון"].replace("-", "", inplace=True)
    df_mizav["ציון"] = pd.to_numeric(df_mizav["ציון"])

    data = pd.DataFrame()
    for year in df_mizav["שנה"].unique():
        d = (
            df_mizav[df_mizav["שנה"] == year]
            .groupby(["שם רשות", "קוד מבחן"])["ציון"]
            .mean()
            .reset_index()
        )
        p = d.pivot(index="שם רשות", columns="קוד מבחן", values="ציון").reset_index()
        p["שנה"] = year
        data = pd.concat([data, p])
    return data


def main():
    print("=== RUN ===")

    df = education_picture()
    df["periphrailty_group"] = pd.cut(
        pd.to_numeric(df["periphrailty_class"], errors="coerce"),
        bins=[-np.inf, 3, 7, np.inf],
        labels=["גבוה", "בינוני", "נמוך"],
        ordered=False,
    )
    df["socio_group"] = pd.cut(
        pd.to_numeric(df["אשכול סוציו-אקונומי"], errors="coerce"),
        bins=[-np.inf, 3, 7, np.inf],
        labels=["נמוך", "בינוני", "גבוה"],
        ordered=False,
    )
    kmeans = KMeans(n_clusters=5, random_state=0, n_init="auto").fit(
        df[["אשכול סוציו-אקונומי", "periphrailty_class"]]
    )
    df["group"] = kmeans.labels_

    df["אנגלית"] = (
        (4 * df["אחוז זכאות 4 יחידות אנגלית"])
        + (5 * df["אחוז זכאות 5 יחידות אנגלית"])
        + (
            3
            * (
                1
                - (df["אחוז זכאות 4 יחידות אנגלית"] + df["אחוז זכאות 5 יחידות אנגלית"])
            )
        )
    )
    df["מתמטיקה"] = (4 * df["אחוז זכאות 4 יחידות מתמטיקה-  חינוך רגיל"]) + (
        5 * df["אחוז זכאות 5 יחידות מתמטיקה-  חינוך רגיל"]
    )
    df_viroment = clean_viroment()
    df_viroment.columns = df_viroment.columns.str.replace('"', "", regex=False)
    base_cols = [c for c in df_viroment.columns if "ארצי" not in c]
    df_viroment = df_viroment[base_cols].copy()
    df_viroment = df_viroment.replace("-", np.nan)
    num_col = base_cols[4:]
    df_viroment[num_col] = df_viroment[num_col].apply(pd.to_numeric, errors="coerce")
    df_viroment["שנה"] = df_viroment["שנהל"].astype(str).str.strip().map(year_map)

    df_viroment = df_viroment.groupby(["סמל רשות", "שם רשות", "שנה"], as_index=False)[
        num_col
    ].mean()
    df_viroment = df_viroment[df_viroment["שנה"] >= 2018]

    # export
    clean_mizav().to_csv("./data/clean/mizav.csv", index=False)
    df.to_csv("./data/clean/data.csv", index=False)
    df_viroment.to_csv("./data/clean/sviva.csv", index=False)


if __name__ == "__main__":
    main()
