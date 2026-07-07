import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from django.db.models import Sum, Count, Avg, F, Q
from django.db.models.functions import TruncMonth, TruncWeek, TruncDay
from django.utils import timezone

from apps.production.models import ProductionRecord
from apps.inventory.models import InventoryRecord
from apps.departments.models import Department


class AnalyticsEngine:

    @staticmethod
    def production_efficiency(department_id=None, date_from=None, date_to=None):
        qs = ProductionRecord.objects.all()
        if department_id:
            qs = qs.filter(department_id=department_id)
        if date_from:
            qs = qs.filter(production_date__gte=date_from)
        if date_to:
            qs = qs.filter(production_date__lte=date_to)

        records = qs.values('id', 'product_name', 'planned_quantity', 'actual_quantity',
                            'production_date', 'production_cost', 'department__name')

        if not records:
            return {'efficiency': 0, 'count': 0, 'total_planned': 0, 'total_actual': 0}

        df = pd.DataFrame(list(records))
        df['efficiency'] = np.where(
            df['planned_quantity'] > 0,
            (df['actual_quantity'] / df['planned_quantity']) * 100,
            0
        )

        return {
            'efficiency': round(float(df['efficiency'].mean()), 2),
            'count': len(df),
            'total_planned': int(df['planned_quantity'].sum()),
            'total_actual': int(df['actual_quantity'].sum()),
            'records': df.to_dict('records')[:100],
        }

    @staticmethod
    def monthly_production_trend(department_id=None, months=12):
        cutoff = timezone.now().date() - timedelta(days=30 * months)
        qs = ProductionRecord.objects.filter(production_date__gte=cutoff)
        if department_id:
            qs = qs.filter(department_id=department_id)

        monthly = qs.annotate(
            month=TruncMonth('production_date')
        ).values('month').annotate(
            total_planned=Sum('planned_quantity'),
            total_actual=Sum('actual_quantity'),
            total_cost=Sum('production_cost'),
            count=Count('id'),
        ).order_by('month')

        data = []
        for row in monthly:
            planned = float(row['total_planned'] or 0)
            actual = float(row['total_actual'] or 0)
            eff = (actual / planned * 100) if planned > 0 else 0
            data.append({
                'month': row['month'].strftime('%Y-%m') if row['month'] else '',
                'planned': int(row['total_planned'] or 0),
                'actual': int(row['total_actual'] or 0),
                'cost': float(row['total_cost'] or 0),
                'efficiency': round(eff, 2),
                'count': row['count'],
            })

        return data

    @staticmethod
    def department_performance():
        departments = Department.objects.annotate(
            total_planned=Sum('production_records__planned_quantity'),
            total_actual=Sum('production_records__actual_quantity'),
            total_cost=Sum('production_records__production_cost'),
            record_count=Count('production_records'),
        ).values('id', 'name', 'total_planned', 'total_actual', 'total_cost', 'record_count')

        data = []
        for dept in departments:
            planned = float(dept['total_planned'] or 0)
            actual = float(dept['total_actual'] or 0)
            eff = (actual / planned * 100) if planned > 0 else 0
            data.append({
                'id': dept['id'],
                'name': dept['name'],
                'planned': int(dept['total_planned'] or 0),
                'actual': int(dept['total_actual'] or 0),
                'cost': float(dept['total_cost'] or 0),
                'efficiency': round(eff, 2),
                'record_count': dept['record_count'],
            })

        return data

    @staticmethod
    def inventory_status():
        records = InventoryRecord.objects.all()
        total = records.count()
        healthy = records.filter(quantity_in_stock__gt=F('reorder_level')).count()
        low = records.filter(
            quantity_in_stock__gt=0,
            quantity_in_stock__lte=F('reorder_level')
        ).count()
        critical = records.filter(quantity_in_stock=0).count()
        total_value = float(records.aggregate(
            total=Sum(F('quantity_in_stock') * F('unit_cost'))
        )['total'] or 0)

        return {
            'total': total,
            'healthy': healthy,
            'low': low,
            'critical': critical,
            'healthy_pct': round((healthy / total * 100), 2) if total > 0 else 0,
            'low_pct': round((low / total * 100), 2) if total > 0 else 0,
            'critical_pct': round((critical / total * 100), 2) if total > 0 else 0,
            'total_value': round(total_value, 2),
        }

    @staticmethod
    def inventory_by_category():
        records = InventoryRecord.objects.values('category').annotate(
            count=Count('id'),
            total_qty=Sum('quantity_in_stock'),
            total_value=Sum(F('quantity_in_stock') * F('unit_cost')),
        ).order_by('category')

        data = []
        for row in records:
            data.append({
                'category': row['category'],
                'count': row['count'],
                'total_quantity': int(row['total_qty'] or 0),
                'total_value': float(row['total_value'] or 0),
            })

        return data

    @staticmethod
    def cost_analysis(department_id=None, date_from=None, date_to=None):
        qs = ProductionRecord.objects.all()
        if department_id:
            qs = qs.filter(department_id=department_id)
        if date_from:
            qs = qs.filter(production_date__gte=date_from)
        if date_to:
            qs = qs.filter(production_date__lte=date_to)

        monthly = qs.annotate(
            month=TruncMonth('production_date')
        ).values('month').annotate(
            total_cost=Sum('production_cost'),
            total_units=Sum('actual_quantity'),
            count=Count('id'),
        ).order_by('month')

        data = []
        for row in monthly:
            units = float(row['total_units'] or 0)
            cost = float(row['total_cost'] or 0)
            data.append({
                'month': row['month'].strftime('%Y-%m') if row['month'] else '',
                'total_cost': cost,
                'total_units': int(row['total_units'] or 0),
                'cost_per_unit': round(cost / units, 2) if units > 0 else 0,
                'count': row['count'],
            })

        return data

    @staticmethod
    def weekly_production(department_id=None):
        cutoff = timezone.now().date() - timedelta(days=90)
        qs = ProductionRecord.objects.filter(production_date__gte=cutoff)
        if department_id:
            qs = qs.filter(department_id=department_id)

        weekly = qs.annotate(
            week=TruncWeek('production_date')
        ).values('week').annotate(
            total_planned=Sum('planned_quantity'),
            total_actual=Sum('actual_quantity'),
            total_cost=Sum('production_cost'),
        ).order_by('week')

        data = []
        for row in weekly:
            planned = float(row['total_planned'] or 0)
            actual = float(row['total_actual'] or 0)
            data.append({
                'week': row['week'].strftime('%Y-W%W') if row['week'] else '',
                'planned': int(row['total_planned'] or 0),
                'actual': int(row['total_actual'] or 0),
                'cost': float(row['total_cost'] or 0),
                'efficiency': round((actual / planned * 100), 2) if planned > 0 else 0,
            })

        return data

    @staticmethod
    def kpi_summary():
        prod_count = ProductionRecord.objects.count()
        inventory_count = InventoryRecord.objects.count()
        dept_count = Department.objects.count()
        from apps.accounts.models import User
        user_count = User.objects.count()

        efficiency_data = AnalyticsEngine.production_efficiency()
        inventory_status = AnalyticsEngine.inventory_status()
        low_stock_items = InventoryRecord.objects.filter(
            quantity_in_stock__lte=F('reorder_level')
        ).count()
        critical_stock_items = InventoryRecord.objects.filter(
            quantity_in_stock=0
        ).count()

        total_produced = ProductionRecord.objects.aggregate(
            total=Sum('actual_quantity')
        )['total'] or 0

        total_cost = ProductionRecord.objects.aggregate(
            total=Sum('production_cost')
        )['total'] or 0

        return {
            'total_products_produced': int(total_produced),
            'total_inventory_items': inventory_count,
            'total_departments': dept_count,
            'total_users': user_count,
            'production_efficiency': efficiency_data['efficiency'],
            'inventory_health_pct': inventory_status['healthy_pct'],
            'low_stock_alerts': low_stock_items,
            'critical_stock_alerts': critical_stock_items,
            'total_production_cost': float(total_cost),
            'total_production_records': prod_count,
            'total_inventory_value': inventory_status['total_value'],
        }

    @staticmethod
    def production_vs_plan():
        records = ProductionRecord.objects.values('production_date').annotate(
            total_planned=Sum('planned_quantity'),
            total_actual=Sum('actual_quantity'),
        ).order_by('production_date')[:30]

        data = []
        for row in records:
            data.append({
                'date': row['production_date'].isoformat() if row['production_date'] else '',
                'planned': int(row['total_planned'] or 0),
                'actual': int(row['total_actual'] or 0),
            })

        return data
