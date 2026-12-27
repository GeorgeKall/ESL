## ESL Project Repo

### Setup

#### 1. Clone the repository

```bash
git clone <https://github.com/GeorgeKall/ESL.git>
cd <ESL>
```

#### 2. Create a virtual environment

If you don't already have a virtual environment for this project:

```bash
python -m venv .venv
```

#### 3. Activate the virtual environment

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

#### 4. Install dependencies

With the virtual environment activated, install the required packages:

```bash
pip install -r requirements.txt
```

#### 5. Start Jupyter

```bash
jupyter notebook
```

Or open the project in VS Code and select the `.venv` Python interpreter as your notebook kernel.


### Dataset 

The dataset we use is from the High School Longitudinal Study of 2009 (HSLS:09) of more than 21,000 9th graders in 944 schools, conducted by National Center for Education Statistics US. We used part of the public available data, that you can find and download here [https://nces.ed.gov/datalab/onlinecodebook/session/codebook/89cc3268-db62-4561-8f36-41f8b0a570b3]()

# Experimental structure 

## sensitive attributes to test 
* sex 
* race 
* parents_education 
* family income 
* socio-economic status 

## Models 
* Linear Regression OLS and Huber Loss??? (of course could use quadratic and absolute)
* non linear regression
- simple smoothers and run it with a knn
- kernel smoother gaussian kernel 
- kernel ridge regression 
## data split 
* each model trained will have the exact same data split and data samples for the training and testing
* due to the size a 80/20 or 70/30 could work well 
## Experimental setup 
* 20% of dataset is set aside for training -> use 25% of the dataset for sanity check and see that its working -> train o nthe full 80% doing 5 fold validation to hyperparameter tune -> then to eval bias and var, after hyperparameters are fixed, plot the reslts of 25%,50%,75% and 100% of the training set 
* i would do this training evaluation 4/5 times on different sensitive features and see which model evaluates most fairly 
- this may be overkill and i dont know if its too much, but a pipeline that trains this strucutre with one sensitive attribute could demonstrate which attributes effects the results and of course we will see how biased the model is.  
- i think the way we do it with the sensitive attributes is that we pick 4/5 then we remove all of them from the dataset and only inject one to see its influence on the results. 
- then maybe only having one linear and one non linear is better


