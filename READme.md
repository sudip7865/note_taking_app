# How to run project on my local machine
To run project on locally on your machine you first download all packages from requirments.txt file.

Run this command on terminal:

```
   $ pip install -r requirments.txt

```

Then create a file with name  `.flaskenv` which should have following key value :

```

   $ FLASK_APP="app.py"

```

And then run :
```
  $ flask run
```

# Endpoints

It have following endpoints:

### Check grammer

Check grammer of a sentence.

**endpoints** : /check-grammer \
**method** : POST \
**data** : pass data=value in json

### Save Html file
Save markdown file as html file inside uploads folder.

**endpoints** : /save

**method** : POST

**data** : pass file=file in json

### List of filels in uploads folder
This will return list of html file present inside uploads folder.

**endpoints** : /files  \
**method** : POST   \
**data** : pass files=file in json      \

### Get file
This will return file from uploads folder base on file name that you passed.


**endpoints** : /get_file  \
**method** : POST   \
**data** : pass name=file_name in json      \



This project created inspired by [roadmap.sh](https://roadmap.sh/projects/markdown-note-taking-app)