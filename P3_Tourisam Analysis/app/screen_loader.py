# ======================================
# Global Screen Loader (CENTER + BLUR)
# ======================================

import streamlit as st
import time


def show_global_loader(message="Loading..."):
    """
    Shows a centered loader with background blur.
    Returns a placeholder which MUST be cleared.
    """

    placeholder = st.empty()

    with placeholder.container():
        st.markdown(
            f"""
            <style>
            .blur-overlay {{
                position: fixed;
                inset: 0;
                background: rgba(255,255,255,0.6);
                backdrop-filter: blur(6px);
                z-index: 9998;
            }}

            .loader-wrapper {{
                position: fixed;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%);
                z-index: 9999;
                display: flex;
                flex-direction: column;
                align-items: center;
            }}

            .loader {{
                width: 60px;
                height: 60px;
                border: 6px solid #e0e0e0;
                border-top: 6px solid #2563eb;
                border-radius: 50%;
                animation: spin 0.8s linear infinite;
            }}

            @keyframes spin {{
                0% {{ transform: rotate(0deg); }}
                100% {{ transform: rotate(360deg); }}
            }}
            </style>

            <div class="blur-overlay"></div>

            <div class="loader-wrapper">
                <div class="loader"></div>
                <div style="margin-top:14px;
                            font-size:16px;
                            font-weight:500;
                            color:#333;">
                    {message}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    # very small delay only for perception (no glitch)
    time.sleep(0.3)

    return placeholder
