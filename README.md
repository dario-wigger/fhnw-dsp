# dsp\_hs2023

Course material for the course 'Einführung in Data Science mit Python' taking
place in autumn semester 2023 (HS 2023).

***

You have to work in our standardized Data Science software stack
for this course. **Only what's running through A-Z in this stack will be graded.**

## Setting up the Development Environment

Docker is a platform for developing and running applications and it's very
useful for developing Data Science codes in homogeneous environments as well.
We will use JupyterLab inside a Docker Container to be able to run code in a
standard python ml environment.

After setting this up you'll be able to connect to JupyterLab inside your
docker container on your local machine through your browser.

### 1. Install Docker on your computer

Depending on your operating system you have to install docker in different ways.

You'll find detailed instructions here: https://docs.docker.com/get-docker

### 2. Fork this repository

Fork this repository to your own user space by pressing the fork button on the
upper right.

Add `@mathias.graf1` (the trailing "1" is not a typo) and `@florian.schaerer` as
a maintainer to your fork. If you don't do this we won't see your submissions for the graded assignments.

### 3. Log in to docker

Authenticate to the GitLab Docker registry with a personal access token, see

[docs](https://docs.gitlab.com/ee/user/packages/container_registry/#authenticating-to-the-gitlab-container-registry) 
and [settings](https://gitlab.fhnw.ch/-/profile/personal_access_tokens).

Choose scope `read_registry` und `write_registry` to generate the access token.

```bash
# login to the FHNW GitLab docker registry first
$ docker login cr.gitlab.fhnw.ch -u <username> -p <token>
```

### 4. Clone your fork to your computer

For this you might wanna set up a ssh-key for your computer, see here:
https://docs.gitlab.com/ee/ssh/

In your fork on GitLab find the address with which you can clone your Repo.
Clone into your dsp directory (MY\_DSP\_DIR) using:

```bash
$ git clone MY_REPO_FORK
$ cd dsp_hs2023
```

### 5. Start a dsp container on your machine

Run the following command. If you are using a Mac with an ARM chip (The ones with an "M" in the name of the chip), add "_arm64" to the name of the container (instead of "dsp_hs2023:v20230919" write "dsp_hs2023:v20230919_arm64").

```bash
$ docker run -d \
    -p 8877:8888 \
    --user root \
    -v "$(pwd)":/home/jovyan/work/ \
    --name=dsp_hs2023 \
    cr.gitlab.fhnw.ch/ml/courses/dsp/dsp_hs2023/dsp_hs2023:v20230919 start.sh jupyter lab --LabApp.token=''
```

### 6. Check that your container is running

```bash
$ docker ps -a
```

### 7. Connect to your container through your browser

Enter [http://localhost:8877/lab](http://localhost:8877/lab) in your browser. You will see a jupyter lab which runs inside of the container.

### 8. Restart

If you later on need to restart your container you can just run

```bash
$ docker start dsp_hs2023  
```

## Submitting assignments

You can now edit files in the clone of your fork on your local machine.
Whenever you want to upload something to your Repo on GitLab you need to
'commit' and 'push' it:

```bash
# commit MY_FILE
$ git commit MY_FILE -m 'my commit message'

# push all commits to the server
$ git push
```

**By pushing your commits to your personal fork on GitLab you will submit the
graded Assignments!**

## Updating your fork

New assignments (including the graded assignments) will **not automatically appear**
in your fork of the repository, you have to fetch them from the main branch of the 
upstream repo. If you have cloned your fork using **https**, add the upstream
repository as https as well. If you used **ssh** to clone your fork, also use ssh
for the upstream.

### Adding the upstream repository using ssh

```bash
# add the original repo as remote upstream. You only have to do this once
$ git remote add upstream git@gitlab.fhnw.ch:ml/courses/dsp/dsp_hs2023/dsp_hs2023.git
```

### Adding the upstream repository using https

```bash
# add the original repo as remote upstream. You only have to do this once
$ git remote add upstream https://gitlab.fhnw.ch/ml/courses/dsp/dsp_hs2023/dsp_hs2023.git
```

### Pulling the upstream repository
```bash
# now whenever you want to merge the changes from the remote upstream repository
# ie the one you forked from, you can do:
$ git pull upstream main 

# push the upstream changes to the forked remote repository
$ git push
```
