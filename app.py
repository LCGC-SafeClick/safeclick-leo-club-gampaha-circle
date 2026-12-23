import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="SAFE CLICK", page_icon="🛡️", layout="wide")

st.markdown("""
<style>
.main{background-color:#f4f8ff;}
.hero{background:linear-gradient(135deg,#0f2a5c,#0077b6,#00b4d8);
padding:35px;border-radius:22px;color:white;text-align:center;}
.card{background:white;padding:20px;border-radius:18px;
box-shadow:0 4px 14px rgba(0,0,0,.08);margin-bottom:16px;}
.rule-card{background:white;padding:12px;border-radius:14px;
box-shadow:0 4px 14px rgba(0,0,0,.08);margin-bottom:12px;
height:145px;overflow:hidden;}
</style>
""", unsafe_allow_html=True)

CERT = "Sri Lanka CERT:\nHotline: 101\nLandline: 0112 691692\nReport: cert.gov.lk/report_incident"

IMAGES={
"home":"https://images.unsplash.com/photo-1563986768609-322da13575f3?w=1200",
"phone":"https://images.unsplash.com/photo-1512941937669-90a1b58e7e9c?w=900",
"bank":"https://images.unsplash.com/photo-1554224155-6726b3ff858f?w=900",
"job":"https://images.unsplash.com/photo-1521737604893-d14cc237f11d?w=900",
"parcel":"https://images.unsplash.com/photo-1587293852726-70cdb56c2866?w=900",
"money":"https://images.unsplash.com/photo-1554224154-26032ffc0d07?w=900",
"virus":"https://images.unsplash.com/photo-1563013544-824ae1b704d3?w=900",
"social":"https://images.unsplash.com/photo-1611162617213-7d7a39e9b1d7?w=900",
"friend":"https://images.unsplash.com/photo-1529156069898-49953e39b3ac?w=900"}

questions=[
{"short":"Q1 Online Shopping","title":"Cheap Phone Seller","img":"phone",
"correct":"Reviews and customer experiences available outside the seller's own page.",
"story":"A popular phone is much cheaper than other shops in Sri Lanka. Facebook page has many followers, but asks bank transfer before delivery.",
"flags":["Price too good to be true","Pay before delivery","Only good comments on own page","No shop address in Sri Lanka"],
"advice":"Followers and comments can be fake. Check reviews outside page, like Google, Ikman, Daraz reviews.",
"do":"Check outside reviews, use cash on delivery, keep screenshots.",
"dont":"Do not transfer money only because price is low.",
"steps":["Stop and do not pay quickly.","Search seller name, phone number and bank account on Google/Facebook.","Ask shop address and cash on delivery.","Check reviews outside their page.","If price is much lower than market, treat as danger."],
"if_happened":"Already paid? Save chats and receipts, call bank immediately, report page. Do not pay extra for delivery or refund fee.",
"inform":["Your bank immediately if you paid - use number on your bank card (BOC, People's Bank, Commercial Bank, HNB, Sampath, etc.)","Consumer Affairs Authority (CAA) - Hotline: 1977",CERT,"Nearest police station / Police emergency: 119"]},
{"short":"Q2 Fake Job","title":"Fake Job Offer on WhatsApp","img":"job",
"correct":"Search for the company and compare the offer with its published vacancies.",
"story":"WhatsApp job offer from company you never applied to. High salary, but pay registration fee first. Foreign job scams are also common in Sri Lanka.",
"flags":["Job without applying","Registration fee","Only WhatsApp contact","Salary too high"],
"advice":"Real companies pay you. You do not pay them to get a job.",
"do":"Check official website and published vacancies.",
"dont":"Do not pay fee or send NIC/bank details.",
"steps":["Do not pay registration/training fee.","Search company on Google.","Compare with official vacancies.","Ask official email, not only WhatsApp.","Never send NIC, passport, bank details or OTP."],
"if_happened":"Already paid/sent documents? Save chats, call bank if money sent, report number, watch for misuse of NIC details.",
"inform":["WhatsApp - report and block the number","Company whose name was used - call number from official website",CERT,"If foreign job: Sri Lanka Bureau of Foreign Employment (SLBFE) - 1989"]},
{"short":"Q3 Bank / OTP","title":"Bank OTP Call","img":"bank",
"correct":"End the call and contact the bank using a number from its official website or my bank card.",
"story":"Caller says they are from BOC / People's Bank / your bank and asks OTP to stop a problem.",
"flags":["Asking OTP/PIN","Fear and urgency","Do not cut call"],
"advice":"OTP is like your signature. Sri Lankan banks will never ask OTP by phone.",
"do":"Cut call, call bank using number on card.",
"dont":"Never share OTP, PIN, CVV or password.",
"steps":["Cut call immediately.","Do not share OTP/PIN/password.","Call bank yourself from card number.","Ask bank if real problem exists.","Block and report scam number."],
"if_happened":"Shared OTP? Call bank NOW, freeze account/card, change online banking password, check transactions.",
"inform":["Your bank immediately - use number on your bank card, ask to freeze account/card","Central Bank of Sri Lanka - Hotline: 1935",CERT,"Nearest police station / Police emergency: 119"]},
{"short":"Q4 Parcel Scam","title":"Parcel Delivery Fee Message","img":"parcel",
"correct":"Check the parcel status through the delivery company's official website or contact details.",
"story":"SMS says parcel cannot be delivered until you pay small fee through link. Fake messages use names like Sri Lanka Post, Daraz, courier companies.",
"flags":["Payment link","You ordered nothing","Wrong link spelling","Urgent warning"],
"advice":"Fee is small, real target is card details.",
"do":"Check tracking on official courier / Sri Lanka Post website yourself.",
"dont":"Do not click SMS link or enter card details.",
"steps":["Do not click link.","Think if you really ordered parcel.","Go to official courier website yourself.","Call courier hotline from official site.","Delete and report message."],
"if_happened":"Entered card details? Call bank, block card, change passwords, check transactions immediately.",
"inform":["Your bank immediately if card details entered","Courier company / Sri Lanka Post - official hotline from website, not SMS link",CERT]},
{"short":"Q5 Investment Scam","title":"Guaranteed High Returns","img":"money",
"correct":"Whether the company is registered with the relevant financial authorities and its activities can be independently verified.",
"story":"Ad promises guaranteed high profit in few days if you invest online. Pyramid and online investment scams target Sri Lankans on Facebook/TikTok/Telegram.",
"flags":["Guaranteed profit","Profit in few days","No risk","Invest today pressure"],
"advice":"Real investments have risk. Guaranteed high profit is scam sign.",
"do":"Check if company is registered with Central Bank / SEC Sri Lanka.",
"dont":"Do not trust profit screenshots from others.",
"steps":["Stop if profit guaranteed.","Check registration with Central Bank of Sri Lanka.","Search company name + scam.","Ask bank/trusted person.","Never invest borrowed money or all savings."],
"if_happened":"Already invested? Do not invest more to withdraw. Save proof, call bank, report company, warn friends.",
"inform":["Your bank immediately if money sent","Central Bank of Sri Lanka - Hotline: 1935 / 011 2477504",CERT,"Nearest police station / Police emergency: 119"]},
{"short":"Q6 Virus Pop-up","title":"Virus Pop-up Warning","img":"virus",
"correct":"Close the pop-up and run a scan using the security software already installed on my device.",
"story":"Pop-up says device infected and tells you to call number immediately. Sometimes fake Dialog/Mobitel or phone brand warnings appear.",
"flags":["Countdown warning","Phone number in pop-up","Install app request","Remote access request"],
"advice":"Website cannot properly scan your phone. This is fake warning.",
"do":"Close pop-up, scan with your own antivirus.",
"dont":"Do not call number or install apps from pop-up.",
"steps":["Do not call pop-up number.","Close tab/browser, restart if stuck.","Scan with installed antivirus.","Update device and browser.","Do not install apps or give remote access."],
"if_happened":"Installed app/called? Uninstall app, disconnect internet, change passwords from safe device, scan device, call bank if paid.",
"inform":[CERT,"Your bank if you paid money or gave card details"]},
{"short":"Q7 Account Verify","title":"Account Suspension Message","img":"social",
"correct":"Check my account notifications to see whether a similar warning appears there.",
"story":"Message says Facebook/Instagram/TikTok account will be suspended in 24 hours unless you verify through link.",
"flags":["24 hours deadline","Verification link","Unknown sender","Fake login page"],
"advice":"This steals password, then scammers ask your friends for money in Sinhala/English.",
"do":"Open app yourself, check notifications, turn on two-factor authentication.",
"dont":"Do not login through message links.",
"steps":["Do not click verification link.","Open app yourself.","Check notifications/settings inside app.","Turn on two-factor authentication.","Use strong different password."],
"if_happened":"Entered password? Change password now, turn on two-factor, logout all devices, check email/phone, warn friends.",
"inform":[CERT,"Facebook/Instagram/TikTok Help Centre in the app","Your friends and family - warn them by call"]},
{"short":"Q8 Friend Impersonation","title":"Friend Asking Emergency Money","img":"friend",
"correct":"Call my friend using their usual phone number to confirm the request.",
"story":"Friend asks urgent money to bank account through WhatsApp/Facebook. It feels unusual.",
"flags":["Urgent money","New bank account","Cannot talk on call","Different message style"],
"advice":"Account may be hacked or fake. Voice call to usual Sri Lankan number can save money.",
"do":"Call usual number and confirm by voice.",
"dont":"Do not send money only based on chat.",
"steps":["Do not send money from chat only.","Call friend on usual number.","Ask question only real friend knows.","Check bank account name.","If cannot talk, red flag."],
"if_happened":"Sent money? Call bank immediately with details/time, save chats, report account, inform real friend another way.",
"inform":["Your real friend - call usual Sri Lankan mobile number","Your bank immediately if money sent",CERT,"Nearest police station / Police emergency: 119"]},
]

@st.cache_data
def load_data():
    for name in ["data.xlsx","safeclick.xlsx"]:
        if os.path.exists(name):
            xls=pd.ExcelFile(name); break
    else:
        return None
    for s in xls.sheet_names:
        if s.strip().lower()=="final data set":
            return pd.read_excel(xls,sheet_name=s).dropna(how="all")
    return None

st.sidebar.title("🛡️ SAFE CLICK")
st.sidebar.write("Think Before You Click")
page=st.sidebar.radio("Go to page",["🏠 Home","📊 Our Findings","🔍 Scam Guide","🧠 Test Yourself"])
# CLUB LOGO - navigation bar down
st.sidebar.divider()
if os.path.exists("club.png"):
    st.sidebar.image("club.png",width=160)
st.sidebar.caption("SAFE CLICK - Think Before You Click")

# LEO LOGO - top right corner every page
if os.path.exists("leo.png"):
    c1,c2=st.columns([5,1])
    with c2:
        st.image("leo.png",width=100)

try:
    df=load_data()
except Exception as e:
    st.error(f"Dataset could not be loaded: {e}")
    st.info("Close Excel and run again. Keep data.xlsx in same folder.")
    df=None

if df is None:
    st.warning("data.xlsx not found in project folder.")
    total,res,average_score=0,pd.DataFrame(),0
else:
    total=len(df)
    scenario_cols=df.columns[4:12]
    clean=lambda x:str(x).strip().lower().replace("’","'")
    rows=[]
    for col,q in zip(scenario_cols,questions):
        correct=int((df[col].apply(clean)==clean(q["correct"])).sum())
        rows.append({"Question":q["short"],"Title":q["title"],"Correct":correct,
                     "Wrong / Risky":total-correct,
                     "Correct %":round(correct/total*100,1) if total else 0})
    res=pd.DataFrame(rows)
    df["Score_out_of_8"]=df.apply(lambda row:sum(1 for col,q in zip(scenario_cols,questions) if clean(row[col])==clean(q["correct"])),axis=1)
    average_score=df["Score_out_of_8"].mean() if total else 0

if page=="🏠 Home":
    st.markdown('<div class="hero"><h1 style="color:white;">🛡️ SAFE CLICK</h1><h3 style="color:white;">Stop. Check. Then Click.</h3><p>Online safety for Sri Lanka. Learn scams, what our survey found, and what to do if you face them.</p></div>',unsafe_allow_html=True)
    st.write("**SAFE CLICK** is an online safety awareness initiative by the **Leo Club of Gampaha Circle**.")
    st.image(IMAGES["home"],use_container_width=True)
    st.header("Why this matters in Sri Lanka")
    st.write("Scammers use Facebook, WhatsApp, TikTok, SMS and bank calls in Sinhala and English. They hack our **fear, urgency, greed and trust**.")
    cols=st.columns(4)
    for col,(icon,text) in zip(cols,[("😨","Fear"),("⏰","Urgency"),("💰","Greed"),("❤️","Trust")]):
        col.markdown(f'<div class="card"><h2>{icon}</h2><h3>{text}</h3></div>',unsafe_allow_html=True)

elif page=="📊 Our Findings":
    st.title("📊 What We Found")
    if total==0: st.stop()
    c1,c2,c3,c4=st.columns(4)
    c1.metric("People Surveyed",total)
    c2.metric("Average Score",f"{average_score:.1f} / 8")
    c3.metric("Average Safe Answers",f"{res['Correct %'].mean():.1f}%")
    c4.metric("Scam Types Studied","8")
    weakest=res.loc[res["Correct %"].idxmin()]; strongest=res.loc[res["Correct %"].idxmax()]
    st.success(f"✅ Strongest: **{strongest['Title']}** - {strongest['Correct %']}% safe")
    st.error(f"⚠️ Weakest: **{weakest['Title']}** - only {weakest['Correct %']}% safe")
    fig=px.bar(res,x="Question",y="Correct %",text="Correct %",color="Correct %",
               color_continuous_scale="RdYlGn",range_y=[0,100],
               title="Percentage Who Chose the Safest Answer")
    fig.update_traces(texttemplate="%{text}%",textposition="outside")
    st.plotly_chart(fig,use_container_width=True)
    melted=res.melt(id_vars="Question",value_vars=["Correct","Wrong / Risky"],var_name="Answer",value_name="People")
    st.plotly_chart(px.bar(melted,x="Question",y="People",color="Answer",barmode="stack",title="Correct vs Risky Answers"),use_container_width=True)
    st.dataframe(res.sort_values("Correct %"),use_container_width=True)
    st.info("Focus awareness first on lowest 3 areas.")
    st.header("Score Distribution (Out of 8)")
    score_counts=df["Score_out_of_8"].value_counts().reindex(range(9),fill_value=0).reset_index()
    score_counts.columns=["Score","People"]
    fig2=px.bar(score_counts,x="Score",y="People",text="People",title="How Many People Got Each Score Out of 8")
    fig2.update_xaxes(dtick=1); fig2.update_traces(textposition="outside")
    st.plotly_chart(fig2,use_container_width=True)
    st.success("Share with family and friends. Awareness is protection.")

elif page=="🔍 Scam Guide":
    st.subheader("🔍 Scam Guide: What To Do")
    with st.expander("🚨 Golden Rules For Every Scam", expanded=True):
        rules=[("1. STOP ⏸️","Wait 5 minutes."),
               ("2. CHECK 🔎","Verify from official website, app or usual number."),
               ("3. NEVER SHARE 🔐","OTP, PIN, password, CVV only for you."),
               ("4. CHECK LINK 🔗","Fake sites copy logo, not real address."),
               ("5. CALL, DON'T CHAT 📞","Confirm money by voice call."),
               ("6. PROTECT 🛡️","Strong password + two-factor authentication."),
               ("7. REPORT","Sri Lanka CERT:<br>Hotline: 101<br>Landline: 0112 691692<br>Report: cert.gov.lk/report_incident"),
               ("8. TELL OTHERS 👨‍👩‍👧","Warn family and friends.")]
        for row in range(2):
            cols=st.columns(4)
            for col_idx in range(4):
                title,text=rules[row*4+col_idx]
                cols[col_idx].markdown(f'<div class="rule-card"><b>{title}</b><br><small>{text}</small></div>',unsafe_allow_html=True)

    options=[q["short"]+" - "+q["title"] for q in questions]
    selected=st.selectbox("Choose a scam question",options)
    i=options.index(selected); q=questions[i]
    c_img,c_info=st.columns([1,2])
    with c_img:
        st.image(IMAGES[q["img"]],width=320)
    with c_info:
        st.subheader(q["short"]+" - "+q["title"])
        if total: st.metric("Answered safely",f"{res.iloc[i]['Correct %']}%")
        st.write("**Situation:**",q["story"])
        st.info(q["advice"])
    c1,c2=st.columns(2)
    with c1:
        st.markdown("**🚩 Red Flags**")
        for f in q["flags"]: st.write("•",f)
    with c2:
        st.markdown("**✅ Safe Action**")
        st.success("DO: "+q["do"])
        st.error("DON'T: "+q["dont"])
    st.write("**Safest answer:**",q["correct"])
    st.markdown("**🧭 Step by Step**")
    for n,step in enumerate(q["steps"],1):
        st.write(f"{n}. {step}")
    st.markdown("**🚨 If This Already Happened**")
    st.error(q["if_happened"])
    st.markdown("**📞 Who To Inform**")
    for person in q["inform"]:
        st.markdown("- " + person.replace("\n", "  \n&nbsp;&nbsp;&nbsp;&nbsp;"))
    st.success("You are not foolish. Anyone can be targeted. Acting fast is important.")

elif page=="🧠 Test Yourself":
    st.title("🧠 Test Yourself")
    score=0
    for i,q in enumerate(questions):
        st.subheader(q["title"]); st.write(q["story"])
        answer=st.radio("Safest action?",["Act quickly before time runs out",q["correct"],"Trust sender and ask more details"],key=f"quiz{i}",index=None)
        if answer==q["correct"]:
            score+=1; st.success("Correct. "+q["advice"])
        elif answer is not None:
            st.error("Risky. Safest: "+q["correct"])
    st.metric("Your Score",f"{score} / 8")
    if score==8: st.balloons(); st.success("Excellent, SAFE CLICK hero!")
    elif score>=5: st.info("Good. Check Scam Guide for missed ones.")
    else: st.warning("Read Scam Guide and try again.")