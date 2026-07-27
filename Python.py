import webview

# التأكد من توجيه النافذة إلى ملف index.html واسم SlaxStrap
if __name__ == '__main__':
    api = API() # الكائن الخاص بالدوال التي أنشأتها للواجهة
    
    window = webview.create_window(
        title="SlaxStrap",
        url="index.html",
        width=960,
        height=620,
        resizable=True,
        frameless=True, # نافذة بدون إطار ويندوز التقليدي
        easy_drag=False,
        js_api=api,
        min_size=(850, 550)
    )
    
    webview.start(debug=False)
