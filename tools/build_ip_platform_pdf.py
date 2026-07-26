from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    KeepTogether, ListFlowable, ListItem
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon
from reportlab.graphics import renderPDF
from pathlib import Path

OUT = Path('output/Nen_tang_quan_tri_tai_san_tri_tue_cap_tinh.pdf')
OUT.parent.mkdir(parents=True, exist_ok=True)

REG = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
ITALIC = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf'
pdfmetrics.registerFont(TTFont('DejaVu', REG))
pdfmetrics.registerFont(TTFont('DejaVu-Bold', BOLD))
pdfmetrics.registerFont(TTFont('DejaVu-Italic', ITALIC))

NAVY = colors.HexColor('#153A5B')
TEAL = colors.HexColor('#168A8A')
LIGHT_BLUE = colors.HexColor('#EAF3F8')
LIGHT_TEAL = colors.HexColor('#E9F6F5')
LIGHT_GRAY = colors.HexColor('#F4F6F8')
ORANGE = colors.HexColor('#D97706')
RED = colors.HexColor('#B42318')
DARK = colors.HexColor('#1F2937')
MID = colors.HexColor('#4B5563')

PAGE_W, PAGE_H = A4
MARGIN = 18 * mm

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='VNBody', parent=styles['BodyText'], fontName='DejaVu', fontSize=9.4, leading=14, textColor=DARK, spaceAfter=5))
styles.add(ParagraphStyle(name='VNBodySmall', parent=styles['BodyText'], fontName='DejaVu', fontSize=8.2, leading=11.5, textColor=DARK, spaceAfter=3))
styles.add(ParagraphStyle(name='TitleMain', parent=styles['Title'], fontName='DejaVu-Bold', fontSize=25, leading=31, textColor=NAVY, alignment=TA_CENTER, spaceAfter=5))
styles.add(ParagraphStyle(name='TitleTeal', parent=styles['Title'], fontName='DejaVu-Bold', fontSize=25, leading=31, textColor=TEAL, alignment=TA_CENTER, spaceAfter=12))
styles.add(ParagraphStyle(name='Subtitle', parent=styles['Normal'], fontName='DejaVu', fontSize=13, leading=18, textColor=DARK, alignment=TA_CENTER))
styles.add(ParagraphStyle(name='H1VN', parent=styles['Heading1'], fontName='DejaVu-Bold', fontSize=15.5, leading=20, textColor=NAVY, spaceBefore=7, spaceAfter=7))
styles.add(ParagraphStyle(name='H2VN', parent=styles['Heading2'], fontName='DejaVu-Bold', fontSize=11.5, leading=15, textColor=TEAL, spaceBefore=5, spaceAfter=4))
styles.add(ParagraphStyle(name='Callout', parent=styles['BodyText'], fontName='DejaVu', fontSize=9.5, leading=14, textColor=DARK, leftIndent=5, rightIndent=5, spaceAfter=0))
styles.add(ParagraphStyle(name='TableHead', parent=styles['BodyText'], fontName='DejaVu-Bold', fontSize=8, leading=10, textColor=colors.white, alignment=TA_CENTER))
styles.add(ParagraphStyle(name='TableBody', parent=styles['BodyText'], fontName='DejaVu', fontSize=7.6, leading=10, textColor=DARK))
styles.add(ParagraphStyle(name='TableBodyBold', parent=styles['BodyText'], fontName='DejaVu-Bold', fontSize=7.6, leading=10, textColor=NAVY))
styles.add(ParagraphStyle(name='Quote', parent=styles['BodyText'], fontName='DejaVu-Bold', fontSize=10.2, leading=15, textColor=NAVY, alignment=TA_LEFT))


def P(text, style='VNBody'):
    return Paragraph(text, styles[style])


def bullets(items, level=0, small=False):
    st = styles['VNBodySmall' if small else 'VNBody']
    return ListFlowable(
        [ListItem(Paragraph(x, st), leftIndent=12) for x in items],
        bulletType='bullet',
        start='circle',
        leftIndent=18 + level * 10,
        bulletFontName='DejaVu',
        bulletFontSize=6,
        spaceAfter=5,
    )


def numbered(items):
    return ListFlowable(
        [ListItem(Paragraph(x, styles['VNBody']), leftIndent=14) for x in items],
        bulletType='1',
        leftIndent=20,
        bulletFontName='DejaVu-Bold',
        bulletFontSize=8.5,
        spaceAfter=5,
    )


def callout(text, color=LIGHT_TEAL, border=TEAL):
    t = Table([[P(text, 'Callout')]], colWidths=[PAGE_W - 2 * MARGIN - 8 * mm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), color),
        ('BOX', (0, 0), (-1, -1), 0.8, border),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
        ('RIGHTPADDING', (0, 0), (-1, -1), 7),
        ('TOPPADDING', (0, 0), (-1, -1), 7),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
    ]))
    return t


def arrow(d, x1, y1, x2, y2, color=TEAL):
    d.add(Line(x1, y1, x2, y2, strokeColor=color, strokeWidth=1.5))
    if x2 >= x1:
        d.add(Polygon(points=[x2, y2, x2-5, y2+3, x2-5, y2-3], fillColor=color, strokeColor=color))
    else:
        d.add(Polygon(points=[x2, y2, x2+5, y2+3, x2+5, y2-3], fillColor=color, strokeColor=color))


def flow_diagram():
    d = Drawing(480, 95)
    labels = ['NGUỒN\nDỮ LIỆU','TIẾP NHẬN\nTẠM','CHUẨN\nHÓA','ĐỐI SÁNH\nTRÙNG','XÁC MINH\nPHÊ DUYỆT','DỮ LIỆU\nCHÍNH','CÔNG KHAI /\nDASHBOARD']
    xs = [0, 70, 140, 210, 280, 350, 420]
    widths = [55,55,55,55,55,55,60]
    for i,(x,w,label) in enumerate(zip(xs,widths,labels)):
        fill = LIGHT_BLUE if i % 2 == 0 else LIGHT_TEAL
        stroke = NAVY if i % 2 == 0 else TEAL
        d.add(Rect(x, 32, w, 38, rx=5, ry=5, fillColor=fill, strokeColor=stroke, strokeWidth=1.1))
        parts = label.split('\n')
        d.add(String(x+w/2, 54, parts[0], fontName='DejaVu-Bold', fontSize=7, fillColor=stroke, textAnchor='middle'))
        if len(parts)>1:
            d.add(String(x+w/2, 43, parts[1], fontName='DejaVu-Bold', fontSize=7, fillColor=stroke, textAnchor='middle'))
        if i < len(xs)-1:
            arrow(d, x+w, 51, xs[i+1]-4, 51)
    return d


def five_axis_diagram():
    d = Drawing(300, 245)
    labels = [
        ('1. CHỦ THỂ', 95, 205, NAVY, LIGHT_BLUE),
        ('2. TÀI SẢN TRÍ TUỆ', 75, 160, TEAL, LIGHT_TEAL),
        ('3. ĐƠN – VĂN BẰNG – QUYỀN', 55, 115, NAVY, LIGHT_BLUE),
        ('4. KHAI THÁC – HỖ TRỢ – RỦI RO', 35, 70, TEAL, LIGHT_TEAL),
        ('5. KHÔNG GIAN ĐỊA LÝ', 75, 25, NAVY, LIGHT_BLUE),
    ]
    for idx,(lab,x,y,stroke,fill) in enumerate(labels):
        w = 150 if idx in (0,4) else (190 if idx==1 else (230 if idx==2 else 270))
        d.add(Rect(x,y,w,28,rx=6,ry=6,fillColor=fill,strokeColor=stroke,strokeWidth=1.2))
        d.add(String(x+w/2,y+10,lab,fontName='DejaVu-Bold',fontSize=8,fillColor=stroke,textAnchor='middle'))
        if idx < len(labels)-1:
            d.add(Line(150,y,150,labels[idx+1][2]+28,strokeColor=MID,strokeWidth=1))
            d.add(Polygon(points=[150,labels[idx+1][2]+28,147,labels[idx+1][2]+34,153,labels[idx+1][2]+34],fillColor=MID,strokeColor=MID))
    return d


def header_footer(canvas, doc):
    canvas.saveState()
    if doc.page > 1:
        canvas.setFont('DejaVu-Bold', 7.5)
        canvas.setFillColor(NAVY)
        canvas.drawString(MARGIN, PAGE_H - 11*mm, 'NỀN TẢNG QUẢN TRỊ TÀI SẢN TRÍ TUỆ CẤP TỈNH')
        canvas.setFont('DejaVu', 7)
        canvas.setFillColor(MID)
        canvas.drawRightString(PAGE_W-MARGIN, PAGE_H - 11*mm, 'Tài liệu làm việc với nhà thầu')
        canvas.setStrokeColor(colors.HexColor('#D5DEE5'))
        canvas.line(MARGIN, PAGE_H-13*mm, PAGE_W-MARGIN, PAGE_H-13*mm)
    canvas.setFont('DejaVu', 7.5)
    canvas.setFillColor(MID)
    canvas.drawCentredString(PAGE_W/2, 10*mm, str(doc.page))
    canvas.restoreState()

story = []

# Cover
story += [Spacer(1, 28*mm), P('NỀN TẢNG QUẢN TRỊ', 'TitleMain'), P('TÀI SẢN TRÍ TUỆ CẤP TỈNH', 'TitleTeal'), P('Bản diễn giải dễ hiểu phục vụ làm việc với đơn vị phát triển phần mềm', 'Subtitle'), Spacer(1, 14*mm), five_axis_diagram(), Spacer(1, 12*mm), callout('<b>Mục tiêu:</b> quản lý toàn bộ vòng đời tài sản trí tuệ, dữ liệu pháp lý, khai thác, rủi ro, bản đồ và hỗ trợ ra quyết định.', LIGHT_BLUE, NAVY), Spacer(1, 24*mm), P('Tháng 7 năm 2026', 'Subtitle'), PageBreak()]

# 1
story += [P('1. Hiểu đơn giản: nền tảng này là gì?', 'H1VN')]
story += [P('Có thể hình dung đây là một <b>trung tâm dữ liệu và điều hành tài sản trí tuệ của tỉnh</b>. Hệ thống không chỉ dùng để lưu hồ sơ đơn, văn bằng, quyết định hoặc file PDF, mà phải giúp cơ quan quản lý trả lời được các câu hỏi thực tế:')]
story += [bullets([
    'Tỉnh đang có những tài sản trí tuệ nào?',
    'Tài sản thuộc về ai, do ai quản lý hoặc ai đang được quyền sử dụng?',
    'Tài sản đang ở giai đoạn tiềm năng, đang nộp đơn, đã được cấp, còn hiệu lực hay đã chấm dứt?',
    'Tài sản nào đã được li-xăng, chuyển nhượng, định giá, góp vốn hoặc thương mại hóa?',
    'Văn bằng, quyền sử dụng, kỳ kiểm tra hoặc hồ sơ nào sắp đến hạn?',
    'Tài sản, vùng nguyên liệu, vùng sản xuất và cơ sở sản xuất nằm ở đâu trên bản đồ?',
    'Dữ liệu nào được công khai, dữ liệu nào chỉ dùng nội bộ hoặc phải bảo mật?',
    'Chủ thể nào đang cần hỗ trợ về đăng ký, khai thác hoặc bảo vệ quyền?'
])]
story += [callout('<b>Phần mềm quản lý hồ sơ</b> chủ yếu giúp nhập, lưu, tìm kiếm và chuyển trạng thái hồ sơ. <b>Nền tảng quản trị tài sản trí tuệ</b> quản lý toàn bộ vòng đời, quan hệ giữa các chủ thể, sự kiện pháp lý, hoạt động khai thác, GIS, cảnh báo, rủi ro và dữ liệu phục vụ quyết định quản lý.')]
story += [P('Ví dụ dễ hình dung', 'H2VN'), P('Với một chỉ dẫn địa lý, phần mềm hồ sơ đơn giản chỉ có thể lưu tên tài sản, số văn bằng, ngày cấp và file quyết định. Nền tảng quản trị phải quản lý thêm:')]
story += [bullets([
    'Chủ sở hữu hoặc cơ quan có quyền quản lý.',
    'Tổ chức trực tiếp quản lý và tổ chức kiểm soát chất lượng.',
    'Quy chế quản lý, quy chế sử dụng và lịch sử các phiên bản quy chế.',
    'Vùng địa lý được bảo hộ, vùng sản xuất, vùng nguyên liệu và cơ sở sản xuất.',
    'Danh sách các đơn vị được cấp quyền sử dụng, thời hạn và sản phẩm được phép sử dụng.',
    'Kết quả kiểm tra định kỳ, vi phạm, yêu cầu khắc phục, tạm đình chỉ hoặc thu hồi.',
    'Hoạt động quảng bá, phát triển thị trường và kết quả khai thác.',
    'Lịch sử thay đổi thông tin sau sắp xếp đơn vị hành chính.'
])]

# 2
story += [P('2. Hai nhóm tài sản phải được quản lý theo hai cách khác nhau', 'H1VN'), P('2.1. Nhóm 1 — Tài sản trí tuệ cộng đồng', 'H2VN')]
story += [P('Bao gồm chủ yếu: chỉ dẫn địa lý, nhãn hiệu chứng nhận, nhãn hiệu tập thể và tài sản địa phương khác do cơ quan nhà nước hoặc tổ chức được giao quản lý.')]
story += [P('Nhóm này phải được quản lý <b>đầy đủ, liên tục và có trách nhiệm rõ ràng</b> trong toàn bộ vòng đời. Các lớp thông tin cần có gồm:')]
story += [numbered([
    'Hồ sơ pháp lý: hồ sơ đơn, quyết định cấp, văn bằng, hiệu lực, sửa đổi, gia hạn và chứng cứ.',
    'Hồ sơ quản trị: chủ sở hữu, tổ chức quản lý, quy chế, tiêu chí chất lượng và quy trình kiểm soát.',
    'Hồ sơ không gian: khu vực địa lý, vùng sản xuất, vùng nguyên liệu và địa giới lịch sử.',
    'Hồ sơ cấp quyền: đơn vị xin cấp quyền, quyết định, ngày cấp, ngày hết hạn, trạng thái sử dụng.',
    'Hồ sơ kiểm tra: kế hoạch kiểm tra, kết quả, vi phạm, khắc phục, đình chỉ và thu hồi.',
    'Hồ sơ khai thác: quảng bá, phát triển thị trường, sản phẩm lưu thông và kết quả kinh tế nếu được thu thập.'
])]
story += [P('2.2. Nhóm 2 — Tài sản của tổ chức, cá nhân ngoài Nhà nước', 'H2VN')]
story += [P('Chủ thể có thể là cá nhân, doanh nghiệp, HTX, viện, trường, hội, hiệp hội hoặc tổ chức KH&CN. Loại tài sản gồm nhãn hiệu, sáng chế, giải pháp hữu ích, kiểu dáng công nghiệp, quyền tác giả, giống cây trồng và các đối tượng khác.')]
story += [P('Mục tiêu quản lý của Nhà nước là nắm thông tin tổng quan để thống kê, báo cáo, phân tích hiện trạng, xác định nhu cầu hỗ trợ, theo dõi xác lập quyền và năng lực thương mại hóa.')]
story += [bullets([
    'Chủ thể, loại tài sản, tên tài sản, lĩnh vực, sản phẩm hoặc công nghệ liên quan.',
    'Trạng thái: tiềm năng, đang tra cứu, chuẩn bị hồ sơ, đã nộp đơn, đang thẩm định, đã cấp, còn hiệu lực hoặc hết hiệu lực.',
    'Số đơn, ngày nộp, số văn bằng và thời hạn hiệu lực nếu có.',
    'Chủ đơn, chủ sở hữu, tác giả hoặc nhà sáng chế.',
    'Hiện trạng sử dụng, khả năng thương mại hóa và nhu cầu hỗ trợ.',
    'Nguồn hình thành: chương trình Nhà nước hỗ trợ hoặc nguồn tự chủ.',
    'Nguồn dữ liệu và trạng thái xác minh.'
])]
story += [callout('<b>Lưu ý:</b> Không nên yêu cầu doanh nghiệp cung cấp toàn bộ bí mật kỹ thuật, bí mật kinh doanh hoặc chi tiết hợp đồng thương mại nếu không có căn cứ và nhu cầu quản lý rõ ràng.', colors.HexColor('#FDECEC'), RED)]

# 3
story += [P('3. Mô hình 5 trục dữ liệu', 'H1VN'), five_axis_diagram()]
story += [bullets([
    '<b>Chủ thể:</b> cá nhân, doanh nghiệp, HTX, cơ quan nhà nước, hội, hiệp hội, viện, trường, tác giả, nhà sáng chế và tổ chức quản lý.',
    '<b>Tài sản:</b> mỗi tài sản có loại hình pháp lý, tên, mô tả, sản phẩm liên quan và trạng thái vòng đời.',
    '<b>Quyền:</b> đơn đăng ký, văn bằng, phạm vi bảo hộ và từng sự kiện pháp lý như sửa đổi, gia hạn, chuyển nhượng hoặc chấm dứt.',
    '<b>Khai thác và rủi ro:</b> cấp quyền sử dụng, li-xăng, định giá, góp vốn, thương mại hóa, kiểm tra, vi phạm và cảnh báo.',
    '<b>Địa lý:</b> địa chỉ chủ thể, vùng chỉ dẫn địa lý, vùng nguyên liệu, vùng sản xuất, cơ sở sản xuất và địa giới lịch sử.'
])]
story += [callout('Một tài sản có thể có nhiều chủ sở hữu, nhiều đơn, nhiều văn bằng, nhiều người sử dụng và nhiều vùng liên quan. Vì vậy hệ thống phải hỗ trợ quan hệ nhiều–nhiều; không được nhập danh sách chủ sở hữu hoặc đơn vị sử dụng vào một ô văn bản.', LIGHT_BLUE, NAVY)]

# 4 modules table
story += [P('4. Các phân hệ nghiệp vụ tối thiểu', 'H1VN')]
modules = [
('M01','Dữ liệu chủ và địa giới','Cơ quan, tổ chức, doanh nghiệp, HTX, cá nhân, mã số thuế, địa chỉ, đơn vị hành chính hiện hành và lịch sử.'),
('M02','Khảo sát và đánh giá năng lực','Đợt khảo sát, bộ câu hỏi, phiếu trả lời, chứng cứ, điểm năng lực, mức trưởng thành và nhu cầu hỗ trợ.'),
('M03','Nguồn lực và hoạt động KH&CN','Nhân lực R&D, kinh phí, thiết bị, phòng thí nghiệm, nhiệm vụ KH&CN và kết quả nghiên cứu.'),
('M04','Đổi mới sáng tạo và công nghệ','Công nghệ, mức trưởng thành, đổi mới sản phẩm, quy trình, tổ chức, marketing và mô hình kinh doanh.'),
('M05','Đăng bạ tài sản trí tuệ','Tài sản, tài sản tiềm năng, đơn đăng ký, văn bằng, quyền bảo hộ, chủ thể liên quan và sự kiện pháp lý.'),
('M06','Quản trị tài sản cộng đồng','Chỉ dẫn địa lý, nhãn hiệu chứng nhận, nhãn hiệu tập thể, quy chế, vùng, tiêu chí chất lượng, cấp quyền, kiểm tra và thu hồi.'),
('M07','Hỗ trợ và thương mại hóa','Tra cứu, đăng ký, tư vấn, đào tạo, định giá, li-xăng, chuyển nhượng, góp vốn và kết quả hỗ trợ.'),
('M08','Bản đồ GIS','Điểm, đường, vùng, ranh giới hành chính, vùng sản xuất, vùng nguyên liệu, cơ sở nghiên cứu và cơ sở sản xuất.'),
('M09','Tài liệu và chứng cứ','Văn bằng, quyết định, quy chế, bản đồ, hợp đồng, biên bản, báo cáo, file đính kèm, phiên bản và mức bảo mật.'),
('M10','Tích hợp và chất lượng dữ liệu','Import, API, vùng tiếp nhận tạm, chuẩn hóa, phát hiện trùng, đối soát, xử lý xung đột nguồn và nhật ký đồng bộ.'),
('M11','Dashboard và cổng công khai','Tra cứu, bản đồ, thống kê, cảnh báo, báo cáo, bộ lọc, phân bố tài sản và nhu cầu hỗ trợ.'),
('M12','Quản trị hệ thống và an toàn','Tài khoản, vai trò, phân quyền đến trường dữ liệu, nhật ký, sao lưu, phục hồi và xuất dữ liệu.'),
]
data = [[P('Mã','TableHead'),P('Phân hệ','TableHead'),P('Nội dung chính','TableHead')]]
for a,b,c in modules:
    data.append([P(a,'TableBodyBold'),P(b,'TableBodyBold'),P(c,'TableBody')])
t=Table(data,colWidths=[16*mm,46*mm,112*mm],repeatRows=1)
t.setStyle(TableStyle([
('BACKGROUND',(0,0),(-1,0),NAVY),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#CCD6DE')),
('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),
('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,LIGHT_GRAY])]))
story += [t]

# 5 flow
story += [P('5. Luồng hoạt động của dữ liệu', 'H1VN'), flow_diagram()]
story += [P('Nguồn dữ liệu có thể đến từ cơ quan trung ương, hồ sơ của Sở KH&CN, dữ liệu nông nghiệp và OCOP, tổ chức quản lý tài sản cộng đồng, viện trường, doanh nghiệp tự khai, API hoặc import Excel/CSV.')]
story += [P('Mỗi bản ghi phải có:', 'H2VN'), bullets([
    'Nguồn, ngày thu thập và khóa tại nguồn.',
    'Mức tin cậy, người xác minh và ngày xác minh.',
    'Phiên bản, lịch sử thay đổi và tài liệu chứng minh.',
    'Trạng thái xử lý, lỗi cần bổ sung và ngày phê duyệt.',
    'Mức công khai hoặc mức bảo mật.'
])]
story += [callout('<b>Dữ liệu tự khai hoặc dữ liệu import không được đưa thẳng lên cổng công khai.</b> Phải qua kiểm tra, xác minh, phê duyệt và lựa chọn trường được phép xuất bản.', colors.HexColor('#FFF4E5'), ORANGE)]

# 6
story += [P('6. GIS, dashboard, cảnh báo và cổng công khai', 'H1VN'), P('6.1. GIS', 'H2VN')]
story += [P('Bản đồ phải là lớp khai thác của cơ sở dữ liệu, không phải một phần mềm độc lập. Khi thay đổi vùng trong hồ sơ tài sản, bản đồ phải được cập nhật theo; khi bấm vào vùng trên bản đồ, người dùng phải mở được hồ sơ liên quan.')]
story += [bullets([
    'Địa giới hành chính hiện hành và lịch sử.',
    'Vùng chỉ dẫn địa lý, vùng nguyên liệu và vùng sản xuất.',
    'Tổ chức quản lý và đơn vị được quyền sử dụng.',
    'Doanh nghiệp, HTX, viện trường, cơ sở nghiên cứu và cơ sở sản xuất.',
    'Điểm kiểm tra và vi phạm ở chế độ nội bộ.'
])]
story += [P('6.2. Dashboard và cảnh báo', 'H2VN'), P('Dashboard cần thể hiện tổng số tài sản, phân bố theo loại và địa bàn, tài sản còn hiệu lực, sắp hết hạn, đang khai thác, chưa khai thác, hồ sơ chờ xác minh, đơn vị được cấp quyền và vi phạm đang xử lý.')]
story += [bullets([
    'Văn bằng hoặc quyền sử dụng sắp hết hạn.',
    'Kiểm tra định kỳ đến hạn.',
    'Hồ sơ thiếu tài liệu hoặc quá lâu chưa cập nhật.',
    'Dữ liệu trùng, dữ liệu xung đột giữa các nguồn.',
    'Vi phạm chưa xử lý hoặc yêu cầu khắc phục quá hạn.'
])]
story += [P('6.3. Phân loại dữ liệu', 'H2VN')]
class_rows = [
('Công khai','Tên tài sản, loại tài sản, thông tin văn bằng theo nguồn công khai, tổ chức quản lý, vùng tổng quát và thông tin tra cứu được phê duyệt.'),
('Nội bộ','Điểm năng lực, nhu cầu hỗ trợ, trạng thái hồ sơ, ghi chú thẩm định và các lớp điều hành.'),
('Hạn chế','Dữ liệu tài chính, hợp đồng, giá trị giao dịch, thông tin liên hệ cá nhân và kết quả kiểm tra chưa công bố.'),
('Bí mật','Mật khẩu, nhật ký an ninh, bí mật kỹ thuật, bí mật kinh doanh và dữ liệu định danh nhạy cảm.'),
]
data=[[P('Mức','TableHead'),P('Ví dụ dữ liệu','TableHead')]]+[[P(a,'TableBodyBold'),P(b,'TableBody')] for a,b in class_rows]
t=Table(data,colWidths=[28*mm,146*mm],repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),TEAL),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#CCD6DE')),('VALIGN',(0,0),(-1,-1),'TOP'),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,LIGHT_GRAY]),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
story += [t, Spacer(1,4), callout('Cổng công khai không được đọc trực tiếp từ bảng nghiệp vụ. Phải có lớp dữ liệu xuất bản riêng, chỉ chứa những trường đã được phê duyệt.', LIGHT_BLUE, NAVY)]

# 7 licenses
story += [P('7. Phần mềm nền tảng và dịch vụ có thể phải mua license', 'H1VN'), P('7.1. Thành phần có thể ưu tiên mã nguồn mở', 'H2VN')]
story += [bullets([
    'Hệ điều hành: Linux Server.',
    'Cơ sở dữ liệu: PostgreSQL và PostGIS.',
    'GIS Server: GeoServer hoặc MapServer.',
    'Bản đồ web: OpenLayers hoặc Leaflet.',
    'Lưu trữ tài liệu: MinIO hoặc nền tảng S3 compatible.',
    'Tìm kiếm: OpenSearch hoặc Elasticsearch theo giấy phép phù hợp.',
    'Dashboard: Metabase, Apache Superset hoặc dashboard phát triển trực tiếp.'
])]
story += [callout('Mã nguồn mở không có nghĩa là không có chi phí. Vẫn có chi phí phát triển, cấu hình, vận hành, bảo trì, cập nhật bảo mật, giám sát và hỗ trợ kỹ thuật.', LIGHT_TEAL, TEAL)]
story += [P('7.2. Thành phần có thể phải mua license hoặc trả phí định kỳ', 'H2VN')]
lic = [
('Hệ điều hành','Windows Server và các quyền truy cập liên quan nếu áp dụng.'),
('Cơ sở dữ liệu thương mại','Microsoft SQL Server Standard/Enterprise, Oracle Database hoặc sản phẩm tương đương.'),
('Nền tảng GIS thương mại','ArcGIS Enterprise, ArcGIS Server, ArcGIS Online, ArcGIS Pro và các module mở rộng.'),
('Bản đồ nền và geocoding','Google Maps Platform, Mapbox, HERE, Bing Maps, ảnh vệ tinh hoặc dịch vụ tìm địa chỉ.'),
('Dashboard/BI','Power BI Pro/Premium, Tableau, Qlik hoặc giải pháp BI thương mại.'),
('Cloud và hạ tầng','Máy chủ, database managed service, object storage, backup, băng thông, IP tĩnh, load balancer, firewall và CDN.'),
('Thông báo','SMS Brandname, email transaction, Zalo OA, OTP và push notification.'),
('Chữ ký số','Chữ ký số chuyên dùng công vụ, chữ ký số công cộng hoặc ký số từ xa.'),
('OCR và AI','OCR đọc văn bằng, AI trích xuất dữ liệu, chatbot, tìm kiếm ngữ nghĩa, dịch thuật và API phân tích.'),
('An toàn thông tin','WAF, antivirus, EDR, SIEM, DLP, công cụ quét lỗ hổng và sao lưu thương mại.'),
('Tài nguyên thiết kế','Font, icon, hình ảnh, theme, plugin và thư viện giao diện có license thương mại.'),
]
data=[[P('Nhóm','TableHead'),P('Ví dụ','TableHead')]]+[[P(a,'TableBodyBold'),P(b,'TableBody')] for a,b in lic]
t=Table(data,colWidths=[45*mm,129*mm],repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),NAVY),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#CCD6DE')),('VALIGN',(0,0),(-1,-1),'TOP'),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,LIGHT_GRAY]),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
story += [t]

# 8 table mandatory
story += [P('8. Bảng kê bắt buộc nhà thầu phải cung cấp', 'H1VN'), P('Đối với từng thành phần công nghệ, nhà thầu phải kê khai tối thiểu:')]
rows=[
('Tên sản phẩm','Tên thương mại, phiên bản, nhà sản xuất hoặc dự án mã nguồn mở.'),
('Loại giấy phép','Mã nguồn mở, license mua một lần, thuê bao, tính theo người dùng, máy chủ, CPU hoặc lưu lượng.'),
('Quy mô','Số lượng license, số tài khoản, số máy chủ hoặc dung lượng được cấp.'),
('Thời hạn','Vĩnh viễn, theo tháng, theo năm hoặc theo thời hạn hợp đồng.'),
('Chi phí','Chi phí ban đầu, phí gia hạn hằng năm và phí phát sinh theo lưu lượng.'),
('Chủ tài khoản','Tài khoản đứng tên chủ đầu tư hay nhà thầu; cơ chế bàn giao khi kết thúc hợp đồng.'),
('Khi hết hạn','Chức năng nào ngừng hoạt động, dữ liệu có còn truy cập và xuất được hay không.'),
('Phương án thay thế','Có thể thay thế bằng giải pháp khác không; chi phí và mức độ phụ thuộc nhà cung cấp.'),
]
data=[[P('Nội dung kê khai','TableHead'),P('Yêu cầu','TableHead')]]+[[P(a,'TableBodyBold'),P(b,'TableBody')] for a,b in rows]
t=Table(data,colWidths=[48*mm,126*mm],repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),TEAL),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#CCD6DE')),('VALIGN',(0,0),(-1,-1),'TOP'),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,LIGHT_GRAY]),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
story += [t, Spacer(1,5), callout('Hồ sơ đặt hàng và báo giá phải tách rõ ba nhóm chi phí: <b>phát triển phần mềm một lần — mua hoặc thuê license — vận hành định kỳ</b>.', colors.HexColor('#FFF4E5'), ORANGE)]

# 9 contract
story += [P('9. Những điểm phải ghi rõ trong hợp đồng', 'H1VN')]
story += [numbered([
    'Toàn bộ dữ liệu thuộc cơ quan chủ đầu tư; nhà thầu không được khóa dữ liệu trong định dạng độc quyền.',
    'Tài khoản quản trị cao nhất của máy chủ, cơ sở dữ liệu, cloud, domain, SSL, GIS, dashboard, API, SMS và email phải được bàn giao.',
    'Quy định rõ phần mã nguồn được bàn giao, kho mã nguồn, quyền sử dụng, quyền sửa đổi và quyền thuê đơn vị khác bảo trì.',
    'Bàn giao script cài đặt, cấu hình môi trường, sơ đồ kiến trúc, ERD, từ điển dữ liệu, tài liệu API, tài liệu sao lưu và phục hồi.',
    'Hệ thống phải cho phép xuất Excel, CSV, JSON, GeoJSON, dữ liệu GIS, file tài liệu gốc và bản sao cơ sở dữ liệu.',
    'Nhà thầu phải công bố danh sách thư viện, license mã nguồn mở và các thành phần phụ thuộc; không sử dụng phần mềm crack, dùng thử hoặc không rõ nguồn gốc.',
    'Mô tả rõ chức năng bị ảnh hưởng khi license hoặc thuê bao hết hạn.',
    'Quy định thời gian bảo hành, SLA hỗ trợ, thời gian phản hồi sự cố và trách nhiệm cập nhật bảo mật.'
])]

# 10 questions
story += [P('10. Các câu hỏi nên hỏi trực tiếp nhà thầu', 'H1VN')]
qs = [
'Hệ thống sử dụng những phần mềm, nền tảng và dịch vụ nào?',
'Thành phần nào là mã nguồn mở, thành phần nào phải mua license?',
'License và tài khoản dịch vụ đứng tên chủ đầu tư hay nhà thầu?',
'Tổng chi phí gia hạn và vận hành mỗi năm là bao nhiêu?',
'Nếu không gia hạn thì chức năng nào ngừng hoạt động?',
'Dữ liệu, file và bản sao lưu được lưu ở đâu?',
'Có thể chuyển hệ thống sang máy chủ hoặc nhà cung cấp khác không?',
'Có bàn giao đầy đủ mã nguồn, kho mã và tài liệu cài đặt không?',
'Có API để kết nối với các hệ thống khác không?',
'GIS sử dụng nền tảng nào; bản đồ nền và geocoding có tính phí không?',
'Dashboard có cần mua license cho từng người dùng không?',
'Có sử dụng OCR, AI, SMS, email, Zalo, OTP hoặc API tính phí không?',
'Dữ liệu tự khai được kiểm tra, xác minh và phê duyệt như thế nào?',
'Ai được quyền chọn trường dữ liệu để công khai?',
'Hệ thống có lưu người sửa, giá trị cũ, giá trị mới và thời gian sửa không?',
'Có quản lý địa giới cũ, địa giới mới và lịch sử sáp nhập không?',
'Có phát hiện chủ thể, tài sản hoặc văn bằng bị trùng không?',
'Có cảnh báo hết hạn và kiểm tra định kỳ không?',
'Kịch bản sao lưu, phục hồi và ứng cứu sự cố là gì?',
'Tiêu chí nghiệm thu được chứng minh bằng những tình huống nghiệp vụ nào?'
]
story += [numbered(qs)]

# 11 acceptance
story += [P('11. Tiêu chí nghiệm thu theo tình huống thực tế', 'H1VN'), P('Không nên nghiệm thu chỉ bằng việc kiểm tra màn hình có mở được. Nhà thầu cần chạy được các kịch bản:')]
story += [bullets([
    'Nhập một chỉ dẫn địa lý có hồ sơ pháp lý, vùng polygon và tổ chức quản lý.',
    'Cấp quyền sử dụng cho nhiều đơn vị, mỗi đơn vị có thời hạn khác nhau.',
    'Tạm đình chỉ hoặc thu hồi một đơn vị nhưng vẫn giữ toàn bộ lịch sử.',
    'Sửa tên địa bàn sau sáp nhập nhưng vẫn báo cáo được theo địa giới cũ và mới.',
    'Import file có dữ liệu trùng và chứng minh hệ thống phát hiện, đối soát được.',
    'Doanh nghiệp tự khai một tài sản, cán bộ yêu cầu bổ sung rồi phê duyệt.',
    'Tạo cảnh báo hết hạn theo các mốc thời gian được cấu hình.',
    'Công khai một số trường nhưng không làm lộ hợp đồng, dữ liệu cá nhân hoặc ghi chú nội bộ.',
    'Xuất toàn bộ hồ sơ tài sản gồm dữ liệu có cấu trúc và file chứng cứ.',
    'Khôi phục hệ thống từ bản sao lưu và chứng minh nhật ký chỉnh sửa.',
    'Cài đặt lại hệ thống trên một môi trường mới từ bộ tài liệu và mã nguồn bàn giao.'
])]

# 12 quote
story += [P('12. Câu mô tả ngắn để gửi nhà thầu', 'H1VN')]
story += [callout('<b>Chúng tôi không cần một phần mềm chỉ để nhập và lưu văn bằng.</b> Chúng tôi cần một nền tảng quản trị dữ liệu tài sản trí tuệ cấp tỉnh, trong đó mỗi chủ thể, tài sản, đơn đăng ký, văn bằng, sự kiện pháp lý, hoạt động khai thác, vùng địa lý và tài liệu chứng cứ được quản lý thành các dữ liệu có liên kết. Hệ thống phải hỗ trợ hai cơ chế quản lý khác nhau cho tài sản cộng đồng và tài sản của tổ chức, cá nhân; có cổng tự khai, quy trình xác minh, GIS, dashboard, cảnh báo, phân loại bảo mật, API, lịch sử thay đổi và lớp công khai riêng. Nhà thầu phải kê khai đầy đủ công nghệ, license, phí gia hạn, dịch vụ vận hành và bàn giao toàn bộ tài khoản, dữ liệu, mã nguồn cùng tài liệu kỹ thuật.', LIGHT_BLUE, NAVY)]

story += [P('13. Kết luận dễ nhớ', 'H1VN')]
story += [callout('<b>TÀI SẢN LÀ GÌ — THUỘC VỀ AI — ĐƯỢC BẢO HỘ THẾ NÀO — NẰM Ở ĐÂU — AI ĐANG SỬ DỤNG — ĐANG KHAI THÁC RA SAO — CÓ RỦI RO GÌ — CẦN HỖ TRỢ GÌ — DỮ LIỆU NÀO ĐƯỢC CÔNG KHAI</b>', LIGHT_TEAL, TEAL)]
story += [Spacer(1,10), P('Tài liệu được biên soạn phục vụ trao đổi yêu cầu nghiệp vụ và kỹ thuật với đơn vị phát triển phần mềm.', 'VNBodySmall')]

doc = SimpleDocTemplate(str(OUT), pagesize=A4, rightMargin=MARGIN, leftMargin=MARGIN, topMargin=17*mm, bottomMargin=17*mm, title='Nền tảng quản trị tài sản trí tuệ cấp tỉnh', author='OpenAI')
doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
print(OUT)
