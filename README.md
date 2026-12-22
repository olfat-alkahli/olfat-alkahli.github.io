# موقع ألفت الكحلي — Olfat Elkohly Portfolio

موقع شخصي ثابت ثنائي اللغة، العربية على `index.html` والإنجليزية على `en.html`، جاهز للنشر على **GitHub Pages**.

## محتوى المستودع

كل الملفات في جذر المستودع:

| الملف | المحتوى |
|---|---|
| `index.html` | الصفحة العربية (الرئيسية) |
| `en.html` | الصفحة الإنجليزية |
| `style.css` | التنسيق |
| `main.js` | الحركة وفلترة الأعمال ونموذج التواصل |
| `olfat.webp` | الصورة الشخصية |
| `hero-*.webp` | خلفيات الواجهة |
| `w03.webp` … `w13.webp` | صور الأعمال |
| `og-image.jpg` | صورة المشاركة |
| `build.py` | **مصدر المحتوى**: النصوص والأعمال والخبرات كلها هنا |
| `sitemap.xml`، `robots.txt`، `favicon.svg` | ملفات محركات البحث والأيقونة |

## النشر على GitHub Pages (مرة واحدة)

1. أنشئ مستودعاً جديداً على GitHub، مثلاً `olfat-portfolio`.
2. ارفع كل محتويات هذا المجلد إلى جذر المستودع. يجب أن يكون `index.html` في الجذر مباشرة.

   ```bash
   cd olfat-portfolio
   git init
   git add .
   git commit -m "Initial portfolio"
   git branch -M main
   git remote add origin https://github.com/USERNAME/olfat-portfolio.git
   git push -u origin main
   ```

3. من المستودع افتح: **Settings ← Pages ← Build and deployment**. اختر **Deploy from a branch**، ثم الفرع `main` والمجلد `/ (root)`، واضغط **Save**.
4. بعد دقيقة أو دقيقتين يظهر الرابط: `https://USERNAME.github.io/olfat-portfolio/`
5. افتح `build.py` وغيّر السطر:

   ```python
   SITE_URL = "https://USERNAME.github.io/olfat-portfolio"
   ```

   ثم شغّل `python3 build.py` وارفع التعديل. هذا السطر يُستخدم في روابط المشاركة وsitemap.

### ربط نطاق خاص (اختياري)

- أضف النطاق في **Settings ← Pages ← Custom domain**. GitHub ينشئ ملف `CNAME` تلقائياً.
- في إعدادات DNS عند مزود النطاق:
  - **نطاق فرعي** مثل `www`: سجل `CNAME` يشير إلى `USERNAME.github.io`.
  - **النطاق الرئيسي**: أربعة سجلات `A` تشير إلى `185.199.108.153` و`185.199.109.153` و`185.199.110.153` و`185.199.111.153`.
- فعّل **Enforce HTTPS** بعد أن يجهز الشهادة.
- غيّر `SITE_URL` في `build.py` إلى النطاق الجديد، وأعد البناء.

## تعديل المحتوى

كل النصوص موجودة في `build.py`:

| المتغير | المحتوى |
|---|---|
| `WORKS` | نماذج الأعمال: الصورة، والتصنيف، والرابط، والعنوان والمصدر بالعربي والإنجليزي |
| `JOBS` | الخبرات |
| `SKILLS_*` و`INTERESTS_*` | المهارات والاهتمامات |
| `EDU` | التعليم والدورات والعضويات |
| `T["ar"]` و`T["en"]` | نصوص الواجهة لكل لغة |

**لإضافة عمل جديد:**

1. ضع صورته في جذر المستودع بصيغة webp (مثل `w14.webp`)، ويُفضّل عرض 900px.
2. أضف سطراً في `WORKS`.
3. شغّل:

   ```bash
   python3 build.py
   git add . && git commit -m "Add work" && git push
   ```

الموقع يتحدث تلقائياً خلال دقيقة.

## نموذج التواصل

يعمل عبر **FormSubmit** (مجاني) ويرسل إلى `Olfat9462@gmail.com`.

**مهم:** أول رسالة ترسلها من الموقع يتبعها بريد تفعيل من FormSubmit، ويجب الضغط على **Activate**. قبل التفعيل لن تصل الرسائل.

## الاختبار محلياً

```bash
python3 -m http.server 8000
# افتح http://localhost:8000/ و http://localhost:8000/en.html
```
