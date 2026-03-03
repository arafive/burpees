
import pandas as pd
import matplotlib.pyplot as plt

plt.rc('font', family='Helvetica', weight='normal', size=8)
work_dir = '/home/daniele/Scrivania/Burpees'

df = pd.read_excel(f'{work_dir}/burpees.xlsx', index_col=0, parse_dates=True)

# Plot
df.iloc[:,0:3].plot(lw=1.2).legend(fontsize=6) # lw=1.5 default
plt.grid(alpha=0.3, which='both')
plt.axhline(y=10, color='black', lw=1, ls='--', alpha=0.75, zorder=10)
plt.ylim(0, df.iloc[:,0].max()+5)

plt.savefig(f'{work_dir}/burpees.png', dpi=300, format='png', bbox_inches='tight')
plt.show()
plt.close()

print('\n\nDone')