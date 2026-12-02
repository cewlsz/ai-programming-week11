import pandas as pd


def 정제(df):
    # 원본을 바꾸지 않도록 복사한다.
    df = df.copy()
    print("시작:", len(df))

    # 점수가 비어 있는 행을 삭제한다.
    df = df.dropna(subset=["점수"]).copy()
    print("빈칸 제거 후:", len(df))

    # 모든 열이 완전히 같은 행은 하나만 남긴다.
    df = df.drop_duplicates().copy()
    print("중복 제거 후:", len(df))

    # 반과 과목의 앞뒤 공백을 제거한다.
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()
    print("공백 제거 후:", len(df))

    # 점수가 0~100 범위인 행만 남긴다.
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)].copy()
    print("범위 밖 제거 후:", len(df))

    return df

def 반별평균(df):
    return df.groupby("반")["점수"].mean()
if __name__ == "__main__":
    원본 = pd.read_csv("scores_2026.csv")
    결과 = 정제(원본)

    print("반 종류:", sorted(결과["반"].unique()))
    print("과목 종류:", sorted(결과["과목"].unique()))

    수학 = 결과[결과["과목"] == "수학"]
    print("수학 행 수:", len(수학))

    print("\n반별 평균:")
    print(결과.groupby("반")["점수"].mean().round(2))

    print("\n과목·반별 평균:")
    print(결과.groupby(["과목", "반"])["점수"].mean().round(2))
    print("\n반별 통계:")
    통계 = 결과.groupby("반")["점수"].agg(["count", "mean", "median", "max"])
    print(통계.round(2))