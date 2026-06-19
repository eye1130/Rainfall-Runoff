import io
import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill


def export_runoff_excel(basin, results):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = '入库流量计算结果'

    header_font = Font(name='微软雅黑', bold=True, size=11)
    header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
    header_font_white = Font(name='微软雅黑', bold=True, size=11, color='FFFFFF')
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )

    ws.merge_cells('A1:F1')
    title_cell = ws['A1']
    ws['A1'] = f'入库流量计算结果 - {basin.name}'
    ws['A1'].font = Font(name='微软雅黑', bold=True, size=14)
    ws['A1'].alignment = Alignment(horizontal='center')

    ws['A3'] = '集雨面积'
    ws['B3'] = f'{basin.area} km²'
    ws['D3'] = '径流系数'
    ws['E3'] = f'{basin.default_c}'
    ws['A3'].font = Font(name='微软雅黑', bold=True)
    ws['D3'].font = Font(name='微软雅黑', bold=True)

    headers = ['时间', '降雨量(mm)', '降雨强度(mm/h)', '径流系数', '入库流量(m³/s)', '备注']
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=5, column=col_idx, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal='center', vertical='center')
        cell.border = thin_border

    for row_idx, r in enumerate(results, 6):
        ws.cell(row=row_idx, column=1,
                value=r.time.strftime('%Y-%m-%d %H:%M')).border = thin_border
        ws.cell(row=row_idx, column=2,
                value=round(r.rainfall, 1)).border = thin_border
        ws.cell(row=row_idx, column=3,
                value=round(r.intensity, 2)).border = thin_border
        ws.cell(row=row_idx, column=4,
                value=r.coefficient).border = thin_border
        ws.cell(row=row_idx, column=5,
                value=round(r.runoff, 3)).border = thin_border
        ws.cell(row=row_idx, column=6).border = thin_border

    ws.column_dimensions['A'].width = 18
    ws.column_dimensions['B'].width = 14
    ws.column_dimensions['C'].width = 18
    ws.column_dimensions['D'].width = 12
    ws.column_dimensions['E'].width = 18
    ws.column_dimensions['F'].width = 12

    output = io.BytesIO()
    wb.save(output)
    output.seek(0)
    return output
