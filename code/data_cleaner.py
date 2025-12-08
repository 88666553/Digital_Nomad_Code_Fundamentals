import pandas as pd
import numpy as np
import os
from typing import Union, Dict, Any
import logging

class DataCleaner:
    """
    数据清洗工具类
    支持 CSV/Excel 文件的读取、清洗、分析和导出
    """
    
    def __init__(self):
        self.data = None
        self.original_data = None
        self.cleaning_report = {}
        
        # 配置日志
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
    
    def load_data(self, file_path: str) -> pd.DataFrame:
        """
        读取 CSV 或 Excel 文件
        
        Args:
            file_path: 文件路径
            
        Returns:
            pd.DataFrame: 原始数据
        """
        try:
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"文件不存在: {file_path}")
            
            file_extension = os.path.splitext(file_path)[1].lower()
            
            if file_extension == '.csv':
                self.data = pd.read_csv(file_path)
            elif file_extension in ['.xlsx', '.xls']:
                self.data = pd.read_excel(file_path)
            else:
                raise ValueError(f"不支持的文件格式: {file_extension}")
            
            self.original_data = self.data.copy()
            self.logger.info(f"成功加载数据: {self.data.shape[0]} 行, {self.data.shape[1]} 列")
            
            return self.data
            
        except Exception as e:
            self.logger.error(f"加载数据失败: {e}")
            raise
    
    def standardize_column_names(self) -> None:
        """
        标准化列名：
        1. 转换为小写
        2. 替换空格和特殊字符为下划线
        3. 删除前后空格
        """
        if self.data is None:
            raise ValueError("请先加载数据")
        
        original_columns = self.data.columns.tolist()
        
        # 标准化列名
        standardized_columns = []
        for col in original_columns:
            # 转换为字符串，处理空格和特殊字符
            col_name = str(col).strip().lower()
            # 替换空格和特殊字符为下划线
            col_name = ''.join(['_' if not c.isalnum() and c != '_' else c for c in col_name])
            # 移除多个连续的下划线
            while '__' in col_name:
                col_name = col_name.replace('__', '_')
            # 移除开头和结尾的下划线
            col_name = col_name.strip('_')
            standardized_columns.append(col_name)
        
        self.data.columns = standardized_columns
        
        # 记录列名变化
        column_mapping = dict(zip(original_columns, standardized_columns))
        self.cleaning_report['column_standardization'] = column_mapping
        
        self.logger.info(f"列名标准化完成: {len(column_mapping)} 列")
    
    def remove_empty_values(self, strategy: str = 'drop', fill_value: Any = None) -> None:
        """
        处理空值
        
        Args:
            strategy: 处理策略 ('drop', 'fill', 'forward_fill', 'backward_fill')
            fill_value: 当 strategy 为 'fill' 时使用的填充值
        """
        if self.data is None:
            raise ValueError("请先加载数据")
        
        original_shape = self.data.shape
        
        if strategy == 'drop':
            # 删除包含空值的行
            self.data = self.data.dropna()
            
        elif strategy == 'fill':
            # 使用指定值填充空值
            if fill_value is None:
                # 数值列用均值填充，非数值列用众数填充
                for col in self.data.columns:
                    if self.data[col].dtype in ['int64', 'float64']:
                        self.data[col] = self.data[col].fillna(self.data[col].mean())
                    else:
                        self.data[col] = self.data[col].fillna(self.data[col].mode().iloc[0] if not self.data[col].mode().empty else 'Unknown')
            else:
                self.data = self.data.fillna(fill_value)
                
        elif strategy == 'forward_fill':
            # 前向填充
            self.data = self.data.fillna(method='ffill')
            
        elif strategy == 'backward_fill':
            # 后向填充
            self.data = self.data.fillna(method='bfill')
            
        else:
            raise ValueError(f"不支持的策略: {strategy}")
        
        cleaned_shape = self.data.shape
        self.cleaning_report['missing_value_treatment'] = {
            'strategy': strategy,
            'original_rows': original_shape[0],
            'cleaned_rows': cleaned_shape[0],
            'rows_removed': original_shape[0] - cleaned_shape[0]
        }
        
        self.logger.info(f"空值处理完成: 移除了 {original_shape[0] - cleaned_shape[0]} 行")
    
    def remove_duplicates(self, subset: list = None, keep: str = 'first') -> None:
        """
        删除重复行
        
        Args:
            subset: 用于检测重复的列名列表，None 表示所有列
            keep: 保留重复项的策略 ('first', 'last', False)
        """
        if self.data is None:
            raise ValueError("请先加载数据")
        
        original_shape = self.data.shape
        
        if subset is None:
            self.data = self.data.drop_duplicates(keep=keep)
        else:
            self.data = self.data.drop_duplicates(subset=subset, keep=keep)
        
        cleaned_shape = self.data.shape
        self.cleaning_report['duplicate_removal'] = {
            'original_rows': original_shape[0],
            'cleaned_rows': cleaned_shape[0],
            'duplicates_removed': original_shape[0] - cleaned_shape[0]
        }
        
        self.logger.info(f"重复数据删除完成: 移除了 {original_shape[0] - cleaned_shape[0]} 行")
    
    def generate_statistics(self) -> pd.DataFrame:
        """
        生成基本统计信息
        
        Returns:
            pd.DataFrame: 包含统计信息的 DataFrame
        """
        if self.data is None:
            raise ValueError("请先加载数据")
        
        stats_data = []
        
        for col in self.data.columns:
            col_stats = {
                'column_name': col,
                'data_type': str(self.data[col].dtype),
                'total_count': len(self.data[col]),
                'unique_count': self.data[col].nunique(),
                'missing_count': self.data[col].isnull().sum(),
                'missing_rate': (self.data[col].isnull().sum() / len(self.data[col])) * 100
            }
            
            # 数值列的统计
            if self.data[col].dtype in ['int64', 'float64']:
                col_stats.update({
                    'mean': self.data[col].mean(),
                    'median': self.data[col].median(),
                    'std': self.data[col].std(),
                    'min': self.data[col].min(),
                    'max': self.data[col].max(),
                    'q25': self.data[col].quantile(0.25),
                    'q75': self.data[col].quantile(0.75)
                })
            else:
                # 非数值列的统计
                col_stats.update({
                    'most_frequent': self.data[col].mode().iloc[0] if not self.data[col].mode().empty else None,
                    'mean': None,
                    'median': None,
                    'std': None,
                    'min': None,
                    'max': None,
                    'q25': None,
                    'q75': None
                })
            
            stats_data.append(col_stats)
        
        stats_df = pd.DataFrame(stats_data)
        self.cleaning_report['statistics'] = stats_df
        
        return stats_df
    
    def export_summary(self, output_path: str = 'summary.csv') -> None:
        """
        导出清洗报告和统计信息到 CSV
        
        Args:
            output_path: 输出文件路径
        """
        if self.data is None:
            raise ValueError("请先加载数据")
        
        try:
            # 生成统计信息
            stats_df = self.generate_statistics()
            
            # 导出到 CSV
            stats_df.to_csv(output_path, index=False, encoding='utf-8-sig')
            self.logger.info(f"统计报告已导出到: {output_path}")
            
        except Exception as e:
            self.logger.error(f"导出失败: {e}")
            raise
    
    def export_cleaned_data(self, output_path: str) -> None:
        """
        导出清洗后的数据
        
        Args:
            output_path: 输出文件路径
        """
        if self.data is None:
            raise ValueError("请先加载数据")
        
        try:
            file_extension = os.path.splitext(output_path)[1].lower()
            
            if file_extension == '.csv':
                self.data.to_csv(output_path, index=False, encoding='utf-8-sig')
            elif file_extension in ['.xlsx', '.xls']:
                self.data.to_excel(output_path, index=False)
            else:
                raise ValueError(f"不支持的输出格式: {file_extension}")
            
            self.logger.info(f"清洗后数据已导出到: {output_path}")
            
        except Exception as e:
            self.logger.error(f"导出失败: {e}")
            raise
    
    def get_cleaning_report(self) -> Dict[str, Any]:
        """
        获取清洗报告
        
        Returns:
            Dict: 清洗报告
        """
        return self.cleaning_report
    
    def clean_data(self, file_path: str, 
                   missing_strategy: str = 'drop',
                   remove_duplicates_flag: bool = True,
                   output_cleaned: str = None,
                   output_summary: str = 'summary.csv') -> Dict[str, Any]:
        """
        一键清洗数据流程
        
        Args:
            file_path: 输入文件路径
            missing_strategy: 空值处理策略
            remove_duplicates_flag: 是否删除重复项
            output_cleaned: 清洗后数据输出路径
            output_summary: 统计报告输出路径
            
        Returns:
            Dict: 清洗报告
        """
        try:
            # 1. 加载数据
            self.load_data(file_path)
            
            # 2. 标准化列名
            self.standardize_column_names()
            
            # 3. 处理空值
            self.remove_empty_values(strategy=missing_strategy)
            
            # 4. 删除重复项
            if remove_duplicates_flag:
                self.remove_duplicates()
            
            # 5. 生成统计信息
            self.generate_statistics()
            
            # 6. 导出统计报告
            self.export_summary(output_summary)
            
            # 7. 导出清洗后数据（可选）
            if output_cleaned:
                self.export_cleaned_data(output_cleaned)
            
            # 添加最终统计
            self.cleaning_report['final_shape'] = self.data.shape
            self.cleaning_report['original_shape'] = self.original_data.shape
            
            return self.get_cleaning_report()
            
        except Exception as e:
            self.logger.error(f"数据清洗失败: {e}")
            raise


def main():
    """
    示例用法
    """
    # 创建数据清洗器
    cleaner = DataCleaner()
    
    # 示例：如果存在数据文件
    sample_files = ['data.csv', 'data.xlsx', 'sample.csv', 'sample.xlsx']
    
    print("=== 数据清洗工具 ===")
    print("支持的文件格式: CSV, Excel (.xlsx, .xls)")
    print()
    
    # 查找可用的数据文件
    available_files = [f for f in sample_files if os.path.exists(f)]
    
    if available_files:
        print(f"发现数据文件: {available_files[0]}")
        file_path = available_files[0]
        
        try:
            # 执行一键清洗
            report = cleaner.clean_data(
                file_path=file_path,
                missing_strategy='fill',  # 使用填充策略
                remove_duplicates_flag=True,
                output_cleaned='cleaned_data.csv',
                output_summary='summary.csv'
            )
            
            print("\n=== 清洗完成 ===")
            print(f"原始数据形状: {report['original_shape']}")
            print(f"清洗后数据形状: {report['final_shape']}")
            print(f"统计报告已保存到: summary.csv")
            print(f"清洗后数据已保存到: cleaned_data.csv")
            
        except Exception as e:
            print(f"清洗失败: {e}")
    else:
        print("未找到示例数据文件")
        print("\n使用示例:")
        print("cleaner = DataCleaner()")
        print("report = cleaner.clean_data('your_file.csv')")
        print("# 或者分步操作:")
        print("cleaner.load_data('your_file.csv')")
        print("cleaner.standardize_column_names()")
        print("cleaner.remove_empty_values(strategy='fill')")
        print("cleaner.export_summary('summary.csv')")


if __name__ == "__main__":
    main()