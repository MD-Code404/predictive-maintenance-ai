import { cn } from '../../lib/utils'

interface StatsCardProps {
  title: string
  value: number | string
  icon: React.ReactNode
  variant?: 'default' | 'healthy' | 'warning' | 'critical'
}

export function StatsCard({ title, value, icon, variant = 'default' }: StatsCardProps) {
  return (
    <div className={cn(
      "card flex items-center gap-4",
      variant === 'healthy' && "border-healthy/30",
      variant === 'warning' && "border-warning/30",
      variant === 'critical' && "border-critical/30 animate-pulse"
    )}>
      <div className={cn(
        "p-3 rounded-lg",
        variant === 'default' && "bg-primary/20 text-primary",
        variant === 'healthy' && "bg-healthy/20 text-healthy",
        variant === 'warning' && "bg-warning/20 text-warning",
        variant === 'critical' && "bg-critical/20 text-critical"
      )}>
        {icon}
      </div>
      <div>
        <p className="text-sm text-gray-400">{title}</p>
        <p className={cn(
          "text-2xl font-bold",
          variant === 'healthy' && "text-healthy",
          variant === 'warning' && "text-warning",
          variant === 'critical' && "text-critical"
        )}>
          {value}
        </p>
      </div>
    </div>
  )
}
