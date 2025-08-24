import streamlit as st
import os
import sys

sys.path.append("/shared")

# ページ設定
st.set_page_config(
    page_title="Baseball Game Admin",
    page_icon="⚾",
    layout="wide",
    initial_sidebar_state="expanded",
)


def main():
    st.title("⚾ Baseball Game 管理画面")
    st.markdown("---")

    # サイドバー
    st.sidebar.title("🎛️ 管理メニュー")

    page = st.sidebar.selectbox(
        "ページを選択",
        [
            "📊 ダッシュボード",
            "⚙️ パラメータ調整",
            "🔄 一括シミュレーション",
            "📈 統計分析",
            "🏷️ バージョン管理",
        ],
    )

    # 環境変数表示（デバッグ用）
    with st.sidebar.expander("🔧 環境情報"):
        st.code(f"""
DATABASE_URL: {os.getenv("DATABASE_URL", "Not Set")}
BACKEND_URL: {os.getenv("BACKEND_URL", "Not Set")}
        """)

    # ページルーティング
    if page == "📊 ダッシュボード":
        show_dashboard()
    elif page == "⚙️ パラメータ調整":
        show_parameter_tuning()
    elif page == "🔄 一括シミュレーション":
        show_bulk_simulation()
    elif page == "📈 統計分析":
        show_stats_analysis()
    elif page == "🏷️ バージョン管理":
        show_version_management()


def show_dashboard():
    st.header("📊 ダッシュボード")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("現在のバージョン", "1.0.0", delta=None)

    with col2:
        st.metric("今日のシミュレーション", "150", delta="12")

    with col3:
        st.metric("アクティブプレイヤー", "25", delta="3")

    st.markdown("---")

    # 最近のアクティビティ
    st.subheader("🕐 最近のアクティビティ")
    activities = [
        {"時刻": "14:30", "アクション": "パラメータ調整", "詳細": "打撃力を +2 調整"},
        {"時刻": "13:45", "アクション": "シミュレーション", "詳細": "1000試合実行完了"},
        {"時刻": "12:20", "アクション": "バージョンアップ", "詳細": "v1.0.0 → v1.0.1"},
    ]

    for activity in activities:
        with st.container():
            st.write(
                f"**{activity['時刻']}** - {activity['アクション']}: {activity['詳細']}"
            )


def show_parameter_tuning():
    st.header("⚙️ パラメータ調整")

    # バージョン選択
    version = st.selectbox("調整対象バージョン", ["1.0.0", "1.0.1", "新規作成"])

    if version == "新規作成":
        new_version = st.text_input("新バージョン名", "1.1.0")
        if st.button("新バージョン作成"):
            st.success(f"バージョン {new_version} を作成しました")

    st.markdown("---")

    # パラメータ調整UI
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("打撃パラメータ")
        power_base = st.slider("基礎パワー", 0, 100, 75)
        contact_base = st.slider("基礎ミート力", 0, 100, 70)
        speed_base = st.slider("基礎走力", 0, 100, 65)

    with col2:
        st.subheader("投球パラメータ")
        velocity_base = st.slider("基礎球速", 0, 100, 80)
        control_base = st.slider("基礎制球力", 0, 100, 75)
        stamina_base = st.slider("基礎スタミナ", 0, 100, 70)

    # 保存ボタン
    if st.button("パラメータを保存", type="primary"):
        # TODO: 実際の保存処理
        st.success("パラメータを保存しました")

        # プレビュー表示
        with st.expander("保存されたパラメータ"):
            st.json(
                {
                    "version": version,
                    "batting": {
                        "power_base": power_base,
                        "contact_base": contact_base,
                        "speed_base": speed_base,
                    },
                    "pitching": {
                        "velocity_base": velocity_base,
                        "control_base": control_base,
                        "stamina_base": stamina_base,
                    },
                }
            )


def show_bulk_simulation():
    st.header("🔄 一括シミュレーション")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("シミュレーション設定")
        sim_count = st.number_input("シミュレーション回数", 1, 10000, 1000)
        sim_version = st.selectbox("使用バージョン", ["1.0.0", "1.0.1"])
        parallel = st.checkbox("並列実行", True)

        if st.button("シミュレーション開始", type="primary"):
            # プログレスバー
            progress = st.progress(0)
            status = st.empty()

            # TODO: 実際のシミュレーション処理
            import time

            for i in range(100):
                progress.progress(i + 1)
                status.text(f"進行中... {i + 1}/100")
                time.sleep(0.01)

            st.success(f"{sim_count}回のシミュレーションが完了しました")

    with col2:
        st.subheader("実行履歴")
        history = [
            {"時刻": "14:25", "回数": 1000, "バージョン": "1.0.0", "状態": "完了"},
            {"時刻": "13:40", "回数": 500, "バージョン": "1.0.1", "状態": "完了"},
            {"時刻": "12:15", "回数": 2000, "バージョン": "1.0.0", "状態": "エラー"},
        ]

        for h in history:
            status_color = "🟢" if h["状態"] == "完了" else "🔴"
            st.write(
                f"{status_color} **{h['時刻']}** - {h['回数']}回 (v{h['バージョン']})"
            )


def show_stats_analysis():
    st.header("📈 統計分析")

    # バージョン比較
    versions = st.multiselect(
        "比較するバージョン", ["1.0.0", "1.0.1"], default=["1.0.0"]
    )

    if versions:
        # サンプルデータでグラフ表示
        import plotly.graph_objects as go
        import pandas as pd
        import numpy as np

        # サンプルデータ生成
        dates = pd.date_range("2024-01-01", periods=30, freq="D")
        data = []

        for version in versions:
            batting_avg = 0.250 + np.random.normal(0, 0.02, 30)
            data.append(
                go.Scatter(
                    x=dates,
                    y=batting_avg,
                    name=f"Version {version}",
                    mode="lines+markers",
                )
            )

        fig = go.Figure(data=data)
        fig.update_layout(
            title="バージョン別打率推移", xaxis_title="日付", yaxis_title="打率"
        )

        st.plotly_chart(fig, use_container_width=True)

        # 統計サマリー
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("平均打率", ".267", delta="0.012")
        with col2:
            st.metric("平均本塁打", "23.4", delta="1.2")
        with col3:
            st.metric("平均得点", "5.8", delta="-0.3")


def show_version_management():
    st.header("🏷️ バージョン管理")

    # 現在のバージョン一覧
    versions = [
        {
            "version": "1.0.0",
            "created": "2024-01-15",
            "games": 15420,
            "status": "アクティブ",
        },
        {
            "version": "1.0.1",
            "created": "2024-01-20",
            "games": 8932,
            "status": "テスト中",
        },
        {
            "version": "0.9.5",
            "created": "2024-01-10",
            "games": 25673,
            "status": "アーカイブ",
        },
    ]

    for v in versions:
        with st.container():
            col1, col2, col3, col4, col5 = st.columns([2, 2, 2, 2, 2])

            with col1:
                st.write(f"**v{v['version']}**")
            with col2:
                st.write(v["created"])
            with col3:
                st.write(f"{v['games']:,} games")
            with col4:
                status_color = {
                    "アクティブ": "🟢",
                    "テスト中": "🟡",
                    "アーカイブ": "⚪",
                }
                st.write(f"{status_color[v['status']]} {v['status']}")
            with col5:
                if st.button("詳細", key=f"detail_{v['version']}"):
                    st.info(f"バージョン {v['version']} の詳細情報")

    st.markdown("---")

    # 新規バージョン作成
    with st.expander("🆕 新規バージョン作成"):
        base_version = st.selectbox("ベースバージョン", ["1.0.1", "1.0.0"])
        new_version_name = st.text_input("新バージョン名", "1.1.0")
        description = st.text_area("変更内容", "パラメータ調整による性能改善")

        if st.button("バージョン作成"):
            st.success(f"バージョン {new_version_name} を作成しました")


if __name__ == "__main__":
    main()
