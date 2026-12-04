# pairwise-pdf-export-font

## 领域

应用开发

## 主题

PDF 导出字体与分页

## 说明

字体按嵌入子集、分页按内容边界、导出按内容快照。

## 目录

- `desktop/__init__.py`
- `desktop/pdfexport.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_pdfexport.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
