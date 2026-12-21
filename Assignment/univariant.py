class Univariant():
    def quanQual(dataset):
        quan=[]
        qual=[]
        for col in dataset.columns:
            if dataset[col].dtype =='str':
                qual.append(col)
            else:
                quan.append(col)
        return quan,qual
        
    def freqTable(dataset,colName):
        freqTable=pd.DataFrame(columns=['UniqueValues','Frequency','RelativeFreq','CummilativeSum'])
        freqTable['UniqueValues']=dataset[colName].value_counts().index
        freqTable['Frequency']=dataset[colName].value_counts().values
        freqTable['RelativeFreq']=freqTable['Frequency']/103
        freqTable['CummilativeSum']=freqTable['RelativeFreq'].cumsum()
        return freqTable

    def Stats(dataset,quan):
        import pandas as pd
        import numpy as np
        descriptive=pd.DataFrame(index=['Mean','Median','Mode','Q1_25%','Q2_50%','Q3_75%','Q4_100%','IQR','1.5rule','Lesser','Greater','Min','Max','kurtosis',
            'skew','Var','Std'],columns=quan)       
        for cols in quan:
            descriptive.loc['Mean', cols] = dataset[cols].mean()
            descriptive.loc['Median',cols] = dataset[cols].median()
            descriptive.loc['Mode',cols] = dataset[cols].mode()[0]
            descriptive.loc['Q1_25%',cols] = dataset.describe().loc['25%'][cols]#np.percentile(dataset[cols],25)
            descriptive.loc['Q2_50%',cols] = dataset.describe().loc['50%'][cols]#np.percentile(dataset[cols],50)
            descriptive.loc['Q3_75%',cols] = dataset.describe().loc['75%'][cols]#np.percentile(dataset[cols],75)
            descriptive.loc['Q4_100%',cols] = dataset.describe().loc['max'][cols]#np.percentile(dataset[cols],100)
            descriptive.loc['IQR',cols]= descriptive.loc['Q3_75%',cols]- descriptive.loc['Q1_25%',cols]
            descriptive.loc['1.5rule',cols]=1.5*descriptive.loc['IQR',cols]
            descriptive.loc['Lesser',cols]=descriptive.loc['Q1_25%',cols]- descriptive.loc['1.5rule',cols]
            descriptive.loc['Greater',cols]=descriptive.loc['Q3_75%',cols]+ descriptive.loc['1.5rule',cols]
            descriptive.loc['Min',cols]=dataset[cols].min()
            descriptive.loc['Max',cols]=dataset[cols].max()
            descriptive.loc['kurtosis',cols]=dataset[cols].kurtosis()
            descriptive.loc['skew',cols]=dataset[cols].skew()
            descriptive.loc['Var',cols]=dataset[cols].var()
            descriptive.loc['Std',cols]=dataset[cols].std()
        return descriptive

    def stdNDistGraph(dataset):
        import seaborn as sns
        mean=dataset.mean()
        std=dataset.std()
        values=[i for i in dataset]
        zScore=[((j-mean)/std) for j in values]
        sns.distplot(zScore,kde=True)
        #sum(zScore)/len(zScore)
            
    def get_ProbabilityDistribution(dataset,stRange,endRange):
        from matplotlib import pyplot
        from scipy.stats import norm
        import seaborn as sns 
        ax=sns.distplot(dataset,kde=True,kde_kws={'color':'blue'}, color='Green')
        pyplot.axvline(stRange,color='Red')
        pyplot.axvline(endRange,color='Red')
        sample=dataset
        sampMean=sample.mean()
        sampStd=sample.std()
        print('Mean:',sampMean)
        print('Standard Deviation:',sampStd)
        dist=norm(sampMean,sampStd)
        values =[value for value in range(stRange,endRange)]
        probability=[dist.pdf(value) for value in values]
        prob=sum(probability)
        print('Range',stRange,':',endRange)
        print('Probability:',prob)
        return prob