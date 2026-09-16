"""
SWAG Product Comparison Dashboard
Version 3.0 — Ultra Premium Dark Design
"""

import io
import re
import hashlib
import time
import xmlrpc.client
from datetime import datetime, timedelta
from concurrent.futures import ThreadPoolExecutor, as_completed

import pandas as pd
import streamlit as st
import streamlit.components.v1 as _stcomp

st.set_page_config(
    page_title="SWAG Dashboard",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('');

/* ── RESET ─────────────────────────────────────────── */
*,html,body,[class*="css"]{
  font-family:system-ui,'Tajawal',sans-serif !important;
  box-sizing:border-box;
}

/* ── APP BACKGROUND ─────────────────────────────────── */
.stApp{background:#F5F7FA !important;}
.stApp > header{background:transparent !important;}
.block-container{
  padding:1rem 2rem !important;
  max-width:100% !important;
}

/* ── SIDEBAR ────────────────────────────────────────── */
section[data-testid="stSidebar"]{
  background:#FFFFFF !important;
  border-right:2px solid #E2E8F0 !important;
}
section[data-testid="stSidebar"] *{
  color:#0A0A0A !important;
  font-size:15px !important;
  font-weight:700 !important;
}
section[data-testid="stSidebar"] .section-tag{
  font-size:10px !important;
  font-weight:800 !important;
  letter-spacing:3px !important;
  color:#1A7A82 !important;
}

/* ── METRICS ────────────────────────────────────────── */
[data-testid="stMetric"]{
  background:#FFFFFF !important;
  border:2px solid #E2E8F0 !important;
  border-radius:12px !important;
  padding:20px 24px !important;
  box-shadow:0 1px 4px rgba(0,0,0,0.06) !important;
}
[data-testid="stMetric"]:hover{
  border-color:#1A7A82 !important;
  box-shadow:0 4px 12px rgba(26,122,130,0.1) !important;
}
[data-testid="stMetricLabel"]{
  font-size:12px !important;
  font-weight:800 !important;
  letter-spacing:3px !important;
  text-transform:uppercase !important;
  color:#111827 !important;
}
[data-testid="stMetricValue"]{
  font-family:system-ui,sans-serif !important;
  font-size:52px !important;
  font-weight:700 !important;
  color:#0A0A0A !important;
  line-height:1.1 !important;
}

/* ── TABS ───────────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"]{
  background:#FFFFFF !important;
  border-bottom:2px solid #E2E8F0 !important;
  gap:0 !important;
}
.stTabs [data-baseweb="tab"]{
  font-size:13px !important;
  font-weight:800 !important;
  letter-spacing:2px !important;
  text-transform:uppercase !important;
  color:#374151 !important;
  padding:16px 24px !important;
  border-radius:0 !important;
  border-bottom:3px solid transparent !important;
  background:transparent !important;
  min-height:48px !important;
}
.stTabs [aria-selected="true"]{
  color:#0A0A0A !important;
  border-bottom:3px solid #1A7A82 !important;
}

/* ── INPUTS ─────────────────────────────────────────── */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea{
  background:#FFFFFF !important;
  border:2px solid #D1D5DB !important;
  border-radius:10px !important;
  color:#0A0A0A !important;
  font-size:17px !important;
  font-weight:700 !important;
  padding:10px 14px !important;
}
.stTextInput input:focus,
.stTextArea textarea:focus{
  border-color:#1A7A82 !important;
  box-shadow:0 0 0 3px rgba(26,122,130,0.12) !important;
}
.stTextInput label,
.stNumberInput label,
.stTextArea label,
.stSelectbox label,
.stMultiSelect label{
  font-size:12px !important;
  font-weight:800 !important;
  letter-spacing:3px !important;
  text-transform:uppercase !important;
  color:#1A7A82 !important;
}

/* ── SELECT ─────────────────────────────────────────── */
[data-baseweb="select"] div,
[data-baseweb="select"] span,
[data-baseweb="select"] input{
  background:#FFFFFF !important;
  color:#0A0A0A !important;
  font-size:16px !important;
  font-weight:700 !important;
  border-color:#D1D5DB !important;
  border-radius:10px !important;
}
[data-baseweb="popover"],
[data-baseweb="popover"] *,
[role="listbox"],
[role="listbox"] *,
[role="option"],
[data-baseweb="menu"],
[data-baseweb="menu"] *{
  background:#FFFFFF !important;
  color:#0A0A0A !important;
  font-size:16px !important;
  font-weight:700 !important;
}
[role="option"]:hover,
[data-baseweb="menu"] li:hover{
  background:#EEF9FA !important;
  color:#1A7A82 !important;
}
[aria-selected="true"]{
  background:#EEF9FA !important;
  color:#1A7A82 !important;
  font-weight:700 !important;
}
[data-baseweb="tag"]{
  background:#EEF9FA !important;
  color:#1A7A82 !important;
  border-radius:100px !important;
  border:1.5px solid #1A7A82 !important;
  font-size:13px !important;
  font-weight:700 !important;
}

/* ── BUTTONS ────────────────────────────────────────── */
.stButton button{
  font-size:13px !important;
  font-weight:800 !important;
  letter-spacing:1.5px !important;
  text-transform:uppercase !important;
  border-radius:100px !important;
  min-height:44px !important;
  transition:all 0.15s ease !important;
}
.stButton button[kind="primary"],
.stFormSubmitButton button{
  background:#1A7A82 !important;
  color:#FFFFFF !important;
  border:none !important;
  padding:12px 32px !important;
  box-shadow:0 2px 8px rgba(26,122,130,0.25) !important;
}
.stButton button[kind="primary"]:hover{
  background:#145F66 !important;
  transform:translateY(-1px) !important;
  box-shadow:0 4px 16px rgba(26,122,130,0.35) !important;
}
.stButton button[kind="secondary"]{
  background:#FFFFFF !important;
  color:#1A7A82 !important;
  border:2px solid #1A7A82 !important;
}
.stButton button[kind="secondary"]:hover{
  background:#F0FAFA !important;
}

/* ── DOWNLOAD BUTTONS ───────────────────────────────── */
.stDownloadButton button{
  background:#FFFFFF !important;
  color:#1A7A82 !important;
  border:2px solid #D1D5DB !important;
  border-radius:100px !important;
  font-size:13px !important;
  font-weight:800 !important;
  letter-spacing:1.5px !important;
  text-transform:uppercase !important;
  min-height:40px !important;
  transition:all 0.15s !important;
}
.stDownloadButton button:hover{
  border-color:#1A7A82 !important;
  background:#F0FAFA !important;
}

/* ── TOGGLE / RADIO / CHECKBOX ──────────────────────── */
.stToggle label,
.stCheckbox label,
.stRadio label,
div[data-testid="stRadio"] p,
.stCheckbox p,
.stRadio p{
  color:#0A0A0A !important;
  font-size:15px !important;
  font-weight:700 !important;
  letter-spacing:0.5px !important;
}
[data-testid="stToggle"] span[data-checked="true"]{
  background:#1A7A82 !important;
}

/* ── EXPANDER ───────────────────────────────────────── */
[data-testid="stExpander"]{
  background:#FFFFFF !important;
  border:2px solid #E2E8F0 !important;
  border-radius:12px !important;
  box-shadow:0 1px 3px rgba(0,0,0,0.05) !important;
  overflow:hidden !important;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p{
  color:#1A7A82 !important;
  font-size:13px !important;
  font-weight:800 !important;
  letter-spacing:2px !important;
  text-transform:uppercase !important;
  padding:14px !important;
  min-height:48px !important;
  display:flex !important;
  align-items:center !important;
}

/* ── FILE UPLOADER ──────────────────────────────────── */
[data-testid="stFileUploader"]{
  background:#FAFAFA !important;
  border:2px dashed #D1D5DB !important;
  border-radius:10px !important;
}
[data-testid="stFileUploader"] p,
[data-testid="stFileUploader"] span{
  color:#374151 !important;
  font-size:14px !important;
  font-weight:600 !important;
}

/* ── PROGRESS BAR ───────────────────────────────────── */
[data-testid="stProgressBar"]>div{
  background:linear-gradient(90deg,#1A7A82,#D4A84B) !important;
  border-radius:100px !important;
}
[data-testid="stProgressBar"]{
  background:#E2E8F0 !important;
  border-radius:100px !important;
  height:6px !important;
}

/* ── SCROLLBAR ──────────────────────────────────────── */
::-webkit-scrollbar{width:5px;height:5px;}
::-webkit-scrollbar-track{background:#F5F7FA;}
::-webkit-scrollbar-thumb{background:#1A7A82;border-radius:100px;}

/* ── CAPTION ────────────────────────────────────────── */
.stCaption,[data-testid="stCaptionContainer"] p{
  color:#111827 !important;
  font-size:14px !important;
  font-weight:700 !important;
  letter-spacing:0.5px !important;
}

/* ── BODY TEXT ──────────────────────────────────────── */
h1,h2,h3,h4,h5,h6{
  color:#0A0A0A !important;
  font-weight:800 !important;
}
.stMarkdown p,.stMarkdown li{
  color:#0A0A0A !important;
  font-size:16px !important;
  font-weight:700 !important;
  line-height:1.7 !important;
}
p,div,span{color:#0A0A0A;font-size:15px;font-weight:600;}

/* ── NUMBER INPUT ───────────────────────────────────── */
.stNumberInput button{
  color:#1A7A82 !important;
  background:#F0FAFA !important;
  border-color:#D1D5DB !important;
  min-width:36px !important;
  min-height:36px !important;
  font-size:18px !important;
}

/* ── DATA TABLE (st.dataframe) ──────────────────────── */
[data-testid="stDataFrame"] th{
  background:#1A7A82 !important;
  color:#FFFFFF !important;
  font-size:12px !important;
  font-weight:800 !important;
  letter-spacing:1px !important;
  text-transform:uppercase !important;
  padding:12px !important;
}
[data-testid="stDataFrame"] td{
  font-size:15px !important;
  font-weight:700 !important;
  color:#0A0A0A !important;
  padding:10px !important;
}
[data-testid="stDataFrame"]{
  border:2px solid #E2E8F0 !important;
  border-radius:10px !important;
  overflow:hidden !important;
}

/* ── CUSTOM BANNERS ─────────────────────────────────── */
.info-banner{
  background:#EEF9FA;
  border-left:4px solid #1A7A82;
  padding:12px 18px;
  font-size:14px;
  font-weight:700;
  letter-spacing:0.5px;
  color:#1A7A82;
  margin-bottom:12px;
  border-radius:0 8px 8px 0;
  word-break:break-word;
}
.warn-banner{
  background:#FFFBEB;
  border-left:4px solid #D97706;
  padding:12px 18px;
  font-size:13px;
  font-weight:700;
  letter-spacing:1px;
  color:#92400E;
  margin-bottom:12px;
  border-radius:0 8px 8px 0;
}
.alert-missing{
  background:#FEF2F2;
  border-left:4px solid #EF4444;
  padding:12px 18px;
  font-size:13px;
  font-weight:700;
  letter-spacing:1px;
  color:#991B1B;
  margin-bottom:10px;
  border-radius:0 8px 8px 0;
}
.alert-price{
  background:#FFFBEB;
  border-left:4px solid #F59E0B;
  padding:12px 18px;
  font-size:13px;
  font-weight:700;
  color:#92400E;
  margin-bottom:10px;
  border-radius:0 8px 8px 0;
}

/* ── SECTION TAG ────────────────────────────────────── */
.section-tag{
  font-size:13px;
  font-weight:800;
  letter-spacing:3px;
  text-transform:uppercase;
  color:#1A7A82;
  margin:24px 0 14px;
  display:flex;
  align-items:center;
  gap:10px;
}
.section-tag::before{
  content:'';width:24px;height:2px;background:#1A7A82;flex-shrink:0;
}

/* ── HERO ───────────────────────────────────────────── */
.hero-section{
  padding:40px 0 28px;
  border-bottom:2px solid #E2E8F0;
}
.hero-title{
  font-family:system-ui,sans-serif !important;
  font-size:56px !important;
  font-weight:600 !important;
  color:#0A0A0A !important;
  letter-spacing:-1px;
  line-height:1.1;
}
.hero-title em{color:#1A7A82;font-style:normal;}

/* ── SWAG TABLE ─────────────────────────────────────── */
.swag-wrap{
  width:100%;overflow-x:auto;
  -webkit-overflow-scrolling:touch;
  border:2px solid #E2E8F0;
  border-radius:12px;
  margin-bottom:10px;
}
.swag-tbl{
  width:100%;border-collapse:collapse;
  font-family:system-ui,'Tajawal',sans-serif;
  min-width:500px;
}
.swag-tbl thead tr{background:#1A7A82;}
.swag-tbl thead th{
  color:#FFFFFF;
  font-size:12px;font-weight:800;
  letter-spacing:2px;text-transform:uppercase;
  padding:14px 18px;text-align:center;white-space:nowrap;
}
.swag-tbl tbody tr{
  border-bottom:1px solid #F3F4F6;
  transition:background 0.15s;
}
.swag-tbl tbody tr:nth-child(even) td{background:#F9FAFB;}
.swag-tbl tbody tr:hover td{background:#EEF9FA !important;}
.swag-tbl tbody td{
  padding:13px 18px;text-align:center;
  font-size:15px;font-weight:700;
  color:#0A0A0A;
}
.swag-tbl tbody td.cf{
  font-size:14px;font-weight:800;
  color:#1A7A82;text-align:left;
  border-right:2px solid #E2E8F0;
}
.swag-tbl tbody tr.rl td{
  background:#FFFBEB !important;
  color:#92400E;
}
.swag-tbl tbody td.na-cell{
  color:#DC2626 !important;
  font-weight:800 !important;
  font-size:13px !important;
}
.swag-tbl tbody td.zero-cell{
  color:#9CA3AF !important;
  font-weight:700 !important;
}

/* ── SIZE TABLE ─────────────────────────────────────── */
.sz-tbl{
  width:100%;border-collapse:collapse;
  font-family:system-ui,sans-serif;
  font-size:14px;min-width:400px;
}
.sz-tbl th{
  background:#1A7A82;color:#fff;
  font-size:11px;font-weight:800;
  letter-spacing:2px;text-transform:uppercase;
  padding:12px 14px;text-align:center;
}
.sz-tbl td{
  padding:11px 14px;color:#111827;font-weight:700;
  border-bottom:1px solid #F3F4F6;text-align:center;
}
.sz-tbl tbody tr:nth-child(even) td{background:#F9FAFB;}
.sz-tbl tbody tr:hover td{background:#EEF9FA;}

/* ── SNAPSHOT ───────────────────────────────────────── */
.snap-greeting{
  font-family:system-ui,sans-serif;
  font-size:44px;font-weight:600;color:#0A0A0A;
  margin-bottom:4px;line-height:1.15;
}
.snap-greeting em{font-style:normal;color:#1A7A82;}
.snap-date{
  font-family:system-ui,sans-serif;font-size:12px;
  letter-spacing:3px;text-transform:uppercase;
  color:#6B7280;font-weight:700;margin-bottom:24px;
}
.snap-cards{
  display:grid;
  grid-template-columns:repeat(auto-fit,minmax(130px,1fr));
  gap:12px;margin-bottom:24px;
}
.snap-card{
  background:#FFFFFF;border:2px solid #E2E8F0;
  border-radius:12px;padding:18px;
  transition:border-color 0.15s,box-shadow 0.15s;
}
.snap-card:hover{
  border-color:#1A7A82;
  box-shadow:0 4px 12px rgba(26,122,130,0.1);
}
.sc-label{
  font-size:11px;font-weight:800;
  letter-spacing:3px;text-transform:uppercase;
  color:#111827;margin-bottom:8px;
}
.sc-val{
  font-family:system-ui,sans-serif;
  font-size:40px;font-weight:700;
  color:#0A0A0A;line-height:1;margin-bottom:4px;
}
.sc-val.teal{color:#1A7A82;}
.sc-val.gold{color:#B45309;}
.sc-val.red-v{color:#DC2626;}
.sc-sub{
  font-size:13px;font-weight:700;color:#111827;
}
.snap-divider{
  height:2px;margin:28px 0 20px;background:#E2E8F0;
}

/* ── SYSTEM PILLS ───────────────────────────────────── */
.snap-sys-row{
  display:flex;gap:8px;flex-wrap:wrap;
  margin-bottom:12px;align-items:flex-start;
}
.sp{
  display:flex;align-items:center;gap:7px;
  border-radius:100px;padding:7px 14px;
}
.sp-online{background:#D1FAE5;border:2px solid #6EE7B7;}
.sp-offline{background:#F3F4F6;border:2px solid #E5E7EB;}
.sp-error{background:#FEE2E2;border:2px solid #FCA5A5;}
.sp-nodata{background:#FFFBEB;border:2px solid #FDE68A;}
.sd{width:8px;height:8px;border-radius:50%;flex-shrink:0;}
.sd-online{background:#059669;}
.sd-offline{background:#9CA3AF;}
.sd-error{background:#EF4444;}
.sd-nodata{background:#D97706;}
.sn{font-size:13px;font-weight:700;letter-spacing:0.5px;}
.sn-online{color:#065F46;}
.sn-offline{color:#6B7280;}
.sn-error{color:#991B1B;}
.sn-nodata{color:#92400E;}
.sb{
  font-size:9px;font-weight:700;
  letter-spacing:1.5px;text-transform:uppercase;
  padding:2px 8px;border-radius:100px;
}
.sb-online{background:#A7F3D0;color:#065F46;}
.sb-offline{background:#E5E7EB;color:#6B7280;}
.sb-error{background:#FECACA;color:#991B1B;}
.sb-nodata{background:#FDE68A;color:#92400E;}

/* ── LAST RUN ────────────────────────────────────────── */
.snap-last{
  display:flex;align-items:center;gap:14px;flex-wrap:wrap;
  background:#EEF9FA;border:2px solid #1A7A82;
  border-radius:8px;padding:14px 18px;margin-top:12px;
}
.sl-label{
  font-size:10px;font-weight:800;
  letter-spacing:3px;text-transform:uppercase;
  color:#1A7A82;flex-shrink:0;
}
.sl-val{
  font-family:system-ui,sans-serif;
  font-size:20px;font-weight:600;color:#0A0A0A;
}
.sl-meta{font-size:13px;font-weight:600;color:#6B7280;}
.sl-ago{font-size:13px;font-weight:600;color:#9CA3AF;}
.sl-rows{font-size:14px;font-weight:800;color:#1A7A82;}

/* ── SEASON PILLS ────────────────────────────────────── */
.sc-hdr{
  font-family:system-ui,sans-serif;
  font-size:38px;font-weight:600;
  color:#0A0A0A;margin-bottom:4px;line-height:1.15;
}
.sc-hdr em{font-style:normal;color:#1A7A82;}
.sc-sub{
  font-size:11px;letter-spacing:4px;
  text-transform:uppercase;color:#6B7280;
  font-weight:700;margin-bottom:24px;
}
.sc-pill-ok{
  background:#FFFFFF;border:2px solid #1A7A82;
  border-radius:12px;padding:12px 10px;text-align:center;
  box-shadow:0 1px 4px rgba(26,122,130,0.1);
}
.sc-pill-no{
  background:#F9FAFB;border:2px solid #E2E8F0;
  border-radius:12px;padding:12px 10px;text-align:center;
}
.sc-pill-label{
  font-size:9px;font-weight:800;letter-spacing:2px;
  text-transform:uppercase;margin-bottom:4px;word-break:break-word;
}
.sc-pill-field{
  font-size:10px;color:#6B7280;font-weight:600;
  word-break:break-all;margin-bottom:4px;
}
.sc-pill-count{
  font-family:system-ui,sans-serif;
  font-size:28px;font-weight:600;color:#0A0A0A;
}
.sc-pill-unit{font-size:10px;color:#9CA3AF;font-weight:600;}

/* ── LOGIN ───────────────────────────────────────────── */
.login-bg{
  display:none !important;
  position:fixed;inset:0;background:#F5F7FA;
  overflow:hidden;z-index:0;pointer-events:none;
}
.login-particle{display:none !important;}
.login-title-big{
  font-family:system-ui,sans-serif;
  font-size:52px;font-weight:300;color:#fff;
  text-align:center;letter-spacing:8px;margin-bottom:6px;
}
.login-eyebrow{
  font-family:system-ui,sans-serif;font-size:10px;
  letter-spacing:5px;text-transform:uppercase;
  color:#4AACB4;text-align:center;margin-bottom:32px;
}

/* ── MOBILE ──────────────────────────────────────────── */
@media (max-width:768px){
  .block-container{padding:0.5rem 1rem !important;}
  [data-testid="stMetricValue"]{font-size:32px !important;}
  [data-testid="stMetricLabel"]{font-size:9px !important;}
  .swag-tbl thead th{font-size:9px !important;padding:10px 8px !important;}
  .swag-tbl tbody td{font-size:12px !important;padding:10px 8px !important;}
  .stTabs [data-baseweb="tab"]{
    font-size:11px !important;padding:12px 10px !important;
  }
  .stTextInput input,.stNumberInput input{font-size:16px !important;}
  .hero-title{font-size:36px !important;}
  .sc-hdr{font-size:28px !important;}
  .snap-cards{grid-template-columns:repeat(2,1fr) !important;}
  .sc-val{font-size:26px !important;}
  .stButton button{font-size:10px !important;min-height:44px !important;}
  .section-tag{font-size:9px !important;letter-spacing:2px !important;}
}

/* ── TABLET ──────────────────────────────────────────── */
@media (min-width:769px) and (max-width:1024px){
  .snap-cards{grid-template-columns:repeat(3,1fr) !important;}
  [data-testid="stMetricValue"]{font-size:40px !important;}
}

/* ── TOUCH ───────────────────────────────────────────── */
@media (hover:none){
  .stButton button{min-height:48px !important;}
  .stDownloadButton button{min-height:44px !important;}
  [data-testid="stExpander"] summary{min-height:52px !important;}
  .stTabs [data-baseweb="tab"]{min-height:48px !important;}
}

/* ── PERFORMANCE ─────────────────────────────────────── */
*{
  -webkit-tap-highlight-color:transparent;
  scroll-behavior:smooth;
}
.swag-wrap,[data-testid="stDataFrame"]{
  will-change:scroll-position;
  -webkit-overflow-scrolling:touch;
}
.stButton button,
[data-testid="stMetric"],
.snap-card{transition:all 0.15s ease !important;}

/* ══ ARABIC RTL SUPPORT ═══════════════════════════════════════ */

/* When body has dir=rtl (set by JS below) */
[dir="rtl"],
[dir="rtl"] *{
  font-family:'Tajawal',system-ui,sans-serif !important;
}

/* RTL text alignment */
[dir="rtl"] .stMarkdown p,
[dir="rtl"] .stMarkdown li,
[dir="rtl"] p,
[dir="rtl"] div,
[dir="rtl"] span,
[dir="rtl"] label{
  text-align:right !important;
  direction:rtl !important;
}

/* RTL inputs */
[dir="rtl"] .stTextInput input,
[dir="rtl"] .stTextArea textarea,
[dir="rtl"] .stNumberInput input{
  text-align:right !important;
  direction:rtl !important;
}

/* RTL labels */
[dir="rtl"] .stTextInput label,
[dir="rtl"] .stSelectbox label,
[dir="rtl"] .stMultiSelect label,
[dir="rtl"] .stNumberInput label,
[dir="rtl"] .stRadio label,
[dir="rtl"] .stCheckbox label{
  text-align:right !important;
  direction:rtl !important;
  letter-spacing:0 !important;
}

/* RTL sidebar */
[dir="rtl"] section[data-testid="stSidebar"]{
  border-right:none !important;
  border-left:2px solid #E2E8F0 !important;
}

/* RTL section tags */
[dir="rtl"] .section-tag{
  flex-direction:row-reverse !important;
  letter-spacing:0 !important;
}
[dir="rtl"] .section-tag::before{
  display:none !important;
}
[dir="rtl"] .section-tag::after{
  content:'';width:24px;height:2px;background:#1A7A82;flex-shrink:0;
}

/* RTL info banners */
[dir="rtl"] .info-banner,
[dir="rtl"] .warn-banner,
[dir="rtl"] .alert-missing,
[dir="rtl"] .alert-price{
  border-left:none !important;
  border-right:4px solid #1A7A82 !important;
  border-radius:8px 0 0 8px !important;
  text-align:right !important;
  direction:rtl !important;
}
[dir="rtl"] .warn-banner{border-right-color:#D97706 !important;}
[dir="rtl"] .alert-missing{border-right-color:#EF4444 !important;}
[dir="rtl"] .alert-price{border-right-color:#F59E0B !important;}

/* RTL snap last run */
[dir="rtl"] .snap-last{
  border-left:none !important;
  border-right:2px solid #1A7A82 !important;
  flex-direction:row-reverse !important;
}

/* RTL table */
[dir="rtl"] .swag-tbl thead th,
[dir="rtl"] .swag-tbl tbody td{
  text-align:right !important;
  direction:rtl !important;
}
[dir="rtl"] .swag-tbl tbody td.cf{
  border-right:none !important;
  border-left:2px solid #E2E8F0 !important;
  text-align:right !important;
}

/* RTL hero */
[dir="rtl"] .hero-title,
[dir="rtl"] .sc-hdr{
  text-align:right !important;
  direction:rtl !important;
}

/* RTL metrics */
[dir="rtl"] [data-testid="stMetricLabel"],
[dir="rtl"] [data-testid="stMetricValue"]{
  text-align:right !important;
  direction:rtl !important;
  letter-spacing:0 !important;
}

/* RTL tabs */
[dir="rtl"] .stTabs [data-baseweb="tab-list"]{
  flex-direction:row-reverse !important;
}
[dir="rtl"] .stTabs [data-baseweb="tab"]{
  letter-spacing:0 !important;
}

/* RTL snap cards */
[dir="rtl"] .snap-greeting,
[dir="rtl"] .snap-date,
[dir="rtl"] .sc-label,
[dir="rtl"] .sc-sub{
  text-align:right !important;
  direction:rtl !important;
  letter-spacing:0 !important;
}

/* RTL system pills */
[dir="rtl"] .sp{flex-direction:row-reverse !important;}
[dir="rtl"] .snap-sys-row{flex-direction:row-reverse !important;}

/* RTL select */
[dir="rtl"] [data-baseweb="select"] div,
[dir="rtl"] [data-baseweb="popover"] *,
[dir="rtl"] [role="option"]{
  text-align:right !important;
  direction:rtl !important;
}

/* RTL st.columns reverse */
[dir="rtl"] [data-testid="stColumns"]{
  flex-direction:row-reverse !important;
}

/* RTL buttons letter-spacing remove */
[dir="rtl"] .stButton button,
[dir="rtl"] .stDownloadButton button{
  letter-spacing:0 !important;
}

</style>
""", unsafe_allow_html=True)

# TABLE CSS injected separately so it's reusable
_TABLE_CSS = """<style>
.swag-wrap{width:100%;overflow-x:auto;-webkit-overflow-scrolling:touch;border:2px solid #E2E8F0;border-radius:10px;margin-bottom:8px;}
.swag-tbl{width:100%;border-collapse:collapse;font-family:system-ui,'Tajawal',sans-serif;}
.swag-tbl thead tr{background:#1A7A82;}
.swag-tbl thead th{
  color:#FFFFFF;font-family:system-ui,sans-serif;
  font-size:10px;letter-spacing:2px;text-transform:uppercase;font-weight:700;
  padding:14px 16px;text-align:center;white-space:nowrap;
}
.swag-tbl tbody tr{border-bottom:1px solid #F3F4F6;transition:background 0.15s;}
.swag-tbl tbody tr:nth-child(even) td{background:#F9FAFB;}
.swag-tbl tbody tr:last-child{border-bottom:none;}
.swag-tbl tbody tr:hover td{background:#EEF9FA !important;}
.swag-tbl tbody td{
  padding:12px 16px;text-align:center;
  font-size:13px;font-weight:600;
  color:#111827;
}
.swag-tbl tbody td.cf{
  font-family:system-ui,monospace;font-size:12px;letter-spacing:0.5px;
  color:#1A7A82;font-weight:700;
  border-right:2px solid #E2E8F0;
  text-align:left;
}
.swag-tbl tbody tr.rl td{background:#FFFBEB !important;color:#92400E;}
.swag-tbl tbody td.na-cell{
  color:#DC2626 !important;
  font-weight:700 !important;
  font-size:13px !important;
}
.swag-tbl tbody td.zero-cell{
  color:#9CA3AF !important;
  font-weight:600 !important;
}
</style>"""

# ─────────────────────────────────────────────────────────────────────────────
# CONSTANTS
# ─────────────────────────────────────────────────────────────────────────────
SYSTEM_KEYS = ["SWAG", "STOCK", "LAROUCHE", "DIFFC", "FASHIONLIMITS"]

# ─────────────────────────────────────────────────────────────────────────────
# LANGUAGE
# ─────────────────────────────────────────────────────────────────────────────
def get_lang():
    return st.session_state.get("lang", "EN")

def t(en, ar):
    return ar if get_lang() == "AR" else en

def get_system_name(key):
    cfg = get_system_config(key) or {}
    return cfg.get("name_ar", cfg.get("name", key)) if get_lang() == "AR" else cfg.get("name", key)

def translate_system_names(df):
    if df is None or df.empty:
        return df
    sys_col = t("System", "النظام")
    if sys_col not in df.columns:
        return df
    key_to_name = {k: get_system_name(k) for k in SYSTEM_KEYS}
    out = df.copy()
    out[sys_col] = out[sys_col].map(lambda v: key_to_name.get(v, v))
    return out

# ─────────────────────────────────────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────────────────────────────────────
_DEF = {
    "authenticated": False, "user_email": "", "lang": "EN",
    "last_run": None, "total_df": None, "branch_df": None,
    "transfers_df": None, "reorder_df": None, "sys_stats": {},
    "search_exact": False, "low_stock_thresh": 5,
    "show_transfers": False, "show_reorder": False,
    "reorder_target_days": 30,
    "reorder_point": 10,
    "pdf_codes": None, "pdf_mode": "total",
    "so_analytics_df": None, "so_last_model": "", "so_last_system": "",
}
for k, v in _DEF.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ─────────────────────────────────────────────────────────────────────────────
# SESSION LOGIN RESTORE
# ─────────────────────────────────────────────────────────────────────────────
_COOKIE_SECRET = "swag_2025_secure"

def _make_token(email):
    return hashlib.sha256(f"{_COOKIE_SECRET}_{email}".encode()).hexdigest()[:32]

def _verify_token(email, token):
    return bool(email and token and token == _make_token(email))

def restore_session():
    if "last_active" not in st.session_state:
        st.session_state["last_active"] = datetime.now().strftime("%H:%M")
    st.session_state["last_active"] = datetime.now().strftime("%H:%M")
    if st.session_state.get("authenticated"):
        return
    try:
        params = st.query_params
        email = params.get("u", "")
        token = params.get("t", "")
        if email and token and _verify_token(email, token):
            st.session_state.authenticated = True
            st.session_state.user_email = email
    except Exception:
        pass

# ─────────────────────────────────────────────────────────────────────────────
# XML-RPC
# ─────────────────────────────────────────────────────────────────────────────
# CONFIG HELPER — normalises key aliases + strips trailing /odoo from URL
# ─────────────────────────────────────────────────────────────────────────────
_KEY_ALIASES: dict = {
    # Both spellings map to the canonical key stored in secrets
    "FASHION_LIMITS" : "FASHIONLIMITS",
    "FASHIONLIMITS"  : "FASHIONLIMITS",
}

def _canonical_key(key: str) -> str:
    """Return the canonical secrets key for any alias."""
    return _KEY_ALIASES.get(key, key)

def get_system_config(key: str) -> dict | None:
    """
    Fetch config from st.secrets, trying canonical key then known aliases.
    Strips a trailing '/odoo' from the URL so XML-RPC proxy works correctly:
      proxy builds  url + /xmlrpc/2/common
      so url must be  https://host.swag.com.sa  (no /odoo suffix)
    Returns dict or None.
    """
    canonical = _canonical_key(key)
    # Try canonical first, then the raw key as fallback
    cfg = st.secrets.get(canonical) or st.secrets.get(key)
    if not cfg:
        return None
    cfg = dict(cfg)                         # make mutable copy
    url = str(cfg.get("url", "")).rstrip("/")
    if url.endswith("/odoo"):
        url = url[: -len("/odoo")]
    cfg["url"] = url
    return cfg

# ─────────────────────────────────────────────────────────────────────────────
@st.cache_resource
def _proxy(url, ep):
    return xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/{ep}", allow_none=True)

@st.cache_data(ttl=28800, show_spinner=False)
def _auth(url, db, user, api_key):
    """
    Returns structured dict:
      {"ok": True,  "uid": <int>}
      {"ok": False, "error": "<TAG>: <detail>"}
    Tags: NO_RESPONSE | BAD_CREDENTIALS | AUTH_EXCEPTION
    """
    try:
        uid = _proxy(url, "common").authenticate(db, user, api_key, {})
        if uid:
            return {"ok": True, "uid": uid}
        return {"ok": False, "error": "BAD_CREDENTIALS: uid=False — check user/api_key"}
    except ConnectionRefusedError as e:
        return {"ok": False, "error": f"NO_RESPONSE: {e}"}
    except Exception as e:
        return {"ok": False, "error": f"AUTH_EXCEPTION: {e}"}

def _auth_uid(url, db, user, api_key):
    """Backward-compat wrapper — returns uid int or None."""
    r = _auth(url, db, user, api_key)
    return r["uid"] if r["ok"] else None

def _x(url, db, uid, key, model, method, domain, kw):
    return _proxy(url, "object").execute_kw(db, uid, key, model, method, domain, kw)

# ─────────────────────────────────────────────────────────────────────────────
# DOMAIN BUILDER
# ─────────────────────────────────────────────────────────────────────────────
def _domain(codes, exact):
    if exact:
        return [["default_code", "in", codes]]
    if len(codes) == 1:
        return [["default_code", "=like", f"{codes[0]}%"]]
    parts = [["default_code", "=like", f"{c}%"] for c in codes]
    return ["|"] * (len(parts) - 1) + parts

# ─────────────────────────────────────────────────────────────────────────────
# PDF PARSING
# ─────────────────────────────────────────────────────────────────────────────
_RE_BRACKET = re.compile(r'\[([A-Za-z0-9\-_()]{3,30})\]')
_RE_SR_LINE = re.compile(
    r'(?:^|\s)([A-Z]{2,6}\d+(?:-\d+)?(?:-[A-Z0-9()]{1,10})?)\s+.{0,80}?\d+\.?\d*\s+SR',
    re.MULTILINE)
_RE_GENERAL = re.compile(
    r'\b([A-Z]{2,6}\d+(?:-\d+)?(?:-[A-Z0-9]{1,4})?(?:\([^)]{1,15}\))?)\b')
# Extra patterns for common invoice formats
_RE_DASH_MODEL = re.compile(r'\b([A-Z]{1,4}\d{2,6}(?:-[A-Z0-9]{1,6}){0,3})\b')
_RE_MIXED = re.compile(r'\b([A-Z][A-Z0-9]{2,5}\d{2,8})\b')
_EXCLUDE = frozenset([
    'SR','VAT','TAX','PCS','QTY','NO','REF','INV','PO','SO',
    'DO','ID','EN','AR','PDF','AED','SAR','USD','KWD','OMR',
    'BHD','JOD','EGP','TRY'
])

def _valid(code):
    c = code.strip().upper()
    return (bool(re.search(r'[A-Z]', c)) and bool(re.search(r'\d', c))
            and 4 <= len(c) <= 25 and c not in _EXCLUDE)

def extract_base_model(code):
    code = re.sub(r'\([^)]*\)', '', code)
    for s in ['-2XL','-3XL','-4XL','-XXL','-XL','-L','-M','-S','-XS','-2X','-3X']:
        if code.upper().endswith(s.upper()):
            code = code[:-len(s)]; break
    return re.sub(r'-\d{2,3}$', '', code).strip()

def get_unique_base_models(raw):
    seen, out = set(), []
    for item in raw:
        b = extract_base_model(item["code"])
        if b and b not in seen:
            seen.add(b)
            out.append({"sequence": item["sequence"], "code": b})
    return out

@st.cache_data(show_spinner=False)
def parse_invoice_pdf_cached(file_bytes):
    try:
        from pypdf import PdfReader
    except ImportError:
        return []
    text = ""
    for page in PdfReader(io.BytesIO(file_bytes)).pages:
        text += (page.extract_text() or "") + "\n"
    if not text.strip():
        return []
    # Bracketed codes like "[DX0174-2]" are printed EXACTLY as the real model
    # code on these invoices — trust them alone when present. Running the
    # looser fallback patterns (_RE_GENERAL/_RE_DASH_MODEL/_RE_MIXED/_RE_SR_LINE)
    # on top of them was picking up noise: the Order Number itself (e.g.
    # "S34410" from "Order : S34410") matches the generic letter+digit
    # pattern and got treated as a model code, and _RE_MIXED (which doesn't
    # allow dashes) was truncating "DX0174-2" into a second, separate
    # "DX0174" entry. Only fall back to the looser patterns when the invoice
    # has no bracketed codes at all (a different invoice layout).
    bracket_hits = _RE_BRACKET.findall(text)
    if bracket_hits:
        raw = bracket_hits
    else:
        raw = ([m.group(1) for m in _RE_SR_LINE.finditer(text)]
               + _RE_GENERAL.findall(text)
               + _RE_DASH_MODEL.findall(text)
               + _RE_MIXED.findall(text))
    seen, out = set(), []
    seq = 1
    for c in raw:
        u = c.strip().upper()
        if _valid(u) and u not in seen:
            seen.add(u)
            out.append({"sequence": seq, "code": u})
            seq += 1
    return out

# ─────────────────────────────────────────────────────────────────────────────
# EXCEL HELPERS
# ─────────────────────────────────────────────────────────────────────────────
def _style_worksheet(ws, df_clean, lang="EN"):
    from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    from openpyxl.formatting.rule import DataBarRule
    if lang == "AR":
        ws.sheet_view.rightToLeft = True
    # White professional theme
    hdr_fill  = PatternFill("solid", fgColor="1A7A82")   # teal header
    hdr_font  = Font(bold=True, color="FFFFFF", size=11, name="Calibri")
    hdr_align = Alignment(horizontal="center", vertical="center")
    thin      = Side(border_style="thin", color="D0D0D0")
    border    = Border(left=thin, right=thin, top=thin, bottom=thin)
    alt_fill  = PatternFill("solid", fgColor="F2FAFA")   # very light teal
    zero_fill = PatternFill("solid", fgColor="FFF3CD")   # light amber for zero
    zero_font = Font(color="856404", bold=True, name="Calibri")
    norm_font = Font(name="Calibri", size=10, color="333333")
    num_align = Alignment(horizontal="right",  vertical="center")
    ctr_align = Alignment(horizontal="center", vertical="center")
    tot_fill  = PatternFill("solid", fgColor="E8F5F6")   # light teal total row
    tot_font  = Font(bold=True, name="Calibri", color="1A7A82")
    max_row   = ws.max_row
    max_col   = ws.max_column
    ws.row_dimensions[1].height = 28
    for col_num in range(1, max_col + 1):
        cell = ws.cell(row=1, column=col_num)
        cell.fill = hdr_fill; cell.font = hdr_font
        cell.alignment = hdr_align; cell.border = border
    col_names = [ws.cell(row=1, column=c).value for c in range(1, max_col + 1)]
    on_hand_col = None
    for i, name in enumerate(col_names, 1):
        if name in ("On Hand", "متوفر"): on_hand_col = i
    for row in ws.iter_rows(min_row=2, max_row=max_row):
        is_zero = False
        if on_hand_col:
            val = ws.cell(row=row[0].row, column=on_hand_col).value
            is_zero = (val is None or
                       str(val).strip() in ['0','Not Available','غير متوفر','—','-','']
                       or val == 0)
        for cell in row:
            cell.border = border
            cell.font   = zero_font if is_zero else norm_font
            if is_zero:              cell.fill = zero_fill
            elif cell.row % 2 == 0: cell.fill = alt_fill
            cell.alignment = num_align if isinstance(cell.value, (int, float)) else ctr_align
        ws.row_dimensions[row[0].row].height = 18
    for col_num in range(1, max_col + 1):
        col_letter = get_column_letter(col_num)
        max_len = 0
        for r in ws.iter_rows(min_col=col_num, max_col=col_num):
            for cell in r:
                if cell.value: max_len = max(max_len, len(str(cell.value)))
        ws.column_dimensions[col_letter].width = min(max(max_len + 3, 12), 45)
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(max_col)}{max_row}"
    if on_hand_col and max_row > 1:
        col_letter = get_column_letter(on_hand_col)
        ws.conditional_formatting.add(
            f"{col_letter}2:{col_letter}{max_row}",
            DataBarRule(start_type="min", end_type="max", color="1A7A82"))
    total_row = max_row + 1
    ws.cell(row=total_row, column=1, value="TOTAL")
    ws.cell(row=total_row, column=1).font      = tot_font
    ws.cell(row=total_row, column=1).fill      = tot_fill
    ws.cell(row=total_row, column=1).alignment = ctr_align
    if on_hand_col:
        col = get_column_letter(on_hand_col)
        ws.cell(row=total_row, column=on_hand_col,
                value=f"=SUM({col}2:{col}{max_row})")
        ws.cell(row=total_row, column=on_hand_col).font      = tot_font
        ws.cell(row=total_row, column=on_hand_col).fill      = tot_fill
        ws.cell(row=total_row, column=on_hand_col).alignment = ctr_align
    ws.row_dimensions[total_row].height = 20
    ws.sheet_properties.tabColor = "4AACB4"
    footer_row = total_row + 2
    ws.cell(row=footer_row, column=1,
            value=f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}  |  SWAG Dashboard")
    ws.cell(row=footer_row, column=1).font = Font(italic=True, color="1A7A82", size=9, name="Calibri")
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToPage   = True
    ws.page_setup.fitToWidth  = 1
    ws.print_title_rows       = "1:1"
    ws.sheet_view.zoomScale   = 85

def to_csv(df):
    return df.drop(columns=["_status"], errors="ignore").to_csv(index=False).encode("utf-8-sig")

def to_excel(df):
    lang  = st.session_state.get('lang', 'EN')
    buf   = io.BytesIO()
    clean = df.drop(columns=['_status','_avail'], errors='ignore').copy()

    # Clean product names — remove [CODE] prefix from display_name
    if "Product" in clean.columns:
        def _strip_bracket(v):
            s=str(v or "").strip()
            if s.startswith("[") and "]" in s:
                end=s.index("]"); part=s[end+1:].strip()
                if part: return part
            return s
        clean["Product"]=clean["Product"].apply(_strip_bracket)

    oh    = 'On Hand' if 'On Hand' in clean.columns else ('متوفر' if 'متوفر' in clean.columns else None)
    if oh:
        na = 'غير متوفر' if lang == 'AR' else 'Not Available'
        clean[oh] = clean[oh].apply(
            lambda x: na if (pd.isna(x) or str(x).strip() in ['0','']) or x == 0 else x)
    desired = [t("Model Code","رمز الموديل"), t("System","النظام"),
               t("Branch","الفرع"), t("Location","الموقع"),
               t("Sale Price","سعر البيع"), t("On Hand","متوفر")]
    ordered  = [c for c in desired if c in clean.columns]
    remaining = [c for c in clean.columns if c not in ordered]
    clean    = clean[ordered + remaining]
    with pd.ExcelWriter(buf, engine='openpyxl') as w:
        clean.to_excel(w, index=False, sheet_name='Data')
        _style_worksheet(w.sheets['Data'], clean, lang=lang)
    return buf.getvalue()

def to_excel_season(comp_df, long_df, branch_df, size_df, season_name, active_systems):
    """
    Dedicated Season Comparison Excel export.
    Sheets:
      1. Summary    — KPIs + stock value per system
      2. Company    — Model × System qty+price matrix
      3. Branch     — Model × Branch qty matrix
      4. Size       — Base model × Size pivot
      5. NOT AVAILABLE — models missing per system
      6. Price Gap  — models with 10%+ price diff
    """
    from openpyxl.styles import (PatternFill, Font, Alignment,
                                  Border, Side, GradientFill)
    from openpyxl.utils import get_column_letter
    from openpyxl.styles.differential import DifferentialStyle
    from openpyxl.formatting.rule import ColorScaleRule, DataBarRule
    from datetime import datetime

    buf = io.BytesIO()

    # ── Color palette ────────────────────────────────────────────────────────
    C_TEAL     = "1A7A82"
    C_TEAL_LT  = "EEF9FA"
    C_TEAL_MID = "C5E8EA"
    C_GOLD     = "B45309"
    C_GOLD_LT  = "FFFBEB"
    C_RED      = "DC2626"
    C_RED_LT   = "FEF2F2"
    C_GREEN    = "059669"
    C_GREEN_LT = "D1FAE5"
    C_GREY_HDR = "374151"
    C_GREY_ROW = "F9FAFB"
    C_WHITE    = "FFFFFF"
    C_BLACK    = "111827"
    C_BORDER   = "E2E8F0"

    def _thin(color=C_BORDER):
        s = Side(border_style="thin", color=color)
        return Border(left=s, right=s, top=s, bottom=s)

    def _hdr_style(ws, row, bg=C_TEAL, fg=C_WHITE, sz=11):
        for cell in ws[row]:
            if cell.value is None: continue
            cell.fill = PatternFill("solid", fgColor=bg)
            cell.font = Font(bold=True, color=fg, size=sz, name="Calibri")
            cell.alignment = Alignment(horizontal="center", vertical="center",
                                       wrap_text=True)
            cell.border = _thin(bg)
        ws.row_dimensions[row].height = 32

    def _style_data_rows(ws, start_row, end_row, max_col,
                         na_col_indices=None):
        """Style all data rows with alternating fills + NOT AVAILABLE red."""
        for r in range(start_row, end_row + 1):
            is_even = (r - start_row) % 2 == 0
            row_fill = PatternFill("solid", fgColor=C_GREY_ROW if is_even else C_WHITE)
            for c in range(1, max_col + 1):
                cell = ws.cell(r, c)
                val  = cell.value
                # NOT AVAILABLE → red
                if str(val) == "NOT AVAILABLE":
                    cell.fill = PatternFill("solid", fgColor=C_RED_LT)
                    cell.font = Font(bold=True, color=C_RED, size=10, name="Calibri",
                                     italic=False)
                    cell.alignment = Alignment(horizontal="center", vertical="center")
                else:
                    cell.fill = row_fill
                    is_num   = isinstance(val, (int, float)) and val == val
                    cell.font = Font(
                        color=C_TEAL if (na_col_indices and c in na_col_indices)
                              else (C_BLACK if is_num else C_GREY_HDR),
                        bold=is_num, size=10, name="Calibri")
                    cell.alignment = Alignment(
                        horizontal="right" if is_num else "left",
                        vertical="center")
                cell.border = _thin()

    def _freeze_and_filter(ws, cell="B2"):
        ws.freeze_panes = cell
        ws.auto_filter.ref = ws.dimensions
        ws.sheet_view.showGridLines = False

    def _col_widths(ws, max_row=200):
        for col in ws.columns:
            max_len = 0
            col_letter = get_column_letter(col[0].column)
            for cell in col[:min(max_row, len(col))]:
                try:
                    max_len = max(max_len, len(str(cell.value or "")))
                except: pass
            ws.column_dimensions[col_letter].width = min(max(max_len + 3, 10), 42)

    with pd.ExcelWriter(buf, engine="openpyxl") as writer:

        # ══════════════════════════════════════════════════════════════
        # SHEET 1: SUMMARY
        # ══════════════════════════════════════════════════════════════
        wb = writer.book

        ws_sum = wb.create_sheet("Summary")
        ws_sum.sheet_view.showGridLines = False

        # Title block
        ws_sum.merge_cells("A1:D1")
        t1 = ws_sum["A1"]
        t1.value = f"SWAG Season Report — {season_name}"
        t1.font  = Font(bold=True, size=18, color=C_TEAL, name="Calibri")
        t1.alignment = Alignment(horizontal="left", vertical="center")
        ws_sum.row_dimensions[1].height = 40

        ws_sum.merge_cells("A2:D2")
        t2 = ws_sum["A2"]
        t2.value = datetime.now().strftime("Generated: %Y-%m-%d %H:%M")
        t2.font  = Font(italic=True, size=10, color=C_GREY_HDR, name="Calibri")
        ws_sum.row_dimensions[2].height = 20

        ws_sum.row_dimensions[3].height = 10  # spacer

        # KPI table
        kpi_headers = ["Metric", "Value"]
        for ci, h in enumerate(kpi_headers, 1):
            c = ws_sum.cell(4, ci, h)
            c.fill = PatternFill("solid", fgColor=C_TEAL)
            c.font = Font(bold=True, color=C_WHITE, size=11, name="Calibri")
            c.alignment = Alignment(horizontal="center", vertical="center")
            c.border = _thin(C_TEAL)
        ws_sum.row_dimensions[4].height = 28

        _long_ok = long_df[long_df.get("_na","") != "NOT AVAILABLE"] if "_na" in long_df.columns else long_df
        total_models = long_df["Model Code"].nunique() if "Model Code" in long_df.columns else 0
        total_units  = int(_long_ok["Qty"].sum()) if "Qty" in _long_ok.columns else 0
        n_branches   = _long_ok[_long_ok.get("Branch","—") != "—"]["Branch"].nunique() if "Branch" in _long_ok.columns else 0
        n_systems    = len(active_systems)

        kpi_data = [
            ("Season", season_name),
            ("Total Models", f"{total_models:,}"),
            ("Total Units", f"{total_units:,}"),
            ("Systems", n_systems),
            ("Branches with Stock", n_branches),
        ]
        # Add value per system
        for sk in active_systems:
            sdf = _long_ok[_long_ok["System"]==sk] if "System" in _long_ok.columns else pd.DataFrame()
            if not sdf.empty and "Qty" in sdf.columns and "Price" in sdf.columns:
                sv = (sdf.groupby("Model Code").agg({"Qty":"sum","Price":"max"})
                       .assign(v=lambda d:d["Qty"]*d["Price"])["v"].sum())
                try:
                    from streamlit import secrets
                    sname = secrets.get(sk,{}).get("name",sk)
                except: sname = sk
                kpi_data.append((f"{sname} — Units", f"{int(sdf['Qty'].sum()):,}"))
                kpi_data.append((f"{sname} — Stock Value", f"{sv:,.0f} SAR"))

        for ri, (metric, val) in enumerate(kpi_data, 5):
            is_even = ri % 2 == 0
            row_fill = PatternFill("solid", fgColor=C_TEAL_LT if is_even else C_WHITE)
            mc = ws_sum.cell(ri, 1, metric)
            vc = ws_sum.cell(ri, 2, val)
            for cc in [mc, vc]:
                cc.fill = row_fill
                cc.font = Font(
                    bold=(cc==vc), size=11, name="Calibri",
                    color=C_TEAL if cc==vc else C_BLACK)
                cc.alignment = Alignment(horizontal="left" if cc==mc else "right",
                                          vertical="center")
                cc.border = _thin()
            ws_sum.row_dimensions[ri].height = 24

        ws_sum.column_dimensions["A"].width = 32
        ws_sum.column_dimensions["B"].width = 22
        ws_sum.sheet_properties.tabColor = C_TEAL

        # ══════════════════════════════════════════════════════════════
        # SHEET 2: COMPANY MATRIX
        # ══════════════════════════════════════════════════════════════
        if comp_df is not None and not comp_df.empty:
            clean_comp = comp_df.drop(columns=["_na"], errors="ignore").copy()
            # Clean product names
            if "Product" in clean_comp.columns:
                clean_comp["Product"] = clean_comp["Product"].apply(
                    lambda v: (v[v.index("]")+1:].strip()
                               if str(v).startswith("[") and "]" in str(v) else v))

            clean_comp.to_excel(writer, index=False, sheet_name="Company")
            ws_c = writer.sheets["Company"]
            _hdr_style(ws_c, 1)

            # Find NOT AVAILABLE col indices
            na_cols = []
            for ci, col in enumerate(clean_comp.columns, 1):
                if "Qty" in str(col):
                    na_cols.append(ci)

            max_r = ws_c.max_row
            max_c = ws_c.max_column
            if max_r > 1:
                _style_data_rows(ws_c, 2, max_r, max_c, na_col_indices=na_cols)

            # Color scale on Qty columns (green = high, white = 0)
            for ci in na_cols:
                col_letter = get_column_letter(ci)
                try:
                    ws_c.conditional_formatting.add(
                        f"{col_letter}2:{col_letter}{max_r}",
                        ColorScaleRule(
                            start_type="num", start_value=0,
                            start_color="FFFFFF",
                            mid_type="percentile", mid_value=50,
                            mid_color=C_TEAL_MID,
                            end_type="max", end_color=C_TEAL))
                except: pass

            # Total column bold gold
            if "Total" in clean_comp.columns:
                tc_idx = list(clean_comp.columns).index("Total") + 1
                tc_letter = get_column_letter(tc_idx)
                for r in range(2, max_r + 1):
                    cell = ws_c.cell(r, tc_idx)
                    if str(cell.value) != "NOT AVAILABLE":
                        cell.font = Font(bold=True, color=C_GOLD, size=11, name="Calibri")
                        cell.fill = PatternFill("solid", fgColor=C_GOLD_LT)

            _freeze_and_filter(ws_c, "C2")
            _col_widths(ws_c)
            ws_c.sheet_properties.tabColor = C_TEAL

        # ══════════════════════════════════════════════════════════════
        # SHEET 3: BRANCH MATRIX
        # ══════════════════════════════════════════════════════════════
        if branch_df is not None and not branch_df.empty:
            branch_df.to_excel(writer, index=False, sheet_name="Branch")
            ws_b = writer.sheets["Branch"]
            _hdr_style(ws_b, 1)
            max_rb = ws_b.max_row
            max_cb = ws_b.max_column
            if max_rb > 1:
                _style_data_rows(ws_b, 2, max_rb, max_cb)
            _freeze_and_filter(ws_b, "C2")
            _col_widths(ws_b)
            ws_b.sheet_properties.tabColor = C_TEAL

        # ══════════════════════════════════════════════════════════════
        # SHEET 4: SIZE PIVOT
        # ══════════════════════════════════════════════════════════════
        if size_df is not None and not size_df.empty:
            size_df.to_excel(writer, index=False, sheet_name="Sizes")
            ws_s = writer.sheets["Sizes"]
            _hdr_style(ws_s, 1, bg="374151")
            max_rs = ws_s.max_row
            max_cs = ws_s.max_column
            if max_rs > 1:
                _style_data_rows(ws_s, 2, max_rs, max_cs)
            _freeze_and_filter(ws_s, "C2")
            _col_widths(ws_s)
            ws_s.sheet_properties.tabColor = "374151"

        # ══════════════════════════════════════════════════════════════
        # SHEET 5: NOT AVAILABLE (models missing per system)
        # ══════════════════════════════════════════════════════════════
        if comp_df is not None and not comp_df.empty:
            na_rows = []
            for _, row in comp_df.iterrows():
                for col in comp_df.columns:
                    if "Qty" in str(col) and str(row.get(col,"")) == "NOT AVAILABLE":
                        sys_name = col.replace(" Qty","")
                        na_rows.append({
                            "Model Code": row.get("Model Code",""),
                            "Product":    row.get("Product",""),
                            "Season":     row.get("Season",""),
                            "Missing In": sys_name,
                        })
            if na_rows:
                na_df = pd.DataFrame(na_rows)
                na_df.to_excel(writer, index=False, sheet_name="NOT AVAILABLE")
                ws_na = writer.sheets["NOT AVAILABLE"]
                _hdr_style(ws_na, 1, bg=C_RED, fg=C_WHITE)
                for r in range(2, ws_na.max_row + 1):
                    for c in range(1, ws_na.max_column + 1):
                        cell = ws_na.cell(r, c)
                        cell.fill = PatternFill("solid",
                            fgColor=C_RED_LT if r % 2 == 0 else C_WHITE)
                        cell.font = Font(color=C_BLACK, size=10, name="Calibri")
                        cell.alignment = Alignment(horizontal="left", vertical="center")
                        cell.border = _thin()
                _freeze_and_filter(ws_na, "B2")
                _col_widths(ws_na)
                ws_na.sheet_properties.tabColor = C_RED

        # ══════════════════════════════════════════════════════════════
        # SHEET 6: PRICE GAP
        # ══════════════════════════════════════════════════════════════
        if comp_df is not None and not comp_df.empty:
            price_cols = {c.replace(" Price",""): c
                          for c in comp_df.columns if " Price" in str(c)}
            pg_rows = []
            for _, row in comp_df.iterrows():
                prices = {}
                for sn, pc in price_cols.items():
                    v = row.get(pc, 0)
                    try:
                        fv = float(v)
                        if fv > 0: prices[sn] = fv
                    except: pass
                if len(prices) < 2: continue
                mn, mx = min(prices.values()), max(prices.values())
                if mn > 0 and (mx - mn) / mn * 100 >= 10:
                    pg_rows.append({
                        "Model Code":  row.get("Model Code",""),
                        "Product":     row.get("Product",""),
                        "Min Price":   round(mn, 2),
                        "Max Price":   round(mx, 2),
                        "Diff %":      round((mx-mn)/mn*100, 1),
                        "Cheapest In": min(prices, key=prices.get),
                        "Highest In":  max(prices, key=prices.get),
                    })
            if pg_rows:
                pg_df = pd.DataFrame(pg_rows).sort_values("Diff %", ascending=False)
                pg_df.to_excel(writer, index=False, sheet_name="Price Gap")
                ws_pg = writer.sheets["Price Gap"]
                _hdr_style(ws_pg, 1, bg="B45309", fg=C_WHITE)
                for r in range(2, ws_pg.max_row + 1):
                    for c in range(1, ws_pg.max_column + 1):
                        cell = ws_pg.cell(r, c)
                        cell.fill = PatternFill("solid",
                            fgColor=C_GOLD_LT if r % 2 == 0 else C_WHITE)
                        cell.font = Font(color=C_BLACK, size=10, name="Calibri",
                                         bold=isinstance(cell.value, float))
                        cell.alignment = Alignment(
                            horizontal="right" if isinstance(cell.value, float)
                                       else "left",
                            vertical="center")
                        cell.border = _thin()
                _freeze_and_filter(ws_pg, "B2")
                _col_widths(ws_pg)
                ws_pg.sheet_properties.tabColor = "B45309"

        # Remove default empty sheet
        if "Sheet" in wb.sheetnames:
            del wb["Sheet"]

        # Set Summary as first sheet
        wb.move_sheet("Summary", offset=-len(wb.sheetnames))

    return buf.getvalue()


def to_excel_bulk(df):
    lang    = st.session_state.get("lang", "EN")
    buf     = io.BytesIO()
    sys_col = t("System", "النظام")
    desired = [t("Model Code","رمز الموديل"), t("System","النظام"),
               t("Branch","الفرع"), t("Location","الموقع"),
               t("Sale Price","سعر البيع"), t("On Hand","متوفر")]
    with pd.ExcelWriter(buf, engine="openpyxl") as w:
        def _ws(data, name):
            c  = data.drop(columns=["_status"], errors="ignore").copy()
            oh = t("On Hand", "متوفر")
            if oh in c.columns:
                na = 'غير متوفر' if lang == 'AR' else 'Not Available'
                c[oh] = c[oh].apply(
                    lambda x: na if (pd.isna(x) or str(x).strip() in ['0','']) or x == 0 else x)
            ordered   = [col for col in desired if col in c.columns]
            remaining = [col for col in c.columns if col not in ordered]
            c = c[ordered + remaining]
            c.to_excel(w, index=False, sheet_name=name[:31])
            _style_worksheet(w.sheets[name[:31]], c, lang=lang)
        _ws(df, t("All Systems", "كل الأنظمة"))
        if sys_col in df.columns:
            for key in SYSTEM_KEYS:
                nm  = get_system_name(key)
                sub = df[df[sys_col] == nm]
                if not sub.empty:
                    _ws(sub, nm)
    return buf.getvalue()

# ─────────────────────────────────────────────────────────────────────────────
# PURCHASE SUMMARY
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_data(ttl=3600, show_spinner=False)
def get_purchase_summary_by_model(model_codes_tuple, date_from, date_to, system_key="SWAG"):
    empty = pd.DataFrame(columns=["Model Code", "Purchase Qty"])
    cfg = get_system_config(system_key)
    if not cfg: return empty
    ar = _auth(cfg["url"], cfg["db"], cfg["user"], cfg["api_key"])
    if not ar["ok"]: return empty
    uid = ar["uid"]; u = cfg["url"]; db = cfg["db"]; ak = cfg["api_key"]
    try:
        dom = [
            ["order_id.state", "in", ["purchase", "done"]],
            ["order_id.date_order", ">=", f"{date_from} 00:00:00"],
            ["order_id.date_order", "<=", f"{date_to} 23:59:59"],
        ]
        if model_codes_tuple:
            dom.append(["product_id.default_code", "in", list(model_codes_tuple)])
        lines = _x(u, db, uid, ak, "purchase.order.line", "search_read", [dom],
                   {"fields": ["product_id", "product_qty"], "limit": 10000, "order": "id desc"})
        if not lines: return empty
        pids = list({l["product_id"][0] for l in lines if isinstance(l.get("product_id"), list)})
        prods = _x(u, db, uid, ak, "product.product", "search_read",
                   [[["id", "in", pids]]],
                   {"fields": ["id", "default_code"], "limit": len(pids) + 10})
        pmap = {p["id"]: p for p in prods}
        agg = {}
        for line in lines:
            pid  = line["product_id"][0] if isinstance(line.get("product_id"), list) else None
            mc   = pmap.get(pid, {}).get("default_code", "").strip()
            if not mc: continue
            agg[mc] = agg.get(mc, 0) + float(line.get("product_qty") or 0)
        if not agg: return empty
        df = pd.DataFrame([{"Model Code": mc, "Purchase Qty": qty} for mc, qty in agg.items()])
        return df.groupby("Model Code", as_index=False)["Purchase Qty"].sum()
    except Exception:
        return empty

# ─────────────────────────────────────────────────────────────────────────────
# PURCHASE HISTORY
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_data(ttl=1800, show_spinner=False)
def fetch_swag_purchase_history(model_code, date_from, date_to, system_key="SWAG"):
    cols = ["Date","PO","Vendor","Brand Category","Category",
            "Model Code","Product","Qty","Unit Price","Subtotal"]
    empty = pd.DataFrame(columns=cols)
    cfg = get_system_config(system_key)
    if not cfg: return empty
    ar = _auth(cfg["url"], cfg["db"], cfg["user"], cfg["api_key"])
    if not ar["ok"]: return empty
    uid = ar["uid"]; u = cfg["url"]; db = cfg["db"]; ak = cfg["api_key"]
    try:
        dom = [
            ["order_id.state", "in", ["purchase", "done"]],
            ["order_id.date_order", ">=", f"{date_from} 00:00:00"],
            ["order_id.date_order", "<=", f"{date_to} 23:59:59"],
        ]
        if model_code and model_code.strip():
            dom.append(["product_id.default_code", "=", model_code.strip()])
        lines = _x(u, db, uid, ak, "purchase.order.line", "search_read", [dom],
                   {"fields": ["order_id","product_id","product_qty","price_unit"],
                    "limit": 5000, "order": "order_id desc"})
        if not lines: return empty
        oids = list({l["order_id"][0] for l in lines if isinstance(l.get("order_id"), list)})
        pids = list({l["product_id"][0] for l in lines if isinstance(l.get("product_id"), list)})
        orders  = _x(u, db, uid, ak, "purchase.order", "search_read",
                     [[["id","in",oids]]],
                     {"fields":["id","name","partner_id","date_order"],"limit":len(oids)+10})
        omap    = {o["id"]: o for o in orders}
        prods   = _x(u, db, uid, ak, "product.product", "search_read",
                     [[["id","in",pids]]],
                     {"fields":["id","default_code","display_name","categ_id","product_tmpl_id"],
                      "limit":len(pids)+10})
        pmap    = {p["id"]: p for p in prods}
        tids    = list({p["product_tmpl_id"][0] for p in prods
                        if isinstance(p.get("product_tmpl_id"), list)})
        tmap    = {}
        if tids:
            try:
                tmpls = _x(u, db, uid, ak, "product.template", "search_read",
                           [[["id","in",tids]]],
                           {"fields":["id","x_brand_category_id"],"limit":len(tids)+10})
                tmap = {t_["id"]: t_ for t_ in tmpls}
            except Exception:
                pass
        rows = []
        for line in lines:
            oid   = line["order_id"][0] if isinstance(line.get("order_id"), list) else None
            pid   = line["product_id"][0] if isinstance(line.get("product_id"), list) else None
            order = omap.get(oid, {})
            prod  = pmap.get(pid, {})
            raw_d = order.get("date_order") or ""
            try:    ds = datetime.strptime(raw_d, "%Y-%m-%d %H:%M:%S").strftime("%Y-%m-%d")
            except: ds = raw_d[:10] if raw_d else "—"
            partner = order.get("partner_id")
            vendor  = partner[1] if isinstance(partner, list) else (str(partner) if partner else "—")
            categ   = prod.get("categ_id")
            category = categ[1] if isinstance(categ, list) else (str(categ) if categ else "")
            brand_category = ""
            tr = prod.get("product_tmpl_id")
            if isinstance(tr, list) and tr:
                tmpl = tmap.get(tr[0], {})
                bc   = tmpl.get("x_brand_category_id")
                if isinstance(bc, list): brand_category = bc[1] if len(bc) > 1 else ""
                elif bc: brand_category = str(bc)
            qty   = float(line.get("product_qty") or 0)
            price = float(line.get("price_unit") or 0)
            rows.append({
                "Date": ds, "PO": order.get("name") or "—",
                "Vendor": vendor, "Brand Category": brand_category,
                "Category": category,
                "Model Code": prod.get("default_code") or "",
                "Product": prod.get("display_name") or "",
                "Qty": qty, "Unit Price": price,
                "Subtotal": round(qty * price, 2),
            })
        if not rows: return empty
        return pd.DataFrame(rows).sort_values(by="Date", ascending=False).reset_index(drop=True)
    except Exception:
        return empty

# ─────────────────────────────────────────────────────────────────────────────
# SALES HISTORY
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_data(ttl=3600, show_spinner=False)
def fetch_swag_sales_history(model_code=None, date_from=None, date_to=None, system_key="SWAG"):
    empty = pd.DataFrame(columns=[
        "Date","SO","Customer","Branch","Brand Category","Category",
        "Model Code","Product","Qty","Unit Price","Subtotal"])
    cfg = get_system_config(system_key)
    if not cfg: return empty
    ar = _auth(cfg["url"], cfg["db"], cfg["user"], cfg["api_key"])
    if not ar["ok"]: return empty
    uid = ar["uid"]; u, db, ak = cfg["url"], cfg["db"], cfg["api_key"]
    try:
        dom = [
            ["order_id.state","in",["sale","done"]],
            ["order_id.date_order",">=",f"{date_from} 00:00:00"],
            ["order_id.date_order","<=",f"{date_to} 23:59:59"],
        ]
        if model_code:
            dom.append(["product_id.default_code","=like",f"{model_code}%"])
        lines = _x(u, db, uid, ak, "sale.order.line", "search_read", [dom],
                   {"fields":["order_id","product_id","product_uom_qty","price_unit","price_subtotal"],
                    "limit":15000,"order":"order_id desc"})
        if not lines: return empty
        oids  = list({l["order_id"][0] for l in lines if isinstance(l.get("order_id"), list)})
        orders = _x(u, db, uid, ak, "sale.order", "search_read",
                    [[["id","in",oids]]],
                    {"fields":["id","name","partner_id","date_order","branch_id"],
                     "limit":len(oids)+10})
        omap  = {o["id"]: o for o in orders}
        pids  = list({l["product_id"][0] for l in lines if isinstance(l.get("product_id"), list)})
        prods = _x(u, db, uid, ak, "product.product", "search_read",
                   [[["id","in",pids]]],
                   {"fields":["id","default_code","name","categ_id","product_tmpl_id"],
                    "limit":len(pids)+10})
        pmap  = {p["id"]: p for p in prods}
        tids  = list({p["product_tmpl_id"][0] for p in prods
                      if isinstance(p.get("product_tmpl_id"), list)})
        tmap  = {}
        if tids:
            try:
                tmpls = _x(u, db, uid, ak, "product.template", "search_read",
                           [[["id","in",tids]]],
                           {"fields":["id","x_studio_brand_category"],"limit":len(tids)+10})
                tmap = {tt["id"]: tt for tt in tmpls}
            except Exception:
                pass
        rows = []
        for line in lines:
            oid = line["order_id"][0] if isinstance(line.get("order_id"), list) else None
            pid = line["product_id"][0] if isinstance(line.get("product_id"), list) else None
            o   = omap.get(oid, {})
            p   = pmap.get(pid, {})
            tr  = p.get("product_tmpl_id")
            tid = tr[0] if isinstance(tr, list) else tr
            tmpl = tmap.get(tid, {})
            br   = o.get("branch_id")
            branch = br[1] if isinstance(br, list) and len(br)>1 else (str(br) if br else "Unknown")
            cat  = p.get("categ_id")
            categ = cat[1] if isinstance(cat, list) and len(cat)>1 else (str(cat) if cat else "")
            bcr  = tmpl.get("x_studio_brand_category", "")
            brand_cat = bcr[1] if isinstance(bcr, list) and len(bcr)>1 else (str(bcr) if bcr else "")
            partner = o.get("partner_id")
            customer = partner[1] if isinstance(partner, list) and len(partner)>1 else (str(partner) if partner else "")
            pname = line.get("product_id")
            pdisplay = pname[1] if isinstance(pname, list) and len(pname)>1 else p.get("name","")
            raw_d = str(o.get("date_order",""))
            rows.append({
                "Date": raw_d[:10] if raw_d else "",
                "SO": o.get("name",""), "Customer": customer,
                "Branch": branch, "Brand Category": brand_cat or "(No Brand)",
                "Category": categ or "(No Category)",
                "Model Code": str(p.get("default_code","")).strip(),
                "Product": pdisplay,
                "Qty": float(line.get("product_uom_qty") or 0),
                "Unit Price": float(line.get("price_unit") or 0),
                "Subtotal": float(line.get("price_subtotal") or 0),
            })
        df = pd.DataFrame(rows)
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        return df.sort_values("Date", ascending=False).reset_index(drop=True)
    except Exception:
        return empty


# ─────────────────────────────────────────────────────────────────────────────
# DEAD STOCK FINDER — SWAG only (FAST VERSION)
# Strategy:
#   - Use product.product qty_available directly (no quant scan)
#   - Get last sale via a SINGLE search_read with date filter + group_by trick
#   - Chunk size 1000 to minimize API round trips
#   - Cache 10 min so repeat runs are instant
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_data(ttl=600, show_spinner=False)
def fetch_dead_stock(threshold_days=60, system_key="SWAG",
                     _progress=None, _status_text=None):
    """
    _progress     : st.progress() object — updated 0.0→1.0
    _status_text  : st.empty()     object — live step messages
    Returns (df, is_partial) tuple.
      is_partial=True  means timeout/error interrupted midway — partial results returned
      is_partial=False means full run completed
    """
    empty_cols = [
        "Model Code","Product","Category","On Hand",
        "Unit Price","Frozen Value (SAR)",
        "Last Sale Date","Days Since Sale","Status"
    ]
    empty = pd.DataFrame(columns=empty_cols)

    def _prog(pct, msg=""):
        if _progress:
            _progress.progress(min(pct, 1.0))
        if _status_text and msg:
            _status_text.markdown(
                f"<div class='info-banner' style='margin:4px 0;'>{msg}</div>",
                unsafe_allow_html=True)

    cfg = get_system_config(system_key)
    if not cfg:
        _prog(1.0, "No config found for system.")
        return empty, False
    ar = _auth(cfg["url"], cfg["db"], cfg["user"], cfg["api_key"])
    if not ar["ok"]:
        _prog(1.0, f"Auth failed: {ar['error']}")
        return empty, False
    uid = ar["uid"]; u, db, ak = cfg["url"], cfg["db"], cfg["api_key"]

    today  = datetime.now().date()
    cutoff = (today - timedelta(days=threshold_days)).strftime("%Y-%m-%d")
    rows         = []
    is_partial   = False
    last_sale_map= {}

    try:
        # ── Step 1: In-stock products ────────────────────────────────────
        _prog(0.05, t(
            "Step 1/4 — Loading in-stock products...",
            "الخطوة 1/4 — تحميل المنتجات المتوفرة..."))

        all_prods = _x(u, db, uid, ak, "product.product", "search_read",
                       [[["qty_available",">",0],["sale_ok","=",True]]],
                       {"fields":["id","default_code","display_name",
                                  "categ_id","list_price","qty_available"],
                        "limit":10000,"order":"default_code asc"})

        if not all_prods:
            _prog(1.0, t("No in-stock products found.","لا توجد منتجات في المخزون."))
            return empty, False

        all_pids = [p["id"] for p in all_prods]
        prod_map = {p["id"]: p for p in all_prods}
        _prog(0.15, t(
            f"Step 1/4 — Found {len(all_pids):,} in-stock products.",
            f"الخطوة 1/4 — تم العثور على {len(all_pids):,} منتج في المخزون."))

        # ── Step 2: Recently sold pids (single fast call) ────────────────
        _prog(0.20, t(
            f"Step 2/4 — Checking recent sales (last {threshold_days} days)...",
            f"الخطوة 2/4 — فحص المبيعات الأخيرة (آخر {threshold_days} يوم)..."))

        recent_sol = _x(u, db, uid, ak, "sale.order.line", "search_read",
                        [[["product_id","in",all_pids],
                          ["order_id.state","in",["sale","done"]],
                          ["order_id.date_order",">=",f"{cutoff} 00:00:00"]]],
                        {"fields":["product_id"],"limit":50000})

        recently_sold = set()
        for ln in (recent_sol or []):
            pid = ln["product_id"][0] if isinstance(ln.get("product_id"),list) else None
            if pid: recently_sold.add(pid)

        dead_pids = [p for p in all_pids if p not in recently_sold]
        _prog(0.35, t(
            f"Step 2/4 — {len(dead_pids):,} items have no recent sale (dead candidates).",
            f"الخطوة 2/4 — {len(dead_pids):,} صنف بلا مبيعات حديثة (مرشحون للركود)."))

        if not dead_pids:
            _prog(1.0, t(
                "All products sold recently — no dead stock!",
                "جميع المنتجات بيعت مؤخراً — لا مخزون راكد!"))
            return empty, False

        # ── Step 3: Last sale date per dead candidate ────────────────────
        # Smaller chunk = more progress updates + less timeout risk
        CHUNK      = 200
        n_chunks   = max(1, (len(dead_pids) + CHUNK - 1) // CHUNK)
        prog_start = 0.35
        prog_end   = 0.85

        _prog(prog_start, t(
            f"Step 3/4 — Fetching sale history for {len(dead_pids):,} items "
            f"({n_chunks} batches)...",
            f"الخطوة 3/4 — جلب تاريخ المبيعات لـ {len(dead_pids):,} صنف "
            f"({n_chunks} دفعة)..."))

        for batch_idx, i in enumerate(range(0, len(dead_pids), CHUNK)):
            chunk = dead_pids[i:i+CHUNK]
            batch_num = batch_idx + 1

            # live progress per batch
            pct = prog_start + (prog_end - prog_start) * (batch_idx / n_chunks)
            _prog(pct, t(
                f"Step 3/4 — Batch {batch_num}/{n_chunks} "
                f"({min(i+CHUNK, len(dead_pids)):,}/{len(dead_pids):,} items)...",
                f"الخطوة 3/4 — الدفعة {batch_num}/{n_chunks} "
                f"({min(i+CHUNK, len(dead_pids)):,}/{len(dead_pids):,} صنف)..."))

            try:
                sol_chunk = _x(u, db, uid, ak, "sale.order.line", "search_read",
                               [[["product_id","in",chunk],
                                 ["order_id.state","in",["sale","done"]]]],
                               {"fields":["product_id","order_id"],
                                "limit":50000,"order":"id desc"})
            except Exception as chunk_err:
                # One batch failed — mark partial and continue with what we have
                is_partial = True
                _prog(pct, t(
                    f"⚠️ Batch {batch_num} failed ({chunk_err}) — continuing with partial results.",
                    f"⚠️ فشلت الدفعة {batch_num} — متابعة بنتائج جزئية."))
                continue

            if not sol_chunk: continue

            oids = list({ln["order_id"][0] for ln in sol_chunk
                         if isinstance(ln.get("order_id"),list)})
            if not oids: continue

            try:
                orders_ch = _x(u, db, uid, ak, "sale.order", "search_read",
                               [[["id","in",oids]]],
                               {"fields":["id","date_order"],
                                "limit":len(oids)+5})
            except Exception:
                is_partial = True
                continue

            odate = {}
            for o in orders_ch:
                raw = o.get("date_order","")
                if raw:
                    try:
                        odate[o["id"]] = datetime.strptime(
                            raw, "%Y-%m-%d %H:%M:%S").date()
                    except Exception:
                        pass

            for ln in sol_chunk:
                pid = ln["product_id"][0] if isinstance(ln.get("product_id"),list) else None
                oid = ln["order_id"][0]    if isinstance(ln.get("order_id"),list) else None
                if pid is None or oid is None: continue
                d = odate.get(oid)
                if d is None: continue
                if pid not in last_sale_map or d > last_sale_map[pid]:
                    last_sale_map[pid] = d

        # ── Step 4: Build rows ───────────────────────────────────────────
        _prog(0.90, t(
            "Step 4/4 — Building results...",
            "الخطوة 4/4 — بناء النتائج..."))

        for pid in dead_pids:
            prod      = prod_map.get(pid, {})
            code      = str(prod.get("default_code") or "").strip()
            name      = prod.get("display_name") or ""
            cat       = prod.get("categ_id")
            categ     = cat[1] if isinstance(cat,list) and len(cat)>1 else ""
            price     = float(prod.get("list_price") or 0)
            qty       = float(prod.get("qty_available") or 0)
            if qty <= 0: continue
            frozen_val = round(qty * price, 2)

            last_sale = last_sale_map.get(pid)
            if last_sale is None:
                days_since = 99999
                status     = "Never Sold"
            else:
                days_since = (today - last_sale).days
                status     = "Dead Stock"

            rows.append({
                "Model Code"        : code if code else "—",
                "Product"           : name,
                "Category"          : categ,
                "On Hand"           : int(qty),
                "Unit Price"        : price,
                "Frozen Value (SAR)": frozen_val,
                "Last Sale Date"    : last_sale.strftime("%Y-%m-%d") if last_sale else "Never",
                "Days Since Sale"   : days_since,
                "Status"            : status,
            })

        if not rows:
            _prog(1.0, t("No dead stock found.","لا يوجد مخزون راكد."))
            return empty, False

        df = pd.DataFrame(rows)
        df = df.sort_values("Frozen Value (SAR)", ascending=False).reset_index(drop=True)
        _prog(1.0, t(
            f"Done — {len(df):,} dead stock items found.",
            f"اكتمل — تم العثور على {len(df):,} صنف راكد."))
        return df, is_partial

    except Exception as e:
        # Top-level failure — return whatever rows we built so far
        is_partial = True
        _prog(1.0, f"⚠️ Error: {e}")
        if rows:
            df = pd.DataFrame(rows)
            df = df.sort_values("Frozen Value (SAR)", ascending=False).reset_index(drop=True)
            return df, is_partial
        return empty, is_partial

# ─────────────────────────────────────────────────────────────────────────────
# COLUMN MAPS
# ─────────────────────────────────────────────────────────────────────────────
_COL_EN = {
    "System":"System","Model Code":"Model Code","Product":"Product",
    "Sale Price":"Sale Price","On Hand":"On Hand","Branch":"Branch",
    "Location":"Location","Reference":"Reference","Type":"Type",
    "State":"State","From":"From","To":"To","Qty":"Qty",
    "Scheduled":"Scheduled","Sold(30d)":"Sold(30d)","Daily Vel":"Daily Vel",
    "Days Left":"Days Left","Suggest":"Suggest","Priority":"Priority",
    "Purchase Qty":"Purchase Qty",
}
_COL_AR = {
    "System":"النظام","Model Code":"رمز الموديل","Product":"المنتج",
    "Sale Price":"سعر البيع","On Hand":"متوفر","Branch":"الفرع",
    "Location":"الموقع","Reference":"المرجع","Type":"النوع",
    "State":"الحالة","From":"من","To":"إلى","Qty":"الكمية",
    "Scheduled":"المجدول","Sold(30d)":"مباع(30ي)","Daily Vel":"معدل/يوم",
    "Days Left":"أيام متبقية","Suggest":"المقترح","Priority":"الأولوية",
    "Purchase Qty":"كمية المشتريات",
}

def localize_columns(df):
    if df is None or df.empty: return df
    return df.rename(columns=_COL_AR if get_lang() == "AR" else _COL_EN)

def prepare_df(df):
    return translate_system_names(localize_columns(df))

# ─────────────────────────────────────────────────────────────────────────────
# FETCH ALL DATA
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_data(ttl=120, show_spinner=False)
def fetch_all_data(codes_tuple, exact=False, need_branch=False,
                   need_transfers=False, need_reorder=False,
                   target_days=30, reorder_point=10):
    DAYS  = 30
    dfrom = (datetime.now() - timedelta(days=DAYS)).strftime("%Y-%m-%d 00:00:00")
    codes = list(codes_tuple)
    dom   = _domain(codes, exact)

    CS="System";CM="Model Code";CPR="Product";CP="Sale Price"
    CQ="On Hand";CB="Branch";CR="Reference";CT="Type"
    CST="State";CF="From";CTO="To";CQT="Qty"
    CD="Scheduled";CSOLD="Sold(30d)";CVEL="Daily Vel"
    CDAY="Days Left";CSUGG="Suggest";CPRI="Priority"
    SM={"draft":"Draft","waiting":"Waiting","confirmed":"Confirmed","assigned":"Ready"}

    def _one(key):
        cfg = get_system_config(key)
        # Store RAW KEY in System column so ns-matching works correctly.
        # prepare_df() will translate it to display name afterwards.
        sn  = key
        R   = {"key":key,"total":[],"branch":[],"transfers":[],"reorder":[]}
        if not cfg:
            R["total"].append({CS:sn,CM:"—",
                CPR:f"No config — add [{_canonical_key(key)}] to secrets.toml",
                CP:0.0,CQ:0,"_status":"ERROR"})
            return R
        auth_r = _auth(cfg["url"],cfg["db"],cfg["user"],cfg["api_key"])
        if not auth_r["ok"]:
            err_short = auth_r["error"].split(":")[0]   # e.g. BAD_CREDENTIALS
            R["total"].append({CS:sn,CM:"—",
                CPR:f"{err_short} — {auth_r['error']}",
                CP:0.0,CQ:0,"_status":"ERROR"})
            return R
        uid=auth_r["uid"];u=cfg["url"];db=cfg["db"];ak=cfg["api_key"]
        try:
            # Force full multi-company visibility. Without this, Odoo's
            # default company-based record rules use the API user's single
            # active company as context, so internal locations belonging to
            # OTHER companies in the same multi-brand DB (e.g. a sub-brand
            # like "B204- بلو براند") get silently dropped from location/
            # quant searches — even though the warehouse record itself was
            # still visible. That's exactly why B204 showed a real 14-unit
            # on-hand qty in Odoo but 0 in our branch matrix (the qty fell
            # into "Unassigned/Other" instead, since its location never
            # came back from our search at all). Passing every company id
            # explicitly removes that silent filtering.
            try:
                _companies = _x(u,db,uid,ak,"res.company","search_read",[[]],
                                 {"fields":["id"],"limit":1000})
                _company_ids = [c["id"] for c in (_companies or [])]
            except Exception:
                _company_ids = []
            _ctx = {"allowed_company_ids": _company_ids} if _company_ids else {}

            prods = _x(u,db,uid,ak,"product.product","search_read",[dom],
                       {"fields":["id","display_name","default_code","list_price"],
                        "limit":2000,"order":"default_code asc","context":_ctx})
            if not prods:
                R["total"].append({CS:sn,CM:"—",CPR:"Not found",CP:0.0,CQ:0,"_status":"NOT_FOUND"})
                return R
            pids = [p["id"] for p in prods]
            pmap = {p["id"]:p for p in prods}

            # Use stock.quant for accurate qty across ALL internal locations
            _all_locs = _x(u,db,uid,ak,"stock.location","search_read",
                          [[["usage","=","internal"],["active","=",True]]],
                          {"fields":["id"],"limit":10000,"context":_ctx})
            _loc_ids_all = [l["id"] for l in (_all_locs or [])]
            _qty_map = {}  # pid → total qty
            if _loc_ids_all:
                _qs_all = _x(u,db,uid,ak,"stock.quant","search_read",
                             [[["product_id","in",pids],
                               ["location_id","in",_loc_ids_all],
                               ["quantity",">",0]]],
                             {"fields":["product_id","quantity"],"limit":50000,"context":_ctx})
                for _q in (_qs_all or []):
                    _pid = _q["product_id"][0] if isinstance(_q.get("product_id"),list) else _q.get("product_id")
                    _qty_map[_pid] = _qty_map.get(_pid,0) + float(_q.get("quantity") or 0)

            for p in prods:
                R["total"].append({
                    CS:sn,CM:p.get("default_code") or "—",
                    CPR:p.get("display_name") or "",
                    CP:float(p.get("list_price") or 0),
                    CQ:int(_qty_map.get(p["id"],0)),
                    "_status":"OK"})
            if need_branch:
              try:
                # A "branch" = one warehouse's main stock location, NOT every
                # internal bin/rack under it. Some companies (e.g. Different
                # Clothes) split a branch into many sub-locations
                # (C2-01-01, C2-01-02...) — those must roll up into the branch,
                # not appear as separate fake branches.
                whs = _x(u,db,uid,ak,"stock.warehouse","search_read",[[]],
                          {"fields":["id","name","lot_stock_id","view_location_id"],
                           "limit":1000,"context":_ctx})
                roots = {}  # root_location_id -> branch display name
                for w in (whs or []):
                    # Prefer the warehouse's TOP-LEVEL view_location_id as the
                    # rollup root, not lot_stock_id (Stock). lot_stock_id is
                    # only ONE child under the warehouse (alongside Input,
                    # Output, QC, Packing, and any extra storage locations
                    # some branches add). Using lot_stock_id as root silently
                    # drops all quantity sitting in those sibling locations —
                    # this is exactly why a warehouse like W10 was only
                    # showing stock from a single location instead of all of
                    # them. view_location_id covers the whole warehouse tree.
                    vl = w.get("view_location_id")
                    ls = w.get("lot_stock_id")
                    wname = w.get("name") or ""
                    if isinstance(vl,list) and vl:
                        roots[vl[0]] = wname or (vl[1] if len(vl)>1 else str(vl[0]))
                    elif isinstance(ls,list) and ls:
                        # Fallback for warehouses with no view_location_id set
                        roots[ls[0]] = wname or (ls[1] if len(ls)>1 else str(ls[0]))

                loc_to_branch = {}
                if roots:
                    # Resolve every internal location to its warehouse root by
                    # walking the REAL parent_id chain ourselves, in small
                    # targeted batches — NOT by fetching every stock.location
                    # record in the database in one shot. An earlier version
                    # of this fix did fetch everything in one unfiltered call
                    # (all companies, all usage types) and that request was
                    # big enough to time out on some of these Odoo instances,
                    # which killed branch data for EVERY system at once (the
                    # whole _one() call fails and only "Total Stock" is left).
                    # Walking upward in small batches — starting from just the
                    # known internal leaf locations and fetching only their
                    # ancestors, a level at a time — keeps every request small
                    # regardless of how big the full location table is.
                    _root_id_set = set(rid for rid in roots.keys() if isinstance(rid,int))
                    _parent_map = {}
                    _frontier = set(_loc_ids_all)
                    for _hop in range(30):  # generous depth guard
                        _to_fetch = [i for i in _frontier if i not in _parent_map]
                        if not _to_fetch:
                            break
                        _batch = _x(u,db,uid,ak,"stock.location","search_read",
                                    [[["id","in",_to_fetch]]],
                                    {"fields":["id","parent_id"],"limit":len(_to_fetch),
                                     "context":_ctx}) or []
                        _next_frontier = set()
                        for _l in _batch:
                            _pid = _l.get("parent_id")
                            _pid = _pid[0] if isinstance(_pid,list) and _pid else None
                            _parent_map[_l["id"]] = _pid
                            if (_pid is not None and _pid not in _parent_map
                                    and _pid not in _root_id_set):
                                _next_frontier.add(_pid)
                        if not _next_frontier:
                            break
                        _frontier = _next_frontier

                    _resolve_cache = {}
                    def _resolve_root(lid):
                        if lid in _resolve_cache:
                            return _resolve_cache[lid]
                        seen_chain, cur = [], lid
                        for _hop in range(30):
                            if cur in _root_id_set:
                                for c in seen_chain: _resolve_cache[c] = cur
                                _resolve_cache[lid] = cur
                                return cur
                            seen_chain.append(cur)
                            nxt = _parent_map.get(cur)
                            if nxt is None or nxt == cur:
                                break
                            cur = nxt
                        for c in seen_chain: _resolve_cache[c] = None
                        return None

                    for lid in _loc_ids_all:
                        rid = _resolve_root(lid)
                        if rid is not None:
                            loc_to_branch[lid] = rid

                    # Some internal locations don't live under ANY registered
                    # warehouse root (orphaned locations, or a warehouse whose
                    # config got edited/deleted after the location was
                    # created). The TOTAL column above counts every internal
                    # location, so if we silently drop these here, branch sum
                    # < total and the numbers never reconcile. Bucket them
                    # into a visible "Unassigned / Other" column instead of
                    # losing them.
                    _unassigned = [lid for lid in _loc_ids_all if lid not in loc_to_branch]
                    if _unassigned:
                        _UNASSIGNED_KEY = "UNASSIGNED"
                        # NOTE: this runs inside _one(), which executes on a
                        # background thread pool worker — don't call t() here
                        # (it reads Streamlit session state, which isn't
                        # thread-safe). Use a plain bilingual label instead.
                        roots[_UNASSIGNED_KEY] = "Unassigned / Other (غير مخصص)"
                        for lid in _unassigned:
                            loc_to_branch[lid] = _UNASSIGNED_KEY
                else:
                    # Fallback: no warehouse config found — treat every
                    # internal location as its own branch (old behavior)
                    all_locs = _x(u,db,uid,ak,"stock.location","search_read",
                                  [[["usage","=","internal"],["active","=",True]]],
                                  {"fields":["id","display_name"],"limit":20000,
                                   "context":_ctx}) or []
                    roots = {l["id"]: l.get("display_name") or str(l["id"]) for l in all_locs}
                    loc_to_branch = {l["id"]: l["id"] for l in all_locs}

                loc_ids = list(loc_to_branch.keys())

                qs = _x(u,db,uid,ak,"stock.quant","search_read",
                        [[["product_id","in",pids],
                          ["location_id","in",loc_ids]]],
                        {"fields":["product_id","location_id","quantity"],
                         "limit":200000,"context":_ctx}) if loc_ids else []

                # Sum quantity per (product, BRANCH) — rolling up any bin/rack
                # sub-location into its parent branch
                _qty_by_pl = {}
                for q in (qs or []):
                    _pr = q.get("product_id")
                    pid = (_pr[0] if isinstance(_pr,list) and _pr else _pr)
                    _lo = q.get("location_id")
                    lid = (_lo[0] if isinstance(_lo,list) and _lo else _lo)
                    if pid is None or lid is None: continue
                    bid = loc_to_branch.get(lid)
                    if bid is None: continue
                    _qty_by_pl[(pid,bid)] = _qty_by_pl.get((pid,bid),0) + float(q.get("quantity") or 0)

                loc_list = list(roots.items())  # one row per real branch now

                # Full cross-join: every model × every branch, defaulting to 0
                # so branches/models with no stock still show up
                for p in prods:
                    pid   = p["id"]
                    _code = p.get("default_code") or "—"
                    _name = p.get("display_name") or ""
                    # Clean [CODE] prefix from display_name
                    if _name.startswith("[") and "]" in _name:
                        _name = _name[_name.index("]")+1:].strip()
                    _price = float(p.get("list_price") or 0)
                    for lid, ln in loc_list:
                        R["branch"].append({
                            CS:sn,CB:ln,CM:_code,
                            CPR:_name,
                            CP:_price,
                            CQ:int(_qty_by_pl.get((pid,lid),0)),"_status":"OK"})
              except Exception:
                # Branch computation failed for this system (e.g. a slow/
                # huge location tree, or a transient RPC hiccup) — don't
                # let it take down Total Stock, which already succeeded
                # above. Branch Stock just won't have rows for this one
                # system instead of blowing up the whole result.
                pass
            if need_transfers:
                mvs = _x(u,db,uid,ak,"stock.move","search_read",
                         [[["product_id","in",pids],
                           ["state","in",["draft","waiting","confirmed","assigned"]]]],
                         {"fields":["picking_id","product_id","product_uom_qty"],"limit":2000})
                if mvs:
                    pkids = list({m["picking_id"][0] for m in mvs if isinstance(m.get("picking_id"),list)})
                    if pkids:
                        pks   = _x(u,db,uid,ak,"stock.picking","search_read",
                                   [[["id","in",pkids]]],
                                   {"fields":["id","name","picking_type_id","state",
                                              "location_id","location_dest_id","scheduled_date"]})
                        pkmap = {p["id"]:p for p in pks}
                        for mv in mvs:
                            pr = mv.get("picking_id")
                            if not isinstance(pr,list): continue
                            pk = pkmap.get(pr[0],{})
                            def _n(f,_p=pk):
                                v=_p.get(f); return v[1] if isinstance(v,list) else (v or "—")
                            sd = pk.get("scheduled_date") or "—"
                            if sd != "—":
                                try: sd=datetime.strptime(sd,"%Y-%m-%d %H:%M:%S").strftime("%Y-%m-%d")
                                except: pass
                            pid2 = mv["product_id"][0] if isinstance(mv.get("product_id"),list) else None
                            pm2  = pmap.get(pid2,{})
                            R["transfers"].append({
                                CS:sn,CR:pk.get("name") or "—",
                                CT:_n("picking_type_id"),
                                CST:SM.get(pk.get("state",""),pk.get("state","")),
                                CF:_n("location_id"),CTO:_n("location_dest_id"),
                                CM:pm2.get("default_code") or "—",
                                CQT:int(mv.get("product_uom_qty") or 0),
                                CD:sd,"_status":"OK"})
            if need_reorder:
                sl = _x(u,db,uid,ak,"sale.order.line","search_read",
                        [[["product_id","in",pids],
                          ["order_id.state","in",["sale","done"]],
                          ["order_id.date_order",">=",dfrom]]],
                        {"fields":["product_id","product_uom_qty"],"limit":10000})
                sm2 = {}
                for l in sl:
                    pid = l["product_id"][0] if isinstance(l.get("product_id"),list) else None
                    if pid: sm2[pid] = sm2.get(pid,0)+float(l.get("product_uom_qty") or 0)
                for p in prods:
                    pid  = p["id"]; cq=int(p.get("qty_available") or 0)
                    sold = sm2.get(pid,0); vel=round(sold/DAYS,2)
                    dl   = str(round(cq/vel,1)) if vel>0 else "∞"
                    sg   = max(0,round(target_days*vel-cq))
                    pr2  = ("Critical" if cq<=0 else "Low" if cq<=reorder_point else "OK")
                    R["reorder"].append({
                        CS:sn,CM:p.get("default_code") or "—",
                        CPR:p.get("display_name") or "",
                        CQ:cq,CSOLD:int(sold),CVEL:vel,
                        CDAY:dl,CSUGG:sg,CPRI:pr2,"_status":"OK"})
        except Exception as e:
            R["total"].append({CS:sn,CM:"—",CPR:f"Error: {e}",CP:0.0,CQ:0,"_status":"ERROR"})
        return R

    at=[];ab=[];atr=[];ar=[]
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(_one,k):k for k in SYSTEM_KEYS}
        for f in as_completed(futs):
            r = f.result()
            at.extend(r["total"]);ab.extend(r["branch"])
            atr.extend(r["transfers"]);ar.extend(r["reorder"])

    def _df(rows,cols):
        return pd.DataFrame(rows) if rows else pd.DataFrame(columns=cols)
    return {
        "total"    : _df(at,  ["System","Model Code","Product","Sale Price","On Hand","_status"]),
        "branch"   : _df(ab,  ["System","Branch","Model Code","Sale Price","On Hand","_status"]),
        "transfers": _df(atr, ["System","Reference","Type","State","From","To","Model Code","Qty","Scheduled","_status"]),
        "reorder"  : _df(ar,  ["System","Model Code","Product","On Hand","Sold(30d)","Daily Vel","Days Left","Suggest","Priority","_status"]),
    }

# ─────────────────────────────────────────────────────────────────────────────
# EXCEL PURCHASE / SALES EXPORT
# ─────────────────────────────────────────────────────────────────────────────
def _excel_generic(df, sheet_name, hdr_color="1A7A82", hdr_txt="FFFFFF"):
    from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    buf = io.BytesIO()
    clean = df.copy()
    with pd.ExcelWriter(buf, engine="openpyxl") as w:
        clean.to_excel(w, index=False, sheet_name=sheet_name)
        ws  = w.sheets[sheet_name]
        hfill = PatternFill("solid", fgColor=hdr_color)
        hfont = Font(bold=True, color=hdr_txt, size=11, name="Calibri")
        halign = Alignment(horizontal="center", vertical="center")
        thin   = Side(border_style="thin", color="1A2A2C")
        border = Border(left=thin, right=thin, top=thin, bottom=thin)
        afill  = PatternFill("solid", fgColor="F2FAFA")
        nfont  = Font(name="Calibri", size=10, color="333333")
        num_a  = Alignment(horizontal="right",  vertical="center")
        ctr_a  = Alignment(horizontal="center", vertical="center")
        tfill  = PatternFill("solid", fgColor="1A7A82")
        tfont  = Font(bold=True, name="Calibri", color="1A7A82")
        mr, mc = ws.max_row, ws.max_column
        ws.row_dimensions[1].height = 28
        for c in range(1, mc+1):
            cell = ws.cell(row=1, column=c)
            cell.fill=hfill; cell.font=hfont; cell.alignment=halign; cell.border=border
        for row in ws.iter_rows(min_row=2, max_row=mr):
            for cell in row:
                cell.border=border; cell.font=nfont
                if cell.row%2==0: cell.fill=afill
                cell.alignment = num_a if isinstance(cell.value,(int,float)) else ctr_a
            ws.row_dimensions[row[0].row].height=18
        for c in range(1, mc+1):
            cl = get_column_letter(c)
            ml = max((len(str(ws.cell(row=r,column=c).value or "")) for r in range(1,mr+1)), default=8)
            ws.column_dimensions[cl].width = min(max(ml+3,12),50)
        ws.freeze_panes=f"A2"; ws.auto_filter.ref=f"A1:{get_column_letter(mc)}{mr}"
        tr = mr+1
        ws.cell(row=tr,column=1,value="TOTAL").font=tfont
        ws.cell(row=tr,column=1).fill=tfill
        ws.cell(row=tr,column=1).alignment=ctr_a
        cnames = [ws.cell(row=1,column=c).value for c in range(1,mc+1)]
        for cn in ("Qty","Subtotal"):
            if cn in cnames:
                ci=cnames.index(cn)+1; cl=get_column_letter(ci)
                ws.cell(row=tr,column=ci,value=f"=SUM({cl}2:{cl}{mr})")
                ws.cell(row=tr,column=ci).font=tfont
                ws.cell(row=tr,column=ci).fill=tfill
                ws.cell(row=tr,column=ci).alignment=ctr_a
        ws.sheet_properties.tabColor="4AACB4"
    return buf.getvalue()

def to_excel_purchase(df): return _excel_generic(df, "SWAG Purchase")
def to_excel_sales(df):
    d = df.copy()
    if "Date" in d.columns: d["Date"] = d["Date"].astype(str).str[:10]
    return _excel_generic(d, "SWAG Sales")

# ─────────────────────────────────────────────────────────────────────────────
# BRANCH MATRIX EXCEL
# ─────────────────────────────────────────────────────────────────────────────
def to_excel_branch_matrix(df_branch_filtered, lang="EN"):
    from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    if df_branch_filtered is None or df_branch_filtered.empty: return b""
    cm = t("Model Code","رمز الموديل"); cb = t("Branch","الفرع")
    cl = t("Location","الموقع");        cp = t("Sale Price","سعر البيع")
    cq = t("On Hand","متوفر");          cpr = t("Product","المنتج")
    lp = t("Purchase Qty","كمية المشتريات")
    df = df_branch_filtered.copy()
    pc = cl if cl in df.columns else (cb if cb in df.columns else None)
    if not pc or cm not in df.columns:
        buf = io.BytesIO()
        with pd.ExcelWriter(buf, engine="openpyxl") as w:
            df.to_excel(w, index=False, sheet_name="BranchMatrix")
        return buf.getvalue()
    if cq in df.columns: df[cq] = pd.to_numeric(df[cq], errors="coerce").fillna(0)
    else: df[cq] = 0
    pivot = (df.pivot_table(index=cm, columns=pc, values=cq, aggfunc="sum", fill_value=0)
             .reset_index())
    pivot.columns.name = None
    if cp in df.columns:
        pm = df.groupby(cm)[cp].first().reset_index()
        pivot = pivot.merge(pm, on=cm, how="left")
        pivot[cp] = pd.to_numeric(pivot[cp], errors="coerce").fillna(0).round(2)
    else: pivot[cp] = 0.0
    tdf = st.session_state.get("total_df")
    pmap = {}
    if tdf is not None and not tdf.empty and cm in tdf.columns and cpr in tdf.columns:
        pmap = tdf.groupby(cm)[cpr].first().dropna().to_dict()
    pivot[cpr] = pivot[cm].map(pmap).fillna("")
    purmap = {}
    if tdf is not None and not tdf.empty:
        for k in ["Purchase Qty","كمية المشتريات",lp]:
            if k in tdf.columns and cm in tdf.columns:
                tmp = tdf.groupby(cm)[k].sum().to_dict()
                if tmp: purmap = tmp; break
    if not purmap:
        um = pivot[cm].dropna().unique().tolist()
        if um:
            try:
                ed = datetime.now().date(); sd = ed - timedelta(days=365)
                pdf = get_purchase_summary_by_model(tuple(um),
                      sd.strftime("%Y-%m-%d"), ed.strftime("%Y-%m-%d"))
                if not pdf.empty: purmap = dict(zip(pdf["Model Code"], pdf["Purchase Qty"]))
            except Exception: pass
    pivot[lp] = pivot[cm].map(purmap).fillna(0).astype(int)
    fixed = [cm,cpr,cp,lp]
    locs  = sorted(c for c in pivot.columns if c not in fixed)
    pivot = pivot[[c for c in fixed if c in pivot.columns] + locs]
    buf = io.BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as writer:
        pivot.to_excel(writer, index=False, sheet_name="BranchMatrix")
        ws = writer.sheets["BranchMatrix"]
        if lang == "AR": ws.sheet_view.rightToLeft = True
        hfill = PatternFill("solid", fgColor="1A7A82")
        hfont = Font(bold=True, color="FFFFFF", size=11, name="Calibri")
        halign = Alignment(horizontal="center", vertical="center")
        thin   = Side(border_style="thin", color="1A2A2C")
        border = Border(left=thin, right=thin, top=thin, bottom=thin)
        afill  = PatternFill("solid", fgColor="F2FAFA")
        nfont  = Font(name="Calibri", size=10, color="333333")
        num_a  = Alignment(horizontal="right",  vertical="center")
        ctr_a  = Alignment(horizontal="center", vertical="center")
        tfill  = PatternFill("solid", fgColor="1A7A82")
        tfont  = Font(bold=True, color="1A7A82", name="Calibri")
        zfill  = PatternFill("solid", fgColor="FFF3CD")
        zfont  = Font(color="1A7A82", bold=True, name="Calibri")
        mr, mc = ws.max_row, ws.max_column
        cnames = [ws.cell(row=1, column=c).value for c in range(1, mc+1)]
        ws.row_dimensions[1].height = 28
        for c in range(1, mc+1):
            cell = ws.cell(row=1, column=c)
            cell.fill=hfill; cell.font=hfont; cell.alignment=halign; cell.border=border
        for ri in range(2, mr+1):
            for ci in range(1, mc+1):
                cell = ws.cell(row=ri, column=ci)
                cn   = cnames[ci-1]
                is_loc = cn not in (cm,cpr,cp,lp,None)
                cell.border=border; cell.font=nfont
                if ri%2==0: cell.fill=afill
                if is_loc and isinstance(cell.value,(int,float)) and cell.value==0:
                    cell.fill=zfill; cell.font=zfont
                cell.alignment = num_a if isinstance(cell.value,(int,float)) else ctr_a
            ws.row_dimensions[ri].height=18
        for c in range(1, mc+1):
            cl2 = get_column_letter(c)
            ml  = max((len(str(ws.cell(row=r,column=c).value or "")) for r in range(1,mr+1)), default=8)
            ws.column_dimensions[cl2].width = min(max(ml+3,12),50)
        ws.freeze_panes=f"A2"; ws.auto_filter.ref=f"A1:{get_column_letter(mc)}{mr}"
        tr = mr+1
        tc = ws.cell(row=tr,column=1,value=t("TOTAL","الإجمالي"))
        tc.font=tfont; tc.fill=tfill; tc.alignment=ctr_a
        ws.row_dimensions[tr].height=22
        for ci,cn in enumerate(cnames,start=1):
            if cn in (None,cm,cpr,cp): continue
            cl2 = get_column_letter(ci)
            tot = ws.cell(row=tr,column=ci)
            tot.value=f"=SUM({cl2}2:{cl2}{mr})"
            tot.font=tfont; tot.fill=tfill; tot.alignment=num_a
        ws.sheet_properties.tabColor="4AACB4"
        ws.page_setup.orientation="landscape"; ws.page_setup.fitToPage=True
        ws.page_setup.fitToWidth=1; ws.print_title_rows="1:1"
        ws.sheet_view.zoomScale=85
    return buf.getvalue()

def dl_name(tag, ext):
    return f"swag_{tag}_{datetime.now().strftime('%Y%m%d_%H%M')}.{ext}"

# ─────────────────────────────────────────────────────────────────────────────
# PRICE HISTORY
# ─────────────────────────────────────────────────────────────────────────────


# ─────────────────────────────────────────────────────────────────────────────
# QTY DISPLAY
# ─────────────────────────────────────────────────────────────────────────────
def get_qty_display(qty, lang="EN"):
    """Show actual qty including 0. Only NaN → Not Available."""
    try:
        v = float(qty)
        if pd.isna(v):
            return "—"
        return int(v)   # show 0 as 0
    except Exception:
        return "—"

# ─────────────────────────────────────────────────────────────────────────────
# DISPLAY DF
# ─────────────────────────────────────────────────────────────────────────────
def display_df(df, thresh=0, table_key="tbl"):
    if df is None or df.empty:
        st.info(t("No data.", "لا بيانات."))
        return pd.DataFrame()
    work    = df.copy()
    sys_col = t("System","النظام"); mc_col = t("Model Code","رمز الموديل")
    pr_col  = t("Product","المنتج"); br_col = t("Branch","الفرع")
    loc_col = t("Location","الموقع"); qc = t("On Hand","متوفر")
    pc      = t("Sale Price","سعر البيع")
    has_sys = sys_col in work.columns; has_br = br_col in work.columns
    fc = st.columns([2,2,2,1.5])
    if has_sys:
        all_sys = sorted(work[sys_col].dropna().unique().tolist())
        with fc[0]:
            sel_sys = st.multiselect(t("Company","الشركة"), options=all_sys,
                                     default=all_sys, key=f"{table_key}_sys")
        if sel_sys: work = work[work[sys_col].isin(sel_sys)]
    if has_br:
        all_br = sorted(work[br_col].dropna().unique().tolist())
        with fc[1]:
            # Format full branch names — no truncation
            sel_br = st.multiselect(
                t("Branch","الفرع"),
                options=all_br,
                default=all_br,
                key=f"{table_key}_br",
                format_func=lambda x: str(x))  # full name always shown
        if sel_br: work = work[work[br_col].isin(sel_br)]
    with fc[2]:
        q = st.text_input(t("Search model / product","بحث موديل / منتج"),
                          value="", placeholder=t("e.g. XP6013","مثال: XP6013"),
                          key=f"{table_key}_q").strip()
    if q:
        ql   = q.lower()
        mask = pd.Series([False]*len(work), index=work.index)
        for col in [mc_col,pr_col,loc_col]:
            if col in work.columns:
                mask = mask | work[col].fillna("").str.lower().str.contains(ql, regex=False)
        work = work[mask]
    with fc[3]:
        sortable = [c for c in work.columns if c != "_status"]
        sort_by  = st.selectbox(t("Sort by","ترتيب"), options=["—"]+sortable,
                                index=0, key=f"{table_key}_sort")
    if sort_by and sort_by != "—" and sort_by in work.columns:
        try:
            work = work.sort_values(
                by=sort_by,
                key=lambda s: pd.to_numeric(s,errors="coerce").fillna(0)
                              if pd.api.types.is_numeric_dtype(pd.to_numeric(s,errors="coerce"))
                              else s, ascending=True)
        except Exception:
            work = work.sort_values(by=sort_by)
    if work.empty:
        st.warning(t("No rows match your filters.","لا توجد نتائج بعد الفلتر."))
        return pd.DataFrame()
    if qc in work.columns:
        raw_q = pd.to_numeric(work[qc],errors="coerce")
        mn,mx = int(raw_q.min() or 0), int(raw_q.max() or 0)
        if mx > mn:
            qr    = st.slider(t("Qty range","نطاق الكمية"),
                              min_value=0,max_value=mx,value=(0,mx),
                              key=f"{table_key}_qrange")
            raw_q2 = pd.to_numeric(work[qc],errors="coerce")
            work   = work[(raw_q2>=qr[0])&(raw_q2<=qr[1])]
    ok_work = work[work["_status"]=="OK"] if "_status" in work.columns else work
    sm1,sm2,sm3,sm4 = st.columns(4)
    sm1.metric(t("Rows","الصفوف"), len(work))
    if qc in ok_work.columns:
        sm2.metric(t("Total Qty","إجمالي الكمية"),
                   int(pd.to_numeric(ok_work[qc],errors="coerce").fillna(0).sum()))
    if pc in ok_work.columns:
        vp = pd.to_numeric(ok_work[pc],errors="coerce")
        sm3.metric(t("Avg Price (SAR)","متوسط السعر ر.س"),
                   f"{vp[vp>0].mean():,.0f}" if not vp[vp>0].empty else "—")
    if has_sys and sys_col in ok_work.columns:
        sm4.metric(t("Companies","الشركات"), ok_work[sys_col].nunique())
    show     = work.drop(columns=["_status"],errors="ignore").copy()
    _raw_qty = (pd.to_numeric(work[qc],errors="coerce").fillna(0)
                if qc in work.columns else pd.Series(dtype=float,index=work.index))
    if pc in show.columns:
        show[pc] = pd.to_numeric(show[pc],errors="coerce").map(
            lambda v: f"{v:.2f} SAR" if pd.notna(v) else "—")
    if qc in show.columns:
        _lang = get_lang()
        _na_text = "Not Available" if _lang=="EN" else "غير متوفر"
        _status_col = work["_status"] if "_status" in work.columns else pd.Series("OK",index=work.index)
        def _qty_fmt(pair):
            idx, v = pair
            if _status_col.get(idx,"OK") == "not_available":
                return _na_text
            return get_qty_display(v, _lang)
        show[qc] = pd.Series(
            [_qty_fmt((i,v)) for i,v in zip(show.index, pd.to_numeric(show[qc],errors="coerce"))],
            index=show.index)
    low_idx  = set()
    if thresh > 0 and qc in work.columns:
        raw_q3  = pd.to_numeric(work[qc],errors="coerce")
        low_idx = set(work.index[(raw_q3>0)&(raw_q3<=thresh)])
    _zero_set = set(_raw_qty.index[_raw_qty==0]) if not _raw_qty.empty else set()
    _na_en = "Not Available"; _na_ar = "غير متوفر"
    cols = show.columns.tolist()
    th_  = "".join(f"<th>{c}</th>" for c in cols)
    def _row(idx_row):
        i,row = idx_row
        is_zero = i in _zero_set
        cls = " na-row" if is_zero else (" rl" if i in low_idx else "")
        cells = "".join(
            f'<td class="cf">{v}</td>' if ci==0
            else (f'<td class="na-cell">{v}</td>'
                  if is_zero and isinstance(v,str) and v in (_na_en,_na_ar)
                  else f"<td>{v}</td>")
            for ci,v in enumerate(row))
        return f'<tr class="{cls}">{cells}</tr>'
    tbody = "".join(_row(x) for x in show.iterrows())
    st.markdown(
        f'{_TABLE_CSS}<div class="swag-wrap">'
        f'<table class="swag-tbl"><thead><tr>{th_}</tr></thead>'
        f'<tbody>{tbody}</tbody></table></div>',
        unsafe_allow_html=True)
    st.caption(f"{len(show)} {t('rows shown','صفوف معروضة')} / {len(df)} {t('total','إجمالي')}")
    return work.drop(columns=["_status"],errors="ignore").copy()

def _render_html_table(df_display):
    if df_display is None or df_display.empty:
        st.info(t("No data.","لا بيانات.")); return
    cols = df_display.columns.tolist()
    th_  = "".join(f"<th>{c}</th>" for c in cols)
    def _row(idx_row):
        _,row = idx_row
        cells = "".join(
            f'<td class="cf">{v}</td>' if ci==0 else f"<td>{v}</td>"
            for ci,v in enumerate(row))
        return f"<tr>{cells}</tr>"
    tbody = "".join(_row(x) for x in df_display.iterrows())
    st.markdown(
        f'{_TABLE_CSS}<div class="swag-wrap">'
        f'<table class="swag-tbl"><thead><tr>{th_}</tr></thead>'
        f'<tbody>{tbody}</tbody></table></div>',
        unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# SIZE BREAKDOWN HELPER
# ─────────────────────────────────────────────────────────────────────────────

# Canonical size order for columns
_SIZE_ORDER = ["2XS","XS","S","M","L","XL","XXL","2XL","3XL","4XL","5XL","OSFA"]

# Regex: extract size suffix from model code
import re as _re
_SIZE_RE = _re.compile(
    r'-?(2XS|XS|S|M|L|XL|XXL|2XL|3XL|4XL|5XL|OSFA|OS)$',
    _re.IGNORECASE
)

def _extract_size(code: str):
    """Return (base_model, size) from a model code like XP6013-M."""
    code = str(code).strip()
    m = _SIZE_RE.search(code)
    if m:
        size = m.group(0).lstrip("-").upper()
        base = code[:m.start()].rstrip("-").strip()
        return base, size
    return code, ""   # no recognisable size suffix

def build_size_pivot(df, mc_col, qc_col, sc_col, pc_col, thr=0):
    """
    Build size-breakdown pivot from the flat stock dataframe.
    Returns (pivot_df, size_cols_found) or (None, []) if not possible.

    Columns: System | Base Model | Price | S | M | L | XL | XXL | ... | Total
    Rows   : one per (system × base_model)
    Color  : applied via HTML in caller
    """
    if df is None or df.empty: return None, []
    if mc_col not in df.columns or qc_col not in df.columns: return None, []

    work = df.copy()
    work["_qty_num"] = pd.to_numeric(work[qc_col], errors="coerce").fillna(0)
    work[["_base","_size"]] = work[mc_col].apply(
        lambda c: pd.Series(_extract_size(str(c))))

    # Only rows that have a recognised size
    sized = work[work["_size"] != ""].copy()
    if sized.empty: return None, []

    # Pivot: index = (system, base_model), columns = size, values = sum qty
    idx_cols = [c for c in [sc_col, "_base"] if c in sized.columns]
    pivot = (sized
             .pivot_table(index=idx_cols, columns="_size",
                          values="_qty_num", aggfunc="sum", fill_value=0)
             .reset_index())
    pivot.columns.name = None

    # Add price (first price for that base model)
    if pc_col in sized.columns:
        price_map = (sized.groupby("_base")[pc_col]
                     .first().reset_index()
                     .rename(columns={"_base":"_base", pc_col:"_price"}))
        pivot = pivot.merge(price_map, on="_base", how="left")
    else:
        pivot["_price"] = 0.0

    # Add Total column
    size_cols_found = [s for s in _SIZE_ORDER if s in pivot.columns]
    # Also pick up any sizes NOT in our canonical list
    extra_sizes = [c for c in pivot.columns
                   if c not in idx_cols + ["_price","_base"]
                   and c not in _SIZE_ORDER]
    size_cols_found = size_cols_found + sorted(extra_sizes)

    pivot["Total"] = pivot[size_cols_found].sum(axis=1)

    # Final column order
    base_col_name  = t("Base Model","الموديل الأساسي")
    price_col_name = t("Unit Price","سعر الوحدة")
    sys_col_label  = sc_col if sc_col in pivot.columns else None

    rename_map = {"_base": base_col_name, "_price": price_col_name}
    pivot = pivot.rename(columns=rename_map)

    ordered = []
    if sys_col_label and sys_col_label in pivot.columns:
        ordered.append(sys_col_label)
    ordered += [base_col_name, price_col_name]
    ordered += size_cols_found + ["Total"]
    ordered  = [c for c in ordered if c in pivot.columns]
    pivot    = pivot[ordered].sort_values(
        [sys_col_label, base_col_name] if sys_col_label else [base_col_name]
    ).reset_index(drop=True)

    return pivot, size_cols_found


def render_size_pivot(pivot_df, size_cols, thr=0):
    """Render the pivot as a colour-coded HTML table."""
    if pivot_df is None or pivot_df.empty:
        return

    cols = pivot_df.columns.tolist()
    th   = "".join(f"<th>{c}</th>" for c in cols)

    def _cell(col, val):
        # Size columns — colour by qty
        if col in size_cols or col == "Total":
            try:
                v = float(val)
            except Exception:
                return f"<td>{val}</td>"
            if v == 0:
                return (f'<td style="color:#DC2626;'
                        f'font-size:11px;">0</td>')
            elif thr > 0 and v <= thr:
                return (f'<td style="color:#D4A84B;font-weight:600;">'
                        f'{int(v)}</td>')
            else:
                return (f'<td style="color:#7FCDD3;font-weight:500;">'
                        f'{int(v)}</td>')
        # Total column bold
        if col == "Total":
            return f'<td style="color:#111827;font-weight:600;">{int(float(val)) if val else 0}</td>'
        # Price column
        if "Price" in str(col) or "سعر" in str(col):
            try:
                return f'<td style="color:#D4A84B;font-family:system-ui,monospace;font-size:11px;">{float(val):.2f}</td>'
            except Exception:
                return f"<td>{val}</td>"
        # Base model — monospace
        return f'<td class="cf">{val}</td>'

    def _row(ir):
        _, row = ir
        cells = "".join(_cell(col, val) for col, val in row.items())
        return f"<tr>{cells}</tr>"

    tbody = "".join(_row(x) for x in pivot_df.iterrows())

    _SZ_CSS = """<style>
.sz-wrap{width:100%;overflow-x:auto;border:1px solid rgba(74,172,180,0.08);
  border-radius:4px;overflow:hidden;margin-bottom:4px;}
.sz-tbl{width:100%;border-collapse:collapse;
  font-family:system-ui,'Tajawal',sans-serif;}
.sz-tbl thead tr{background:#E0F4F5;
  border-bottom:1px solid rgba(74,172,180,0.15);}
.sz-tbl thead th{color:#1A7A82;font-family:system-ui,sans-serif;
  font-size:8px;letter-spacing:3px;text-transform:uppercase;
  font-weight:600;padding:12px 14px;text-align:center;white-space:nowrap;}
.sz-tbl tbody tr{border-bottom:1px solid #F3F4F6;
  transition:background 0.15s;}
.sz-tbl tbody tr:hover td{background:#EEF9FA;}
.sz-tbl tbody td{padding:10px 14px;text-align:center;
  font-size:12px;color:#6B7280;}
.sz-tbl tbody td.cf{font-family:system-ui,monospace;font-size:11px;
  letter-spacing:0.5px;color:#111827;font-weight:500;
  border-right:1px solid rgba(74,172,180,0.08);}
</style>"""

    st.markdown(
        f'{_SZ_CSS}<div class="sz-wrap">'
        f'<table class="sz-tbl"><thead><tr>{th}</tr></thead>'
        f'<tbody>{tbody}</tbody></table></div>',
        unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# LOGIN
# ─────────────────────────────────────────────────────────────────────────────
def show_login():
    # Wake up screen — show friendly message + auto refresh
    # Streamlit automatically shows this page when waking from sleep
    # Ensure proper mobile viewport + language direction
    _login_lang = get_lang()
    _login_dir  = "rtl" if _login_lang == "AR" else "ltr"

    # Auto-refresh page every 3 seconds when sleeping (Streamlit shows login page when waking)
    st.markdown("""
    <style>
    .wake-banner{
        background:linear-gradient(135deg,#1A7A82,#145F66);
        border-radius:12px;padding:16px 20px;margin-bottom:16px;
        text-align:center;animation:pulse 2s infinite;
    }
    @keyframes pulse{0%,100%{opacity:1}50%{opacity:0.8}}
    .wake-title{font-size:16px;font-weight:800;color:#fff;margin-bottom:4px;}
    .wake-sub{font-size:12px;color:rgba(255,255,255,0.7);}
    </style>
    <div class='wake-banner'>
      <div class='wake-title'>⚡ SWAG Dashboard — Loading...</div>
      <div class='wake-sub'>App is starting up. Please wait a moment then login.</div>
    </div>
    <script>
    // If this is a wake-up scenario, auto-refresh in 3 seconds
    setTimeout(function(){
        window.location.reload();
    }, 8000);
    </script>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <style>
    @media (max-width:768px){{
      .stTextInput input,.stTextArea textarea,.stSelectbox select{{
        font-size:16px !important;
      }}
    }}
    body, .stApp {{
      direction:{_login_dir} !important;
      font-family:{'Tajawal,Outfit' if _login_lang=='AR' else 'Outfit,Tajawal'},sans-serif !important;
    }}
    </style>
    <script>
    document.documentElement.setAttribute('dir','{_login_dir}');
    document.body.setAttribute('dir','{_login_dir}');
    </script>
    """, unsafe_allow_html=True)
    # ── Language toggle — fixed top right, above animated bg ─────────────
    # Inject CSS to push the radio widget to fixed top-right corner
    st.markdown("""
    <style>
    /* Force language toggle to fixed top-right above everything */
    div[data-testid="stRadio"]:has(label[style*="display: none"]) {
      position: fixed !important;
      top: 16px !important;
      right: 20px !important;
      z-index: 9999 !important;
      background: rgba(6,13,14,0.85) !important;
      border: 1px solid rgba(74,172,180,0.3) !important;
      border-radius: 100px !important;
      padding: 4px 12px !important;
      backdrop-filter: blur(10px) !important;
    }
    div[data-testid="stRadio"]:has(label[style*="display: none"]) label {
      color: rgba(255,255,255,0.7) !important;
      font-family: Outfit, sans-serif !important;
      font-size: 10px !important;
      letter-spacing: 2px !important;
    }
    div[data-testid="stRadio"]:has(label[style*="display: none"]) label[data-checked="true"],
    div[data-testid="stRadio"]:has(label[style*="display: none"]) [aria-checked="true"] + div {
      color: #4AACB4 !important;
    }
    </style>
    """, unsafe_allow_html=True)

    lg = st.radio("",["EN","AR"],horizontal=True,
                  index=0 if get_lang()=="EN" else 1,
                  label_visibility="collapsed", key="llr")
    if lg != get_lang():
        st.session_state.lang = lg
        st.rerun()

    # ── Animated background + form ────────────────────────────────────────
    st.markdown("""
<style>
@keyframes float1{0%,100%{transform:translateY(0) rotate(0deg);}50%{transform:translateY(-18px) rotate(5deg);}}
@keyframes float2{0%,100%{transform:translateY(0) rotate(45deg);}50%{transform:translateY(-24px) rotate(50deg);}}
@keyframes float3{0%,100%{transform:translateY(0) rotate(20deg);}50%{transform:translateY(-12px) rotate(15deg);}}
@keyframes float4{0%,100%{transform:translateY(0) rotate(70deg);}60%{transform:translateY(-20px) rotate(65deg);}}
@keyframes float5{0%,100%{transform:translateY(0) rotate(30deg);}40%{transform:translateY(-16px) rotate(35deg);}}
@keyframes glowPulse{0%,100%{box-shadow:0 0 40px rgba(74,172,180,0.15),0 0 80px rgba(74,172,180,0.06);}
  50%{box-shadow:0 0 60px rgba(74,172,180,0.3),0 0 120px rgba(74,172,180,0.12),0 0 180px rgba(212,168,75,0.06);}}
@keyframes logoSpin{0%{transform:rotate(0deg);}100%{transform:rotate(360deg);}}
@keyframes titleReveal{from{opacity:0;transform:translateY(20px);}to{opacity:1;transform:translateY(0);}}
@keyframes shimmerBtn{0%{background-position:-200% center;}100%{background-position:200% center;}}
@keyframes beamRotate{0%{transform:rotate(0deg);}100%{transform:rotate(360deg);}}
@keyframes fadeInUp{from{opacity:0;transform:translateY(30px);}to{opacity:1;transform:translateY(0);}}
@keyframes borderGlow{0%,100%{border-color:rgba(74,172,180,0.2);}50%{border-color:#1A7A82;}}
@keyframes dotPulse{0%,100%{transform:scale(1);opacity:1;}50%{transform:scale(1.4);opacity:0.7;}}

.login-bg{
  display:none !important;  /* hidden by default — login page enables via style attr */
  position:fixed;inset:0;background:#F5F7FA;overflow:hidden;z-index:0;
  pointer-events:none;
}
.login-particle{
  position:absolute;opacity:0.06;
}
.login-particle svg path,.login-particle svg rect{stroke:#4AACB4;}

/* Radial glow blobs */
.login-glow-teal{
  position:absolute;width:600px;height:600px;border-radius:50%;
  background:radial-gradient(circle,rgba(74,172,180,0.12) 0%,transparent 70%);
  left:-150px;top:-150px;pointer-events:none;
}
.login-glow-gold{
  position:absolute;width:400px;height:400px;border-radius:50%;
  background:radial-gradient(circle,rgba(212,168,75,0.07) 0%,transparent 70%);
  right:-100px;bottom:-100px;pointer-events:none;
}

/* Grid lines */
.login-grid{
  position:absolute;inset:0;
  background-image:
    linear-gradient(rgba(74,172,180,0.03) 1px,transparent 1px),
    linear-gradient(90deg,rgba(74,172,180,0.03) 1px,transparent 1px);
  background-size:60px 60px;
}

.login-wrap{
  position:relative;z-index:1;
  display:flex;flex-direction:column;align-items:center;
  padding:40px 20px 24px;
  animation:fadeInUp 0.8s ease forwards;
}

/* Logo ring */
.login-logo-ring{
  position:relative;width:100px;height:100px;margin:0 auto 28px;
}
.ring-outer{
  position:absolute;inset:0;border-radius:50%;
  border:1px solid rgba(74,172,180,0.25);
  animation:glowPulse 3s ease-in-out infinite,borderGlow 3s ease-in-out infinite;
}
.ring-inner{
  position:absolute;inset:10px;border-radius:50%;
  border:1px dashed rgba(74,172,180,0.12);
  animation:logoSpin 20s linear infinite;
}
.ring-center{
  position:absolute;inset:20px;
  display:flex;align-items:center;justify-content:center;
}
.ring-dot{
  position:absolute;width:6px;height:6px;border-radius:50%;background:#D4A84B;
  animation:dotPulse 2s ease-in-out infinite;
}
.ring-dot.t{top:3px;left:50%;transform:translateX(-50%);}
.ring-dot.r{right:3px;top:50%;transform:translateY(-50%);animation-delay:0.5s;}
.ring-dot.b{bottom:3px;left:50%;transform:translateX(-50%);animation-delay:1s;}
.ring-dot.l{left:3px;top:50%;transform:translateY(-50%);animation-delay:1.5s;}

.login-title-big{
  font-family:system-ui,sans-serif;
  font-size:52px;font-weight:300;color:#111827;
  text-align:center;letter-spacing:8px;
  margin-bottom:6px;
  text-shadow:0 0 40px rgba(74,172,180,0.3);
}
.login-eyebrow{
  font-family:system-ui,sans-serif;font-size:9px;letter-spacing:5px;
  text-transform:uppercase;color:#1A7A82;text-align:center;
  margin-bottom:32px;
}

/* Glass card */
.login-glass{
  width:100%;max-width:380px;
  background:#F9FAFB;
  backdrop-filter:blur(20px);-webkit-backdrop-filter:blur(20px);
  border:1.5px solid #B3D9DB;
  border-radius:16px;padding:32px;
  box-shadow:0 24px 64px rgba(0,0,0,0.4),inset 0 1px 0 rgba(255,255,255,0.05);
  animation:fadeInUp 0.9s 0.2s ease both;
}

.login-footer{
  font-family:system-ui,sans-serif;font-size:8px;
  letter-spacing:3px;color:#D1D5DB;
  text-align:center;margin-top:24px;text-transform:uppercase;
}
</style>

<div class="login-bg" style="display:block !important;">
  <div class="login-glow-teal"></div>
  <div class="login-glow-gold"></div>
  <div class="login-grid"></div>

  <!-- Floating particles -->
  <div class="login-particle" style="top:8%;left:6%;animation:float1 7s ease-in-out infinite;">
    <svg width="48" height="48" viewBox="0 0 48 48" fill="none">
      <path d="M24 4 L44 24 L24 44 L4 24 Z" stroke="#4AACB4" stroke-width="0.8" fill="none"/>
      <path d="M24 12 L36 24 L24 36 L12 24 Z" stroke="#4AACB4" stroke-width="0.5" fill="none" opacity="0.5"/>
    </svg>
  </div>
  <div class="login-particle" style="top:15%;right:8%;animation:float2 9s ease-in-out infinite;">
    <svg width="32" height="32" viewBox="0 0 32 32" fill="none">
      <rect x="4" y="4" width="24" height="24" stroke="#D4A84B" stroke-width="0.6" fill="none" opacity="0.6"/>
    </svg>
  </div>
  <div class="login-particle" style="top:60%;left:4%;animation:float3 8s ease-in-out infinite;">
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
      <path d="M12 2 L22 12 L12 22 L2 12 Z" stroke="#4AACB4" stroke-width="0.8" fill="rgba(74,172,180,0.06)"/>
    </svg>
  </div>
  <div class="login-particle" style="bottom:20%;right:5%;animation:float4 10s ease-in-out infinite;">
    <svg width="40" height="40" viewBox="0 0 40 40" fill="none">
      <path d="M20 3 L37 20 L20 37 L3 20 Z" stroke="#4AACB4" stroke-width="0.6" fill="none"/>
      <circle cx="20" cy="3" r="1.5" fill="#D4A84B"/>
      <circle cx="37" cy="20" r="1.5" fill="#D4A84B"/>
      <circle cx="20" cy="37" r="1.5" fill="#D4A84B"/>
      <circle cx="3" cy="20" r="1.5" fill="#D4A84B"/>
    </svg>
  </div>
  <div class="login-particle" style="top:40%;right:3%;animation:float5 6s ease-in-out infinite;">
    <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
      <rect x="2" y="2" width="16" height="16" stroke="#D4A84B" stroke-width="0.6" fill="none" opacity="0.5" transform="rotate(45 10 10)"/>
    </svg>
  </div>
  <div class="login-particle" style="bottom:35%;left:8%;animation:float2 11s ease-in-out infinite;">
    <svg width="28" height="28" viewBox="0 0 28 28" fill="none">
      <path d="M14 2 L26 14 L14 26 L2 14 Z" stroke="#4AACB4" stroke-width="0.5" fill="none" opacity="0.4"/>
    </svg>
  </div>
</div>
""", unsafe_allow_html=True)

    _,col,_ = st.columns([1,1.2,1])
    with col:
        st.markdown("""
        <div class="login-wrap">
          <div class="login-logo-ring">
            <div class="ring-outer"></div>
            <div class="ring-inner"></div>
            <div class="ring-dot t"></div>
            <div class="ring-dot r"></div>
            <div class="ring-dot b"></div>
            <div class="ring-dot l"></div>
            <div class="ring-center">
              <svg width="44" height="44" viewBox="0 0 44 44" fill="none">
                <path d="M22 4 L38 22 L22 40 L6 22 Z" stroke="#4AACB4" stroke-width="1.2" fill="none"/>
                <path d="M22 10 L32 22 L22 34 L12 22 Z" stroke="#4AACB4" stroke-width="0.7" fill="none" opacity="0.5"/>
                <path d="M22 15 L28 22 L22 29 L16 22 Z" fill="#4AACB4" opacity="0.5"/>
              </svg>
            </div>
          </div>
          <div class="login-title-big">SWAG</div>
          <div class="login-eyebrow">Product Intelligence · 5 Systems</div>
        </div>
        """, unsafe_allow_html=True)

        # Style the Streamlit form container to look like glass card
        st.markdown("""
        <style>
        /* Target the form container directly */
        [data-testid="stForm"]{
          background:#F9FAFB !important;
          backdrop-filter:blur(20px) !important;
          -webkit-backdrop-filter:blur(20px) !important;
          border:1.5px solid #1A7A82 !important;
          border-radius:16px !important;
          padding:24px !important;
          box-shadow:0 24px 64px rgba(0,0,0,0.4),
                     inset 0 1px 0 rgba(255,255,255,0.05) !important;
          animation:fadeInUp 0.9s 0.2s ease both !important;
        }
        </style>
        """, unsafe_allow_html=True)

        with st.form("lf", clear_on_submit=False):
            em = st.text_input(
                t("Email","البريد الإلكتروني"),
                placeholder="you@swag.com.sa")
            pw = st.text_input(
                t("Password","كلمة المرور"),
                type="password", placeholder="••••••••")
            st.markdown("<br>", unsafe_allow_html=True)
            sub = st.form_submit_button(
                t("Sign In →","تسجيل الدخول →"),
                use_container_width=True, type="primary")

        # Fix 2: Footer — brighter so it's readable
        st.markdown("""
        <div style='text-align:center;margin-top:20px;
                    font-family:system-ui,sans-serif;font-size:9px;
                    letter-spacing:3px;text-transform:uppercase;
                    color:#6B7280;'>
          SWAG DASHBOARD · 2025 · POWERED BY ODOO
        </div>
        """, unsafe_allow_html=True)

        if sub:
            if not em or not pw:
                st.error(t("Fill in both fields.","يرجى ملء جميع الحقول.")); return
            if "LOGIN" not in st.secrets:
                st.error("LOGIN section missing in secrets.toml"); return
            cfg = st.secrets["LOGIN"]
            with st.spinner(t("Authenticating...","جارٍ التحقق...")):
                try:
                    _login_url = str(cfg.get("url","")).rstrip("/")
                    if _login_url.endswith("/odoo"):
                        _login_url = _login_url[:-len("/odoo")]
                    proxy = xmlrpc.client.ServerProxy(
                        f"{_login_url}/xmlrpc/2/common", allow_none=True)
                    uid = proxy.authenticate(cfg["db"], em, pw, {})
                    if uid:
                        token = _make_token(em)
                        st.query_params["u"] = em
                        st.query_params["t"] = token
                        st.session_state.authenticated = True
                        st.session_state.user_email    = em
                        time.sleep(0.3); st.rerun()
                    else:
                        st.error(t("Wrong email or password.",
                                   "بريد إلكتروني أو كلمة مرور خاطئة."))
                except Exception as e:
                    st.error(f"Connection error: {e}")

# ─────────────────────────────────────────────────────────────────────────────
# LOGOUT
# ─────────────────────────────────────────────────────────────────────────────
def do_logout():
    try: st.query_params.clear()
    except Exception: pass
    st.session_state.authenticated = False
    st.session_state.user_email    = ""
    st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# DASHBOARD
# ─────────────────────────────────────────────────────────────────────────────
def show_dashboard():
    # ── Keep-alive ping ──
    st.markdown('''<script>
    (function(){setInterval(function(){
        var e=new MouseEvent("mousemove",{bubbles:true});
        document.dispatchEvent(e);
        fetch(window.location.href,{method:"HEAD",cache:"no-cache"}).catch(function(){});
    },240000);})();
    </script>''', unsafe_allow_html=True)


    # ── SIDEBAR ──────────────────────────────────────────────────────────────
    with st.sidebar:
        st.markdown(f"""
        <div style='padding:24px 0 20px;border-bottom:1px solid rgba(74,172,180,0.08);margin-bottom:20px;'>
          <div style='display:flex;align-items:center;gap:10px;'>
            <svg width="28" height="28" viewBox="0 0 32 32" fill="none">
              <path d="M16 2 L28 16 L16 30 L4 16 Z" stroke="#4AACB4" stroke-width="1" fill="rgba(74,172,180,0.04)"/>
              <path d="M16 9 L23 16 L16 23 L9 16 Z" fill="#4AACB4" opacity="0.3"/>
              <circle cx="16" cy="2"  r="1.5" fill="#D4A84B"/>
              <circle cx="28" cy="16" r="1.5" fill="#D4A84B"/>
              <circle cx="16" cy="30" r="1.5" fill="#D4A84B"/>
              <circle cx="4"  cy="16" r="1.5" fill="#D4A84B"/>
            </svg>
            <div>
              <div style='font-family:system-ui,sans-serif;font-size:13px;font-weight:600;
                          color:#111827;letter-spacing:2px;text-transform:uppercase;'>SWAG</div>
              <div style='font-family:system-ui,sans-serif;font-size:7px;
                          letter-spacing:3px;color:#1A7A82;text-transform:uppercase;'>Dashboard</div>
            </div>
          </div>
        </div>""", unsafe_allow_html=True)

        lc2 = st.radio(t("Language","اللغة"),["EN","AR"],
                       index=0 if get_lang()=="EN" else 1, horizontal=True)
        if lc2!=get_lang(): st.session_state.lang=lc2; st.rerun()

        st.markdown(f"""
        <div style='margin:16px 0 8px;font-family:system-ui,sans-serif;font-size:7px;
                    letter-spacing:3px;text-transform:uppercase;color:#9CA3AF;'>
          {st.session_state.user_email}
        </div>""", unsafe_allow_html=True)
        if st.button(t("Logout →","خروج →"), use_container_width=True, type="secondary"):
            do_logout()
        if st.button(t("🔄 Reload Data","🔄 تحديث البيانات"), use_container_width=True, type="secondary"):
            try:
                fetch_all_data.clear()
                st.cache_data.clear()
            except Exception:
                pass
            for _k in ["total_df","branch_df","transfers_df","reorder_df",
                       "sc_info","sc_long","sc_sname"]:
                st.session_state.pop(_k, None)
            st.rerun()

        st.divider()

        st.markdown(
            f"<div class='section-tag'>{t('Page','الصفحة')}</div>",
            unsafe_allow_html=True)
        _pg_opts=[
            t("🔍 Product Comparison","🔍 مقارنة المنتجات"),
            t("🌾 Season Comparison","🌾 مقارنة الموسم"),
            t("📦 Purchase History","📦 سجل المشتريات"),
            t("📊 Inventory Dashboard","📊 لوحة المخزون")]
        _cur_pg=st.session_state.get("_cur_page",_pg_opts[0])
        for _pgo in _pg_opts:
            _is_sel=_cur_pg==_pgo
            if st.button(
                _pgo,
                key=f"page_btn_{_pgo}",
                use_container_width=True,
                type="primary" if _is_sel else "secondary"):
                st.session_state["_cur_page"]=_pgo
                st.rerun()

        st.divider()
        # ── Auto-refresh status ──────────────────────────────────────
        _last = st.session_state.get("last_active","—")
        st.markdown(f"""
        <div style='background:#EEF9FA;border-radius:8px;padding:10px 12px;
          margin-bottom:12px;border:1.5px solid #1A7A82;'>
          <div style='font-size:9px;font-weight:800;letter-spacing:2px;
            text-transform:uppercase;color:#1A7A82;margin-bottom:3px;'>
            🟢 {t("APP ACTIVE","التطبيق نشط")}
          </div>
          <div style='font-size:11px;color:#374151;font-weight:600;'>
            {t("Last active:","آخر نشاط:")} {_last}
          </div>
          <div style='font-size:10px;color:#9CA3AF;'>
            {t("Auto-refresh keeps app awake","التحديث التلقائي يبقي التطبيق نشطاً")}
          </div>
        </div>
        <script>
        // Update active time every 30 seconds
        setInterval(function(){{
            var now = new Date();
            var h = String(now.getHours()).padStart(2,'0');
            var m = String(now.getMinutes()).padStart(2,'0');
        }}, 30000);
        </script>
        """, unsafe_allow_html=True)


        # ── App Status ────
        st.markdown(f"""
        <div style='background:rgba(26,122,130,0.08);border-radius:8px;padding:10px 12px;
          margin-bottom:12px;border:1.5px solid rgba(26,122,130,0.25);'>
          <div style='font-size:9px;font-weight:800;letter-spacing:2px;
            text-transform:uppercase;color:#1A7A82;margin-bottom:3px;'>
            🟢 {t("APP ACTIVE","التطبيق نشط")}
          </div>
          <div style='font-size:10px;color:#9CA3AF;'>
            {t("Auto-refresh keeps app awake","التحديث يبقي التطبيق نشطاً")}
          </div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(f"<div class='section-tag'>{t('Search Mode','وضع البحث')}</div>",
                    unsafe_allow_html=True)
        et = st.toggle(t("Exact match","تطابق تام"), value=st.session_state.search_exact)
        if et!=st.session_state.search_exact:
            st.session_state.search_exact=et
            st.session_state.total_df=None
            st.session_state.branch_df=None
            st.session_state.transfers_df=None
            st.rerun()

        st.divider()
        st.markdown(f"<div class='section-tag'>{t('Low Stock Alert','تنبيه المخزون')}</div>",
                    unsafe_allow_html=True)
        thr = st.number_input(t("Threshold (qty ≤)","الحد (كمية ≤)"),
                              min_value=0, max_value=1000,
                              value=st.session_state.low_stock_thresh, step=1)
        if thr!=st.session_state.low_stock_thresh:
            st.session_state.low_stock_thresh = int(thr)

        st.divider()
        if st.session_state.last_run:
            st.markdown(f"<div class='section-tag'>{t('Last Run','آخر تشغيل')}</div>",
                        unsafe_allow_html=True)
            st.caption(st.session_state.last_run.get("time",""))

    # Hide login page animated background on dashboard
    _lang_now = get_lang()
    _dir_now  = "rtl" if _lang_now == "AR" else "ltr"
    _font_now = "'Tajawal',system-ui,sans-serif" if _lang_now == "AR" else "'Outfit','Tajawal',sans-serif"

    st.markdown(f"""
    <style>
    .login-bg{{display:none !important;}}
    .login-particle{{display:none !important;}}
    /* Set direction for current language */
    body, .stApp, .block-container {{
      direction:{_dir_now} !important;
    }}
    /* Arabic font priority when AR */
    body, .stApp {{
      font-family:{_font_now} !important;
    }}
    </style>
    <script>
    (function(){{
      var dir = '{_dir_now}';
      document.documentElement.setAttribute('dir', dir);
      document.body.setAttribute('dir', dir);
      // Also set on Streamlit app container
      var app = document.querySelector('.stApp');
      if(app) app.setAttribute('dir', dir);
      var main = document.querySelector('.main');
      if(main) main.setAttribute('dir', dir);
    }})();
    </script>
    """, unsafe_allow_html=True)

    # ── PAGE ROUTING — check early so season page skips all product content ──
    _cur_page=st.session_state.get("_cur_page",t("🔍 Product Comparison","🔍 مقارنة المنتجات"))
    _on_season   = "Season"    in _cur_page or "موسم"     in _cur_page
    _on_purchase = "Purchase"  in _cur_page or "مشتريات"  in _cur_page
    _on_inventory= "Inventory" in _cur_page or "المخزون"  in _cur_page

    if _on_purchase:
        # ══════════════════════════════════════════════════════
        # PURCHASE HISTORY PAGE — Animated KPIs + Charts
        # ══════════════════════════════════════════════════════

        # Hide login bg
        st.markdown("""<style>
        .login-bg{display:none!important;}
        .login-particle{display:none!important;}

        /* Animated KPI cards */
        @keyframes countUp{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:translateY(0)}}
        @keyframes barGrow{from{width:0}to{width:var(--w)}}
        @keyframes fadeIn{from{opacity:0}to{opacity:1}}
        @keyframes pulse{0%,100%{box-shadow:0 0 0 0 rgba(26,122,130,0.2)}50%{box-shadow:0 0 0 8px rgba(26,122,130,0)}}

        .ph-hero{
          background:linear-gradient(135deg,#1A7A82 0%,#145F66 50%,#0D4A50 100%);
          border-radius:16px;padding:32px 36px;margin-bottom:24px;
          position:relative;overflow:hidden;
        }
        .ph-hero::before{
          content:'';position:absolute;top:-50%;right:-10%;
          width:300px;height:300px;
          background:rgba(255,255,255,0.04);
          border-radius:50%;
        }
        .ph-hero-title{
          font-family:system-ui,sans-serif;
          font-size:42px;font-weight:600;color:#fff;
          margin-bottom:4px;position:relative;
        }
        .ph-hero-title em{color:#D4A84B;font-style:normal;}
        .ph-hero-sub{
          font-size:11px;letter-spacing:4px;text-transform:uppercase;
          color:rgba(255,255,255,0.5);font-weight:600;
        }

        .ph-kpi{
          background:#fff;border:2px solid #E2E8F0;border-radius:14px;
          padding:20px 24px;text-align:center;
          animation:countUp 0.5s ease forwards;
          transition:all 0.2s;cursor:default;
        }
        .ph-kpi:hover{
          border-color:#1A7A82;
          box-shadow:0 8px 24px rgba(26,122,130,0.15);
          transform:translateY(-3px);
          animation:pulse 2s infinite;
        }
        .ph-kpi-icon{font-size:28px;margin-bottom:8px;}
        .ph-kpi-val{
          font-family:system-ui,sans-serif;
          font-size:40px;font-weight:600;color:#0A0A0A;
          line-height:1;margin-bottom:4px;
        }
        .ph-kpi-val.teal{color:#1A7A82;}
        .ph-kpi-val.gold{color:#B45309;}
        .ph-kpi-val.green{color:#059669;}
        .ph-kpi-val.red{color:#DC2626;}
        .ph-kpi-label{
          font-size:10px;font-weight:800;letter-spacing:3px;
          text-transform:uppercase;color:#6B7280;
        }
        .ph-kpi-sub{font-size:11px;color:#9CA3AF;font-weight:500;margin-top:2px;}

        .ph-section{
          font-size:11px;font-weight:800;letter-spacing:4px;
          text-transform:uppercase;color:#1A7A82;
          margin:28px 0 14px;display:flex;align-items:center;gap:10px;
        }
        .ph-section::before{content:'';width:28px;height:2px;background:#1A7A82;}

        .ph-bar-wrap{margin-bottom:6px;animation:fadeIn 0.6s ease;}
        .ph-bar-label{
          font-size:12px;font-weight:700;color:#374151;
          margin-bottom:3px;display:flex;justify-content:space-between;
        }
        .ph-bar-track{background:#F3F4F6;border-radius:100px;height:10px;overflow:hidden;}
        .ph-bar-fill{
          height:100%;border-radius:100px;
          background:linear-gradient(90deg,#1A7A82,#4AACB4);
          transition:width 1s ease;
        }
        .ph-bar-fill.gold{background:linear-gradient(90deg,#B45309,#D4A84B);}
        </style>""", unsafe_allow_html=True)

        # Hero header
        st.markdown(f"""
        <div class='ph-hero'>
          <div class='ph-hero-title'>Purchase <em>History</em></div>
          <div class='ph-hero-sub'>SWAG · {t('Confirmed Purchase Orders','أوامر الشراء المؤكدة')} · 2026</div>
        </div>""", unsafe_allow_html=True)

        # ── Fetch function ──────────────────────────────────────
        @st.cache_data(ttl=300, show_spinner=False)
        def _fetch_purchase_history(date_from="2026-01-01", date_to="2026-12-31"):
            cfg = get_system_config("SWAG")
            if not cfg: return pd.DataFrame()
            ar = _auth(cfg["url"],cfg["db"],cfg["user"],cfg["api_key"])
            if not ar["ok"]: return pd.DataFrame()
            uid=ar["uid"]; u,db,ak=cfg["url"],cfg["db"],cfg["api_key"]
            x=_proxy(u,"object").execute_kw
            try:
                # Try date_approve first (Enterprise), fallback to date_order
                po_list=[]; _date_f="date_order"
                for _df2 in ["date_approve","date_order"]:
                    try:
                        _res=x(db,uid,ak,"purchase.order","search_read",
                            [[["state","in",["purchase","done"]],
                              [_df2,">=",f"{date_from} 00:00:00"],
                              [_df2,"<=",f"{date_to} 23:59:59"]]],
                            {"fields":["id","name","partner_id",_df2,
                                       "amount_total","currency_id"],
                             "limit":10000,"order":f"{_df2} desc"}) or []
                        if _res: po_list=_res; _date_f=_df2; break
                    except: continue
                if not po_list:
                    po_list=x(db,uid,ak,"purchase.order","search_read",
                        [[["state","in",["purchase","done"]]]],
                        {"fields":["id","name","partner_id","date_order",
                                   "amount_total","currency_id"],
                         "limit":10000,"order":"date_order desc"}) or []
                    _date_f="date_order"
                if not po_list: return pd.DataFrame()

                def _m2n(v):
                    return str(v[1]) if isinstance(v,list) and len(v)>=2 else str(v or "")

                po_map={po["id"]:{
                            "PO":      po.get("name",""),
                            "Vendor":  _m2n(po.get("partner_id","")),
                            "Date":    str(po.get(_date_f) or po.get("date_order",""))[:10],
                            "Total":   float(po.get("amount_total") or 0),
                            "Currency":(_m2n(po.get("currency_id","")) or "SAR"),
                        }
                        for po in po_list}
                po_ids=list(po_map.keys())

                # Fetch currency rates from res.currency.rate
                _cny_rate = 0.0
                try:
                    _cny_curr = x(db,uid,ak,"res.currency","search_read",
                        [[["name","=","CNY"]]],
                        {"fields":["id","name","rate"],"limit":1}) or []
                    if _cny_curr:
                        _sar_curr = x(db,uid,ak,"res.currency","search_read",
                            [[["name","=","SAR"]]],
                            {"fields":["id","name","rate"],"limit":1}) or []
                        _cny_r = float(_cny_curr[0].get("rate") or 0)
                        _sar_r = float(_sar_curr[0].get("rate") or 1) if _sar_curr else 1
                        # rate in Odoo = units per 1 company currency
                        # CNY to SAR: SAR_amount = CNY_amount * (SAR_rate / CNY_rate)
                        if _cny_r > 0:
                            _cny_rate = _sar_r / _cny_r
                except Exception:
                    _cny_rate = 0.0  # will use manual rate if 0

                # Fallback rate if Odoo doesn't have it
                _CNY_TO_SAR_FALLBACK = 0.52  # approx rate — user can override
                if _cny_rate <= 0:
                    _cny_rate = _CNY_TO_SAR_FALLBACK

                lines=x(db,uid,ak,"purchase.order.line","search_read",
                    [[["order_id","in",po_ids],["product_id","!=",False]]],
                    {"fields":["order_id","product_id","product_qty",
                               "price_unit","price_subtotal","qty_received"],
                     "limit":300000}) or []
                if not lines: return pd.DataFrame()

                pids=list({l["product_id"][0] for l in lines if l.get("product_id")})
                fmeta=x(db,uid,ak,"product.product","fields_get",[],{"attributes":["string"]}) or {}
                rf=["id","default_code","display_name","categ_id"]
                for _bf in ["x_brand_category_id","x_studio_brand_category","brand_id","product_brand_id"]:
                    if _bf in fmeta: rf.append(_bf); break

                prods=[]
                for chunk in [pids[i:i+200] for i in range(0,len(pids),200)]:
                    prods.extend(x(db,uid,ak,"product.product","read",[chunk],{"fields":rf}) or [])

                pmap2={}
                for p in prods:
                    nm=str(p.get("display_name") or "").strip()
                    if nm.startswith("[") and "]" in nm: nm=nm[nm.index("]")+1:].strip()
                    pmap2[p["id"]]={
                        "SKU":   str(p.get("default_code") or "").strip(),
                        "Product": nm,
                        "Category": _m2n(p.get("categ_id","")),
                        "Brand": (_m2n(p.get("x_brand_category_id")) or
                                  _m2n(p.get("x_studio_brand_category")) or
                                  _m2n(p.get("brand_id")) or
                                  _m2n(p.get("product_brand_id")) or "—"),
                    }

                rows=[]
                for l in lines:
                    if not l.get("product_id") or not l.get("order_id"): continue
                    pid=l["product_id"][0] if isinstance(l["product_id"],list) else l["product_id"]
                    oid=l["order_id"][0] if isinstance(l["order_id"],list) else l["order_id"]
                    po=po_map.get(oid,{}); p2=pmap2.get(pid,{})
                    _currency = po.get("Currency","SAR")
                    _unit_px  = float(l.get("price_unit") or 0)
                    _subtotal = float(l.get("price_subtotal") or 0)
                    # Convert to SAR if CNY
                    _is_cny   = "CNY" in _currency or "RMB" in _currency or "¥" in _currency
                    _unit_sar = round(_unit_px  * _cny_rate, 2) if _is_cny else _unit_px
                    _sub_sar  = round(_subtotal * _cny_rate, 2) if _is_cny else _subtotal
                    rows.append({
                        "Vendor":           po.get("Vendor","—"),
                        "PO Number":        po.get("PO","—"),
                        "Date":             po.get("Date","—"),
                        "Currency":         _currency,
                        "SKU":              p2.get("SKU","—"),
                        "Product":          p2.get("Product","—"),
                        "Category":         p2.get("Category","—"),
                        "Brand":            p2.get("Brand","—"),
                        "Qty Ordered":      float(l.get("product_qty") or 0),
                        "Qty Received":     float(l.get("qty_received") or 0),
                        "Unit Price (Orig)":_unit_px,
                        "Unit Price (SAR)": _unit_sar,
                        "Subtotal (Orig)":  _subtotal,
                        "Subtotal SAR":     _sub_sar,
                    })
                return pd.DataFrame(rows)
            except Exception as _pe:
                st.error(f"Error: {_pe}")
                return pd.DataFrame()

        # ── Date filter + CNY Rate + Load ───────────────────────
        _pfc1,_pfc2,_pfc3,_pfc4=st.columns([2,2,1.5,1])
        with _pfc1:
            _po_from=st.date_input(t("From","من"),value=pd.Timestamp("2026-01-01"),key="po_from")
        with _pfc2:
            _po_to=st.date_input(t("To","إلى"),value=pd.Timestamp("2026-12-31"),key="po_to")
        with _pfc3:
            _cny_override=st.number_input(
                t("CNY→SAR Rate","سعر اليوان"),
                min_value=0.01,max_value=10.0,
                value=float(st.session_state.get("_cny_rate",0.52)),
                step=0.01,key="cny_rate_input",
                help="1 CNY = ? SAR (e.g. 0.52)")
            st.session_state["_cny_rate"]=_cny_override
        with _pfc4:
            st.markdown("<br>",unsafe_allow_html=True)
            if st.button(t("🔄 Load","🔄 تحميل"),type="primary",key="po_load",use_container_width=True):
                try: _fetch_purchase_history.clear()
                except: pass
                st.session_state.pop("_po_df",None)
                st.session_state.pop("_po_dates",None)

        _po_dfrom=str(_po_from); _po_dto=str(_po_to)
        if "_po_df" not in st.session_state or st.session_state.get("_po_dates","")!=f"{_po_dfrom}_{_po_dto}":
            with st.spinner(t("Fetching SWAG purchase orders...","جلب بيانات المشتريات...")):
                st.session_state["_po_df"]=_fetch_purchase_history(_po_dfrom,_po_dto)
                st.session_state["_po_dates"]=f"{_po_dfrom}_{_po_dto}"

        _po_df=st.session_state.get("_po_df",pd.DataFrame())

        if _po_df.empty:
            st.info(t("No data found. Try a different date range or click Load.",
                       "لا بيانات. جرب نطاقاً آخر أو اضغط تحميل."))
        else:
            # ── ANIMATED KPI CARDS ────────────────────────────────
            _total_pos   = _po_df["PO Number"].nunique() if "PO Number" in _po_df.columns else 0
            _total_units = int(_po_df["Qty Ordered"].sum()) if "Qty Ordered" in _po_df.columns else 0
            _total_recv  = int(_po_df["Qty Received"].sum()) if "Qty Received" in _po_df.columns else 0
            _total_val   = _po_df["Subtotal SAR"].sum() if "Subtotal SAR" in _po_df.columns else 0
            _n_vendors   = _po_df["Vendor"].nunique() if "Vendor" in _po_df.columns else 0
            _n_skus      = _po_df["SKU"].nunique() if "SKU" in _po_df.columns else 0
            _recv_pct    = round(_total_recv/_total_units*100) if _total_units>0 else 0

            _kc=st.columns(4)
            _kpi_data=[
                ("📦",f"{_total_pos:,}","teal",t("Total POs","إجمالي الطلبات"),t("Confirmed","مؤكدة")),
                ("🏷️",f"{_total_units:,}","","t('Total Ordered','إجمالي المطلوب')",t("Units","وحدات")),
                ("✅",f"{_total_recv:,}","green",t("Received","المستلم"),f"{_recv_pct}% {t('of ordered','من المطلوب')}"),
                ("💰",f"{_total_val:,.0f}","gold",t("Total Value","القيمة الإجمالية"),"SAR"),
            ]
            labels=[t("Total POs","إجمالي الطلبات"),t("Total Ordered","إجمالي المطلوب"),
                    t("Received","المستلم"),t("Total Value","القيمة الإجمالية")]
            vals=[f"{_total_pos:,}",f"{_total_units:,}",f"{_total_recv:,}",f"{_total_val:,.0f}"]
            icons=["📦","🏷️","✅","💰"]
            colors=["teal","","green","gold"]
            subs=[t("Confirmed","مؤكدة"),t("Units ordered","وحدات مطلوبة"),
                  f"{_recv_pct}% {t('of ordered','من المطلوب')}","SAR"]

            for _ki,_kc_col in enumerate(_kc):
                _kc_col.markdown(f"""
                <div class='ph-kpi' style='animation-delay:{_ki*0.1}s'>
                  <div class='ph-kpi-icon'>{icons[_ki]}</div>
                  <div class='ph-kpi-val {colors[_ki]}'>{vals[_ki]}</div>
                  <div class='ph-kpi-label'>{labels[_ki]}</div>
                  <div class='ph-kpi-sub'>{subs[_ki]}</div>
                </div>""", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            # Currency breakdown
            if "Currency" in _po_df.columns:
                _curr_grp=_po_df.groupby("Currency")["Subtotal SAR"].sum()
                _cny_val =_curr_grp.get("CNY",_curr_grp.get("RMB",0))
                _sar_val =_curr_grp.get("SAR",0)
                if _cny_val > 0:
                    _cny_orig=(_po_df[_po_df["Currency"].isin(["CNY","RMB"])]["Subtotal (Orig)"].sum()
                               if "Subtotal (Orig)" in _po_df.columns else 0)
                    _curr_html=f"""
                    <div style='background:linear-gradient(135deg,#FEF3C7,#FFFBEB);
                      border:2px solid #D97706;border-radius:12px;
                      padding:14px 20px;margin-bottom:16px;
                      display:flex;gap:32px;align-items:center;flex-wrap:wrap;'>
                      <div>
                        <div style='font-size:9px;font-weight:800;letter-spacing:3px;
                          text-transform:uppercase;color:#92400E;margin-bottom:3px;'>
                          🇨🇳 CNY Purchases</div>
                        <div style='font-family:Cormorant Garamond,serif;font-size:28px;
                          font-weight:600;color:#B45309;'>¥ {_cny_orig:,.0f}</div>
                        <div style='font-size:11px;color:#92400E;font-weight:600;'>
                          = {_cny_val:,.0f} SAR (@ {_cny_override:.2f})</div>
                      </div>
                      <div>
                        <div style='font-size:9px;font-weight:800;letter-spacing:3px;
                          text-transform:uppercase;color:#065F46;margin-bottom:3px;'>
                          🇸🇦 SAR Purchases</div>
                        <div style='font-family:Cormorant Garamond,serif;font-size:28px;
                          font-weight:600;color:#059669;'>{_sar_val:,.0f} SAR</div>
                      </div>
                    </div>"""
                    st.markdown(_curr_html, unsafe_allow_html=True)

            # Row 2 KPIs
            _kc2=st.columns(3)
            _kc2[0].markdown(f"""
            <div class='ph-kpi' style='animation-delay:0.4s'>
              <div class='ph-kpi-icon'>🏢</div>
              <div class='ph-kpi-val teal'>{_n_vendors:,}</div>
              <div class='ph-kpi-label'>{t("Vendors","الموردون")}</div>
              <div class='ph-kpi-sub'>{t("Unique suppliers","موردون فريدون")}</div>
            </div>""", unsafe_allow_html=True)
            _kc2[1].markdown(f"""
            <div class='ph-kpi' style='animation-delay:0.5s'>
              <div class='ph-kpi-icon'>🔢</div>
              <div class='ph-kpi-val'>{_n_skus:,}</div>
              <div class='ph-kpi-label'>{t("Unique SKUs","رموز فريدة")}</div>
              <div class='ph-kpi-sub'>{t("Product variants","متغيرات المنتج")}</div>
            </div>""", unsafe_allow_html=True)
            _avg_po=round(_total_val/_total_pos) if _total_pos>0 else 0
            _kc2[2].markdown(f"""
            <div class='ph-kpi' style='animation-delay:0.6s'>
              <div class='ph-kpi-icon'>📊</div>
              <div class='ph-kpi-val gold'>{_avg_po:,.0f}</div>
              <div class='ph-kpi-label'>{t("Avg PO Value","متوسط قيمة الطلب")}</div>
              <div class='ph-kpi-sub'>SAR {t("per order","لكل طلب")}</div>
            </div>""", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            # ── TOP VENDORS BAR CHART ─────────────────────────────
            st.markdown(f"<div class='ph-section'>{t('Top Vendors by Value','أفضل الموردين حسب القيمة')}</div>",
                        unsafe_allow_html=True)

            _ven_grp=(_po_df.groupby("Vendor",as_index=False)
                      .agg({"Subtotal SAR":"sum","Qty Ordered":"sum","PO Number":"nunique"})
                      .rename(columns={"PO Number":"POs"})
                      .sort_values("Subtotal SAR",ascending=False)
                      .reset_index(drop=True))
            _ven_top=_ven_grp.head(10)
            _max_val=_ven_top["Subtotal SAR"].max() if not _ven_top.empty else 1

            _ven_html="<div style='padding:0 4px;'>"
            for _i,(_,_vr) in enumerate(_ven_top.iterrows()):
                _pct=int(_vr["Subtotal SAR"]/_max_val*100)
                _color="gold" if _i==0 else ("" if _i<3 else "")
                _bar_color=f"background:linear-gradient(90deg,{'#B45309,#D4A84B' if _i==0 else '#1A7A82,#4AACB4'});"
                _ven_html+=f"""
                <div class='ph-bar-wrap'>
                  <div class='ph-bar-label'>
                    <span>{'🥇' if _i==0 else '🥈' if _i==1 else '🥉' if _i==2 else f'{_i+1}.'} {_vr['Vendor']}</span>
                    <span style='color:#1A7A82;font-weight:800;'>{_vr['Subtotal SAR']:,.0f} SAR</span>
                  </div>
                  <div class='ph-bar-track'>
                    <div class='ph-bar-fill' style='width:{_pct}%;{_bar_color}'></div>
                  </div>
                  <div style='font-size:10px;color:#9CA3AF;margin-top:2px;'>
                    {int(_vr['Qty Ordered']):,} units · {int(_vr['POs'])} POs
                  </div>
                </div>"""
            _ven_html+="</div>"
            st.markdown(_ven_html, unsafe_allow_html=True)

            # ── TOP CATEGORIES BAR CHART ──────────────────────────
            if "Category" in _po_df.columns:
                st.markdown(f"<div class='ph-section'>{t('Top Categories','أفضل الفئات')}</div>",
                            unsafe_allow_html=True)
                _cat_grp=(_po_df.groupby("Category",as_index=False)
                          .agg({"Subtotal SAR":"sum","Qty Ordered":"sum"})
                          .sort_values("Subtotal SAR",ascending=False)
                          .reset_index(drop=True))
                _cat_top=_cat_grp.head(8)
                _max_cat=_cat_top["Subtotal SAR"].max() if not _cat_top.empty else 1
                _cat_html="<div style='padding:0 4px;'>"
                for _i,(_,_cr) in enumerate(_cat_top.iterrows()):
                    _pct2=int(_cr["Subtotal SAR"]/_max_cat*100)
                    _cat_html+=f"""
                    <div class='ph-bar-wrap'>
                      <div class='ph-bar-label'>
                        <span>{_cr['Category'] or '—'}</span>
                        <span style='color:#1A7A82;font-weight:800;'>{_cr['Subtotal SAR']:,.0f} SAR</span>
                      </div>
                      <div class='ph-bar-track'>
                        <div class='ph-bar-fill' style='width:{_pct2}%;'></div>
                      </div>
                      <div style='font-size:10px;color:#9CA3AF;margin-top:2px;'>
                        {int(_cr['Qty Ordered']):,} units
                      </div>
                    </div>"""
                _cat_html+="</div>"
                st.markdown(_cat_html, unsafe_allow_html=True)

            # ── MONTHLY TREND ─────────────────────────────────────
            if "Date" in _po_df.columns:
                try:
                    _po_df["Month"]=pd.to_datetime(_po_df["Date"],errors="coerce").dt.strftime("%Y-%m")
                    _monthly=(_po_df.groupby("Month",as_index=False)
                               .agg({"Subtotal SAR":"sum","Qty Ordered":"sum"})
                               .sort_values("Month"))
                    if len(_monthly)>1:
                        st.markdown(f"<div class='ph-section'>{t('Monthly Trend','الاتجاه الشهري')}</div>",
                                    unsafe_allow_html=True)
                        _max_m=_monthly["Subtotal SAR"].max() if not _monthly.empty else 1
                        _trend_html="<div style='display:flex;align-items:flex-end;gap:8px;height:120px;padding:0 4px;margin-bottom:8px;'>"
                        for _,_mr in _monthly.iterrows():
                            _h=int(_mr["Subtotal SAR"]/_max_m*100)
                            _trend_html+=f"""
                            <div style='flex:1;display:flex;flex-direction:column;align-items:center;gap:4px;'>
                              <div style='font-size:9px;color:#1A7A82;font-weight:700;'>{_mr['Subtotal SAR']:,.0f}</div>
                              <div style='width:100%;height:{_h}px;
                                background:linear-gradient(180deg,#4AACB4,#1A7A82);
                                border-radius:6px 6px 0 0;min-height:4px;
                                transition:height 0.8s ease;'></div>
                              <div style='font-size:9px;color:#9CA3AF;white-space:nowrap;'>{str(_mr['Month'])[-2:]}/{str(_mr['Month'])[:4]}</div>
                            </div>"""
                        _trend_html+="</div>"
                        st.markdown(_trend_html, unsafe_allow_html=True)
                except: pass

            # ── DETAIL TABLE (top 50) + DOWNLOAD ─────────────────
            # ── VENDOR REPORT CARD ────────────────────────────────
            st.markdown(f"<div class='ph-section'>{t('Vendor Report Card','بطاقة تقرير الموردين')}</div>",
                        unsafe_allow_html=True)

            if all(c in _po_df.columns for c in ["Vendor","Qty Ordered","Qty Received","Subtotal SAR","PO Number"]):
                _vrc = (_po_df.groupby("Vendor", as_index=False)
                        .agg({
                            "Subtotal SAR":  "sum",
                            "PO Number":     "nunique",
                            "Qty Ordered":   "sum",
                            "Qty Received":  "sum",
                        })
                        .rename(columns={"PO Number": "POs"}))
                _vrc["Delivery %"] = (_vrc["Qty Received"] / _vrc["Qty Ordered"] * 100).round(1)
                _vrc["Delivery %"] = _vrc["Delivery %"].clip(0, 100)
                _vrc = _vrc.sort_values("Delivery %", ascending=False).reset_index(drop=True)
                _best_vendor = _vrc.iloc[0]["Vendor"] if not _vrc.empty else ""

                # ── Animated HTML vendor report card ─────────────────────
                # Build full HTML with embedded CSS for components.html
                _vrc_html = """<!DOCTYPE html>
                <html><head>
                <!-- fonts removed for CSP -->
                <style>
                *{box-sizing:border-box;margin:0;padding:0;}
                body{font-family:system-ui,sans-serif;background:transparent;padding:8px;}

                @keyframes slideIn{from{opacity:0;transform:translateX(-20px)}to{opacity:1;transform:translateX(0)}}
                @keyframes barGrow{from{width:0}to{width:100%}}

                .vrc-wrap{width:100%;overflow-x:auto;border-radius:16px;
                  box-shadow:0 4px 24px rgba(0,0,0,0.08);border:2px solid #E2E8F0;}
                .vrc-table{width:100%;border-collapse:collapse;min-width:700px;}
                .vrc-table thead tr{background:linear-gradient(135deg,#1A7A82,#145F66);}
                .vrc-table thead th{
                  color:#fff;font-size:10px;font-weight:800;
                  letter-spacing:2px;text-transform:uppercase;
                  padding:14px 16px;text-align:left;white-space:nowrap;border:none;}
                .vrc-table thead th:nth-child(n+3){text-align:right;}

                .vrc-row{border-bottom:1px solid #F3F4F6;
                  transition:all 0.2s ease;
                  animation:slideIn 0.4s ease both;}
                .vrc-row:hover{background:#EEF9FA!important;}
                .vrc-row td{padding:14px 16px;font-size:13px;font-weight:600;
                  color:#111827;border:none;}
                .vrc-row td:nth-child(n+3){text-align:right;}

                .best-row{background:linear-gradient(135deg,#F0FDF4,#DCFCE7)!important;}
                .best-row td{color:#065F46!important;}
                .even{background:#F9FAFB;}.odd{background:#FFFFFF;}

                .vrc-medal{font-size:20px;}
                .vrc-vendor{font-weight:800;color:#111827;font-size:14px;}
                .vrc-vendor.best{color:#065F46;}
                .vrc-best-badge{
                  display:inline-block;margin-left:8px;
                  background:#059669;color:#fff;
                  font-size:8px;font-weight:700;letter-spacing:1px;
                  padding:2px 8px;border-radius:100px;vertical-align:middle;}
                .vrc-po{background:#EEF9FA;color:#1A7A82;
                  padding:3px 10px;border-radius:100px;
                  font-weight:700;font-size:12px;display:inline-block;}
                .vrc-qty{color:#111827;font-weight:700;}
                .vrc-recv{color:#059669;font-weight:800;}
                .vrc-spend{color:#B45309;font-weight:800;}

                .vrc-bar-container{display:flex;align-items:center;gap:10px;}
                .vrc-bar-track{flex:1;height:10px;background:#E5E7EB;
                  border-radius:100px;overflow:hidden;min-width:80px;}
                .vrc-bar-fill{height:100%;border-radius:100px;
                  animation:barGrow 1.2s ease both;}
                .vrc-bar-pct{font-size:13px;font-weight:800;color:#111827;
                  min-width:46px;text-align:right;}

                .vrc-status{display:inline-block;padding:4px 14px;
                  border-radius:100px;font-size:10px;font-weight:700;
                  letter-spacing:1px;text-transform:uppercase;white-space:nowrap;}
                .s-excellent{background:#D1FAE5;color:#065F46;border:1.5px solid #6EE7B7;}
                .s-good{background:#EEF9FA;color:#1A7A82;border:1.5px solid #4AACB4;}
                .s-average{background:#FEF3C7;color:#92400E;border:1.5px solid #FCD34D;}
                .s-late{background:#FEE2E2;color:#991B1B;border:1.5px solid #FCA5A5;}
                </style></head><body>
                <div class='vrc-wrap'>
                <table class='vrc-table'>
                <thead>
                  <tr>
                    <th style='width:40px;'>#</th>
                    <th>""" + t("Vendor","المورد") + """</th>
                    <th>""" + t("POs","الطلبات") + """</th>
                    <th>""" + t("Qty Ordered","المطلوب") + """</th>
                    <th>""" + t("Qty Received","المستلم") + """</th>
                    <th>""" + t("Spend SAR","الإنفاق") + """</th>
                    <th style='min-width:180px;'>""" + t("Delivery %","نسبة التسليم") + """</th>
                    <th>""" + t("Status","الحالة") + """</th>
                  </tr>
                </thead>
                <tbody>
                """

                for _vi, _vrow in _vrc.iterrows():
                    _dp      = float(_vrow["Delivery %"])
                    _is_best = _vrow["Vendor"] == _best_vendor
                    _row_cls = "best-row" if _is_best else ("even" if _vi%2==0 else "odd")
                    _medal   = "🥇" if _vi==0 else ("🥈" if _vi==1 else ("🥉" if _vi==2 else str(_vi+1)))
                    _delay   = f"{_vi*0.08:.2f}s"

                    # Bar color
                    if _dp>=95:   _bar="linear-gradient(90deg,#059669,#34D399)"; _scls="s-excellent"; _stxt="★ "+t("Excellent","ممتاز")
                    elif _dp>=80: _bar="linear-gradient(90deg,#1A7A82,#4AACB4)"; _scls="s-good";      _stxt="✓ "+t("Good","جيد")
                    elif _dp>=60: _bar="linear-gradient(90deg,#D97706,#FBBF24)"; _scls="s-average";   _stxt="⚠ "+t("Average","متوسط")
                    else:         _bar="linear-gradient(90deg,#DC2626,#F87171)"; _scls="s-late";      _stxt="✕ "+t("Late","متأخر")

                    _vendor_html = f"""
                    <span class='vrc-vendor {"best" if _is_best else ""}'>{_vrow['Vendor']}</span>
                    {'<span class="vrc-best-badge">BEST</span>' if _is_best else ''}"""

                    _vrc_html += f"""
                    <tr class='vrc-row {_row_cls}' style='animation-delay:{_delay};'>
                      <td><span class='vrc-medal'>{_medal}</span></td>
                      <td>{_vendor_html}</td>
                      <td><span class='vrc-po'>{int(_vrow['POs'])}</span></td>
                      <td><span class='vrc-qty'>{int(_vrow['Qty Ordered']):,}</span></td>
                      <td><span class='vrc-recv'>{int(_vrow['Qty Received']):,}</span></td>
                      <td><span class='vrc-spend'>{_vrow['Subtotal SAR']:,.0f}</span></td>
                      <td>
                        <div class='vrc-bar-container'>
                          <div class='vrc-bar-track'>
                            <div class='vrc-bar-fill'
                              style='width:{_dp:.1f}%;background:{_bar};'></div>
                          </div>
                          <span class='vrc-bar-pct'>{_dp:.1f}%</span>
                        </div>
                      </td>
                      <td><span class='vrc-status {_scls}'>{_stxt}</span></td>
                    </tr>"""

                _vrc_html += "</tbody></table></div></body></html>"
                _stcomp.html(_vrc_html, height=min(len(_vrc)*72+80, 460), scrolling=False)

                # Summary insight
                _best_dp = float(_vrc.iloc[0]["Delivery %"]) if not _vrc.empty else 0
                _worst_dp = float(_vrc.iloc[-1]["Delivery %"]) if len(_vrc)>1 else 0
                _worst_v  = _vrc.iloc[-1]["Vendor"] if len(_vrc)>1 else ""
                st.markdown(f"""
                <div style='display:flex;gap:12px;margin-top:12px;flex-wrap:wrap;'>
                  <div style='background:#D1FAE5;border:1.5px solid #6EE7B7;border-radius:10px;
                    padding:10px 16px;flex:1;min-width:180px;'>
                    <div style='font-size:9px;font-weight:800;letter-spacing:2px;
                      text-transform:uppercase;color:#065F46;margin-bottom:3px;'>
                      ⭐ {t("Best Performer","أفضل مورد")}</div>
                    <div style='font-size:16px;font-weight:700;color:#065F46;'>{_best_vendor}</div>
                    <div style='font-size:12px;color:#059669;font-weight:600;'>{_best_dp:.1f}% {t("delivery","تسليم")}</div>
                  </div>
                  {'<div style="background:#FEE2E2;border:1.5px solid #FCA5A5;border-radius:10px;padding:10px 16px;flex:1;min-width:180px;"><div style="font-size:9px;font-weight:800;letter-spacing:2px;text-transform:uppercase;color:#991B1B;margin-bottom:3px;">⚠️ ' + t("Needs Followup","يحتاج متابعة") + '</div><div style="font-size:16px;font-weight:700;color:#991B1B;">' + _worst_v + '</div><div style="font-size:12px;color:#DC2626;font-weight:600;">' + f"{_worst_dp:.1f}%" + " " + t("delivery","تسليم") + '</div></div>' if len(_vrc)>1 and _worst_dp < 95 else ''}
                </div>
                """, unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)

            st.markdown(f"<div class='ph-section'>{t('Detail View — Top 50','العرض التفصيلي — أعلى 50')}</div>",
                        unsafe_allow_html=True)

            # Search + filter
            _psc1,_psc2=st.columns(2)
            _ph_srch=_psc1.text_input(
                t("Search SKU / Product / Vendor","بحث"),
                placeholder="e.g. RVT196", key="po_srch").strip()
            _ph_ven=_psc2.multiselect(
                t("Filter Vendor","فلتر المورد"),
                options=sorted(_po_df["Vendor"].dropna().unique()) if "Vendor" in _po_df.columns else [],
                key="po_ven")

            _po_show=_po_df.copy()
            if _ph_srch:
                _q=_ph_srch.lower()
                _mask=pd.Series(False,index=_po_show.index)
                for _col in ["SKU","Product","Vendor","PO Number"]:
                    if _col in _po_show.columns:
                        _mask|=_po_show[_col].astype(str).str.lower().str.contains(_q,regex=False,na=False)
                _po_show=_po_show[_mask]
            if _ph_ven and "Vendor" in _po_show.columns:
                _po_show=_po_show[_po_show["Vendor"].isin(_ph_ven)]

            # Show top 50 only
            _po_display=_po_show.head(50).reset_index(drop=True)

            # ── Animated detail table ─────────────────────────────────────

            # Build column headers
            _cols = list(_po_display.columns)
            _num_cols = {"Qty Ordered","Qty Received","Unit Price (Orig)",
                         "Unit Price (SAR)","Subtotal (Orig)","Subtotal SAR"}

            _detail_html = """<!DOCTYPE html>
            <html><head>
            <!-- fonts removed for CSP -->
            <style>
            *{box-sizing:border-box;margin:0;padding:0;}
            body{font-family:system-ui,'Tajawal',sans-serif;background:#fff;padding:0;}

            @keyframes fadeRow{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}

            .dt-wrap{width:100%;overflow-x:auto;border-radius:12px;
              border:2px solid #E2E8F0;
              box-shadow:0 2px 16px rgba(0,0,0,0.06);}
            .dt-tbl{width:100%;border-collapse:collapse;min-width:900px;}

            /* Header */
            .dt-tbl thead tr{
              background:linear-gradient(135deg,#1A7A82,#145F66);
              position:sticky;top:0;z-index:10;}
            .dt-tbl thead th{
              color:#fff;font-size:9px;font-weight:800;
              letter-spacing:2px;text-transform:uppercase;
              padding:12px 12px;text-align:left;
              white-space:nowrap;border:none;
              border-right:1px solid rgba(255,255,255,0.1);}
            .dt-tbl thead th:last-child{border-right:none;}
            .dt-tbl thead th.num{text-align:right;}

            /* Body rows */
            .dt-row{
              border-bottom:1px solid #F3F4F6;
              animation:fadeRow 0.3s ease both;
              transition:background 0.15s;}
            .dt-row:hover{background:#EEF9FA!important;}
            .dt-row.even{background:#F9FAFB;}
            .dt-row.odd{background:#FFFFFF;}

            .dt-row td{
              padding:10px 12px;font-size:12px;
              font-weight:600;color:#111827;
              border:none;white-space:nowrap;
              border-right:1px solid #F3F4F6;}
            .dt-row td:last-child{border-right:none;}
            .dt-row td.num{text-align:right;}

            /* Special columns */
            .td-idx{color:#9CA3AF;font-size:11px;font-weight:500;
              background:#F9FAFB;min-width:32px;text-align:center!important;}
            .td-vendor{font-weight:800;color:#1A7A82;max-width:180px;
              overflow:hidden;text-overflow:ellipsis;}
            .td-po{font-family:monospace;color:#374151;font-weight:700;}
            .td-date{color:#6B7280;font-size:11px;}

            /* Currency badge */
            .td-cny{background:#FEF3C7;color:#92400E;
              padding:2px 8px;border-radius:100px;
              font-size:10px;font-weight:800;display:inline-block;}
            .td-sar{background:#D1FAE5;color:#065F46;
              padding:2px 8px;border-radius:100px;
              font-size:10px;font-weight:800;display:inline-block;}

            /* SKU */
            .td-sku{background:#EEF9FA;color:#1A7A82;
              padding:2px 8px;border-radius:6px;
              font-size:11px;font-weight:700;
              font-family:monospace;display:inline-block;}

            /* Numbers */
            .td-qty{color:#374151;font-weight:700;}
            .td-recv{color:#059669;font-weight:800;}
            .td-price{color:#6B7280;font-weight:600;}
            .td-subtotal{color:#B45309;font-weight:800;}
            .td-subtotal-orig{color:#9CA3AF;font-weight:600;font-size:11px;}

            /* Product / Category */
            .td-product{max-width:160px;overflow:hidden;
              text-overflow:ellipsis;color:#111827;}
            .td-cat{color:#6B7280;font-size:11px;max-width:140px;
              overflow:hidden;text-overflow:ellipsis;}
            </style></head>
            <body><div class='dt-wrap'>
            <table class='dt-tbl'><thead><tr>
            <th style='width:36px;text-align:center;'>#</th>"""

            # Column headers
            _col_classes = {
                "Vendor":"","PO Number":"","Date":"",
                "Currency":"","SKU":"",
                "Product":"","Category":"","Brand":"",
                "Qty Ordered":"num","Qty Received":"num",
                "Unit Price (Orig)":"num","Unit Price (SAR)":"num",
                "Subtotal (Orig)":"num","Subtotal SAR":"num","Month":""
            }
            for _c in _cols:
                _cls = "num" if _c in _num_cols else ""
                _detail_html += f"<th class='{_cls}'>{_c}</th>"
            _detail_html += "</tr></thead><tbody>"

            # Rows
            for _ri,(_,_rw) in enumerate(_po_display.iterrows()):
                _delay = min(_ri*0.03, 1.0)
                _row_cls = "even" if _ri%2==0 else "odd"
                _detail_html += f"<tr class='dt-row {_row_cls}' style='animation-delay:{_delay:.2f}s;'>"
                _detail_html += f"<td class='td-idx'>{_ri}</td>"

                for _c in _cols:
                    _v = _rw[_c]
                    _vs = str(_v) if _v is not None else ""

                    if _c == "Vendor":
                        _detail_html += f"<td class='td-vendor' title='{_vs}'>{_vs[:28]}{'…' if len(_vs)>28 else ''}</td>"
                    elif _c == "PO Number":
                        _detail_html += f"<td class='td-po'>{_vs}</td>"
                    elif _c == "Date":
                        _detail_html += f"<td class='td-date'>{_vs}</td>"
                    elif _c == "Currency":
                        _bdg = "td-cny" if "CNY" in _vs or "RMB" in _vs else "td-sar"
                        _detail_html += f"<td><span class='{_bdg}'>{_vs}</span></td>"
                    elif _c == "SKU":
                        _detail_html += f"<td><span class='td-sku'>{_vs}</span></td>"
                    elif _c == "Product":
                        _detail_html += f"<td class='td-product' title='{_vs}'>{_vs[:22]}{'…' if len(_vs)>22 else ''}</td>"
                    elif _c == "Category":
                        _detail_html += f"<td class='td-cat' title='{_vs}'>{_vs[:20]}{'…' if len(_vs)>20 else ''}</td>"
                    elif _c == "Brand":
                        _detail_html += f"<td class='td-cat'>{_vs}</td>"
                    elif _c == "Qty Ordered":
                        try: _detail_html += f"<td class='td-qty num'>{int(float(_v)):,}</td>"
                        except: _detail_html += f"<td class='num'>{_vs}</td>"
                    elif _c == "Qty Received":
                        try: _detail_html += f"<td class='td-recv num'>{int(float(_v)):,}</td>"
                        except: _detail_html += f"<td class='num'>{_vs}</td>"
                    elif _c in ("Unit Price (Orig)","Unit Price (SAR)"):
                        try: _detail_html += f"<td class='td-price num'>{float(_v):,.2f}</td>"
                        except: _detail_html += f"<td class='num'>{_vs}</td>"
                    elif _c == "Subtotal (Orig)":
                        try: _detail_html += f"<td class='td-subtotal-orig num'>{float(_v):,.0f}</td>"
                        except: _detail_html += f"<td class='num'>{_vs}</td>"
                    elif _c == "Subtotal SAR":
                        try: _detail_html += f"<td class='td-subtotal num'>{float(_v):,.0f}</td>"
                        except: _detail_html += f"<td class='num'>{_vs}</td>"
                    else:
                        _detail_html += f"<td>{_vs}</td>"

                _detail_html += "</tr>"

            _detail_html += "</tbody></table></div></body></html>"

            _stcomp.html(_detail_html, height=540, scrolling=True)
            st.caption(
                f"📋 {t('Showing','عرض')} **{len(_po_display)}** / **{len(_po_show):,}** "
                f"{t('rows — Download below for full data','صف — حمّل أدناه للبيانات الكاملة')}")

            # Download full data
            st.markdown(f"<div class='ph-section'>{t('Download Full Data','تحميل البيانات الكاملة')}</div>",
                        unsafe_allow_html=True)
            _dl1,_dl2,_dl3=st.columns(3)
            _dl1.download_button(
                t("📥 All Data (Excel)","📥 كل البيانات (Excel)"),
                to_excel(_po_show),
                dl_name("purchase_history_2026","xlsx"),
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                key="po_xl",use_container_width=True)
            _dl2.download_button(
                t("📥 Vendor Summary","📥 ملخص الموردين"),
                to_excel(_ven_grp),
                dl_name("vendor_summary_2026","xlsx"),
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                key="po_ven_xl",use_container_width=True)
            _dl3.download_button(
                t("📥 CSV","📥 CSV"),
                _po_show.to_csv(index=False).encode("utf-8-sig"),
                dl_name("purchase_history_2026","csv"),
                "text/csv",key="po_csv",use_container_width=True)

    # ══════════════════════════════════════════════════════════════
    # INVENTORY DASHBOARD PAGE
    # ══════════════════════════════════════════════════════════════
    if _on_inventory:
        st.markdown("""<style>
        .login-bg{display:none!important;}
        @keyframes countUp{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:translateY(0)}}
        @keyframes barGrow{from{width:0}to{width:var(--w)}}
        @keyframes riseUp{from{transform:scaleY(0);opacity:0}to{transform:scaleY(1);opacity:1}}
        @keyframes fadeIn{from{opacity:0}to{opacity:1}}
        @keyframes slideIn{from{opacity:0;transform:translateX(-16px)}to{opacity:1;transform:translateX(0)}}
        .inv-hero{background:linear-gradient(135deg,#1A7A82,#0D4A50);
          border-radius:16px;padding:32px 36px;margin-bottom:24px;position:relative;overflow:hidden;}
        .inv-hero::after{content:"";position:absolute;top:-40%;right:-5%;
          width:280px;height:280px;background:rgba(255,255,255,0.04);border-radius:50%;}
        .inv-hero-title{font-family:"Cormorant Garamond",serif;font-size:44px;
          font-weight:600;color:#fff;margin-bottom:4px;}
        .inv-hero-title em{color:#D4A84B;font-style:normal;}
        .inv-hero-sub{font-size:11px;letter-spacing:4px;text-transform:uppercase;
          color:rgba(255,255,255,0.5);font-weight:600;}
        .inv-kpi{background:#fff;border:2px solid #E2E8F0;border-radius:14px;
          padding:20px;text-align:center;animation:countUp 0.5s ease both;
          transition:all 0.2s;}
        .inv-kpi:hover{border-color:#1A7A82;transform:translateY(-3px);
          box-shadow:0 8px 24px rgba(26,122,130,0.15);}
        .inv-kpi-icon{font-size:26px;margin-bottom:8px;}
        .inv-kpi-val{font-family:"Cormorant Garamond",serif;font-size:38px;
          font-weight:600;color:#0A0A0A;line-height:1;}
        .inv-kpi-val.teal{color:#1A7A82;}.inv-kpi-val.gold{color:#B45309;}
        .inv-kpi-val.green{color:#059669;}.inv-kpi-val.red{color:#DC2626;}
        .inv-kpi-lbl{font-size:10px;font-weight:800;letter-spacing:3px;
          text-transform:uppercase;color:#374151;margin-top:4px;}
        </style>""", unsafe_allow_html=True)

        st.markdown(f"""
        <div class='inv-hero'>
          <div class='inv-hero-title'>Inventory <em>Dashboard</em></div>
          <div class='inv-hero-sub'>{t('All Companies · Live Stock · Full Breakdown',
            'جميع الشركات · مخزون مباشر · تقسيم كامل')}</div>
        </div>""", unsafe_allow_html=True)

        @st.cache_data(ttl=300, show_spinner=False)
        def _fetch_inventory(sys_key):
            cfg = get_system_config(sys_key)
            if not cfg: return pd.DataFrame()
            ar = _auth(cfg["url"],cfg["db"],cfg["user"],cfg["api_key"])
            if not ar["ok"]: return pd.DataFrame()
            uid=ar["uid"]; u,db,ak=cfg["url"],cfg["db"],cfg["api_key"]
            x=_proxy(u,"object").execute_kw
            try:
                locs=x(db,uid,ak,"stock.location","search_read",
                    [[["usage","=","internal"],["active","=",True]]],
                    {"fields":["id"],"limit":5000}) or []
                loc_ids=[l["id"] for l in locs]
                if not loc_ids: return pd.DataFrame()

                quants=x(db,uid,ak,"stock.quant","search_read",
                    [[["location_id","in",loc_ids],["quantity",">",0]]],
                    {"fields":["product_id","quantity","reserved_quantity"],
                     "limit":100000}) or []
                if not quants: return pd.DataFrame()

                pids=list({q["product_id"][0] for q in quants if q.get("product_id")})

                def _mn(v):
                    if isinstance(v,list) and len(v)>=2: return str(v[1])
                    if isinstance(v,str) and v.strip() and v!="False": return v.strip()
                    return ""

                # Step 1: Get product.product fields
                fmeta=x(db,uid,ak,"product.product","fields_get",[],
                        {"attributes":["string","type"]}) or {}

                # Step 2: Find brand fields — check product.product AND product.template
                tmpl_fmeta=x(db,uid,ak,"product.template","fields_get",[],
                             {"attributes":["string","type"]}) or {}

                _pp_brand_fields=[]
                _pt_brand_fields=[]
                for _bf in ["x_brand_category_id","x_studio_brand_category",
                            "brand_id","product_brand_id","x_brand",
                            "x_studio_char_field","x_brand_id"]:
                    if _bf in fmeta: _pp_brand_fields.append(_bf)
                    if _bf in tmpl_fmeta: _pt_brand_fields.append(_bf)

                rf=["id","default_code","display_name","list_price",
                    "categ_id","product_tmpl_id"]+_pp_brand_fields

                prods=[]
                for chunk in [pids[i:i+200] for i in range(0,len(pids),200)]:
                    r=x(db,uid,ak,"product.product","read",[chunk],{"fields":rf}) or []
                    prods.extend(r)

                # Step 3: Fetch brands from product.template if needed
                tmpl_brands={}
                if _pt_brand_fields and not _pp_brand_fields:
                    tmpl_ids=list({p["product_tmpl_id"][0]
                                   for p in prods if p.get("product_tmpl_id")})
                    if tmpl_ids:
                        trf=["id"]+_pt_brand_fields
                        for tchunk in [tmpl_ids[i:i+200] for i in range(0,len(tmpl_ids),200)]:
                            tr=x(db,uid,ak,"product.template","read",
                                 [tchunk],{"fields":trf}) or []
                            for t_ in tr:
                                brand=""
                                for _bf in _pt_brand_fields:
                                    brand=_mn(t_.get(_bf,""))
                                    if brand: break
                                if brand: tmpl_brands[t_["id"]]=brand

                # Step 4: Also try x_categ_brand from categ_id name parsing
                pmap={}
                for p in prods:
                    nm=str(p.get("display_name") or "").strip()
                    if nm.startswith("[") and "]" in nm:
                        nm=nm[nm.index("]")+1:].strip()

                    # Try product.product brand fields
                    brand=""
                    for _bf in _pp_brand_fields:
                        brand=_mn(p.get(_bf,""))
                        if brand: break

                    # Try product.template brands
                    if not brand:
                        tmpl_id=(p["product_tmpl_id"][0]
                                 if isinstance(p.get("product_tmpl_id"),list)
                                 else p.get("product_tmpl_id"))
                        brand=tmpl_brands.get(tmpl_id,"")

                    # Fallback: extract from category name
                    categ_nm=_mn(p.get("categ_id","")) or "Other"
                    if not brand:
                        # Try splitting category like "Men / Nike" → "Nike"
                        _cat_parts=[c.strip() for c in categ_nm.split("/")]
                        if len(_cat_parts)>=2:
                            brand=_cat_parts[-1]  # last part often is brand

                    pmap[p["id"]]={
                        "SKU":     str(p.get("default_code") or "").strip() or "—",
                        "Product": nm or "—",
                        "Price":   float(p.get("list_price") or 0),
                        "Category":categ_nm,
                        "Brand":   brand or "—",
                    }

                rows=[]
                for q in quants:
                    pid=(q["product_id"][0] if isinstance(q["product_id"],list)
                         else q["product_id"])
                    p2=pmap.get(pid,{})
                    qty=float(q.get("quantity") or 0)
                    price=float(p2.get("Price") or 0)
                    rows.append({
                        "SKU":       p2.get("SKU","—"),
                        "Product":   p2.get("Product","—"),
                        "Category":  p2.get("Category","Other"),
                        "Brand":     p2.get("Brand","—"),
                        "Qty":       int(qty),
                        "Reserved":  int(float(q.get("reserved_quantity") or 0)),
                        "Available": int(qty - float(q.get("reserved_quantity") or 0)),
                        "Price SAR": price,
                        "Value SAR": round(qty*price, 2),
                    })
                return pd.DataFrame(rows)
            except Exception as _e:
                st.error(f"Inventory fetch error: {_e}")
                return pd.DataFrame()

        def _inv_bar_chart(df, grp_col, val_col, color="teal"):
            _grp=(df.groupby(grp_col,as_index=False)[val_col].sum()
                  .sort_values(val_col,ascending=False).head(12))
            if _grp.empty: return
            _max=float(_grp[val_col].max()) or 1
            _c1="#1A7A82" if color=="teal" else "#B45309"
            _c2="#4AACB4" if color=="teal" else "#D4A84B"
            _medals=["🥇","🥈","🥉"]
            _h=f"""<!DOCTYPE html><html><head>
<!-- fonts removed for CSP -->
<style>
*{{box-sizing:border-box;margin:0;padding:0;}}
body{{font-family:system-ui,sans-serif;background:#fff;padding:8px;}}
@keyframes bw{{from{{width:0}}to{{width:100%}}}}
@keyframes fu{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:translateY(0)}}}}
.row{{display:flex;align-items:center;gap:10px;padding:10px 12px;
  border-radius:10px;margin-bottom:6px;background:#fff;
  border:1.5px solid #F3F4F6;
  animation:fu .4s ease both;transition:all .2s;}}
.row:hover{{border-color:{_c1};background:#EEF9FA;transform:translateX(4px);}}
.rk{{font-size:18px;width:30px;flex-shrink:0;text-align:center;}}
.info{{flex:2;min-width:0;}}
.nm{{font-size:13px;font-weight:800;color:#111827;
  overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}}
.meta{{font-size:11px;color:#9CA3AF;font-weight:600;margin-top:2px;}}
.bw{{flex:3;}}
.tr{{background:#F3F4F6;border-radius:100px;height:10px;overflow:hidden;margin-bottom:3px;}}
.fl{{height:100%;border-radius:100px;
  background:linear-gradient(90deg,{_c1},{_c2});
  animation:bw 1s ease both;}}
.vl{{font-size:13px;font-weight:800;color:{_c1};
  min-width:100px;text-align:right;flex-shrink:0;}}
</style></head><body>"""
            for _i,(_,_r) in enumerate(_grp.iterrows()):
                _pct=int(_r[val_col]/_max*100)
                _d=f"{_i*0.07:.2f}s"
                _rk=_medals[_i] if _i<3 else str(_i+1)
                _nm=str(_r[grp_col])[:32]
                _qty=f"{int(df[df[grp_col]==_r[grp_col]]['Qty'].sum() if 'Qty' in df.columns else 0):,} units"
                _h+=f"""
<div class='row' style='animation-delay:{_d};'>
  <div class='rk'>{_rk}</div>
  <div class='info'>
    <div class='nm' title='{str(_r[grp_col])}'>{_nm}</div>
    <div class='meta'>{_qty}</div>
  </div>
  <div class='bw'>
    <div class='tr'><div class='fl' style='width:{_pct}%;animation-delay:{_d};'></div></div>
  </div>
  <div class='vl'>{int(_r[val_col]):,} SAR</div>
</div>"""
            _h+="</body></html>"
            _stcomp.html(_h, height=min(len(_grp)*72+20,880), scrolling=False)

        def _inv_animated_table(df, max_rows=50):
            """Animated styled HTML table."""
            _df=df.head(max_rows).reset_index(drop=True)
            _h="""<!DOCTYPE html><html><head>
<!-- fonts removed for CSP -->
<style>
*{box-sizing:border-box;margin:0;padding:0;}
body{font-family:system-ui,'Tajawal',sans-serif;background:#fff;padding:4px;}
@keyframes sr{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:translateY(0)}}
.tw{width:100%;overflow-x:auto;border-radius:12px;
  border:2px solid #E2E8F0;box-shadow:0 2px 12px rgba(0,0,0,0.05);}
table{width:100%;border-collapse:collapse;min-width:600px;}
thead tr{background:linear-gradient(135deg,#1A7A82,#145F66);}
thead th{color:#fff;font-size:10px;font-weight:800;letter-spacing:2px;
  text-transform:uppercase;padding:13px 14px;text-align:left;
  white-space:nowrap;border-right:1px solid rgba(255,255,255,0.1);}
thead th:last-child{border-right:none;}
thead th.r{text-align:right;}
tbody tr{border-bottom:1px solid #F3F4F6;
  animation:sr .3s ease both;transition:background .15s;}
tbody tr:nth-child(even){background:#F9FAFB;}
tbody tr:hover{background:#EEF9FA!important;}
tbody td{padding:11px 14px;font-size:13px;font-weight:600;
  color:#111827;border-right:1px solid #F3F4F6;}
tbody td:last-child{border-right:none;}
tbody td.r{text-align:right;}
.sku{font-family:monospace;font-weight:800;color:#1A7A82;
  background:#EEF9FA;padding:2px 8px;border-radius:6px;display:inline-block;}
.prod{color:#111827;max-width:180px;overflow:hidden;
  text-overflow:ellipsis;white-space:nowrap;display:block;}
.cat{background:#F3F4F6;color:#374151;padding:2px 8px;
  border-radius:100px;font-size:11px;display:inline-block;}
.brand{background:#FFFBEB;color:#92400E;padding:2px 8px;
  border-radius:100px;font-size:11px;display:inline-block;font-weight:700;}
.qty{color:#059669;font-weight:800;font-size:14px;}
.price{color:#6B7280;font-weight:600;}
.val{color:#B45309;font-weight:800;}
.zero{color:#9CA3AF;font-style:italic;}
</style></head><body><div class='tw'><table>"""
            # Headers
            _cols=list(_df.columns)
            _h+="<thead><tr>"
            for _c in _cols:
                _r = "r" if _c in ("Qty","Reserved","Available","Price SAR","Value SAR") else ""
                _h+=f"<th class='{_r}'>{_c}</th>"
            _h+="</tr></thead><tbody>"
            # Rows
            for _i,(_,_rw) in enumerate(_df.iterrows()):
                _d=min(_i*0.025,1.2)
                _h+=f"<tr style='animation-delay:{_d:.3f}s;'>"
                for _c in _cols:
                    _v=_rw[_c]; _vs=str(_v) if _v is not None else ""
                    if _c=="SKU":
                        _h+=f"<td><span class='sku'>{_vs}</span></td>"
                    elif _c=="Product":
                        _h+=f"<td><span class='prod' title='{_vs}'>{_vs[:28]}{'…' if len(_vs)>28 else ''}</span></td>"
                    elif _c=="Category":
                        _h+=f"<td><span class='cat'>{_vs[:20]}</span></td>"
                    elif _c=="Brand":
                        _cls="brand" if _vs!="—" else "zero"
                        _h+=f"<td><span class='{_cls}'>{_vs[:20]}</span></td>"
                    elif _c=="Qty":
                        try: _h+=f"<td class='qty r'>{int(float(_v)):,}</td>"
                        except: _h+=f"<td class='r'>{_vs}</td>"
                    elif _c in ("Reserved","Available"):
                        try: _h+=f"<td class='r' style='color:#6B7280;'>{int(float(_v)):,}</td>"
                        except: _h+=f"<td class='r'>{_vs}</td>"
                    elif _c=="Price SAR":
                        try: _h+=f"<td class='price r'>{float(_v):,.2f}</td>"
                        except: _h+=f"<td class='r'>{_vs}</td>"
                    elif _c=="Value SAR":
                        try: _h+=f"<td class='val r'>{float(_v):,.0f}</td>"
                        except: _h+=f"<td class='r'>{_vs}</td>"
                    else:
                        _h+=f"<td>{_vs[:25]}</td>"
                _h+="</tr>"
            _h+="</tbody></table></div></body></html>"
            _stcomp.html(_h, height=min(len(_df)*46+60,560), scrolling=True)

        def _render_inv(df, sys_name):
            if df.empty:
                st.info(t(f"No data. Press Load {sys_name}.",f"لا بيانات."))
                return

            _agg=(df.groupby(["SKU","Product","Category","Brand","Price SAR"],as_index=False)
                  .agg({"Qty":"sum","Reserved":"sum","Available":"sum","Value SAR":"sum"}))
            _agg=_agg[_agg["Qty"]>0].sort_values("Value SAR",ascending=False).reset_index(drop=True)

            _tq=int(_agg["Qty"].sum())
            _tv=_agg["Value SAR"].sum()
            _ts=len(_agg)
            _tc=_agg["Category"].nunique()
            _bdf=_agg[_agg["Brand"]!="—"]
            _tb=_bdf["Brand"].nunique()
            _ap=_agg[_agg["Price SAR"]>0]["Price SAR"].mean() if (_agg["Price SAR"]>0).any() else 0
            _rs=int(_agg["Reserved"].sum())
            _av=int(_agg["Available"].sum())

            # Build full dashboard in one HTML
            _H = f"""<!DOCTYPE html>
<html>
<head>
<style>
html,body{{margin:0;padding:0;background:#13111C;color:#E8E8F0;font-family:system-ui,-apple-system,sans-serif;}}
body{{padding:14px;}}

@keyframes cu{{0%{{opacity:0;transform:translateY(16px)}}100%{{opacity:1;transform:translateY(0)}}}}
@keyframes bw{{0%{{width:0}}100%{{width:100%}}}}
@keyframes fu{{0%{{opacity:0;transform:translateY(6px)}}100%{{opacity:1;transform:translateY(0)}}}}
@keyframes rb{{0%{{transform:scaleY(0);opacity:0}}100%{{transform:scaleY(1);opacity:1}}}}

/* KPI */
.kgrid{{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-bottom:14px;}}
.kcard{{background:#1E1B2E;border:1px solid #2D2B4E;border-radius:12px;padding:16px 14px;
  animation:cu .5s ease both;transition:all .2s;position:relative;overflow:hidden;}}
.kcard:hover{{transform:translateY(-2px);border-color:var(--c);box-shadow:0 6px 20px rgba(0,0,0,.5);}}
.kcard:before{{content:"";position:absolute;top:0;left:0;right:0;height:3px;background:var(--c);}}
.kico{{font-size:22px;margin-bottom:8px;}}
.kval{{font-size:26px;font-weight:800;color:var(--c);line-height:1.1;margin-bottom:4px;word-break:break-all;}}
.klbl{{font-size:9px;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:#6B7280;}}
.ksub{{font-size:9px;color:#4B5563;margin-top:3px;font-weight:500;}}

/* CHART GRID */
.cgrid{{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:12px;}}
.ccard{{background:#1E1B2E;border:1px solid #2D2B4E;border-radius:12px;padding:16px;}}
.ctitle{{font-size:10px;font-weight:700;letter-spacing:2px;text-transform:uppercase;
  color:#A78BFA;margin-bottom:2px;}}
.csub{{font-size:9px;color:#4B5563;margin-bottom:12px;font-style:italic;}}

/* HBAR */
.hrow{{display:flex;align-items:center;gap:8px;margin-bottom:7px;animation:fu .4s ease both;}}
.hrk{{font-size:13px;width:22px;flex-shrink:0;text-align:center;}}
.hinfo{{flex:2;min-width:0;}}
.hnm{{font-size:11px;font-weight:700;color:#C4C4D4;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}}
.hmeta{{font-size:9px;color:#4B5563;}}
.hbw{{flex:3;}}
.htr{{background:#2D2B4E;border-radius:100px;height:7px;overflow:hidden;}}
.hfl{{height:100%;border-radius:100px;animation:bw .9s ease both;}}
.hvl{{font-size:11px;font-weight:700;min-width:75px;text-align:right;flex-shrink:0;}}

/* COL CHART */
.colwrap{{display:flex;align-items:flex-end;gap:5px;height:130px;
  border-bottom:1px solid #2D2B4E;padding:8px 0 0;margin-bottom:6px;}}
.colbar{{display:flex;flex-direction:column;align-items:center;flex:1;gap:3px;}}
.colfill{{width:100%;border-radius:4px 4px 0 0;animation:rb .8s ease both;
  transform-origin:bottom;transition:filter .15s;}}
.colfill:hover{{filter:brightness(1.3);}}
.colv{{font-size:7px;font-weight:700;color:#C4C4D4;text-align:center;white-space:nowrap;}}
.coll{{font-size:7px;color:#4B5563;text-align:center;writing-mode:vertical-rl;
  transform:rotate(180deg);max-height:55px;overflow:hidden;}}

/* TABLE */
.twrap{{overflow-x:auto;border-radius:10px;border:1px solid #2D2B4E;margin-top:12px;}}
table{{width:100%;border-collapse:collapse;}}
thead tr{{background:#13111C;}}
thead th{{color:#6B7280;font-size:9px;font-weight:700;letter-spacing:1.5px;
  text-transform:uppercase;padding:10px 11px;text-align:left;
  border-bottom:1px solid #2D2B4E;white-space:nowrap;}}
th.r{{text-align:right;}}
tbody tr{{border-bottom:1px solid #1E1B2E;animation:fu .3s ease both;transition:background .15s;}}
tbody tr:nth-child(even){{background:#191628;}}
tbody tr:hover{{background:#2D2B4E!important;}}
td{{padding:9px 11px;font-size:11px;font-weight:500;color:#C4C4D4;}}
td.r{{text-align:right;}}
.tsku{{font-family:monospace;color:#A78BFA;font-weight:700;
  background:#2D2B4E;padding:1px 6px;border-radius:4px;font-size:10px;}}
.tcat{{color:#60A5FA;font-size:10px;}}
.tbrnd{{color:#FBBF24;font-weight:700;font-size:10px;}}
.tqty{{color:#34D399;font-weight:800;font-size:12px;}}
.tval{{color:#F59E0B;font-weight:700;}}
.tna{{color:#374151;font-style:italic;font-size:10px;}}

.sec{{font-size:10px;font-weight:700;letter-spacing:3px;text-transform:uppercase;
  color:#A78BFA;margin:16px 0 10px;display:flex;align-items:center;gap:8px;}}
.sec::before{{content:"";width:20px;height:2px;background:#A78BFA;}}
</style>
</head>
<body>"""

            # KPI Row 1
            _kpis1=[
                ("#A78BFA","📦","TOTAL UNITS",f"{_tq:,}","all locations"),
                ("#F59E0B","💰","STOCK VALUE",f"{_tv:,.0f}","SAR"),
                ("#60A5FA","🔢","UNIQUE SKUS",f"{_ts:,}","products"),
                ("#34D399","✅","AVAILABLE",f"{_av:,}","ready"),
                ("#F87171","🔒","RESERVED",f"{_rs:,}","locked"),
            ]
            _H += "<div class='kgrid'>"
            for _ki,(_c,_ico,_lb,_vl,_sb) in enumerate(_kpis1):
                _H+=f"<div class='kcard' style='--c:{_c};animation-delay:{_ki*0.07:.2f}s;'><div class='kico'>{_ico}</div><div class='kval'>{_vl}</div><div class='klbl'>{_lb}</div><div class='ksub'>{_sb}</div></div>"
            _H += "</div>"

            # KPI Row 2
            _top_cat=_agg["Category"].value_counts().index[0][:12] if len(_agg)>0 else "—"
            _kpis2=[
                ("#C084FC","🏷️","CATEGORIES",str(_tc),"distinct"),
                ("#FBBF24","⭐","BRANDS",str(_tb),"distinct"),
                ("#34D399","💲","AVG PRICE",f"{_ap:,.1f}","SAR"),
                ("#60A5FA","📊","ZERO PRICE",str(int((_agg["Price SAR"]==0).sum())),"no price"),
                ("#F472B6","🏆","TOP CATEG",_top_cat,"by SKUs"),
            ]
            _H += "<div class='kgrid'>"
            for _ki,(_c,_ico,_lb,_vl,_sb) in enumerate(_kpis2):
                _H+=f"<div class='kcard' style='--c:{_c};animation-delay:{0.4+_ki*0.07:.2f}s;'><div class='kico'>{_ico}</div><div class='kval' style='font-size:{"20px" if len(_vl)>9 else "26px"};'>{_vl}</div><div class='klbl'>{_lb}</div><div class='ksub'>{_sb}</div></div>"
            _H += "</div>"

            # Charts row — col chart + donut style bar
            _cat_grp=(_agg.groupby("Category")["Qty"].sum().sort_values(ascending=False).head(8))
            _cat_max=float(_cat_grp.max()) or 1
            _col_colors=["#A78BFA","#818CF8","#60A5FA","#34D399","#F59E0B","#F472B6","#C084FC","#7DD3FC"]

            _cval_grp=(_agg.groupby("Category")["Value SAR"].sum().sort_values(ascending=False).head(8))
            _cval_max=float(_cval_grp.max()) or 1

            _H += "<div class='cgrid'>"

            # Column chart — qty by category
            _H += f"<div class='ccard'><div class='ctitle'>Stock Qty by Category</div><div class='csub'>top categories · units</div><div class='colwrap'>"
            for _ci,(_cnm,_cq) in enumerate(_cat_grp.items()):
                _bh=max(int(_cq/_cat_max*110),4)
                _col=_col_colors[_ci%len(_col_colors)]
                _d=f"{_ci*0.06:.2f}s"
                _H+=f"<div class='colbar'><div class='colv' style='animation-delay:{_d};'>{int(_cq):,}</div><div class='colfill' style='height:{_bh}px;background:{_col};--bh:{_bh}px;animation-delay:{_d};' title='{_cnm}: {int(_cq):,}'></div><div class='coll' style='animation-delay:{_d};'>{str(_cnm)[:12]}</div></div>"
            _H += "</div></div>"

            # H-bar chart — value by category
            _H += f"<div class='ccard'><div class='ctitle'>Stock Value by Category</div><div class='csub'>SAR value · top categories</div>"
            _medals=["🥇","🥈","🥉"]
            for _ci,(_cnm,_cv) in enumerate(_cval_grp.items()):
                _pct=int(_cv/_cval_max*100)
                _col=_col_colors[_ci%len(_col_colors)]
                _d=f"{_ci*0.07:.2f}s"
                _rk=_medals[_ci] if _ci<3 else str(_ci+1)
                _qty2=int(_agg[_agg["Category"]==_cnm]["Qty"].sum())
                _H+=f"<div class='hrow' style='animation-delay:{_d};'><div class='hrk'>{_rk}</div><div class='hinfo'><div class='hnm' title='{_cnm}'>{str(_cnm)[:20]}</div><div class='hmeta'>{_qty2:,} u</div></div><div class='hbw'><div class='htr'><div class='hfl' style='width:{_pct}%;background:{_col};animation-delay:{_d};'></div></div></div><div class='hvl' style='color:{_col};'>{int(_cv):,}</div></div>"
            _H += "</div></div>"  # end cgrid

            # Brand chart (if available)
            if not _bdf.empty and _tb > 1:
                _br_grp=(_bdf.groupby("Brand")["Value SAR"].sum().sort_values(ascending=False).head(8))
                _br_max=float(_br_grp.max()) or 1
                _br_qty_grp=(_bdf.groupby("Brand")["Qty"].sum().sort_values(ascending=False).head(8))
                _br_qty_max=float(_br_qty_grp.max()) or 1
                _gcolors=["#F59E0B","#FBBF24","#F472B6","#A78BFA","#60A5FA","#34D399","#C084FC","#F87171"]

                _H += "<div class='cgrid'>"
                # Brand col chart
                _H += f"<div class='ccard'><div class='ctitle'>Stock Qty by Brand</div><div class='csub'>top brands · units</div><div class='colwrap'>"
                for _bi,(_bnm,_bq) in enumerate(_br_qty_grp.head(8).items()):
                    _bh2=max(int(_bq/_br_qty_max*110),4)
                    _gc=_gcolors[_bi%len(_gcolors)]
                    _d=f"{_bi*0.06:.2f}s"
                    _H+=f"<div class='colbar'><div class='colv' style='animation-delay:{_d};'>{int(_bq):,}</div><div class='colfill' style='height:{_bh2}px;background:{_gc};--bh:{_bh2}px;animation-delay:{_d};' title='{_bnm}'></div><div class='coll' style='animation-delay:{_d};'>{str(_bnm)[:12]}</div></div>"
                _H += "</div></div>"

                # Brand h-bar
                _H += f"<div class='ccard'><div class='ctitle'>Stock Value by Brand</div><div class='csub'>SAR value · top brands</div>"
                for _bi,(_bnm,_bv) in enumerate(_br_grp.items()):
                    _pct=int(_bv/_br_max*100)
                    _gc=_gcolors[_bi%len(_gcolors)]
                    _d=f"{_bi*0.07:.2f}s"
                    _rk=_medals[_bi] if _bi<3 else str(_bi+1)
                    _bqty2=int(_bdf[_bdf["Brand"]==_bnm]["Qty"].sum())
                    _H+=f"<div class='hrow' style='animation-delay:{_d};'><div class='hrk'>{_rk}</div><div class='hinfo'><div class='hnm' title='{_bnm}'>{str(_bnm)[:20]}</div><div class='hmeta'>{_bqty2:,} u</div></div><div class='hbw'><div class='htr'><div class='hfl' style='width:{_pct}%;background:{_gc};animation-delay:{_d};'></div></div></div><div class='hvl' style='color:{_gc};'>{int(_bv):,}</div></div>"
                _H += "</div></div>"

            # Table
            _H += "<div class='sec'>Product Details — Top 20 by Value</div>"
            _t20=_agg.head(20)
            _H += "<div class='twrap'><table><thead><tr><th>#</th><th>SKU</th><th>Product</th><th>Category</th><th>Brand</th><th class='r'>Qty</th><th class='r'>Price</th><th class='r'>Value SAR</th></tr></thead><tbody>"
            for _ti,(_,_tr) in enumerate(_t20.iterrows()):
                _d=f"{_ti*0.025:.3f}s"
                _bc="tbrnd" if _tr["Brand"]!="—" else "tna"
                _H+=f"<tr style='animation-delay:{_d};'><td style='color:#374151;'>{_ti+1}</td><td><span class='tsku'>{_tr['SKU']}</span></td><td style='color:#E8E8F0;max-width:150px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;' title='{_tr['Product']}'>{str(_tr['Product'])[:22]}{'…' if len(str(_tr['Product']))>22 else ''}</td><td class='tcat'>{str(_tr['Category'])[:18]}</td><td class='{_bc}'>{str(_tr['Brand'])[:16]}</td><td class='r tqty'>{int(_tr['Qty']):,}</td><td class='r' style='color:#6B7280;'>{float(_tr['Price SAR']):,.2f}</td><td class='r tval'>{float(_tr['Value SAR']):,.0f}</td></tr>"
            _H += "</tbody></table></div>"
            _H += "</body></html>"

            _stcomp.html(_H, height=1800, scrolling=True)

            # Full inventory expander
            with st.expander(f"📋 {t('Full Inventory','المخزون الكامل')} — {len(_agg):,} SKUs", False):
                _c1,_c2=st.columns(2)
                _isrch=_c1.text_input(t("Search","بحث"),key=f"inv_s_{sys_name}",placeholder="RVT196").strip()
                _icat=_c2.multiselect(t("Filter Category","فلتر الفئة"),
                                      options=sorted(_agg["Category"].dropna().unique()),
                                      key=f"inv_cat_{sys_name}")
                _si=_agg.copy()
                if _isrch:
                    _iq=_isrch.lower()
                    _im=pd.Series(False,index=_si.index)
                    for _ic in ["SKU","Product","Category","Brand"]:
                        _im|=_si[_ic].astype(str).str.lower().str.contains(_iq,regex=False,na=False)
                    _si=_si[_im]
                if _icat: _si=_si[_si["Category"].isin(_icat)]
                _inv_animated_table(_si, max_rows=100)
                st.caption(f"{len(_si):,} / {len(_agg):,} SKUs")
                _d1,_d2=st.columns(2)
                _d1.download_button(t("Excel ↓","إكسل ↓"),to_excel(_si),
                    dl_name(f"inv_{sys_name}","xlsx"),
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    key=f"inv_xl_{sys_name}",use_container_width=True)
                _d2.download_button(t("CSV ↓","CSV ↓"),
                    _si.to_csv(index=False).encode("utf-8-sig"),
                    dl_name(f"inv_{sys_name}","csv"),
                    "text/csv",key=f"inv_csv_{sys_name}",use_container_width=True)

        # ── Company tabs ───────────────────────────────────────────────────
        _inv_tabs=st.tabs([f"🏢 {get_system_name(k)}" for k in SYSTEM_KEYS]+[f"🌐 {t('All','الكل')}"])

        for _i,(_sk,_tab) in enumerate(zip(SYSTEM_KEYS,_inv_tabs[:-1])):
            with _tab:
                _sn=get_system_name(_sk)
                _lc1,_lc2=st.columns([2,5])
                with _lc1:
                    if st.button(f"🔄 {t('Load','تحميل')} {_sn}",
                                 key=f"inv_load_{_sk}",type="primary",
                                 use_container_width=True):
                        try: _fetch_inventory.clear()
                        except: pass
                        with st.spinner(f"Loading {_sn}..."):
                            st.session_state[f"inv_df_{_sk}"]=_fetch_inventory(_sk)
                        st.rerun()

                if f"inv_df_{_sk}" not in st.session_state:
                    st.markdown(f"""
                    <div style='background:#EEF9FA;border:2px dashed #1A7A82;
                      border-radius:12px;padding:40px;text-align:center;margin-top:12px;'>
                      <div style='font-size:40px;margin-bottom:12px;'>📦</div>
                      <div style='font-size:14px;font-weight:700;color:#1A7A82;
                        letter-spacing:2px;text-transform:uppercase;'>
                        {t(f"Click Load {_sn} to fetch inventory",f"اضغط تحميل {_sn}")}
                      </div>
                    </div>""", unsafe_allow_html=True)
                else:
                    _render_inv(st.session_state[f"inv_df_{_sk}"], _sn)

        # ── All tab ────────────────────────────────────────────────────────
        with _inv_tabs[-1]:
            if st.button(f"🔄 {t('Load All Companies','تحميل جميع الشركات')}",
                         key="inv_load_all",type="primary"):
                for _sk2 in SYSTEM_KEYS:
                    with st.spinner(f"Loading {get_system_name(_sk2)}..."):
                        st.session_state[f"inv_df_{_sk2}"]=_fetch_inventory(_sk2)
                st.rerun()

            _all_loaded=all(f"inv_df_{_sk}" in st.session_state for _sk in SYSTEM_KEYS)
            if _all_loaded:
                _all_dfs=[]
                for _sk3 in SYSTEM_KEYS:
                    _d3=st.session_state.get(f"inv_df_{_sk3}",pd.DataFrame())
                    if not _d3.empty:
                        _d3=_d3.copy();_d3["Company"]=get_system_name(_sk3)
                        _all_dfs.append(_d3)
                if _all_dfs:
                    _comb=pd.concat(_all_dfs,ignore_index=True)
                    _kc=st.columns(4)
                    _kc[0].metric(t("Total Units","إجمالي الوحدات"),f"{int(_comb['Qty'].sum()):,}")
                    _kc[1].metric(t("Total Value","القيمة"),f"{_comb['Value SAR'].sum():,.0f} SAR")
                    _kc[2].metric(t("Unique SKUs","رموز"),f"{_comb['SKU'].nunique():,}")
                    _kc[3].metric(t("Companies","الشركات"),f"{_comb['Company'].nunique()}")
                    st.markdown(f"<div class='section-tag'>{t('Value by Company','القيمة حسب الشركة')}</div>",
                                unsafe_allow_html=True)
                    _co=(_comb.groupby("Company",as_index=False)
                         .agg({"Qty":"sum","Value SAR":"sum","SKU":"nunique"})
                         .rename(columns={"SKU":"SKUs"})
                         .sort_values("Value SAR",ascending=False))
                    _co["Value SAR"]=_co["Value SAR"].round(0).astype(int)
                    _co["Qty"]=_co["Qty"].astype(int)
                    st.dataframe(_co,use_container_width=True,height=220,hide_index=True)
                    st.download_button(
                        t("📥 All Companies Excel","📥 إكسل جميع الشركات"),
                        to_excel(_comb),dl_name("inventory_all","xlsx"),
                        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                        key="inv_all_xl")
            else:
                st.info(t("Load individual company tabs first.","قم بتحميل كل شركة أولاً."))


    if _on_season and not _on_purchase:
        ti = 0
        import re as _re2
        from concurrent.futures import ThreadPoolExecutor as _TPE, as_completed as _asc

        # ── Season type detection ─────────────────────────────────────────────
        _STC = [
            (("صيفي","صيف","summer","ss","su"),"SUMMER"),
            (("شتوي","شتاء","winter","aw","fw","wi"),"WINTER"),
            (("ربيعي","ربيع","spring","sp"),"SPRING"),
            (("خريفي","خريف","fall","autumn","fa"),"FALL"),
        ]
        _STL = {"SUMMER":"Summer / صيفي","WINTER":"Winter / شتوي",
                "SPRING":"Spring / ربيعي","FALL":"Fall / خريفي"}
        _SKF = [  # known season fields in priority order
            ("season_id","many2one"),("x_season_id","many2one"),
            ("x_studio_season_id","many2one"),("x_studio_season","many2one"),
            ("x_season","char"),("season","char"),
        ]
        _SBL = {"res.users","res.partner","res.company","stock.location",
                "stock.warehouse","stock.quant","ir.model","ir.ui.view"}
        _SHI = ["season","saison","موسم","فصل","x_season","x_collection","mawsim"]
        _LC  = ["System","Branch","Model Code","Product","Season","Qty","Price","_na"]

        def _stype(lbl):
            s=str(lbl or "").strip().lower()
            for words,canon in _STC:
                for w in words:
                    if (len(w)<=2 and _re2.search(rf"\b{_re2.escape(w)}\b",s)) or (len(w)>2 and w in s):
                        return canon
            return None

        def _syear(lbl):
            ns=_re2.findall(r"\d+",str(lbl or ""))
            if not ns: return ""
            n=ns[-1]
            if len(n)>=4: return n[:4]
            return "20"+n if len(n)==2 else n

        def _snorm(v):
            return _re2.sub(r"[\s\-_/]","",str(v or "").strip().lower())

        def _cname(dn,dc=""):
            s=str(dn or "").strip()
            if s.startswith("[") and "]" in s:
                p=s[s.index("]")+1:].strip()
                if p: return p
            return s

        def _ccode(dc,dn=""):
            c=str(dc or "").strip()
            if not c or c=="False": return ""
            if c.startswith("[") and "]" in c:
                c=c[1:c.index("]")].strip()
            return c

        def _chunks(seq,n):
            for i in range(0,len(seq),n): yield seq[i:i+n]

        # Location name fragments that indicate warehouse zones, not branches
        _LOC_SKIP_WORDS = {
            "input","output","pack","packing","quality","control","qc",
            "virtual","scrap","adjustment","inventory","transit",
            "production","manufacturing","repair","rma","return",
            "المناطق","منطقة","المستودع الافتراضي",
        }

        @st.cache_data(ttl=3600,show_spinner=False)
        def _slocs(sys_key):
            """Return ALL internal location IDs mapped to their SHORT branch name.
            For branch display, use the last meaningful part of complete_name.
            All sub-locations (bins, shelves) map to their parent branch name.
            """
            cfg=get_system_config(sys_key)
            if not cfg: return {}
            ar=_auth(cfg["url"],cfg["db"],cfg["user"],cfg["api_key"])
            if not ar["ok"]: return {}
            uid=ar["uid"]; u,db,ak=cfg["url"],cfg["db"],cfg["api_key"]
            try:
                rs=_proxy(u,"object").execute_kw(
                    db,uid,ak,"stock.location","search_read",
                    [[["usage","=","internal"],["active","=",True]]],
                    {"fields":["id","complete_name","name"],"limit":10000})
                out={}
                skip_words={"input","output","pack","packing","quality","qc",
                            "virtual","scrap","adjustment","transit",
                            "production","repair","rma","return","مناطق"}
                for l in rs or []:
                    full=str(l.get("complete_name") or l.get("name") or "").strip()
                    # Extract branch name: skip generic top-level words
                    parts=[p.strip() for p in full.split("/") if p.strip()]
                    # Remove system-level prefixes (WH, Physical Locations, etc.)
                    branch_parts=[]
                    for p in parts:
                        pl=p.lower()
                        if any(w in pl for w in
                               ["physical location","virtual location",
                                "all locations","مواقع","مستودع افتراضي",
                                "wh/","partners","config"]):
                            continue
                        branch_parts.append(p)
                    # Use last 2 meaningful parts max as branch name
                    if branch_parts:
                        nm=" / ".join(branch_parts[-2:]) if len(branch_parts)>1 else branch_parts[0]
                    else:
                        nm=parts[-1] if parts else str(l["id"])
                    # Skip internal zone names
                    nm_low=nm.lower()
                    if any(w in nm_low for w in skip_words):
                        continue
                    out[l["id"]]=nm
                return out
            except: return {}

        def _get_seasons(x,db,uid,ak,fn,ft):
            seasons={}
            try:
                gs=x(db,uid,ak,"product.template","read_group",
                     [[[fn,"!=",False]]],[fn],[fn],{"lazy":False})
                for g in gs or []:
                    v=g.get(fn)
                    if not v and v is not False: continue
                    if ft=="many2one":
                        if isinstance(v,list) and len(v)>=2: seasons[v[0]]=str(v[1]).strip()
                    else:
                        sv=str(v).strip()
                        if sv: seasons[v]=sv
            except:
                try:
                    rs=x(db,uid,ak,"product.template","search_read",
                         [[[fn,"!=",False]]],{"fields":[fn],"limit":5000})
                    for r in rs:
                        v=r.get(fn)
                        if not v: continue
                        if ft=="many2one":
                            if isinstance(v,list) and len(v)>=2: seasons[v[0]]=str(v[1]).strip()
                        else:
                            sv=str(v).strip()
                            if sv: seasons[v]=sv
                except: pass
            return [(k,lb) for k,lb in seasons.items() if lb]

        @st.cache_data(ttl=3600,show_spinner=False)
        def _sdiscover(sys_key):
            cfg=get_system_config(sys_key)
            if not cfg: return None
            ar=_auth(cfg["url"],cfg["db"],cfg["user"],cfg["api_key"])
            if not ar["ok"]: return None
            uid=ar["uid"]; u,db,ak=cfg["url"],cfg["db"],cfg["api_key"]
            x=_proxy(u,"object").execute_kw
            try:
                fm=x(db,uid,ak,"product.template","fields_get",[],
                     {"attributes":["string","type","relation"]})
            except: return None
            existing=set(fm.keys())
            # Try known fields first
            for fn,ft in _SKF:
                if fn not in existing: continue
                fi=fm[fn]; ft2=fi.get("type",ft); rel=fi.get("relation","") or ""
                sl=_get_seasons(x,db,uid,ak,fn,ft2)
                if sl and len(sl)<=80:
                    return {"field":fn,"ftype":ft2,"relation":rel,
                            "seasons":sorted(sl,key=lambda z:str(z[1]))}
            # Scored fallback
            scored=[]
            for fn,fi in fm.items():
                ft2=fi.get("type",""); rel=fi.get("relation","") or ""; fl=fi.get("string",fn)
                if ft2 not in ("many2one","char","selection"): continue
                if rel in _SBL: continue
                sc=sum(30*(h in fn.lower())+25*(h in fl.lower()) for h in _SHI)
                sc+=40 if fn in {"season_id","x_season_id","x_studio_season_id"} else 0
                sc+=20 if any(h in rel.lower() for h in _SHI) else 0
                if sc>0: scored.append((sc,fn,ft2,rel))
            if not scored: return None
            scored.sort(reverse=True)
            fn,ft2,rel=scored[0][1],scored[0][2],scored[0][3]
            sl=_get_seasons(x,db,uid,ak,fn,ft2)
            if not sl or len(sl)>80: return None
            return {"field":fn,"ftype":ft2,"relation":rel,
                    "seasons":sorted(sl,key=lambda z:str(z[1]))}

        def _sresolve(query,info,mode,year_filter=None):
            """
            Match seasons using type+year — handles all format differences:
              LaRouche: "22/صيفي" = SUMMER 2022
              SWAG:     "صيفي 22" = SUMMER 2022
              FL:       "شتوي23"  = WINTER 2023
            year_filter: optional year string to narrow type mode (e.g. "2025")
            """
            seasons=info.get("seasons",[])
            qt=_stype(query)
            qy=_syear(query)
            # Get year filter from session if set
            _yf=year_filter or st.session_state.get("_sc_year_filter","")
            out_v,out_l=[],[]
            for val,lbl in seasons:
                lt=_stype(lbl)
                ly=_syear(lbl)
                if mode=="type":
                    if qt and lt==qt:
                        # Apply year filter if set
                        if _yf and _yf!="All":
                            if ly==_yf or ly==_yf[-2:] or ("20"+ly[-2:])==_yf:
                                out_v.append(val); out_l.append(lbl)
                        else:
                            out_v.append(val); out_l.append(lbl)
                else:
                    # Exact: match type AND year (format-independent)
                    if qt and ly and lt==qt and (ly==qy or ly==qy[-2:] or qy==ly[-2:]):
                        out_v.append(val); out_l.append(lbl)
                    elif lbl==query or _snorm(lbl)==_snorm(query):
                        out_v.append(val); out_l.append(lbl)
            return out_v,out_l

        # SWAG = master system. Its season defines what we compare.
        _MASTER_SYS = "SWAG"

        def _fetch_swag_season(info, query, mode, inc_archived, sys_key=None):
            """
            Fetch products for selected season from any system.
            Returns {model_code: {name, season, price}} — master dict.
            sys_key: which system to fetch from (default: first system with season match)
            """
            # Find which system to use
            _use_sys=sys_key or _MASTER_SYS
            # Find the system that has this season
            for _ts in [_use_sys]+[s for s in SYSTEM_KEYS if s!=_use_sys]:
                _ti=_sc_info.get(_ts) if '_sc_info' in dir() else info
                if _ti:
                    _tv,_=_sresolve(query,_ti,mode)
                    if _tv:
                        _use_sys=_ts; info=_ti; break
            cfg=get_system_config(_use_sys)
            if not cfg: return {}, pd.DataFrame(columns=_LC)
            ar=_auth(cfg["url"],cfg["db"],cfg["user"],cfg["api_key"])
            if not ar["ok"]: return {}, pd.DataFrame(columns=_LC)
            uid=ar["uid"]; u,db,ak=cfg["url"],cfg["db"],cfg["api_key"]
            x=_proxy(u,"object").execute_kw
            field=info["field"]; ftype=info["ftype"]
            ctx={"active_test":False} if inc_archived else {}

            vals,lbls=_sresolve(query,info,mode)
            val_to_lbl=dict(zip(vals,lbls))
            if not vals: return {}, pd.DataFrame(columns=_LC)

            try:
                # Get templates matching season
                dom=[[[field,"in",vals]]] if len(vals)>1 else [[[field,"=",vals[0]]]]
                trecs=x(db,uid,ak,"product.template","search_read",
                        dom,{"fields":["id",field],"limit":50000,"context":ctx}) or []
                tmpl_season={}
                for tr in trecs:
                    v=tr.get(field)
                    if isinstance(v,list) and v: v=v[0]
                    tmpl_season[tr["id"]]=val_to_lbl.get(v,", ".join(lbls))

                if not tmpl_season: return {}, pd.DataFrame(columns=_LC)

                # Get all product variants
                pmap={}
                for chunk in _chunks(list(tmpl_season.keys()),200):
                    recs=x(db,uid,ak,"product.product","search_read",
                           [[["product_tmpl_id","in",chunk],
                             ["default_code","!=",False]]],
                           {"fields":["id","default_code","display_name",
                                      "list_price","lst_price","product_tmpl_id"],
                            "limit":50000,"context":ctx})
                    if recs:
                        for p in recs:
                            if str(p.get("default_code") or "").strip():
                                pmap[p["id"]]=p

                if not pmap: return {}, pd.DataFrame(columns=_LC)
                pids=list(pmap.keys())

                # Quants
                locs=_slocs(_use_sys)
                # Limit to max 500 locations to prevent memory crash
                _loc_list = list(locs.keys())[:500]
                loc_ids=_loc_list
                quants=[]
                if loc_ids:
                    for chunk in _chunks(pids,1000):
                        qs=x(db,uid,ak,"stock.quant","search_read",
                             [[["product_id","in",chunk],
                               ["location_id","in",loc_ids],
                               ["quantity",">",0]]],
                             {"fields":["product_id","location_id","quantity"],
                              "limit":500000,"context":ctx})
                        if qs: quants.extend(qs)

                def _m(pid):
                    p=pmap.get(pid,{})
                    rc=str(p.get("default_code") or "").strip()
                    rn=str(p.get("display_name") or "").strip()
                    code=_ccode(rc,rn); name=_cname(rn,rc)
                    price=float(p.get("lst_price") or p.get("list_price") or 0)
                    tid=p.get("product_tmpl_id")
                    tid=tid[0] if isinstance(tid,list) and tid else tid
                    return code,name,price,tmpl_season.get(tid,"")

                rows=[]; seen=set(); master={}
                for q in quants:
                    pr=q.get("product_id"); pid=pr[0] if isinstance(pr,list) else pr
                    if pid not in pmap: continue
                    loc=q.get("location_id")
                    bn=(str(loc[1] if len(loc)>1 else locs.get(loc[0],"—")).strip()
                        if isinstance(loc,list) else str(locs.get(loc,"—")).strip())
                    seen.add(pid)
                    code,name,price,slbl=_m(pid)
                    if not code: continue
                    master[code]={"name":name,"season":slbl,"price":price}
                    rows.append({"System":_use_sys,"Branch":bn,
                                 "Model Code":code,"Product":name,"Season":slbl,
                                 "Qty":float(q.get("quantity") or 0),
                                 "Price":price,"_na":""})

                for pid in pids:
                    if pid not in seen:
                        code,name,price,slbl=_m(pid)
                        if not code: continue
                        master[code]={"name":name,"season":slbl,"price":price}
                        rows.append({"System":_use_sys,"Branch":"—",
                                     "Model Code":code,"Product":name,"Season":slbl,
                                     "Qty":0.0,"Price":price,"_na":""})

                df=pd.DataFrame(rows,columns=_LC)
                if not df.empty:
                    df=(df.groupby(["System","Branch","Model Code","_na"],as_index=False)
                          .agg({"Product":"first","Season":"first","Qty":"sum","Price":"max"}))
                return master, df

            except Exception:
                return {}, pd.DataFrame(columns=_LC)

        def _sfetch(sys_key, info, query, mode, inc_archived, master=None):
            """
            Fetch for NON-SWAG systems using SWAG master model codes.
            Does NOT use season field — matches by default_code only.
            Models in master but not here → NOT AVAILABLE.
            """
            if sys_key==_MASTER_SYS:
                # Should not be called for SWAG directly
                return pd.DataFrame(columns=_LC)

            cfg=get_system_config(sys_key)
            if not cfg:
                rows=[{"System":sys_key,"Branch":"—","Model Code":mc,
                       "Product":d["name"],"Season":d["season"],
                       "Qty":0.0,"Price":0.0,"_na":"NOT AVAILABLE"}
                      for mc,d in (master or {}).items()]
                return pd.DataFrame(rows,columns=_LC) if rows else pd.DataFrame(columns=_LC)

            ar=_auth(cfg["url"],cfg["db"],cfg["user"],cfg["api_key"])
            if not ar["ok"]:
                rows=[{"System":sys_key,"Branch":"—","Model Code":mc,
                       "Product":d["name"],"Season":d["season"],
                       "Qty":0.0,"Price":0.0,"_na":"NOT AVAILABLE"}
                      for mc,d in (master or {}).items()]
                return pd.DataFrame(rows,columns=_LC) if rows else pd.DataFrame(columns=_LC)

            uid=ar["uid"]; u,db,ak=cfg["url"],cfg["db"],cfg["api_key"]
            x=_proxy(u,"object").execute_kw
            ctx={"active_test":False} if inc_archived else {}
            master_codes=list(master.keys()) if master else []

            try:
                # Fetch only products whose default_code is in SWAG master
                pmap={}
                for chunk in _chunks(master_codes,500):
                    recs=x(db,uid,ak,"product.product","search_read",
                           [[["default_code","in",chunk]]],
                           {"fields":["id","default_code","display_name",
                                      "list_price","lst_price"],
                            "limit":50000,"context":ctx})
                    if recs:
                        for p in recs:
                            code=_ccode(str(p.get("default_code") or ""))
                            if code: pmap[p["id"]]=p

                found_codes={_ccode(str(p.get("default_code") or "")) for p in pmap.values()}

                pids=list(pmap.keys())
                locs=_slocs(sys_key); loc_ids=list(locs.keys())
                quants=[]
                if loc_ids and pids:
                    for chunk in _chunks(pids,1000):
                        qs=x(db,uid,ak,"stock.quant","search_read",
                             [[["product_id","in",chunk],
                               ["location_id","in",loc_ids],
                               ["quantity",">",0]]],
                             {"fields":["product_id","location_id","quantity"],
                              "limit":500000,"context":ctx})
                        if qs: quants.extend(qs)

                rows=[]; seen=set()
                for q in quants:
                    pr=q.get("product_id"); pid=pr[0] if isinstance(pr,list) else pr
                    if pid not in pmap: continue
                    loc=q.get("location_id")
                    bn=(str(loc[1] if len(loc)>1 else locs.get(loc[0],"—")).strip()
                        if isinstance(loc,list) else str(locs.get(loc,"—")).strip())
                    seen.add(pid)
                    p=pmap[pid]
                    code=_ccode(str(p.get("default_code") or ""))
                    name=_cname(str(p.get("display_name") or ""),str(p.get("default_code") or ""))
                    price=float(p.get("lst_price") or p.get("list_price") or 0)
                    # Use SWAG season for this model
                    mdata=master.get(code,{})
                    slbl=mdata.get("season","")
                    rows.append({"System":sys_key,"Branch":bn,
                                 "Model Code":code,"Product":name,"Season":slbl,
                                 "Qty":float(q.get("quantity") or 0),
                                 "Price":price,"_na":""})

                # Zero-stock: found in this system but no quant
                for pid in pids:
                    if pid not in seen:
                        p=pmap[pid]
                        code=_ccode(str(p.get("default_code") or ""))
                        name=_cname(str(p.get("display_name") or ""),str(p.get("default_code") or ""))
                        price=float(p.get("lst_price") or p.get("list_price") or 0)
                        mdata=master.get(code,{})
                        slbl=mdata.get("season","")
                        rows.append({"System":sys_key,"Branch":"—",
                                     "Model Code":code,"Product":name,"Season":slbl,
                                     "Qty":0.0,"Price":price,"_na":""})

                # NOT AVAILABLE: in SWAG master but not found in this system
                for mc,mdata in (master or {}).items():
                    if mc not in found_codes:
                        rows.append({"System":sys_key,"Branch":"—",
                                     "Model Code":mc,"Product":mdata.get("name",""),
                                     "Season":mdata.get("season",""),
                                     "Qty":0.0,"Price":0.0,"_na":"NOT AVAILABLE"})

                df=pd.DataFrame(rows,columns=_LC)
                if df.empty: return df
                return (df.groupby(["System","Branch","Model Code","_na"],as_index=False)
                          .agg({"Product":"first","Season":"first","Qty":"sum","Price":"max"}))

            except Exception as _e:
                # Return NOT AVAILABLE for all master codes on error
                rows=[{"System":sys_key,"Branch":"—","Model Code":mc,
                       "Product":(d.get("name","") if isinstance(d,dict) else str(d)),
                       "Season":(d.get("season","") if isinstance(d,dict) else ""),
                       "Qty":0.0,"Price":0.0,"_na":"NOT AVAILABLE"}
                      for mc,d in (master or {}).items()]
                return pd.DataFrame(rows,columns=_LC) if rows else pd.DataFrame(columns=_LC)

        def _sfetch_noseas(sys_key,inc_archived,master):
            """Fetch all products from no-season system. Mark NOT AVAILABLE if missing from master."""
            # master can be {code: {name,season,price}} or {code: name}
            def _mn(mc):
                d=(master or {}).get(mc,{})
                return d.get("name","") if isinstance(d,dict) else str(d)
            def _ms(mc):
                d=(master or {}).get(mc,{})
                return d.get("season","") if isinstance(d,dict) else ""
            zeros=[{"System":sys_key,"Branch":"—","Model Code":mc,"Product":_mn(mc),
                    "Season":_ms(mc),"Qty":0.0,"Price":0.0,"_na":"NOT AVAILABLE"}
                   for mc in (master or {})]
            cfg=get_system_config(sys_key)
            if not cfg: return pd.DataFrame(zeros,columns=_LC) if zeros else pd.DataFrame(columns=_LC)
            ar=_auth(cfg["url"],cfg["db"],cfg["user"],cfg["api_key"])
            if not ar["ok"]: return pd.DataFrame(zeros,columns=_LC) if zeros else pd.DataFrame(columns=_LC)
            uid=ar["uid"]; u,db,ak=cfg["url"],cfg["db"],cfg["api_key"]
            x=_proxy(u,"object").execute_kw
            ctx={"active_test":False} if inc_archived else {}
            try:
                prods=x(db,uid,ak,"product.product","search_read",
                        [[["default_code","!=",False],["default_code","!=",""]]],
                        {"fields":["id","default_code","display_name","list_price","lst_price"],
                         "limit":100000,"context":ctx}) or []
                pmap={p["id"]:p for p in prods}; pids=list(pmap.keys())
                this_codes={_ccode(str(p.get("default_code") or "")) for p in prods}-{""}
                locs=_slocs(sys_key); loc_ids=list(locs.keys())
                quants=[]
                if loc_ids and pids:
                    for chunk in _chunks(pids,1000):
                        qs=x(db,uid,ak,"stock.quant","search_read",
                             [[["product_id","in",chunk],["location_id","in",loc_ids],
                               ["quantity",">",0]]],
                             {"fields":["product_id","location_id","quantity"],"limit":500000,"context":ctx})
                        if qs: quants.extend(qs)
                rows=[]; seen=set()
                for q in quants:
                    pr=q.get("product_id"); pid=pr[0] if isinstance(pr,list) else pr
                    if pid not in pmap: continue
                    loc=q.get("location_id")
                    bn=(str(loc[1] if len(loc)>1 else locs.get(loc[0],"—")).strip()
                        if isinstance(loc,list) else str(locs.get(loc,"—")).strip())
                    seen.add(pid)
                    p=pmap[pid]
                    rc=str(p.get("default_code") or "").strip(); rn=str(p.get("display_name") or "").strip()
                    code=_ccode(rc,rn); name=_cname(rn,rc)
                    if not code: continue
                    price=float(p.get("lst_price") or p.get("list_price") or 0)
                    rows.append({"System":sys_key,"Branch":bn,"Model Code":code,"Product":name,
                                 "Season":"","Qty":float(q.get("quantity") or 0),"Price":price,"_na":""})
                for pid in pids:
                    if pid not in seen:
                        p=pmap[pid]; rc=str(p.get("default_code") or "").strip(); rn=str(p.get("display_name") or "").strip()
                        code=_ccode(rc,rn); name=_cname(rn,rc)
                        if not code: continue
                        price=float(p.get("lst_price") or p.get("list_price") or 0)
                        rows.append({"System":sys_key,"Branch":"—","Model Code":code,"Product":name,
                                     "Season":"","Qty":0.0,"Price":price,"_na":""})
                if master:
                    for mc,pn in master.items():
                        if mc and mc not in this_codes:
                            rows.append({"System":sys_key,"Branch":"—","Model Code":mc,"Product":pn,
                                         "Season":"","Qty":0.0,"Price":0.0,"_na":"NOT AVAILABLE"})
                df=pd.DataFrame(rows,columns=_LC)
                if df.empty: return pd.DataFrame(zeros,columns=_LC) if zeros else df
                return (df.groupby(["System","Branch","Model Code","_na"],as_index=False)
                          .agg({"Product":"first","Season":"first","Qty":"sum","Price":"max"}))
            except:
                return pd.DataFrame(zeros,columns=_LC) if zeros else pd.DataFrame(columns=_LC)

        # ═══════════════════════════════════════════════════════
        # UI — Header
        # ═══════════════════════════════════════════════════════
        st.markdown("""
        <style>
        .sc-hdr{font-family:system-ui,sans-serif;font-size:36px;font-weight:300;
          color:#111827;margin-bottom:4px;}
        .sc-hdr em{font-style:normal;color:#1A7A82;}
        .sc-sub{font-family:system-ui,sans-serif;font-size:9px;letter-spacing:4px;
          text-transform:uppercase;color:#9CA3AF;margin-bottom:24px;}
        .sc-pill-ok{background:#EEF9FA;border:1.5px solid #1A7A82;
          border-radius:8px;padding:10px;text-align:center;}
        .sc-pill-no{background:#F9FAFB;border:1px solid #E2E8F0;
          border-radius:8px;padding:10px;text-align:center;}
        .sc-pill-label{font-size:8px;letter-spacing:2px;text-transform:uppercase;margin-bottom:3px;}
        .sc-pill-field{font-size:9px;color:#6B7280;}
        .sc-pill-count{font-family:system-ui,sans-serif;font-size:22px;
          font-weight:300;color:#111827;}
        .sc-pill-unit{font-size:8px;color:#9CA3AF;}
        </style>
        <div class="sc-hdr">Season <em>Comparison</em></div>
        <div class="sc-sub">Compare stock across all systems · all models included</div>
        """,unsafe_allow_html=True)

        # Controls row
        _sc_c1,_sc_c2=st.columns([1,2])
        with _sc_c1:
            if st.button(t("⟳ Reload Season Fields","⟳ إعادة تحميل"),
                         type="secondary",key="sc_reload"):
                try: _sdiscover.clear(); _slocs.clear(); st.cache_data.clear()
                except: pass
                for _k in ["sc_info","sc_long","sc_sname","sc_types","sc_exact","sc_noseas"]:
                    st.session_state.pop(_k,None)
                st.rerun()
        with _sc_c2:
            _sc_inc=st.checkbox(t("Include archived products","تضمين المؤرشف"),
                                value=False,key="sc_inc")

        # ── Discovery (parallel, cached) ────────────────────────────────────
        if "sc_info" not in st.session_state:
            _sc_ph=st.empty()
            _sc_ph.info(t("Detecting season fields...","اكتشاف حقول الموسم..."))
            _sc_imap={}
            with _TPE(max_workers=len(SYSTEM_KEYS)) as _ex:
                _fts={_ex.submit(_sdiscover,_sk):_sk for _sk in SYSTEM_KEYS}
                for _f in _asc(_fts):
                    _sk=_fts[_f]
                    try:
                        _r=_f.result()
                        if _r: _sc_imap[_sk]=_r
                    except: pass
            _sc_ph.empty()
            st.session_state["sc_info"]=_sc_imap
            st.session_state["sc_noseas"]=[s for s in SYSTEM_KEYS if s not in _sc_imap]
            _at=set(); _ae=set()
            for _inf in _sc_imap.values():
                for _,_lb in _inf.get("seasons",[]):
                    _tt=_stype(_lb)
                    if _tt: _at.add(_tt)
                    if _lb.strip(): _ae.add(_lb.strip())
            st.session_state["sc_types"]=sorted(
                _at,key=lambda z:["SUMMER","WINTER","SPRING","FALL"].index(z)
                if z in ["SUMMER","WINTER","SPRING","FALL"] else 9)
            st.session_state["sc_exact"]=sorted(_ae)

        _sc_info  = st.session_state.get("sc_info",{})
        _sc_noseas= st.session_state.get("sc_noseas",[])
        _sc_types = st.session_state.get("sc_types",[])
        _sc_exact = st.session_state.get("sc_exact",[])

        # ── System status pills ─────────────────────────────────────────────
        if _sc_info or _sc_noseas:
            _sc_scols=st.columns(len(SYSTEM_KEYS))
            for _si,_sk in enumerate(SYSTEM_KEYS):
                with _sc_scols[_si]:
                    _sn=get_system_name(_sk)
                    if _sk in _sc_info:
                        _nf=len(_sc_info[_sk].get("seasons",[])); _ff=_sc_info[_sk].get("field","?")
                        st.markdown(f"<div class='sc-pill-ok'>"
                            f"<div class='sc-pill-label' style='color:#1A7A82;'>{_sn}</div>"
                            f"<div class='sc-pill-field'>{_ff}</div>"
                            f"<div class='sc-pill-count'>{_nf}</div>"
                            f"<div class='sc-pill-unit'>{t('seasons','مواسم')}</div></div>",
                            unsafe_allow_html=True)
                    else:
                        st.markdown(f"<div class='sc-pill-no'>"
                            f"<div class='sc-pill-label' style='color:#9CA3AF;'>{_sn}</div>"
                            f"<div class='sc-pill-field' style='color:rgba(212,168,75,0.6);'>"
                            f"{t('All products','كل المنتجات')}</div></div>",
                            unsafe_allow_html=True)

        if not _sc_info:
            st.warning(t("No season fields detected automatically.",
                         "لم يتم اكتشاف حقول موسم تلقائياً."))
            # Manual field setup
            with st.expander(t("Manual Setup","إعداد يدوي"),expanded=True):
                _mf_c1,_mf_c2,_mf_c3=st.columns([2,1,1])
                _mf=_mf_c1.text_input(t("Field name","اسم الحقل"),
                    placeholder="season_id",key="sc_mf").strip()
                _mft=_mf_c2.selectbox(t("Type","النوع"),
                    ["many2one","char","selection"],key="sc_mft")
                _ms=_mf_c3.selectbox(t("System","النظام"),
                    SYSTEM_KEYS,format_func=get_system_name,key="sc_ms")
                if st.button(t("Apply →","تطبيق →"),type="primary",key="sc_mapply") and _mf:
                    _cfg_m=get_system_config(_ms)
                    if _cfg_m:
                        _ar_m=_auth(_cfg_m["url"],_cfg_m["db"],_cfg_m["user"],_cfg_m["api_key"])
                        if _ar_m["ok"]:
                            _xm=_proxy(_cfg_m["url"],"object").execute_kw
                            _sl=_get_seasons(_xm,_cfg_m["db"],_ar_m["uid"],_cfg_m["api_key"],_mf,_mft)
                            if _sl:
                                _imap={_ms:{"field":_mf,"ftype":_mft,"relation":"","seasons":_sl}}
                                for _os in SYSTEM_KEYS:
                                    if _os==_ms: continue
                                    _cfg_o=get_system_config(_os)
                                    if not _cfg_o: continue
                                    _ar_o=_auth(_cfg_o["url"],_cfg_o["db"],_cfg_o["user"],_cfg_o["api_key"])
                                    if not _ar_o["ok"]: continue
                                    _xo=_proxy(_cfg_o["url"],"object").execute_kw
                                    _sl_o=_get_seasons(_xo,_cfg_o["db"],_ar_o["uid"],
                                                       _cfg_o["api_key"],_mf,_mft)
                                    if _sl_o:
                                        _imap[_os]={"field":_mf,"ftype":_mft,
                                                    "relation":"","seasons":_sl_o}
                                st.session_state["sc_info"]=_imap
                                st.session_state["sc_noseas"]=[s for s in SYSTEM_KEYS if s not in _imap]
                                st.success(f"{len(_sl)} seasons found!"); st.rerun()
                            else: st.error("Field found but no values.")
        else:
            st.markdown("<br>",unsafe_allow_html=True)
            # ── Season selector ─────────────────────────────────────────────
            _sc_mode=st.radio(t("Mode","الوضع"),
                [t("By Type (all years)","حسب النوع (كل السنوات)"),
                 t("Exact Season","موسم محدد")],
                horizontal=True,key="sc_mode")
            _sc_q=""; _sc_rm="type"
            if t("By Type","حسب النوع") in _sc_mode:
                _sc_rm="type"
                if _sc_types:
                    _sc_tp=st.selectbox(t("Season Type","نوع الموسم"),
                        [""]+_sc_types,
                        format_func=lambda z: t("— Choose —","— اختر —") if z=="" else _STL.get(z,z),
                        key="sc_tp")
                    if _sc_tp:
                        # Year filter — collect available years for this type
                        _all_years_for_type=set()
                        for _inf2 in _sc_info.values():
                            for _v2,_l2 in _inf2.get("seasons",[]):
                                if _stype(_l2)==_sc_tp and _syear(_l2):
                                    _all_years_for_type.add(_syear(_l2))
                        _sorted_years=["All"]+sorted(_all_years_for_type,reverse=True)
                        _sc_yr=st.selectbox(
                            t("Year","السنة"),_sorted_years,key="sc_yr")
                        if _sc_yr and _sc_yr!="All":
                            # Switch to exact mode for this type+year
                            # Find exact season label for this type+year in master system
                            _sc_q=_sc_tp  # keep type for now
                            st.session_state["_sc_year_filter"]=_sc_yr
                        else:
                            _sc_q=_sc_tp
                            st.session_state.pop("_sc_year_filter",None)
                else: st.warning(t("No season types found.","لا أنواع مواسم."))
            else:
                _sc_rm="exact"
                if _sc_exact:
                    _sc_ep=st.selectbox(t("Season","الموسم"),[""]+_sc_exact,
                        format_func=lambda z: t("— Choose —","— اختر —") if z=="" else z,
                        key="sc_ep")
                    if _sc_ep: _sc_q=_sc_ep
                else: st.warning(t("No seasons found. Reload.","لا مواسم. أعد التحميل."))

            if _sc_q:
                _sc_dp=_STL.get(_sc_q,_sc_q) if _sc_rm=="type" else _sc_q
                st.info(f"**{t('Fetching:','جلب:')}** {_sc_dp} — {t('all models from all systems','جميع الموديلات من جميع الأنظمة')}")
                # Preview matches per system
                _pvc=st.columns(len(_sc_info))
                for _pvi,(_psk,_pinf) in enumerate(_sc_info.items()):
                    _pvv,_pvl=_sresolve(_sc_q,_pinf,_sc_rm)
                    with _pvc[_pvi]:
                        _pvtxt="<br>".join(_pvl[:6])+("..." if len(_pvl)>6 else "") if _pvl else t("No match","لا تطابق")
                        st.markdown(f"<div style='background:#EEF9FA;"
                            f"border:1.5px solid #C5E3E5;border-radius:6px;"
                            f"padding:8px 12px;'>"
                            f"<div style='font-size:8px;letter-spacing:2px;text-transform:uppercase;"
                            f"color:#1A7A82;margin-bottom:4px;'>{get_system_name(_psk)}</div>"
                            f"<div style='font-size:11px;color:#111827;'>{_pvtxt}</div></div>",
                            unsafe_allow_html=True)

            _sc_bc,_=st.columns([1,4])
            with _sc_bc:
                _sc_go=st.button(t("Compare →","قارن →"),type="primary",
                    use_container_width=True,disabled=not bool(_sc_q),key="sc_go")

            if _sc_go and _sc_q:
                _pr=st.progress(0.0)
                _st=st.empty()
                _parts={}

                # ── STEP 1: Find master system ────────────────────────────
                # Try SWAG first. If no match, try other season-aware systems.
                # This handles cases where a season exists in LaRouche but not SWAG.
                _master={}; _master_sys_used=None; _master_df=pd.DataFrame()

                # Try systems in priority: SWAG first, then others
                _sys_priority=["SWAG"]+[s for s in SYSTEM_KEYS if s!="SWAG"]
                for _msys in _sys_priority:
                    _minfo=_sc_info.get(_msys)
                    if not _minfo: continue
                    _vals,_lbls=_sresolve(_sc_q,_minfo,_sc_rm)
                    if not _vals: continue
                    # This system has a match — use it as master
                    _st.info(
                        f"1/2 — {t('Fetching master from','جلب الرئيسي من')} "
                        f"{get_system_name(_msys)} ({len(_vals)} {t('seasons','مواسم')})...")
                    _master, _master_df = _fetch_swag_season(_minfo, _sc_q, _sc_rm, _sc_inc)
                    if _master:
                        _master_sys_used=_msys
                        _parts[_msys]=_master_df
                        break

                _pr.progress(0.35)

                if not _master:
                    st.error(
                        t("No products found for this season in any system.",
                          "لا منتجات لهذا الموسم في أي نظام."))
                else:
                    st.caption(
                        f"📦 {len(_master):,} {t('models from','موديل من')} "
                        f"{get_system_name(_master_sys_used)} "
                        f"{t('(master)','(رئيسي)')}")

                    # ── STEP 2: All other systems by model code ───────────────
                    _other=[s for s in SYSTEM_KEYS if s!=_master_sys_used]
                    _st.info(
                        f"2/2 — {len(_master):,} {t('models. Fetching from other systems...','موديل. جلب من الأنظمة الأخرى...')}")
                    _err_log={}
                    with _TPE(max_workers=max(len(_other),1)) as _ex2:
                        _f2={_ex2.submit(_sfetch,_sk,
                                         _sc_info.get(_sk,{}),
                                         _sc_q,_sc_rm,_sc_inc,_master):_sk
                             for _sk in _other}
                        for _ff in _asc(_f2):
                            _sk2=_f2[_ff]
                            try:
                                _d=_ff.result()
                                if _d is not None and not _d.empty:
                                    _parts[_sk2]=_d
                            except Exception as _fe:
                                _err_log[_sk2]=str(_fe)
                    if _err_log:
                        for _esk,_emsg in _err_log.items():
                            st.caption(f"⚠️ {get_system_name(_esk)}: {_emsg}")

                    _pr.progress(1.0); _pr.empty(); _st.empty()

                    if not _parts:
                        st.error(t("No data found.","لا بيانات."))
                    else:
                        _long_all=pd.concat(_parts.values(),ignore_index=True)
                        _sc_dp2=_STL.get(_sc_q,_sc_q) if _sc_rm=="type" else _sc_q
                        _noseas2=[s for s in SYSTEM_KEYS
                                  if s!=_master_sys_used and s not in _sc_info]
                        st.session_state["sc_long"]=_long_all
                        st.session_state["sc_sname"]=_sc_dp2
                        st.session_state["sc_noseas"]=_noseas2
                        st.session_state["sc_qt"]=_stype(_sc_q) if _sc_rm=="type" else None
                        st.session_state["sc_qraw"]=_sc_q
                        st.session_state["sc_mcount"]=len(_master)
                        st.session_state["sc_master_sys"]=_master_sys_used
                        st.rerun()

            # ── RESULTS ────────────────────────────────────────────────────
            if "sc_long" in st.session_state:
                _long_all = st.session_state["sc_long"]
                _sname    = st.session_state.get("sc_sname","—")
                _noseas2  = st.session_state.get("sc_noseas",[])
                _qt3      = st.session_state.get("sc_qt",None)
                _qraw     = st.session_state.get("sc_qraw","")

                # ── Filter: only show season-matched rows ─────────────────
                # For season-aware systems: keep rows where season matches OR season is blank
                # For no-season systems: keep all (they have no season field)
                # Data is already accurate — SWAG season filter applied at fetch
                # No post-filter needed
                _long=_long_all.copy()
                _mc_count=st.session_state.get("sc_mcount",0)
                if _mc_count:
                    st.caption(f"📦 {_mc_count:,} {t('models from SWAG master for this season','موديل من SWAG الرئيسي لهذا الموسم')}")

                _active=[s for s in SYSTEM_KEYS if s in _long["System"].unique()]

                # Info banner for no-season systems
                if _noseas2:
                    _cf_nms=", ".join(get_system_name(s) for s in _noseas2 if s in _active)
                    if _cf_nms:
                        st.info(f"ℹ️ {t('No season field:','لا حقل موسم:')} **{_cf_nms}** — "
                                f"{t('all products fetched. NOT AVAILABLE = model missing in that system.','كل المنتجات محضرة.')}")

                # ── Metrics ───────────────────────────────────────────────
                _m1,_m2,_m3,_m4=st.columns(4)
                _m1.metric(t("Total Models","إجمالي الموديلات"),
                           f"{_long['Model Code'].nunique():,}")
                _m2.metric(t("Total Units","إجمالي الوحدات"),
                           f"{int(_long[_long['_na']!='NOT AVAILABLE']['Qty'].sum()):,}")
                _m3.metric(t("Systems","الأنظمة"),len(_active))
                _br_with_stock = (
                    _long[
                        (_long["Branch"]!="—") &
                        (_long["_na"]!="NOT AVAILABLE") &
                        (pd.to_numeric(_long["Qty"],errors="coerce").fillna(0)>0)
                    ]["Branch"]
                    .str.split(" / ").str[-1]  # use last part of path as branch name
                    .nunique()
                )
                _m4.metric(t("Branches","الفروع"), _br_with_stock)

                # Stock value
                _svr=[]
                for _svs in _active:
                    _svdf=_long[(_long["System"]==_svs)&(_long["_na"]!="NOT AVAILABLE")]
                    _svv=(_svdf.groupby("Model Code").agg({"Qty":"sum","Price":"max"})
                           .assign(val=lambda d:d["Qty"]*d["Price"])["val"].sum())
                    _svr.append((get_system_name(_svs),_svv))
                if _svr:
                    with st.expander(t("Stock Value per System","قيمة المخزون حسب النظام"),False):
                        _svc=st.columns(len(_svr))
                        for _svi,(_svn,_svv) in enumerate(_svr):
                            _svc[_svi].metric(_svn,f"{_svv:,.0f} SAR")

                # ── Build company pivot (Model Code only as index) ────────
                _av_map={}  # (model_code, system) → "YES" | "NOT AVAILABLE"
                for _,_lr in _long.iterrows():
                    _k=(_lr["Model Code"],_lr["System"])
                    if _av_map.get(_k)!="YES":
                        _av_map[_k]=_lr.get("_na","") or "YES"

                # Numeric qty pivot
                _long_n=_long.copy()
                _long_n["Qty"]=pd.to_numeric(_long_n["Qty"],errors="coerce").fillna(0)
                _long_n["Price"]=pd.to_numeric(_long_n["Price"],errors="coerce").fillna(0)
                _lna=_long_n[_long_n["_na"]!="NOT AVAILABLE"]

                _qp=(_lna.pivot_table(index="Model Code",columns="System",
                                      values="Qty",aggfunc="sum",fill_value=0)
                     .reset_index())
                _qp.columns.name=None
                _pp=(_lna.pivot_table(index="Model Code",columns="System",
                                      values="Price",aggfunc="max",fill_value=0)
                     .reset_index())
                _pp.columns.name=None

                # Aggregate product name + season per model
                _pagg=_long.groupby("Model Code")["Product"].agg(
                    lambda s: next((x for x in s if str(x).strip()),"")).to_dict()
                _sagg=_long.groupby("Model Code")["Season"].agg(
                    lambda s: next((x for x in s if str(x).strip()),"")).to_dict()

                _comp=_qp.copy()
                _comp["Product"]=_comp["Model Code"].map(_pagg).fillna("")
                _comp["Season"] =_comp["Model Code"].map(_sagg).fillna("")
                _comp["Year"]   =_comp["Season"].apply(_syear)

                # Ensure all systems have columns
                _all_sys=[s for s in SYSTEM_KEYS if s in _active or s in _noseas2 or s in _sc_info]
                for _sk5 in _all_sys:
                    if _sk5 not in _comp.columns: _comp[_sk5]=0
                    else: _comp[_sk5]=_comp[_sk5].fillna(0).astype(int)
                    _pcol=f"_p_{_sk5}"
                    _comp[_pcol]=(_pp[_sk5].reindex(_comp.index,fill_value=0).fillna(0).round(2)
                                  if _sk5 in _pp.columns else 0.0)

                _comp["Total"]=_comp[
                    [s for s in _all_sys if s in _comp.columns]].sum(axis=1).astype(int)

                # Apply NOT AVAILABLE display
                for _sk5 in _all_sys:
                    if _sk5 not in _comp.columns: continue
                    def _apna(row,sk=_sk5):
                        st2=_av_map.get((row["Model Code"],sk),"YES")
                        return "NOT AVAILABLE" if st2=="NOT AVAILABLE" else int(row[sk])
                    _comp[_sk5]=_comp.apply(_apna,axis=1)

                # Rename + order
                _ord=["Model Code","Product","Season","Year"]
                _rmap={}
                for _sk5 in _all_sys:
                    _dn=get_system_name(_sk5)
                    _rmap[_sk5]=f"{_dn} Qty"; _rmap[f"_p_{_sk5}"]=f"{_dn} Price"
                    _ord.append(_sk5); _ord.append(f"_p_{_sk5}")
                _ord.append("Total")
                _comp=_comp[[c for c in _ord if c in _comp.columns]].rename(columns=_rmap)
                _comp["Total"]=pd.to_numeric(_comp["Total"],errors="coerce").fillna(0).astype(int)
                _comp=_comp.sort_values(["Total","Model Code"],ascending=[False,True]).reset_index(drop=True)

                # Numeric version for health stats
                _qdn=[f"{get_system_name(s)} Qty" for s in _all_sys]
                _qdn_ok=[c for c in _qdn if c in _comp.columns]
                _cn=pd.DataFrame(index=_comp.index)
                for _cnc in _qdn_ok:
                    _cn[_cnc]=_comp[_cnc].apply(
                        lambda v: -1 if str(v)=="NOT AVAILABLE"
                        else (int(float(v)) if str(v).replace(".","").lstrip("-").isdigit()
                              else -1))

                # Health stats
                if len(_qdn_ok)>=2:
                    _hin=(_cn>0).sum(axis=1)
                    _hc1,_hc2,_hc3=st.columns(3)
                    _hc1.metric(t("Zero-Stock","بلا مخزون"),int((_comp["Total"]==0).sum()))
                    _hc2.metric(t("Single-System Only","نظام واحد فقط"),int((_hin==1).sum()))
                    _hc3.metric(t("In All Systems","في كل الأنظمة"),int((_hin==len(_qdn_ok)).sum()))

                # Price mismatch
                if not _pp.empty:
                    _par=[]
                    for _,_pr2 in _pp.iterrows():
                        _prs={get_system_name(s):float(_pr2.get(s,0) or 0)
                              for s in _all_sys if s in _pr2.index and float(_pr2.get(s,0) or 0)>0}
                        if len(_prs)<2: continue
                        _mn2,_mx2=min(_prs.values()),max(_prs.values())
                        if _mn2>0 and ((_mx2-_mn2)/_mn2)*100>=10:
                            _par.append({"Model Code":_pr2["Model Code"],
                                "Min Price":round(_mn2,2),"Max Price":round(_mx2,2),
                                "Diff %":round(((_mx2-_mn2)/_mn2)*100,1),
                                "Cheapest":min(_prs,key=_prs.get),
                                "Highest":max(_prs,key=_prs.get)})
                    if _par:
                        _padf2=pd.DataFrame(_par).sort_values("Diff %",ascending=False).reset_index(drop=True)
                        with st.expander(f"⚠️ {t('Price Mismatch','فرق أسعار')} — {len(_padf2)} {t('items','أصناف')}",False):
                            st.dataframe(_padf2,use_container_width=True,height=260)

                # ── View selector ─────────────────────────────────────────
                _sc_view=st.radio(t("View","عرض"),
                    [t("Company","بحسب الشركة"),
                     t("Branch","بحسب الفرع"),
                     t("Size","بحسب الحجم")],
                    horizontal=True,key="sc_vw")
                _sc_s=st.text_input(t("Search model / product","بحث"),
                    placeholder="e.g. RVT196",key="sc_srch").strip()

                if t("Company","بحسب الشركة") in _sc_view:
                    _show=_comp.copy()
                    _od=st.checkbox(t("Only differences","الاختلافات فقط"),key="sc_diff")
                    if _od and len(_qdn_ok)>=2:
                        _dm=_cn.max(axis=1)!=_cn.min(axis=1)
                        _show=_show[_dm].reset_index(drop=True)
                    if _sc_s:
                        _q2=_sc_s.lower()
                        _mm=(_show["Model Code"].astype(str).str.lower().str.contains(_q2,regex=False)
                             |_show["Product"].astype(str).str.lower().str.contains(_q2,regex=False))
                        _show=_show[_mm]
                    st.dataframe(_show.head(500),use_container_width=True,height=540)
                    st.caption(f"{min(len(_show),500):,} / {len(_show):,} {t('models','موديل')}")
                    _dc1,_dc2,_dc3=st.columns(3)
                    _dc1.download_button(
                        t("Company Excel","إكسل الشركة"),
                        to_excel(_show),
                        dl_name(f"sc_company_{_sname}","xlsx"),
                        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                        key="sc_xl",use_container_width=True)
                    _dc2.download_button(
                        t("CSV","CSV"),
                        _show.to_csv(index=False).encode("utf-8-sig"),
                        dl_name(f"sc_company_{_sname}","csv"),"text/csv",
                        key="sc_csv",use_container_width=True)
                    # Full report Excel — all sheets
                    _bpiv_full=None
                    if not _long_n.empty:
                        _lb_full=_long_n[(_long_n["Branch"]!="—")&
                                         (_long_n.get("_na","")!="NOT AVAILABLE"
                                          if "_na" in _long_n.columns else True)]
                        if not _lb_full.empty:
                            try:
                                _bpiv_full=_lb_full.pivot_table(
                                    index="Model Code",
                                    columns=["System","Branch"],
                                    values="Qty",aggfunc="sum",fill_value=0)
                                _bpiv_full.columns=[
                                    f"{a} | {b}" for a,b in _bpiv_full.columns]
                                _bpiv_full=_bpiv_full.reset_index()
                                _bcols_f=[c for c in _bpiv_full.columns if " | " in c]
                                for _bc in _bcols_f:
                                    _bpiv_full[_bc]=_bpiv_full[_bc].astype(int)
                                _bpiv_full["Total"]=_bpiv_full[_bcols_f].sum(axis=1)
                                _bpiv_full["Product"]=_bpiv_full["Model Code"].map(_pagg).fillna("")
                            except: _bpiv_full=None
                    _szdf_full=None
                    if not _long_n.empty:
                        try:
                            _lw_f=_long_n.copy()
                            _lw_f["_qty"]=pd.to_numeric(_lw_f["Qty"],errors="coerce").fillna(0)
                            _lw_f[["_base","_size"]]=_lw_f["Model Code"].apply(
                                lambda c:pd.Series(_extract_size(str(c))))
                            _lws_f=_lw_f[_lw_f["_size"]!=""]
                            if not _lws_f.empty:
                                _spiv_f=_lws_f.pivot_table(
                                    index="_base",columns="_size",
                                    values="_qty",aggfunc="sum",fill_value=0).reset_index()
                                _spiv_f.columns.name=None
                                _scf_f=[s for s in _SIZE_ORDER if s in _spiv_f.columns]
                                _spiv_f["Total"]=_spiv_f[_scf_f].sum(axis=1).astype(int)
                                _pm_f=_lws_f.groupby("_base")["Product"].first().to_dict()
                                _spiv_f.insert(1,"Product",_spiv_f["_base"].map(_pm_f).fillna(""))
                                _spiv_f=_spiv_f.rename(columns={"_base":"Base Model"})
                                _szdf_full=_spiv_f
                        except: _szdf_full=None

                    _full_xl=to_excel_season(
                        _comp, _long_n if "_long_n" in dir() else _long,
                        _bpiv_full, _szdf_full, _sname, _active)
                    _dc3.download_button(
                        t("Full Report (6 Sheets)","تقرير كامل (6 صفحات)"),
                        _full_xl,
                        dl_name(f"sc_full_{_sname}","xlsx"),
                        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                        key="sc_full_xl",use_container_width=True)

                elif t("Branch","بحسب الفرع") in _sc_view:
                    _lb2=_long[(_long["Branch"]!="—")&(_long["_na"]!="NOT AVAILABLE")].copy()
                    if _lb2.empty: st.info(t("No branch stock data.","لا بيانات فروع."))
                    else:
                        _bsc=sorted(_lb2["System"].unique())
                        _bsel=st.multiselect(t("Systems","الأنظمة"),_bsc,default=_bsc,
                            format_func=get_system_name,key="sc_brsys")
                        _bnf=st.text_input(t("Branch filter","فلتر الفرع"),
                            placeholder="Jeddah / جدة",key="sc_brnf").strip()
                        if _bsel: _lb2=_lb2[_lb2["System"].isin(_bsel)]
                        if _bnf:
                            _lb2=_lb2[_lb2["Branch"].astype(str).str.lower()
                                      .str.contains(_bnf.lower(),regex=False,na=False)]
                        _bp=(_lb2.pivot_table(index="Model Code",
                                              columns=["System","Branch"],
                                              values="Qty",aggfunc="sum",fill_value=0))
                        _bp.columns=[f"{get_system_name(a)} | {b}" for a,b in _bp.columns]
                        _bp=_bp.reset_index()
                        _bc=[c for c in _bp.columns if " | " in c]
                        for _bcc in _bc: _bp[_bcc]=_bp[_bcc].astype(int)
                        _bp=_bp.copy()
                        _bp["Product"]=_bp["Model Code"].map(_pagg).fillna("")
                        _bp["Total"]=_bp[_bc].sum(axis=1).astype(int)
                        _bp=_bp[_bp["Total"]>0].sort_values(
                            ["Total","Model Code"],ascending=[False,True]).reset_index(drop=True)
                        if _sc_s:
                            _q2=_sc_s.lower()
                            _mm=(_bp["Model Code"].astype(str).str.lower().str.contains(_q2,regex=False)
                                 |_bp["Product"].astype(str).str.lower().str.contains(_q2,regex=False))
                            _bp=_bp[_mm]
                        if len(_bc)>50:
                            st.warning(f"{len(_bc)} {t('branch columns — use system filter above.','عمود فرع — استخدم فلتر الأنظمة.')}")
                        st.dataframe(_bp.head(300),use_container_width=True,height=540)
                        st.caption(f"{min(len(_bp),300):,} / {len(_bp):,} {t('models','موديل')} · {len(_bc)} {t('branches','فرع')}")
                        _db1,_db2=st.columns(2)
                        _db1.download_button("Excel ↓",to_excel(_bp),
                            dl_name(f"sc_branch_{_sname}","xlsx"),
                            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                            key="sc_brxl",use_container_width=True)
                        _db2.download_button("CSV ↓",_bp.to_csv(index=False).encode("utf-8-sig"),
                            dl_name(f"sc_branch_{_sname}","csv"),"text/csv",
                            key="sc_brcsv",use_container_width=True)

                else:  # Size view
                    _lw2=_long[_long["_na"]!="NOT AVAILABLE"].copy()
                    _lw2["_qty"]=pd.to_numeric(_lw2["Qty"],errors="coerce").fillna(0)
                    _lw2[["_base","_size"]]=_lw2["Model Code"].apply(
                        lambda c: pd.Series(_extract_size(str(c))))
                    _lws=_lw2[_lw2["_size"]!=""]
                    if _lws.empty:
                        st.info(t("No size suffixes found (e.g. RVT196-M, needs -S/-M/-L/-XL).",
                                  "لا لاحقات أحجام في رموز الموديل."))
                    else:
                        _sp=(_lws.pivot_table(index="_base",columns="_size",
                                              values="_qty",aggfunc="sum",fill_value=0)
                             .reset_index())
                        _sp.columns.name=None
                        _scf=[s for s in _SIZE_ORDER if s in _sp.columns]
                        _sp["Total"]=_sp[_scf].sum(axis=1).astype(int)
                        _pm3=_lws.groupby("_base")["Product"].first().to_dict()
                        _sp.insert(1,"Product",_sp["_base"].map(_pm3).fillna(""))
                        _sp=_sp.rename(columns={"_base":"Base Model"})
                        if _sc_s:
                            _q2=_sc_s.lower()
                            _sp=_sp[_sp["Base Model"].astype(str).str.lower().str.contains(_q2,regex=False)]
                        _sp=_sp.sort_values(["Total","Base Model"],ascending=[False,True]).reset_index(drop=True)
                        st.dataframe(_sp.head(300),use_container_width=True,height=540)
                        st.caption(f"{min(len(_sp),300):,} / {len(_sp):,} base models")
                        _ds1,_ds2=st.columns(2)
                        _ds1.download_button("Excel ↓",to_excel(_sp),
                            dl_name(f"sc_sizes_{_sname}","xlsx"),
                            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                            key="sc_szxl",use_container_width=True)
                        _ds2.download_button("CSV ↓",_sp.to_csv(index=False).encode("utf-8-sig"),
                            dl_name(f"sc_sizes_{_sname}","csv"),"text/csv",
                            key="sc_szcsv",use_container_width=True)

                # WhatsApp
                _wa=[f"🌾 *SWAG Season — {_sname}*",
                     datetime.now().strftime("%Y-%m-%d %H:%M"),"",
                     f"📦 {t('Models','الموديلات')}: {_long['Model Code'].nunique():,}",
                     f"📊 {t('Units','الوحدات')}: {int(_long[_long['_na']!='NOT AVAILABLE']['Qty'].sum()):,}","",
                     f"{t('By system:','حسب النظام:')}"]
                for _wsk in _active:
                    _wu=int(_long[(_long["System"]==_wsk)&(_long["_na"]!="NOT AVAILABLE")]["Qty"].sum())
                    _wa.append(f"  • {get_system_name(_wsk)}: {_wu:,}")
                _wa_msg="\n".join(_wa+["","_SWAG Dashboard_"])
                with st.expander(t("WhatsApp Summary","ملخص واتساب"),False):
                    st.text_area("",value=_wa_msg,height=180,key="sc_wa")
                    import urllib.parse as _ulp
                    st.markdown(
                        f'<a href="https://wa.me/?text={_ulp.quote(_wa_msg)}" target="_blank"'
                        f' style="display:inline-block;padding:9px 22px;background:#25D366;'
                        f'border-radius:100px;font-size:10px;font-weight:600;'
                        f'letter-spacing:2px;color:#111827;text-decoration:none;">'
                        f'WhatsApp →</a>',unsafe_allow_html=True)

                if st.button(t("Clear","مسح"),type="secondary",key="sc_clear"):
                    for _k in ["sc_long","sc_sname","sc_qt","sc_qraw"]:
                        st.session_state.pop(_k,None)
                    st.rerun()

    # ── TODAY SNAPSHOT (product comparison)
    # Season page already rendered above if _on_season
    if not _on_season and not _on_purchase and not _on_inventory:  # product comparison content below
        _snap      = st.session_state.last_run
        _stats     = st.session_state.sys_stats
        _tdf_cache = st.session_state.total_df

        _email     = st.session_state.user_email or ""
        _firstname = _email.split("@")[0].split(".")[0].capitalize()

        _hour = datetime.now().hour
        if _hour < 12:   _greet = t("Good morning","صباح الخير")
        elif _hour < 17: _greet = t("Good afternoon","مساء الخير")
        else:            _greet = t("Good evening","مساء الخير")

        # System pills
        _sys_pills = ""
        for _k in SYSTEM_KEYS:
            _cfg_ok = bool(get_system_config(_k))
            _stat   = _stats.get(_k,"UNKNOWN") if _snap else ("CONFIGURED" if _cfg_ok else "NO_CONFIG")
            _dname  = get_system_name(_k)
            if not _cfg_ok:           _cls="offline"; _lbl=t("No Config","لا إعداد")
            elif _stat=="OK":         _cls="online";  _lbl=t("Online","متصل")
            elif _stat=="NOT_FOUND":  _cls="nodata";  _lbl=t("No Data","لا بيانات")
            elif _stat=="ERROR":      _cls="error";   _lbl=t("Error","خطأ")
            else:                     _cls="offline"; _lbl="—"
            _sys_pills += (
                f"<div class='sp sp-{_cls}'>"
                f"<div class='sd sd-{_cls}'></div>"
                f"<span class='sn sn-{_cls}'>{_dname}</span>"
                f"<span class='sb sb-{_cls}'>{_lbl}</span>"
                f"</div>")

        # Portfolio value + low stock count
        _port_val  = ""; _low_count = 0
        if _tdf_cache is not None and not _tdf_cache.empty:
            _qcx = t("On Hand","متوفر"); _pcx = t("Sale Price","سعر البيع")
            _okx = _tdf_cache[_tdf_cache["_status"]=="OK"] if "_status" in _tdf_cache.columns else _tdf_cache
            if _qcx in _okx.columns and _pcx in _okx.columns:
                _qv = pd.to_numeric(_okx[_qcx],errors="coerce").fillna(0)
                _pv = pd.to_numeric(_okx[_pcx],errors="coerce").fillna(0)
                _tv = (_qv*_pv).sum()
                _port_val  = f"{_tv/1000:,.0f}K SAR" if _tv>=1000 else f"{_tv:,.0f} SAR"
                _thr_x = st.session_state.low_stock_thresh
                if _thr_x>0: _low_count=int(((_qv>0)&(_qv<=_thr_x)).sum())

        # Last run info
        _last_html = ""
        _online_count = sum(1 for _k in SYSTEM_KEYS if _stats.get(_k)=="OK") if _snap else 0

        if _snap:
            _ago_s  = (datetime.now()-datetime.strptime(_snap["time"],"%Y-%m-%d %H:%M:%S")).total_seconds()
            _ago_str = (f"{int(_ago_s//3600)}h ago" if _ago_s>=3600
                        else f"{int(_ago_s//60)}m ago" if _ago_s>=60 else "just now")
            _last_html = (
                "<div class='snap-last'>"
                f"<div class='sl-label'>{t('Last Run','آخر تشغيل')}</div>"
                f"<div class='sl-val'>{_snap.get('models','—')} {t('model(s)','موديل')}</div>"
                f"<div class='sl-meta'>{_snap['time']}</div>"
                f"<div class='sl-ago'>{_ago_str}</div>"
                + (f"<div class='sl-rows'>→ {_snap.get('rows','?')} rows</div>" if _snap.get('rows') else "")
                + "</div>")

        _online_cls = "teal" if _online_count==len(SYSTEM_KEYS) else ("gold" if _online_count>0 else "red-v")

        # ── Part 1: CSS + greeting + KPI cards ──────────────────────────────────
        _port_card  = (
            "<div class='snap-card' style='animation-delay:.08s;"
            "border-color:rgba(212,168,75,.12)'>"
            f"<div class='sc-label'>{t('Portfolio','المحفظة')}</div>"
            f"<div class='sc-val gold'>{_port_val}</div>"
            f"<div class='sc-sub'>{t('last search','آخر بحث')}</div></div>"
        ) if _port_val else ""

        _low_card = (
            "<div class='snap-card' style='animation-delay:.12s;"
            "border-color:rgba(255,100,80,.1)'>"
            f"<div class='sc-label'>{t('Low Stock','مخزون منخفض')}</div>"
            f"<div class='sc-val red-v'>{_low_count}</div>"
            f"<div class='sc-sub'>{t('items','صنف')}</div></div>"
        ) if _low_count > 0 else ""

        _run_card = (
            "<div class='snap-card' style='animation-delay:.16s'>"
            f"<div class='sc-label'>{t('Last Run','آخر تشغيل')}</div>"
            f"<div class='sc-val' style='font-size:20px'>{_snap.get('rows','—')}</div>"
            f"<div class='sc-sub'>{t('rows','صفوف')}</div></div>"
        ) if _snap else ""

        _sub_online = ("All connected" if _online_count==len(SYSTEM_KEYS)
                       else f"{len(SYSTEM_KEYS)-_online_count} offline")
        _warn_html  = (
            f"<div class='snap-warn'>&#9888; {_low_count} "
            f"{t('items below low stock threshold','صنف تحت حد المخزون المنخفض')}</div>"
        ) if _low_count > 0 else ""

        st.markdown(f"""
        <style>
        @keyframes snapIn{{from{{opacity:0;transform:translateY(-14px)}}to{{opacity:1;transform:translateY(0)}}}}
        @keyframes cardIn{{from{{opacity:0;transform:translateX(-6px)}}to{{opacity:1;transform:translateX(0)}}}}
        @keyframes dotBlink{{0%,100%{{opacity:1}}50%{{opacity:0.25}}}}
        .snap-wrap{{padding:32px 0 20px;animation:snapIn .5s cubic-bezier(.22,.68,0,1.2) both}}
        .snap-greeting{{font-family:system-ui,sans-serif;font-size:40px;font-weight:300;
          color:#111827;margin-bottom:4px;line-height:1.15}}
        .snap-greeting em{{font-style:normal;color:#1A7A82}}
        .snap-date{{font-family:system-ui,sans-serif;font-size:9px;letter-spacing:4px;
          text-transform:uppercase;color:#9CA3AF;margin-bottom:24px}}
        .snap-cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));
          gap:10px;margin-bottom:22px}}
        .snap-card{{background:#F9FAFB;border:1px solid #E2E8F0;
          border-radius:12px;padding:16px 14px;animation:cardIn .5s ease both;
          transition:border-color .2s,background .2s}}
        .snap-card:hover{{border-color:rgba(74,172,180,0.2);background:#EEF9FA}}
        .sc-label{{font-family:system-ui,sans-serif;font-size:8px;letter-spacing:3px;
          text-transform:uppercase;color:#9CA3AF;margin-bottom:10px}}
        .sc-val{{font-family:system-ui,sans-serif;font-size:32px;font-weight:300;
          color:#111827;line-height:1;margin-bottom:3px}}
        .sc-val.teal{{color:#1A7A82}}.sc-val.gold{{color:#D4A84B}}
        .sc-val.red-v{{color:rgba(255,100,80,.85)}}
        .sc-sub{{font-family:system-ui,sans-serif;font-size:9px;
          color:#9CA3AF;letter-spacing:.5px}}
        .snap-sys-label{{font-family:system-ui,sans-serif;font-size:8px;letter-spacing:3px;
          text-transform:uppercase;color:#D1D5DB;margin-bottom:10px}}
        .snap-sys-row{{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px}}
        .sp{{display:flex;align-items:center;gap:7px;border-radius:100px;padding:6px 14px}}
        .sp-online{{background:#EEF9FA;border:1px solid rgba(74,172,180,0.18)}}
        .sp-offline{{background:#F9FAFB;border:1px solid #E2E8F0}}
        .sp-error{{background:rgba(255,100,80,0.05);border:1px solid rgba(255,100,80,0.14)}}
        .sp-nodata{{background:rgba(212,168,75,0.05);border:1px solid rgba(212,168,75,0.14)}}
        .sd{{width:7px;height:7px;border-radius:50%;flex-shrink:0}}
        .sd-online{{background:#4AACB4;animation:dotBlink 2.5s ease-in-out infinite}}
        .sd-offline{{background:rgba(255,255,255,0.14)}}
        .sd-error{{background:rgba(255,100,80,.75)}}
        .sd-nodata{{background:#D4A84B}}
        .sn{{font-family:system-ui,sans-serif;font-size:11px;font-weight:500;letter-spacing:.5px}}
        .sn-online{{color:#1A7A82}}.sn-offline{{color:#9CA3AF}}
        .sn-error{{color:rgba(255,100,80,.7)}}.sn-nodata{{color:#B45309}}
        .sb{{font-family:system-ui,sans-serif;font-size:7px;letter-spacing:1.5px;
          text-transform:uppercase;padding:2px 6px;border-radius:100px}}
        .sb-online{{background:rgba(74,172,180,.1);color:rgba(74,172,180,.55)}}
        .sb-offline{{background:rgba(255,255,255,.03);color:rgba(255,255,255,.14)}}
        .sb-error{{background:rgba(255,100,80,.09);color:rgba(255,100,80,.55)}}
        .sb-nodata{{background:rgba(212,168,75,.09);color:rgba(212,168,75,.55)}}
        .snap-last{{display:flex;align-items:center;gap:14px;flex-wrap:wrap;
          background:#EEF9FA;border:1px solid rgba(74,172,180,0.09);
          border-left:3px solid rgba(74,172,180,0.35);
          border-radius:0 10px 10px 0;padding:12px 18px;margin-top:12px}}
        .sl-label{{font-family:system-ui,sans-serif;font-size:8px;letter-spacing:3px;
          text-transform:uppercase;color:#1A7A82;flex-shrink:0}}
        .sl-val{{font-family:system-ui,sans-serif;font-size:18px;
          font-weight:300;color:#111827;letter-spacing:1px}}
        .sl-meta{{font-family:system-ui,sans-serif;font-size:10px;color:#9CA3AF}}
        .sl-ago{{font-family:system-ui,sans-serif;font-size:10px;color:#9CA3AF}}
        .sl-rows{{font-family:system-ui,sans-serif;font-size:11px;color:#1A7A82;font-weight:500}}
        .snap-warn{{display:inline-flex;align-items:center;gap:8px;
          background:rgba(212,168,75,.06);border:1px solid rgba(212,168,75,.18);
          border-radius:8px;padding:8px 14px;margin-top:8px;
          font-family:system-ui,sans-serif;font-size:10px;
          letter-spacing:1px;color:rgba(212,168,75,.8)}}
        .snap-divider{{height:1px;margin:28px 0 20px;
          background:linear-gradient(90deg,rgba(74,172,180,.25),rgba(74,172,180,.06),transparent)}}
        </style>

        <div class='snap-wrap'>
          <div class='snap-greeting'>{_greet}, <em>{_firstname}</em></div>
          <div class='snap-date'>{datetime.now().strftime("%A, %d %B %Y")} &nbsp;·&nbsp; SWAG Product Intelligence</div>
          <div class='snap-cards'>
            <div class='snap-card' style='animation-delay:.04s'>
              <div class='sc-label'>{t("Systems Online","الأنظمة المتصلة")}</div>
              <div class='sc-val {_online_cls}'>{_online_count}/{len(SYSTEM_KEYS)}</div>
              <div class='sc-sub'>{_sub_online}</div>
            </div>
            {_port_card}{_low_card}{_run_card}
          </div>
          <div class='snap-sys-label'>{t("Connected Systems","الأنظمة المتصلة")}</div>
        """, unsafe_allow_html=True)

        # ── Part 2: sys_pills rendered separately (avoid f-string escape issue) ──
        st.markdown(
            "<div class='snap-sys-row'>" + _sys_pills + "</div>",
            unsafe_allow_html=True)

        # ── Part 3: warn + last run + divider ────────────────────────────────────
        st.markdown(
            _warn_html + _last_html +
            "</div><div class='snap-divider'></div>",
            unsafe_allow_html=True)

        # ── HERO ─────────────────────────────────────────────────────────────────
        st.markdown("""
        <div class="hero-section">

          <div class="hero-inner" style="padding:0 2rem;">
            <div class="eyebrow">Real-time · 4 Odoo Systems · Live Data</div>
            <div class="hero-title">مقارنة <em>المنتجات</em> والمخزون</div>
            <div class="hero-subtitle">Product Comparison Dashboard</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<div style='padding:0 2rem;'>", unsafe_allow_html=True)

        # ── PDF UPLOAD ────────────────────────────────────────────────────────────
        st.markdown(f"<div class='section-tag' style='margin-top:32px;'>{t('Upload Invoice PDF','رفع فاتورة PDF')}</div>",
                    unsafe_allow_html=True)
        st.markdown(f"<div class='info-banner'>{t('⚠️ PDF extraction may miss codes with unusual formatting — use Excel upload below for 100% exact match','⚠️ استخراج PDF قد يفوت رموز بتنسيق غير معتاد — استخدم رفع Excel أدناه للحصول على تطابق دقيق 100%')}</div>",
                    unsafe_allow_html=True)
        p1,p2 = st.columns([2.5,1.5])
        with p1:
            updf = st.file_uploader(t("Upload PDF","رفع PDF"), type=["pdf"],
                                    label_visibility="collapsed", key="pdf_uploader_main")
        with p2:
            emode = None
            if updf:
                emode = st.radio(t("Extract mode","وضع الاستخراج"),
                                 [t("Main models","موديلات رئيسية"),
                                  t("With sizes","مع المقاسات")], horizontal=True)
        if updf:
            fbytes = updf.read()
            fhash  = hashlib.md5(fbytes).hexdigest()
            ck     = f"pdf_{fhash}"
            if ck not in st.session_state:
                with st.spinner(t("Parsing PDF...","جاري قراءة الفاتورة...")):
                    st.session_state[ck] = parse_invoice_pdf_cached(fbytes)
            raw = st.session_state[ck]
            if raw:
                is_main = emode is None or "Main" in emode or "رئيسية" in emode
                unique  = get_unique_base_models(raw) if is_main else list(
                    dict.fromkeys([item["code"] for item in raw]))
                if isinstance(unique[0], dict):
                    unique_sorted = sorted(unique, key=lambda x: x["sequence"])
                    unique_codes  = [item["code"] for item in unique_sorted]
                else:
                    unique_codes  = unique
                    unique_sorted = [{"sequence":i+1,"code":c} for i,c in enumerate(unique_codes)]
                c1,c2 = st.columns(2)
                c1.metric(t("Raw codes","رموز مستخرجة"), len(raw))
                c2.metric(t("Unique models","موديلات فريدة"), len(unique_codes))
                with st.expander(t(f"{len(unique_codes)} codes found","الرموز المستخرجة"), expanded=False):
                    st.code("\n".join(f"{item['sequence']:>3}. {item['code']}"
                                      for item in unique_sorted))
                    st.caption(t("If numbers look wrong or codes are missing, use Excel upload instead — it reads the exact column value with zero guessing.",
                                  "إذا كانت الأرقام خاطئة أو الرموز مفقودة، استخدم رفع Excel بدلاً من ذلك — يقرأ القيمة الدقيقة للعمود بدون تخمين."))
                ca,cb = st.columns(2)
                with ca:
                    if st.button(t("Total Stock","مخزون إجمالي"),
                                 type="primary", use_container_width=True, key="pt"):
                        st.session_state.pdf_codes = unique_codes
                        st.session_state.pdf_mode  = "total"; st.rerun()
                with cb:
                    if st.button(t("Branch-wise","حسب الفرع"),
                                 type="secondary", use_container_width=True, key="pb"):
                        st.session_state.pdf_codes = unique_codes
                        st.session_state.pdf_mode  = "branch"; st.rerun()
            else:
                st.warning(t("No codes found in PDF.","لم يتم العثور على رموز."))

        st.markdown("<br>", unsafe_allow_html=True)

        # ── EXCEL/CSV UPLOAD — EXACT MODEL CODES, ZERO GUESSING ────────────────────
        st.markdown(f"<div class='section-tag'>{t('✅ Upload Excel/CSV — Exact Models (Recommended)','✅ رفع Excel/CSV — موديلات دقيقة (موصى به)')}</div>",
                    unsafe_allow_html=True)
        st.markdown(f"<div class='info-banner'>{t('Best for accuracy — reads the exact text from your chosen column. No pattern matching, no missed codes.','الأفضل للدقة — يقرأ النص الدقيق من العمود المحدد. لا مطابقة أنماط، لا رموز مفقودة.')}</div>",
                    unsafe_allow_html=True)

        uexcel = st.file_uploader(
            t("Upload Excel or CSV file","رفع ملف Excel أو CSV"),
            type=["xlsx","xls","csv"],
            label_visibility="collapsed", key="excel_uploader_main")

        if uexcel:
            try:
                if uexcel.name.lower().endswith(".csv"):
                    _edf_raw = pd.read_csv(uexcel, dtype=str, keep_default_na=False)
                else:
                    _edf_raw = pd.read_excel(uexcel, dtype=str)
                    _edf_raw = _edf_raw.fillna("")

                if _edf_raw.empty:
                    st.warning(t("File is empty.","الملف فارغ."))
                else:
                    ecol1, ecol2 = st.columns([2,1])
                    with ecol1:
                        # Try to auto-detect a likely model-code column
                        _cols_list  = list(_edf_raw.columns)
                        _guess_idx  = 0
                        for _gi, _gc in enumerate(_cols_list):
                            _gcl = str(_gc).lower()
                            if any(k in _gcl for k in
                                   ["model","code","sku","رمز","موديل","item"]):
                                _guess_idx = _gi
                                break
                        chosen_col = st.selectbox(
                            t("Which column has the model codes?","أي عمود يحتوي على رموز الموديل؟"),
                            options=_cols_list,
                            index=_guess_idx,
                            key="excel_model_col")
                    with ecol2:
                        skip_header = st.checkbox(
                            t("Skip header row","تخطي صف العنوان"),
                            value=True, key="excel_skip_hdr")

                    # Extract EXACT values — no regex, no transformation
                    _raw_vals = _edf_raw[chosen_col].astype(str).tolist()
                    _exact_codes, _seen_exact = [], set()
                    for _v in _raw_vals:
                        _vv = _v.strip()
                        if not _vv or _vv.lower() in ("nan","none",""):
                            continue
                        _vvU = _vv.upper()
                        if _vvU not in _seen_exact:
                            _seen_exact.add(_vvU)
                            _exact_codes.append(_vv)  # keep original casing as typed

                    ec1, ec2 = st.columns(2)
                    ec1.metric(t("Total rows in file","إجمالي الصفوف"), len(_raw_vals))
                    ec2.metric(t("Unique exact codes","رموز فريدة دقيقة"), len(_exact_codes))

                    with st.expander(t(f"Preview all {len(_exact_codes)} codes exactly as read",
                                       f"معاينة جميع {len(_exact_codes)} الرموز كما قُرئت بالضبط"),
                                     expanded=False):
                        st.dataframe(
                            pd.DataFrame({
                                "#": range(1, len(_exact_codes)+1),
                                t("Exact Code","الرمز الدقيق"): _exact_codes
                            }),
                            use_container_width=True, height=min(len(_exact_codes)*36+50, 420),
                            hide_index=True)

                    if len(_exact_codes) == 0:
                        st.warning(t("No codes found in that column. Try a different column.",
                                       "لم يتم العثور على رموز في هذا العمود. جرب عمود آخر."))
                    else:
                        exa, exb = st.columns(2)
                        with exa:
                            if st.button(t(f"Total Stock ({len(_exact_codes)} codes)",
                                           f"مخزون إجمالي ({len(_exact_codes)} رمز)"),
                                         type="primary", use_container_width=True, key="ext"):
                                st.session_state.pdf_codes = _exact_codes
                                st.session_state.pdf_mode  = "total"; st.rerun()
                        with exb:
                            if st.button(t(f"Branch-wise ({len(_exact_codes)} codes)",
                                           f"حسب الفرع ({len(_exact_codes)} رمز)"),
                                         type="secondary", use_container_width=True, key="exb"):
                                st.session_state.pdf_codes = _exact_codes
                                st.session_state.pdf_mode  = "branch"; st.rerun()

            except Exception as _exe:
                st.error(t(f"Could not read file: {_exe}",
                           f"تعذر قراءة الملف: {_exe}"))

        st.divider()

        # ── MANUAL SEARCH ─────────────────────────────────────────────────────────
        st.markdown(f"<div class='section-tag'>{t('Manual Search','بحث يدوي')}</div>",
                    unsafe_allow_html=True)
        L,R = st.columns([1.5,1])
        with L:
            if not st.session_state.search_exact:
                st.markdown(f"<div class='info-banner'>{t('Variant mode — XP6013 finds all sizes','وضع المتغيرات — XP6013 يجد جميع المقاسات')}</div>",
                            unsafe_allow_html=True)
            else:
                st.markdown(f"<div class='warn-banner'>{t('Exact match — identical codes only','تطابق تام — رموز مطابقة فقط')}</div>",
                            unsafe_allow_html=True)
            ms   = t("Single Model","موديل واحد")
            mm   = t("Multiple Models","موديلات متعددة")
            mode = st.radio(t("Mode","الوضع"),[ms,mm], horizontal=True,
                            label_visibility="collapsed")
            if mode==mm:
                rt    = st.text_area(t("Codes","الرموز"), height=120, placeholder="ABC123\nDEF456")
                codes = [c.strip() for c in rt.replace(",","\n").splitlines() if c.strip()]
            else:
                sg    = st.text_input(t("Model Code","رمز الموديل"), placeholder="e.g. XP6013")
                codes = [sg.strip()] if sg.strip() else []

            t1,t2,t3,t4,t5 = st.columns(5)
            sz  = t1.toggle(t("Zero","الصفري"),     value=False)
            sb  = t2.toggle(t("Branch","فروع"),      value=False)
            ss  = t3.toggle(t("Sort","ترتيب"),       value=False)
            st_ = t4.toggle(t("Transfers","نقليات"), value=False)
            sr  = t5.toggle(t("Reorder","طلب"),      value=False)

            if sr:
                with st.expander(t("Reorder Settings","إعدادات إعادة الطلب"), expanded=True):
                    rx,ry = st.columns(2)
                    with rx:
                        st.session_state.reorder_target_days = st.slider(
                            t("Target days cover","أيام التغطية"), 7, 180,
                            st.session_state.reorder_target_days)
                    with ry:
                        st.session_state.reorder_point = st.number_input(
                            t("Reorder point","نقطة الطلب"), min_value=0, max_value=9999,
                            value=st.session_state.reorder_point, step=1)

            cbtn = st.button(t("Compare →","مقارنة →"), use_container_width=True, type="primary")

        with R:
            st.markdown(f"<div class='section-tag'>{t('Last Run','آخر تشغيل')}</div>",
                        unsafe_allow_html=True)
            snap  = st.session_state.last_run
            stats = st.session_state.sys_stats
            if not snap:
                st.markdown(f"<div class='info-banner'>{t('Run a comparison first.','قم بتشغيل مقارنة أولاً.')}</div>",
                            unsafe_allow_html=True)
            else:
                on = sum(1 for v in stats.values() if v=="OK")
                st.markdown(
                    f"<div class='snap-card'>"
                    f"<b>{t('Time','الوقت')}</b> &nbsp;{snap.get('time','—')}<br>"
                    f"<b>{t('Models','الموديلات')}</b> &nbsp;{snap.get('models','—')}<br>"
                    f"<b>{t('Online','متصل')}</b> &nbsp;{on}/{len(SYSTEM_KEYS)}<br>"
                    f"<b>{t('Rows','الصفوف')}</b> &nbsp;{snap.get('rows','—')}"
                    f"</div>", unsafe_allow_html=True)
                st.markdown("<div style='margin-top:12px;'></div>", unsafe_allow_html=True)
                for key in SYSTEM_KEYS:
                    s  = stats.get(key,"—")
                    bc = "badge-ok" if s=="OK" else "badge-off" if s=="NOT_FOUND" else "badge-err"
                    bt = "Online" if s=="OK" else "Offline" if s=="NOT_FOUND" else "Error"
                    dn = get_system_name(key)
                    st.markdown(
                        f"<div class='sys-row'>"
                        f"<span style='font-family:system-ui,sans-serif;font-size:11px;"
                        f"letter-spacing:1px;color:#6B7280;'>{dn}</span>"
                        f"<span class='{bc}'>{bt}</span></div>",
                        unsafe_allow_html=True)

        # ── TRIGGER RUN ───────────────────────────────────────────────────────────
        run_codes    = None
        force_branch = False
        if st.session_state.get("pdf_codes"):
            run_codes    = st.session_state.pdf_codes
            force_branch = st.session_state.get("pdf_mode","total") == "branch"
            sb = True
            st.session_state.pdf_codes = None
            st.session_state.pdf_mode  = "total"
        elif cbtn:
            run_codes = codes

        if run_codes is not None:
            if not run_codes:
                st.warning(t("Enter at least one model code.","أدخل رمزاً واحداً.")); st.stop()
            run_codes = list(dict.fromkeys([c.strip() for c in run_codes if c.strip()]))
            ct = tuple(run_codes)
            with st.spinner(t("Fetching from 4 systems...","جلب البيانات من 4 أنظمة...")):
                data = fetch_all_data(
                    ct, exact=st.session_state.search_exact,
                    need_branch=sb or force_branch,
                    need_transfers=st_, need_reorder=sr,
                    target_days=st.session_state.reorder_target_days,
                    reorder_point=st.session_state.reorder_point)

            tdf  = prepare_df(data["total"])
            bdf  = prepare_df(data["branch"])
            trdf = prepare_df(data["transfers"])
            rdf  = prepare_df(data["reorder"])

            raw_tdf = data["total"]
            ns = {k:"NOT_FOUND" for k in SYSTEM_KEYS}
            # raw_tdf["System"] holds the RAW KEY (e.g. "SWAG"), not display name
            # because _one() uses sn = key before prepare_df() translates it.
            # We match on key directly.
            if "_status" in raw_tdf.columns and "System" in raw_tdf.columns:
                for key in SYSTEM_KEYS:
                    # Match both raw key AND display name (safety)
                    dn   = get_system_name(key)
                    mask = (raw_tdf["System"] == key) | (raw_tdf["System"] == dn)
                    if mask.any():
                        sv = raw_tdf.loc[mask,"_status"]
                        if   "OK"          in sv.values: ns[key]="OK"
                        elif "NOT_FOUND"   in sv.values: ns[key]="NOT_FOUND"
                        elif "ERROR"       in sv.values: ns[key]="ERROR"

            qc2     = t("On Hand","متوفر")
            sc2_loc = t("System","النظام")
            mc_loc  = t("Model Code","رمز الموديل")

            # Note: DO NOT mark 0 qty as "not_available"
            # 0 qty = product exists but no stock (should show as 0)
            # "not_available" = product doesn't exist in that system

            if ss and sc2_loc in tdf.columns:
                tdf = tdf.sort_values(sc2_loc).reset_index(drop=True)
            if not bdf.empty and ss and sc2_loc in bdf.columns:
                bdf = bdf.sort_values(sc2_loc).reset_index(drop=True)

            # Purchase Qty — fetch for SWAG + STOCK (both have purchase orders)
            # Other systems (LAROUCHE, DIFFC, FASHIONLIMITS) get 0
            _PUR_SYSTEMS = ["SWAG", "STOCK"]
            tdf["Purchase Qty"] = 0

            ed = datetime.now().date(); sd = ed - timedelta(days=365)
            for _pur_key in _PUR_SYSTEMS:
                _pur_name = get_system_name(_pur_key)
                _pur_mask = (tdf[sc2_loc] == _pur_name)
                if not _pur_mask.any():
                    continue
                _pur_models = tdf.loc[_pur_mask, mc_loc].dropna().unique().tolist()
                if not _pur_models:
                    continue
                with st.spinner(t(
                    f"Fetching purchase totals ({_pur_name})...",
                    f"جلب إجمالي المشتريات ({_pur_name})...")):
                    _pur_df = get_purchase_summary_by_model(
                        tuple(_pur_models),
                        sd.strftime("%Y-%m-%d"),
                        ed.strftime("%Y-%m-%d"),
                        system_key=_pur_key)
                if not _pur_df.empty:
                    _pur_df2 = _pur_df.rename(columns={"Model Code": mc_loc})
                    # Merge into tdf — use _pur_tmp to avoid column name clash
                    _tmp = tdf.merge(_pur_df2[[mc_loc,"Purchase Qty"]]
                                     .rename(columns={"Purchase Qty":"_pur_tmp"}),
                                     on=mc_loc, how="left")
                    # Only update rows for this system
                    _fill = _tmp["_pur_tmp"].fillna(0).astype(int)
                    tdf.loc[_pur_mask, "Purchase Qty"] = _fill[_pur_mask].values
                    # Drop temp column if it leaked into tdf
                    tdf = tdf.drop(columns=["_pur_tmp"], errors="ignore")

            pur_col = t("Purchase Qty","كمية المشتريات")
            tdf = tdf.rename(columns={"Purchase Qty":pur_col})
            desired = [sc2_loc,mc_loc,t("Product","المنتج"),
                       t("Sale Price","سعر البيع"),pur_col,qc2]
            existing = tdf.columns.tolist()
            final    = [c for c in desired if c in existing]
            for c in existing:
                # skip any internal temp columns starting with _
                if c not in final and not c.startswith("_"):
                    final.append(c)
            # Always include _status — needed for downstream filtering
            if "_status" in tdf.columns and "_status" not in final:
                final.append("_status")
            tdf = tdf[final]

            st.session_state.total_df       = tdf
            st.session_state.branch_df      = bdf
            st.session_state.transfers_df   = trdf
            st.session_state.reorder_df     = rdf
            st.session_state.show_transfers = st_
            st.session_state.show_reorder   = sr
            st.session_state.sys_stats      = ns
            st.session_state.last_run       = {
                "time"  : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "models": len(run_codes),
                "rows"  : len(tdf),
            }
            st.rerun()

        # ── RESULTS ───────────────────────────────────────────────────────────────
        tdf  = st.session_state.total_df
        bdf  = st.session_state.branch_df
        trdf = st.session_state.transfers_df
        rdf  = st.session_state.reorder_df
        if tdf is None or tdf.empty:
            st.markdown("</div>", unsafe_allow_html=True)
            return

        st.divider()
        thr   = st.session_state.low_stock_thresh
        qc2   = t("On Hand","متوفر"); pc2 = t("Sale Price","سعر البيع")
        sc2   = t("System","النظام"); stats = st.session_state.sys_stats
        ok    = tdf[tdf["_status"]=="OK"] if "_status" in tdf.columns else tdf
        on    = sum(1 for v in stats.values() if v=="OK")

        # Low stock alert
        if thr>0 and qc2 in ok.columns:
            low = ok[(ok[qc2]>0)&(ok[qc2]<=thr)]
            if not low.empty:
                mc2 = t("Model Code","رمز الموديل")
                det = " · ".join(
                    f"{r.get(mc2,'?')} @ {r.get(sc2,'?')} ({r.get(qc2,0)})"
                    for _,r in low.head(6).iterrows())
                if len(low)>6: det += f" +{len(low)-6}"
                st.markdown(
                    f"<div class='alert-banner'>"
                    f"<div class='alert-dot'></div>"
                    f"<div class='alert-txt'>{t('Low Stock','مخزون منخفض')} — {len(low)} items ≤ {thr}</div>"
                    f"<div class='mono'>{det}</div></div>",
                    unsafe_allow_html=True)

        # Metrics — including stock value calculator
        _ok_qty   = pd.to_numeric(ok[qc2], errors="coerce").fillna(0) if qc2 in ok.columns else pd.Series(dtype=float)
        _ok_price = pd.to_numeric(ok[pc2], errors="coerce").fillna(0) if pc2 in ok.columns else pd.Series(dtype=float)

        # Stock value = qty * price per row, summed
        _stock_value = 0.0
        if qc2 in ok.columns and pc2 in ok.columns:
            _stock_value = (_ok_qty * _ok_price).sum()

        # Per-system stock value
        _sys_values = {}
        if qc2 in ok.columns and pc2 in ok.columns and sc2 in ok.columns:
            for _sys in ok[sc2].dropna().unique():
                _mask = ok[sc2] == _sys
                _sv   = (_ok_qty[_mask] * _ok_price[_mask]).sum()
                _sys_values[_sys] = _sv

        m1,m2,m3,m4,m5,m6 = st.columns(6)
        m1.metric(t("Total Rows","إجمالي الصفوف"), len(tdf))
        m2.metric(t("Systems Online","الأنظمة"), f"{on}/{len(SYSTEM_KEYS)}")
        if qc2 in ok.columns:
            m3.metric(t("Total Qty","إجمالي الكمية"),
                      f"{int(_ok_qty.sum()):,}")
        if pc2 in ok.columns:
            vp = _ok_price[_ok_price>0]
            m4.metric(t("Avg Price (SAR)","متوسط السعر ر.س"),
                      f"{vp.mean():,.0f}" if not vp.empty else "—")
        m5.metric(
            t("Stock Value (SAR)","قيمة المخزون ر.س"),
            f"{_stock_value/1000:,.1f}K" if _stock_value >= 1000 else (f"{_stock_value:,.0f}" if _stock_value > 0 else "—"))
        _zero_val = int((_ok_qty == 0).sum()) if not _ok_qty.empty else 0
        m6.metric(t("Zero Stock Items","أصناف بلا مخزون"), _zero_val)

        hb = bdf  is not None and not bdf.empty
        ht = st.session_state.show_transfers and trdf is not None and not trdf.empty
        hr = st.session_state.show_reorder   and rdf  is not None and not rdf.empty

        # Product tabs
        tlabels = [t("Total Stock","المخزون الإجمالي")]
        if hb: tlabels.append(t("Branch Stock","مخزون الفروع"))
        if ht: tlabels.append(t("Transfers","النقليات"))
        if hr: tlabels.append(t("Reorder","إعادة الطلب"))
        tlabels.append(t("📊 Sales vs Stock","📊 المبيعات vs المخزون"))
        tlabels.append(t("Purchase History","سجل المشتريات"))
        if not _on_season:
            tabs = st.tabs(tlabels); ti = 0
        else:
            tabs = None; ti = 0

        # TAB: TOTAL STOCK
        if not _on_season:
         with tabs[ti]:
            ti += 1

            # ── View toggle ───────────────────────────────────────────────────
            _vt_col, _sz_col = st.columns([3, 1])
            with _vt_col:
                st.markdown(
                    f"<div class='section-tag' style='margin-top:20px;'>"
                    f"{t('Total Stock','المخزون الإجمالي')}</div>",
                    unsafe_allow_html=True)
            with _sz_col:
                st.markdown("<div style='margin-top:18px;'></div>",
                            unsafe_allow_html=True)
                _size_view = st.toggle(
                    t("Size View","عرض الأحجام"),
                    value=False, key="sz_toggle",
                    help=t(
                        "Pivot table: one row per model, sizes as columns (S/M/L/XL/XXL).",
                        "جدول محوري: صف واحد لكل موديل، الأحجام كأعمدة."))

            if not _size_view:
                # ── Normal flat table ─────────────────────────────────────────
                _ft = display_df(tdf, thr, table_key="total")
            else:
                # ── Size Breakdown Pivot ──────────────────────────────────────
                st.markdown(
                    f"<div class='info-banner'>"
                    f"{t('Pivot view — one row per base model × system. Sizes as columns. '
                         'Red = 0 stock, Amber = low stock, Teal = OK.',
                         'عرض محوري — صف واحد لكل موديل × نظام. الأحجام كأعمدة. '
                         'أحمر = لا مخزون، عنبر = مخزون منخفض، تيل = كافٍ.')}"
                    f"</div>", unsafe_allow_html=True)

                _sz_qc = t("On Hand","متوفر")
                _sz_mc = t("Model Code","رمز الموديل")
                _sz_sc = t("System","النظام")
                _sz_pc = t("Sale Price","سعر البيع")

                # Use filtered df if available, else full tdf
                _sz_source = tdf.copy()
                # Apply same OK filter
                if "_status" in _sz_source.columns:
                    _sz_source = _sz_source[_sz_source["_status"]=="OK"].copy()
                # Numeric qty
                if _sz_qc in _sz_source.columns:
                    _sz_source[_sz_qc] = pd.to_numeric(
                        _sz_source[_sz_qc], errors="coerce").fillna(0)

                _pivot_df, _size_cols = build_size_pivot(
                    _sz_source, _sz_mc, _sz_qc, _sz_sc, _sz_pc, thr=thr)

                if _pivot_df is None or _pivot_df.empty:
                    st.markdown(
                        f"<div class='warn-banner'>"
                        f"{t('No size suffixes found in model codes (e.g. XP6013-M). '
                             'Size View works when model codes end with -S/-M/-L/-XL/-XXL etc.',
                             'لم يتم العثور على لاحقات أحجام في رموز الموديل (مثال: XP6013-M). '
                             'يعمل عرض الأحجام عندما تنتهي رموز الموديل بـ -S/-M/-L/-XL/-XXL إلخ.')}"
                        f"</div>", unsafe_allow_html=True)
                    # Fallback to normal view
                    _ft = display_df(tdf, thr, table_key="total")
                else:
                    # Summary metrics for size view
                    _sz_total = int(_pivot_df["Total"].sum()) if "Total" in _pivot_df.columns else 0
                    _base_col = t("Base Model","الموديل الأساسي")
                    _sz_models = _pivot_df[_base_col].nunique() if _base_col in _pivot_df.columns else 0
                    _sz_zero   = sum(
                        int((_pivot_df[s] == 0).sum())
                        for s in _size_cols if s in _pivot_df.columns)

                    _sm1,_sm2,_sm3,_sm4 = st.columns(4)
                    _sm1.metric(t("Base Models","الموديلات"), _sz_models)
                    _sm2.metric(t("Total Units","إجمالي الوحدات"), f"{_sz_total:,}")
                    _sm3.metric(t("Sizes Found","الأحجام"), len(_size_cols))
                    _sm4.metric(t("Zero-Size Slots","خانات فارغة"), f"{_sz_zero:,}")

                    # Optional system filter
                    if _sz_sc in _pivot_df.columns:
                        _sys_opts = sorted(_pivot_df[_sz_sc].dropna().unique().tolist())
                        if len(_sys_opts) > 1:
                            _sel_sys_sz = st.multiselect(
                                t("Filter by System","فلتر حسب النظام"),
                                options=_sys_opts, default=_sys_opts,
                                key="sz_sys_filter")
                            if _sel_sys_sz:
                                _pivot_df = _pivot_df[
                                    _pivot_df[_sz_sc].isin(_sel_sys_sz)]

                    # Model search
                    _sz_search = st.text_input(
                        t("Search base model","بحث موديل أساسي"),
                        placeholder="e.g. XP6013", key="sz_search").strip().upper()
                    if _sz_search:
                        _bc = t("Base Model","الموديل الأساسي")
                        if _bc in _pivot_df.columns:
                            _pivot_df = _pivot_df[
                                _pivot_df[_bc].str.upper().str.contains(
                                    _sz_search, regex=False, na=False)]

                    st.caption(
                        f"{len(_pivot_df)} {t('models','موديل')} · "
                        f"{len(_size_cols)} {t('sizes','حجم')} · "
                        f"{t('Red=0 · Amber=Low · Teal=OK','أحمر=صفر · عنبر=منخفض · تيل=كافٍ')}")

                    render_size_pivot(_pivot_df, _size_cols, thr=thr)

                    # Excel export for size view
                    st.markdown("<br>", unsafe_allow_html=True)
                    _sz_ex1, _sz_ex2 = st.columns([1, 3])
                    _sz_ex1.download_button(
                        t("Size View Excel ↓","Excel عرض الأحجام ↓"),
                        _excel_generic(
                            _pivot_df.fillna(0),
                            t("Size Breakdown","تفصيل الأحجام")),
                        dl_name("size_breakdown","xlsx"),
                        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                        key="sz_excel_dl")

                _ft = None   # no filtered df in size view

            # ── STOCK VALUE BREAKDOWN ─────────────────────────────────────────
            st.markdown(f"<div class='section-tag'>{t('Stock Value by System','قيمة المخزون حسب النظام')}</div>",
                        unsafe_allow_html=True)

            _qc = t("On Hand","متوفر"); _pc = t("Sale Price","سعر البيع"); _sc = t("System","النظام")
            _mc = t("Model Code","رمز الموديل"); _prc = t("Product","المنتج")

            if _qc in tdf.columns and _pc in tdf.columns:
                _ok2  = tdf[tdf["_status"]=="OK"].copy() if "_status" in tdf.columns else tdf.copy()
                _ok2["_qty"]   = pd.to_numeric(_ok2[_qc], errors="coerce").fillna(0)
                _ok2["_price"] = pd.to_numeric(_ok2[_pc], errors="coerce").fillna(0)
                _ok2["_value"] = _ok2["_qty"] * _ok2["_price"]

                # ── Animated per-system value cards ──────────────────────────
                if _sc in _ok2.columns:
                    _sys_list = sorted(_ok2[_sc].dropna().unique().tolist())
                    _max_val  = max((_ok2[_ok2[_sc]==s]["_value"].sum() for s in _sys_list), default=1)
                    _sv_html  = """<!DOCTYPE html><html><head>
                    <!-- fonts removed for CSP -->
                    <style>
                    *{box-sizing:border-box;margin:0;padding:0;}
                    body{font-family:system-ui,sans-serif;background:transparent;padding:4px;}
                    @keyframes countUp{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:translateY(0)}}
                    @keyframes barW{from{width:0}to{width:var(--w)}}
                    .sv-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;}
                    .sv-card{
                      background:#fff;border:2px solid #E2E8F0;border-radius:14px;
                      padding:18px 16px;text-align:center;
                      animation:countUp 0.5s ease both;
                      transition:all 0.2s;cursor:default;
                    }
                    .sv-card:hover{border-color:#1A7A82;transform:translateY(-3px);
                      box-shadow:0 8px 24px rgba(26,122,130,0.15);}
                    .sv-label{font-size:9px;font-weight:800;letter-spacing:3px;
                      text-transform:uppercase;color:#1A7A82;margin-bottom:10px;}
                    .sv-val{font-family:system-ui,sans-serif;font-size:32px;
                      font-weight:600;color:#0A0A0A;line-height:1;margin-bottom:2px;}
                    .sv-unit{font-size:9px;letter-spacing:2px;color:#9CA3AF;
                      text-transform:uppercase;margin-bottom:10px;}
                    .sv-bar-track{background:#F3F4F6;border-radius:100px;
                      height:6px;overflow:hidden;margin-bottom:8px;}
                    .sv-bar-fill{height:100%;border-radius:100px;
                      background:linear-gradient(90deg,#1A7A82,#4AACB4);
                      animation:barW 1s ease both;}
                    .sv-meta{display:flex;justify-content:center;gap:12px;}
                    .sv-meta span{font-size:10px;color:#9CA3AF;font-weight:600;}
                    .sv-meta b{color:#374151;}
                    </style></head><body><div class='sv-grid'>"""

                    for _i,_sn in enumerate(_sys_list):
                        _smask = _ok2[_sc]==_sn
                        _sval  = _ok2.loc[_smask,"_value"].sum()
                        _sqty  = int(_ok2.loc[_smask,"_qty"].sum())
                        _scnt  = int(_smask.sum())
                        _pct   = int(_sval/_max_val*100) if _max_val>0 else 0
                        _delay = f"{_i*0.1:.1f}s"
                        _sv_html += f"""
                        <div class='sv-card' style='animation-delay:{_delay};'>
                          <div class='sv-label'>{_sn}</div>
                          <div class='sv-val'>{_sval:,.0f}</div>
                          <div class='sv-unit'>SAR</div>
                          <div class='sv-bar-track'>
                            <div class='sv-bar-fill' style='width:{_pct}%;'></div>
                          </div>
                          <div class='sv-meta'>
                            <span><b>{_sqty:,}</b> {t("units","وحدة")}</span>
                            <span><b>{_scnt}</b> SKUs</span>
                          </div>
                        </div>"""

                    _sv_html += "</div></body></html>"
                    _stcomp.html(_sv_html, height=200, scrolling=False)

                st.markdown("<br>", unsafe_allow_html=True)

                # ── top 10 models by value ────────────────────────────────────
                st.markdown(f"<div class='section-tag'>{t('Top 10 Models by Stock Value','أعلى 10 موديلات بقيمة المخزون')}</div>",
                            unsafe_allow_html=True)

                _top_cols = [c for c in [_mc, _prc, _sc, "_qty", "_price", "_value"]
                             if c in _ok2.columns]
                _top = (_ok2[_ok2["_qty"]>0][_top_cols]
                        .sort_values("_value", ascending=False)
                        .head(10)
                        .reset_index(drop=True))

                if not _top.empty:
                    _max_tv = float(_top["_value"].max()) if not _top.empty else 1
                    _t10_html = """<!DOCTYPE html><html><head>
                    <!-- fonts removed for CSP -->
                    <style>
                    *{box-sizing:border-box;margin:0;padding:0;}
                    body{font-family:system-ui,sans-serif;background:#fff;padding:6px;}
                    @keyframes slideIn{from{opacity:0;transform:translateX(-16px)}to{opacity:1;transform:translateX(0)}}
                    @keyframes barGrow{from{width:0}to{width:var(--bw)}}
                    .t10-row{display:flex;align-items:center;gap:10px;
                      padding:10px 14px;border-radius:10px;margin-bottom:6px;
                      background:#fff;border:1.5px solid #F3F4F6;
                      animation:slideIn 0.4s ease both;
                      transition:all 0.2s;}
                    .t10-row:hover{border-color:#1A7A82;background:#EEF9FA;transform:translateX(4px);}
                    .t10-row:first-child{background:linear-gradient(135deg,#FFFBEB,#FEF3C7);border-color:#D97706;}
                    .t10-rank{font-size:18px;width:28px;flex-shrink:0;}
                    .t10-info{flex:2;min-width:0;}
                    .t10-code{font-size:12px;font-weight:800;color:#1A7A82;
                      font-family:monospace;}
                    .t10-name{font-size:11px;color:#6B7280;font-weight:500;
                      overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
                    .t10-sys{font-size:10px;color:#9CA3AF;}
                    .t10-bar-wrap{flex:3;min-width:80px;}
                    .t10-bar-track{background:#F3F4F6;border-radius:100px;
                      height:8px;overflow:hidden;margin-bottom:3px;}
                    .t10-bar-fill{height:100%;border-radius:100px;
                      background:linear-gradient(90deg,#B45309,#D4A84B);
                      animation:barGrow 1s ease both;}
                    .t10-row:not(:first-child) .t10-bar-fill{
                      background:linear-gradient(90deg,#1A7A82,#4AACB4);}
                    .t10-val{font-size:13px;font-weight:800;color:#B45309;
                      white-space:nowrap;}
                    .t10-row:not(:first-child) .t10-val{color:#1A7A82;}
                    .t10-qty{font-size:10px;color:#9CA3AF;}
                    </style></head><body>"""

                    _medals=["🥇","🥈","🥉","4","5","6","7","8","9","10"]
                    for _ti,(_,_tr2) in enumerate(_top.iterrows()):
                        _delay=f"{_ti*0.07:.2f}s"
                        _pct=int(_tr2["_value"]/_max_tv*100)
                        _code=str(_tr2.get(_mc,""))
                        _name=str(_tr2.get(_prc,""))[:30]
                        _sys=str(_tr2.get(_sc,""))
                        _val=f"{_tr2['_value']:,.0f} SAR"
                        _qty=f"{int(_tr2['_qty']):,} {t('units','وحدة')}"
                        _rank=_medals[_ti] if _ti<len(_medals) else str(_ti+1)
                        _t10_html+=f"""
                        <div class='t10-row' style='animation-delay:{_delay};'>
                          <div class='t10-rank'>{_rank}</div>
                          <div class='t10-info'>
                            <div class='t10-code'>{_code}</div>
                            <div class='t10-name' title='{_name}'>{_name}</div>
                            <div class='t10-sys'>{_sys}</div>
                          </div>
                          <div class='t10-bar-wrap'>
                            <div class='t10-bar-track'>
                              <div class='t10-bar-fill' style='width:{_pct}%;'></div>
                            </div>
                            <div class='t10-qty'>{_qty}</div>
                          </div>
                          <div class='t10-val'>{_val}</div>
                        </div>"""

                    _t10_html+="</body></html>"
                    _stcomp.html(_t10_html, height=min(len(_top)*70+20, 720), scrolling=False)

                # ── total value summary bar ───────────────────────────────────
                _total_val  = _ok2["_value"].sum()
                _zero_val2  = int((_ok2["_qty"]==0).sum())
                _avail_val  = _ok2.loc[_ok2["_qty"]>0,"_value"].sum()

                st.markdown(f"""
                <div style='background:rgba(212,168,75,0.06);border:1px solid rgba(212,168,75,0.2);
                            border-radius:10px;padding:20px 24px;margin-top:16px;
                            display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:16px;'>
                  <div>
                    <div style='font-family:system-ui,sans-serif;font-size:8px;letter-spacing:4px;
                                text-transform:uppercase;color:#D4A84B;margin-bottom:6px;'>
                      {t("Total Portfolio Value","إجمالي قيمة المحفظة")}
                    </div>
                    <div style='font-family:"Cormorant Garamond",serif;font-size:42px;
                                font-weight:300;color:#111827;line-height:1;'>
                      {_total_val:,.0f}
                      <span style='font-size:18px;color:#D4A84B;letter-spacing:2px;'> SAR</span>
                    </div>
                  </div>
                  <div style='display:flex;gap:28px;flex-wrap:wrap;'>
                    <div style='text-align:center;'>
                      <div style='font-family:"Cormorant Garamond",serif;font-size:24px;
                                  font-weight:300;color:#1A7A82;'>{_avail_val:,.0f}</div>
                      <div style='font-family:system-ui,sans-serif;font-size:8px;letter-spacing:2px;
                                  text-transform:uppercase;color:#9CA3AF;margin-top:2px;'>
                        {t("In-Stock Value","قيمة المتوفر")} SAR
                      </div>
                    </div>
                    <div style='text-align:center;'>
                      <div style='font-family:"Cormorant Garamond",serif;font-size:24px;
                                  font-weight:300;color:#D4A84B;'>{_zero_val2}</div>
                      <div style='font-family:system-ui,sans-serif;font-size:8px;letter-spacing:2px;
                                  text-transform:uppercase;color:#9CA3AF;margin-top:2px;'>
                        {t("Zero-Stock SKUs","أصناف بلا مخزون")}
                      </div>
                    </div>
                    <div style='text-align:center;'>
                      <div style='font-family:"Cormorant Garamond",serif;font-size:24px;
                                  font-weight:300;color:#374151;'>
                        {int(_ok2.loc[_ok2["_qty"]>0,"_qty"].sum()):,}
                      </div>
                      <div style='font-family:system-ui,sans-serif;font-size:8px;letter-spacing:2px;
                                  text-transform:uppercase;color:#9CA3AF;margin-top:2px;'>
                        {t("Total Units","إجمالي الوحدات")}
                      </div>
                    </div>
                  </div>
                </div>""", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            d1,d2,d3,d4 = st.columns(4)
            d1.download_button("CSV ↓", to_csv(tdf), dl_name("total","csv"),
                               "text/csv", use_container_width=True)
            d2.download_button("Excel ↓", to_excel(tdf), dl_name("total","xlsx"),
                               "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                               use_container_width=True)
            d3.download_button(t("All Systems ↓","كل الأنظمة ↓"), to_excel_bulk(tdf),
                               dl_name("bulk","xlsx"),
                               "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                               use_container_width=True)
            if _ft is not None and not _ft.empty:
                d4.download_button(t("Filtered ↓","مفلتر ↓"), to_excel(_ft),
                                   dl_name("filtered","xlsx"),
                                   "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                                   use_container_width=True)

            # ── WhatsApp Share ────────────────────────────────────────────────
            st.divider()
            st.markdown(
                f"<div class='section-tag'>{t('WhatsApp Share','مشاركة واتساب')}</div>",
                unsafe_allow_html=True)

            # Build formatted message from tdf
            _wa_src = (_ft if _ft is not None and not _ft.empty else tdf).copy()
            _wa_src  = _wa_src[_wa_src.get("_status","OK") != "ERROR"] if "_status" in _wa_src.columns else _wa_src
            _wa_src  = _wa_src.drop(columns=["_status"], errors="ignore")

            _wa_qc  = t("On Hand","متوفر")
            _wa_mc  = t("Model Code","رمز الموديل")
            _wa_sc  = t("System","النظام")
            _wa_pc  = t("Sale Price","سعر البيع")
            _wa_pur = t("Purchase Qty","كمية المشتريات")

            def _build_wa_msg(df):
                now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
                lines   = []
                lines.append(f"📦 *SWAG Stock Report*")
                lines.append(f"🕒 {now_str}")
                lines.append("")

                # Group by model code
                mc_col  = _wa_mc  if _wa_mc  in df.columns else (df.columns[1] if len(df.columns)>1 else None)
                sys_col = _wa_sc  if _wa_sc  in df.columns else None
                qty_col = _wa_qc  if _wa_qc  in df.columns else None
                prc_col = _wa_pc  if _wa_pc  in df.columns else None
                pur_col = _wa_pur if _wa_pur in df.columns else None

                if mc_col is None:
                    return t("No data to share.","لا توجد بيانات للمشاركة.")

                models = df[mc_col].dropna().unique().tolist()[:20]  # max 20 models
                for model in models:
                    mask  = df[mc_col] == model
                    rows  = df[mask]
                    lines.append(f"*{model}*")

                    for _, row in rows.iterrows():
                        sys_nm = str(row.get(sys_col,"")).strip() if sys_col else ""
                        qty    = row.get(qty_col, 0) if qty_col else 0
                        price  = row.get(prc_col, 0) if prc_col else 0

                        try: qty_v = int(float(qty))
                        except Exception: qty_v = 0
                        try: prc_v = float(price)
                        except Exception: prc_v = 0.0

                        qty_emoji = "🔴" if qty_v == 0 else ("🟡" if qty_v <= 5 else "🟢")
                        parts = [f"  {qty_emoji} {sys_nm}" if sys_nm else f"  {qty_emoji}"]
                        parts.append(f"Qty: {qty_v:,}")
                        if prc_v > 0:
                            parts.append(f"Price: {prc_v:.0f} SAR")
                        if pur_col and pur_col in row:
                            try:
                                pur_v = int(float(row[pur_col]))
                                if pur_v > 0:
                                    parts.append(f"Purchased: {pur_v:,}")
                            except Exception:
                                pass
                        lines.append(" | ".join(parts))

                    lines.append("")

                if len(models) == 20 and len(df[mc_col].dropna().unique()) > 20:
                    lines.append(f"_...and {len(df[mc_col].dropna().unique())-20} more models_")
                    lines.append("")

                # Summary footer
                if qty_col:
                    _tot_qty = int(pd.to_numeric(df[qty_col], errors="coerce").fillna(0).sum())
                    lines.append(f"📊 *Total Qty: {_tot_qty:,}*")
                if prc_col and qty_col:
                    _tot_val = (
                        pd.to_numeric(df[qty_col], errors="coerce").fillna(0) *
                        pd.to_numeric(df[prc_col], errors="coerce").fillna(0)
                    ).sum()
                    lines.append(f"💰 *Stock Value: {_tot_val:,.0f} SAR*")

                lines.append("")
                lines.append("_Powered by SWAG Dashboard_")
                return "\n".join(lines)

            _wa_msg = _build_wa_msg(_wa_src)

            # Show preview + copy button
            _wac1, _wac2 = st.columns([2.5, 1])
            with _wac1:
                st.text_area(
                    t("Message Preview (copy & paste to WhatsApp)",
                      "معاينة الرسالة (انسخ والصق في واتساب)"),
                    value=_wa_msg,
                    height=200,
                    key="wa_preview",
                    help=t(
                        "Select all text → copy → paste in WhatsApp",
                        "حدد كل النص ← انسخ ← الصق في واتساب"))
            with _wac2:
                st.markdown("<br><br>", unsafe_allow_html=True)

                # Direct WhatsApp link (mobile friendly)
                import urllib.parse as _urlparse
                _wa_encoded = _urlparse.quote(_wa_msg)
                _wa_url     = f"https://wa.me/?text={_wa_encoded}"

                st.markdown(f"""
                <a href="{_wa_url}" target="_blank" rel="noopener"
                   style='display:block;width:100%;padding:12px 0;
                          background:#25D366;border:none;border-radius:100px;
                          font-family:system-ui,sans-serif;font-size:10px;font-weight:600;
                          letter-spacing:2px;text-transform:uppercase;color:#111827;
                          text-align:center;text-decoration:none;
                          transition:background 0.2s;'>
                  WhatsApp →
                </a>""", unsafe_allow_html=True)

                st.markdown("<div style='margin-top:8px;'></div>",
                            unsafe_allow_html=True)

                # Plain text download as fallback
                st.download_button(
                    t("Download .txt ↓","تحميل .txt ↓"),
                    _wa_msg.encode("utf-8"),
                    dl_name("stock_report","txt"),
                    "text/plain",
                    use_container_width=True,
                    key="wa_txt_dl")



        # TAB: BRANCH STOCK
        if not _on_season and hb:
            with tabs[ti]:
                ti += 1
                st.markdown(f"<div class='section-tag' style='margin-top:20px;'>{t('Branch-wise Stock','مخزون حسب الفرع')}</div>",
                            unsafe_allow_html=True)

                # ── Branch + System dropdowns ─────────────────────────────
                bc2 = t("Branch","الفرع")
                okb_all = bdf[bdf["_status"]=="OK"] if "_status" in bdf.columns else bdf

                _br_f1, _br_f2, _br_f3 = st.columns([2,2,2])

                # System filter
                _all_sys_br = sorted(okb_all[sc2].dropna().unique().tolist()) if sc2 in okb_all.columns else []
                with _br_f1:
                    _sel_sys_br = st.multiselect(
                        t("Company","الشركة"),
                        options=_all_sys_br,
                        default=_all_sys_br,
                        key="br_sys_sel")

                # Apply system filter first
                okb_filtered = okb_all[okb_all[sc2].isin(_sel_sys_br)] if _sel_sys_br and sc2 in okb_all.columns else okb_all

                # Branch MULTISELECT — select 1 or more
                _all_br_list = sorted(okb_filtered[bc2].dropna().unique().tolist()) if bc2 in okb_filtered.columns else []
                with _br_f2:
                    _sel_branches = st.multiselect(
                        t("Select Branch(es)","اختر فرع أو أكثر"),
                        options=_all_br_list,
                        default=[],
                        key="br_multi_sel",
                        format_func=lambda x: str(x),
                        placeholder=t("Leave empty = All","اتركه فارغاً = الكل"))

                # Qty threshold
                with _br_f3:
                    _br_min_qty = st.number_input(
                        t("Min Qty","الحد الأدنى"),
                        min_value=0, max_value=10000,
                        value=0, key="br_min_qty")

                # Apply filters
                okb = okb_filtered.copy()
                if _sel_branches:
                    okb = okb[okb[bc2].isin(_sel_branches)]
                if _br_min_qty > 0 and qc2 in okb.columns:
                    okb = okb[pd.to_numeric(okb[qc2],errors="coerce").fillna(0) >= _br_min_qty]

                # KPIs when branches selected
                _mc_col2 = t("Model Code","رمز الموديل")
                if _sel_branches and not okb.empty:
                    _bk1,_bk2,_bk3 = st.columns(3)
                    _bk1.metric(t("Branches","الفروع"), f"{len(_sel_branches)}")
                    _bk2.metric(t("Total Units","إجمالي الوحدات"),
                                f"{int(pd.to_numeric(okb[qc2],errors='coerce').fillna(0).sum()):,}")
                    _bk3.metric(t("Models","الموديلات"),
                                f"{okb[_mc_col2].nunique():,}" if _mc_col2 in okb.columns else "—")

                # Show df — apply system filter
                _show_bdf = okb.copy()
                if _sel_sys_br and sc2 in _show_bdf.columns:
                    _show_bdf = _show_bdf[_show_bdf[sc2].isin(_sel_sys_br)]


                # Qty range slider
                if not _show_bdf.empty and qc2 in _show_bdf.columns:
                    _bqty_num = pd.to_numeric(_show_bdf[qc2],errors="coerce").fillna(0)
                    _bqmin,_bqmax = int(_bqty_num.min()), int(_bqty_num.max())
                    if _bqmax > _bqmin:
                        _bqrange = st.slider(
                            t("Qty range","نطاق الكمية"),
                            _bqmin, _bqmax, (_bqmin, _bqmax),
                            key="br_qty_range")
                        _show_bdf = _show_bdf[
                            (_bqty_num >= _bqrange[0]) &
                            (_bqty_num <= _bqrange[1])]

                # Search
                _br_srch = st.text_input(
                    t("Search model / product","بحث موديل / منتج"),
                    placeholder="e.g. RVT196", key="br_search").strip()
                if _br_srch:
                    _bq = _br_srch.lower()
                    _bmask = pd.Series(False, index=_show_bdf.index)
                    for _bcol in [t("Model Code","رمز الموديل"), t("Product","المنتج"), bc2]:
                        if _bcol in _show_bdf.columns:
                            _bmask |= _show_bdf[_bcol].astype(str).str.lower().str.contains(_bq, regex=False, na=False)
                    _show_bdf = _show_bdf[_bmask]

                # Display animated table
                if not _show_bdf.empty:
                    _show_cols = [c for c in _show_bdf.columns if not c.startswith("_")]
                    _bdf_show  = _show_bdf[_show_cols].head(200).reset_index(drop=True)
                    _num_cols  = {t("On Hand","متوفر"), t("Sale Price","سعر البيع"),
                                  qc2, "On Hand", "Sale Price", "Qty"}

                    # Build animated HTML table
                    _bt_html = """<!DOCTYPE html><html><head>
<!-- fonts removed for CSP -->
<style>
*{box-sizing:border-box;margin:0;padding:0;}
body{font-family:system-ui,'Tajawal',sans-serif;background:#fff;padding:4px;}
@keyframes fadeRow{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:translateY(0)}}
.bt-wrap{width:100%;overflow-x:auto;border-radius:12px;
  border:2px solid #E2E8F0;
  box-shadow:0 2px 12px rgba(0,0,0,0.05);}
.bt-tbl{width:100%;border-collapse:collapse;min-width:600px;}
.bt-tbl thead tr{background:linear-gradient(135deg,#1A7A82,#145F66);}
.bt-tbl thead th{
  color:#fff;font-size:10px;font-weight:800;
  letter-spacing:2px;text-transform:uppercase;
  padding:13px 14px;text-align:left;white-space:nowrap;
  border-right:1px solid rgba(255,255,255,0.1);}
.bt-tbl thead th:last-child{border-right:none;}
.bt-tbl thead th.num{text-align:right;}
.bt-row{border-bottom:1px solid #F3F4F6;
  animation:fadeRow 0.3s ease both;
  transition:background 0.15s;}
.bt-row:nth-child(even){background:#F9FAFB;}
.bt-row:hover{background:#EEF9FA!important;}
.bt-row td{padding:11px 14px;font-size:13px;
  font-weight:600;color:#111827;
  border-right:1px solid #F3F4F6;}
.bt-row td:last-child{border-right:none;}
.bt-row td.num{text-align:right;}
.td-sys{font-weight:800;color:#1A7A82;font-size:13px;}
.td-branch{font-size:12px;color:#374151;font-weight:600;}
.td-code{font-family:monospace;font-weight:800;
  color:#1A7A82;font-size:12px;
  background:#EEF9FA;padding:2px 8px;
  border-radius:6px;display:inline-block;}
.td-product{color:#111827;font-size:12px;max-width:200px;
  overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.td-price{color:#B45309;font-weight:800;}
.td-qty{color:#059669;font-weight:800;font-size:14px;}
</style></head><body>
<div class='bt-wrap'><table class='bt-tbl'><thead><tr>"""

                    # Headers
                    for _bhi, _bhc in enumerate(_bdf_show.columns):
                        _is_num = _bhc in _num_cols
                        _bt_html += f"<th class='{'num' if _is_num else ''}'>{_bhc}</th>"
                    _bt_html += "</tr></thead><tbody>"

                    # Rows
                    _sc_col  = t("System","النظام")
                    _mc_col3 = t("Model Code","رمز الموديل")
                    _pr_col3 = t("Product","المنتج")
                    _px_col  = t("Sale Price","سعر البيع")
                    _qx_col  = qc2

                    for _bri, (_, _brw) in enumerate(_bdf_show.iterrows()):
                        _delay = min(_bri*0.025, 1.2)
                        _bt_html += f"<tr class='bt-row' style='animation-delay:{_delay:.3f}s;'>"
                        for _bci, _bcc in enumerate(_bdf_show.columns):
                            _bv = _brw[_bcc]
                            _bvs = str(_bv) if _bv is not None else ""
                            if _bcc == _sc_col:
                                _bt_html += f"<td class='td-sys'>{_bvs}</td>"
                            elif _bcc == bc2:
                                _bt_html += f"<td class='td-branch' title='{_bvs}'>{_bvs[:30]}</td>"
                            elif _bcc == _mc_col3:
                                _bt_html += f"<td><span class='td-code'>{_bvs}</span></td>"
                            elif _bcc == _pr_col3:
                                _bt_html += f"<td class='td-product' title='{_bvs}'>{_bvs[:28]}{'…' if len(_bvs)>28 else ''}</td>"
                            elif _bcc == _px_col:
                                try: _bt_html += f"<td class='td-price num'>{float(_bv):,.2f}</td>"
                                except: _bt_html += f"<td class='num'>{_bvs}</td>"
                            elif _bcc == _qx_col or _bcc in _num_cols:
                                try: _bt_html += f"<td class='td-qty num'>{int(float(_bv)):,}</td>"
                                except: _bt_html += f"<td class='num'>{_bvs}</td>"
                            else:
                                _bt_html += f"<td>{_bvs[:25]}</td>"
                        _bt_html += "</tr>"

                    _bt_html += "</tbody></table></div></body></html>"
                    _stcomp.html(_bt_html, height=min(len(_bdf_show)*46+60, 560), scrolling=True)
                    st.caption(f"📋 {t('Showing','عرض')} {min(len(_show_bdf),200):,} / {len(_show_bdf):,} {t('rows','صفوف')}")

                    # Downloads
                    _bdl1,_bdl2 = st.columns(2)
                    _bdl1.download_button(
                        t("Excel ↓","إكسل ↓"), to_excel(_show_bdf[_show_cols]),
                        dl_name("branch_stock","xlsx"),
                        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                        key="br_xl", use_container_width=True)
                    _bdl2.download_button(
                        t("CSV ↓","CSV ↓"),
                        _show_bdf[_show_cols].to_csv(index=False).encode("utf-8-sig"),
                        dl_name("branch_stock","csv"),
                        "text/csv", key="br_csv", use_container_width=True)
                else:
                    st.info(t("No data for selected filters.","لا بيانات للفلاتر المحددة."))

                if not okb.empty and bc2 in okb.columns and qc2 in okb.columns:
                    chart = okb.groupby([sc2,bc2])[qc2].sum().reset_index()
                    if not chart.empty:
                        st.markdown(f"<div class='section-tag'>{t('Qty by Branch','الكميات حسب الفرع')}</div>",
                                    unsafe_allow_html=True)

                        _SCOLORS = {
                            get_system_name("SWAG"):          "#1A7A82",
                            get_system_name("LAROUCHE"):      "#D4A84B",
                            get_system_name("DIFFC"):         "#059669",
                            get_system_name("FASHIONLIMITS"): "#7C3AED",
                            get_system_name("STOCK"):         "#DC2626",
                        }
                        _bdata = (chart.groupby([bc2,sc2])[qc2]
                                  .sum().reset_index()
                                  .sort_values(qc2, ascending=False))
                        _btot  = _bdata.groupby(bc2)[qc2].sum().sort_values(ascending=False)
                        _bmax  = int(_btot.max()) if not _btot.empty and _btot.max() > 0 else 1
                        _uniq_sys = _bdata[sc2].unique().tolist()

                        _bar_html = f"""<!DOCTYPE html><html><head>
<!-- fonts removed for CSP -->
<style>
*{{box-sizing:border-box;margin:0;padding:0;}}
body{{font-family:system-ui,'Tajawal',sans-serif;background:#fff;padding:16px 12px 12px;}}

@keyframes riseUp{{
  from{{transform:scaleY(0);opacity:0;transform-origin:bottom;}}
  to{{transform:scaleY(1);opacity:1;transform-origin:bottom;}}
}}
@keyframes fadeIn{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes slideUp{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:translateY(0)}}}}

.chart-outer{{width:100%;overflow-x:auto;-webkit-overflow-scrolling:touch;padding-bottom:4px;}}
.chart-canvas{{
  display:inline-flex;align-items:flex-end;gap:4px;
  width:auto;
  height:240px;
  position:relative;
  border-bottom:2px solid #E2E8F0;
  padding:20px 8px 0;
}}

/* Y-axis grid */
.grid-line{{
  position:absolute;left:0;right:0;
  border-top:1px dashed #F3F4F6;
  z-index:0;
}}

.branch-group{{
  display:flex;flex-direction:column;
  align-items:center;
  flex-shrink:0;
  width:62px;
  position:relative;
  z-index:1;
}}
.branch-group:hover .bar-seg{{filter:brightness(1.1);}}

.bars-stack{{
  display:flex;flex-direction:column-reverse;
  align-items:center;width:42px;
  gap:1px;
}}
.bar-seg{{
  width:42px;border-radius:0;
  animation:riseUp 0.7s cubic-bezier(.22,.97,.58,1) both;
  transform-origin:bottom;
  transition:filter 0.15s;
  cursor:pointer;
}}
.bar-seg:first-child{{border-radius:0 0 4px 4px;}}
.bar-seg:last-child{{border-radius:4px 4px 0 0;}}
.bar-seg:first-child:last-child{{border-radius:4px;}}

.bar-total{{
  font-size:11px;font-weight:800;color:#111827;
  margin-bottom:3px;
  animation:slideUp 0.4s ease both;
  text-align:center;white-space:nowrap;
}}
.bar-lbl{{
  font-size:10px;font-weight:700;color:#374151;
  text-align:center;
  margin-top:5px;
  max-width:54px;
  overflow:hidden;
  display:-webkit-box;
  -webkit-line-clamp:2;
  -webkit-box-orient:vertical;
  line-height:1.3;
  animation:fadeIn 0.5s ease both;
}}

.legend{{
  display:flex;gap:14px;flex-wrap:wrap;
  margin-top:14px;padding:0 2px;
  border-top:1px solid #F3F4F6;
  padding-top:10px;
}}
.leg-item{{display:flex;align-items:center;gap:5px;
  font-size:10px;font-weight:600;color:#374151;}}
.leg-dot{{width:10px;height:10px;border-radius:3px;flex-shrink:0;}}
</style></head><body>
<!-- Custom tooltip -->
<div id='tip' style='
  display:none;position:fixed;
  background:#111827;color:#fff;
  font-size:12px;font-weight:700;
  padding:6px 12px;border-radius:8px;
  pointer-events:none;z-index:9999;
  white-space:nowrap;max-width:260px;
  box-shadow:0 4px 12px rgba(0,0,0,0.25);
  line-height:1.5;
'></div>

<script>
  var tip = document.getElementById('tip');
  document.addEventListener('mousemove', function(e){{
    tip.style.left = (e.clientX+12)+'px';
    tip.style.top  = (e.clientY-36)+'px';
  }});
  function showTip(el, txt){{
    tip.innerHTML = txt;
    tip.style.display='block';
  }}
  function hideTip(){{
    tip.style.display='none';
  }}
</script>

<div class='chart-outer'>
<div class='chart-canvas' id='cc'>
  <div class='grid-line' style='bottom:25%;'></div>
  <div class='grid-line' style='bottom:50%;'></div>
  <div class='grid-line' style='bottom:75%;'></div>
"""
                        _seen = []
                        for _bi,(_bname,_btq) in enumerate(_btot.items()):
                            _delay = min(_bi*0.05, 1.5)
                            _bsegs = _bdata[_bdata[bc2]==_bname]
                            _lbl   = str(_bname)

                            _bar_html += f"""
  <div class='branch-group' style='animation-delay:{_delay:.2f}s;'>
    <div class='bar-total' style='animation-delay:{_delay+0.1:.2f}s;'>{int(_btq):,}</div>
    <div class='bars-stack'>"""

                            for _,_sr in _bsegs.sort_values(qc2,ascending=True).iterrows():
                                _sq    = int(_sr[qc2])
                                _sn2   = str(_sr.get(sc2,""))
                                _scol  = _SCOLORS.get(_sn2,"#94A3B8")
                                _sh    = max(int(_sq/_bmax*195),3)
                                _sd    = min(_delay+0.05,1.5)
                                if (_sn2,_scol) not in _seen: _seen.append((_sn2,_scol))
                                _bar_html += f"""
      <div class='bar-seg'
        style='height:{_sh}px;background:{_scol};animation-delay:{_sd:.2f}s;cursor:pointer;'
        onmouseenter="showTip(this,'<b>{_bname}</b><br>{_sn2}: {_sq:,} units')"
        onmouseleave="hideTip()"></div>"""

                            _bar_html += f"""
    </div>
    <div class='bar-lbl'
      style='animation-delay:{_delay+0.15:.2f}s;cursor:default;'
      onmouseenter="showTip(this,'<b>{_bname}</b><br>Total: {int(_btq):,} units')"
      onmouseleave="hideTip()">{_lbl}</div>
  </div>"""

                        _bar_html += "\n</div></div>"

                        # Legend
                        if _seen:
                            _bar_html += "<div class='legend'>"
                            for _sn,_sc3 in _seen:
                                if _sn:
                                    _bar_html += f"<div class='leg-item'><div class='leg-dot' style='background:{_sc3};'></div>{_sn}</div>"
                            _bar_html += "</div>"

                        _bar_html += "</body></html>"
                        _stcomp.html(_bar_html, height=380, scrolling=False)
                b1,b2,b3,b4 = st.columns(4)
                _dl_df = _show_bdf if "_show_bdf" in dir() and not _show_bdf.empty else bdf
                _dl_cols = [c for c in _dl_df.columns if not c.startswith("_")]
                b1.download_button("CSV ↓",
                                   _dl_df[_dl_cols].to_csv(index=False).encode("utf-8-sig"),
                                   dl_name("branch","csv"),
                                   "text/csv", use_container_width=True)
                b2.download_button("Excel ↓",
                                   to_excel(_dl_df[_dl_cols]),
                                   dl_name("branch","xlsx"),
                                   "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                                   use_container_width=True)
                if "_show_bdf" in dir() and _show_bdf is not None and not _show_bdf.empty:
                    _show_cols2 = [c for c in _show_bdf.columns if not c.startswith("_")]
                    b3.download_button(t("Filtered ↓","مفلتر ↓"),
                                       to_excel(_show_bdf[_show_cols2]),
                                       dl_name("filtered_branch","xlsx"),
                                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                                       use_container_width=True)
                    b4.download_button(t("Matrix ↓","مصفوفة ↓"),
                                       to_excel_branch_matrix(_show_bdf[_show_cols2], get_lang()),
                                       dl_name("matrix","xlsx"),
                                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                                       use_container_width=True)

        # TAB: TRANSFERS
        if not _on_season and ht:
            with tabs[ti]:
                ti += 1
                st.markdown(f"<div class='section-tag' style='margin-top:20px;'>{t('Pending Transfers','النقليات المعلقة')}</div>",
                            unsafe_allow_html=True)
                okt = trdf[trdf["_status"]=="OK"] if "_status" in trdf.columns else trdf
                if not okt.empty:
                    k1,k2,k3 = st.columns(3)
                    k1.metric(t("Total","إجمالي"), len(okt))
                    qd = t("Qty","الكمية")
                    if qd in okt.columns: k2.metric(t("Total Qty","إجمالي الكمية"), int(okt[qd].sum()))
                    if sc2 in okt.columns: k3.metric(t("Systems","الأنظمة"), okt[sc2].nunique())
                display_df(trdf, thresh=0, table_key="transfers")
                x1,x2 = st.columns([1,1])
                x1.download_button("CSV ↓", to_csv(trdf), dl_name("transfers","csv"),
                                   "text/csv", use_container_width=True)
                x2.download_button("Excel ↓", to_excel(trdf), dl_name("transfers","xlsx"),
                                   "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                                   use_container_width=True)

        # TAB: REORDER
        if not _on_season and hr:
            with tabs[ti]:
                ti += 1
                CPRI  = t("Priority","الأولوية"); CSUGG = t("Suggest","المقترح")
                st.markdown(f"<div class='section-tag' style='margin-top:20px;'>{t('Reorder Suggestions','اقتراحات إعادة الطلب')}</div>",
                            unsafe_allow_html=True)
                okr = rdf[rdf["_status"]=="OK"] if "_status" in rdf.columns else rdf
                if not okr.empty:
                    crit = okr[okr[CPRI].str.contains("Critical",na=False)].shape[0] if CPRI in okr.columns else 0
                    lo   = okr[okr[CPRI].str.contains("Low",na=False)].shape[0]      if CPRI in okr.columns else 0
                    okn  = okr[okr[CPRI].str.contains("OK",na=False)].shape[0]       if CPRI in okr.columns else 0
                    sg   = int(okr[CSUGG].sum()) if CSUGG in okr.columns else 0
                    r1,r2,r3,r4 = st.columns(4)
                    r1.metric(t("Critical","حرج"), crit)
                    r2.metric(t("Low","منخفض"), lo)
                    r3.metric(t("OK","كافٍ"), okn)
                    r4.metric(t("To Order","للطلب"), sg)
                    if crit+lo>0:
                        st.markdown(
                            f"<div class='warn-banner'>{crit+lo} {t('products need reordering','منتجات تحتاج إعادة طلب')}</div>",
                            unsafe_allow_html=True)
                    sa = st.toggle(t("Show all","عرض الكل"), value=False)
                    dr = (okr if sa else
                          okr[okr[CPRI].str.contains("Critical|Low",na=False)] if CPRI in okr.columns else okr)
                    display_df(dr.reset_index(drop=True), table_key="reorder")
                o1,o2 = st.columns([1,1])
                o1.download_button("CSV ↓", to_csv(rdf), dl_name("reorder","csv"),
                                   "text/csv", use_container_width=True)
                o2.download_button("Excel ↓", to_excel(rdf), dl_name("reorder","xlsx"),
                                   "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                                   use_container_width=True)


    # TAB: SEASON COMPARISON
# ─────────────────────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────────────────────
restore_session()
if not st.session_state.authenticated:
    show_login()
else:
    show_dashboard()
