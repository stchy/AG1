## Please don't commit to `main`

`main` is our shared, working version of the project. Nobody commits directly to it. All changes go through a **branch** and a **pull request** instead, so someone else sees your work before it's merged and we avoid overwriting each other.

### Before you start working
1. Open the repo in GitHub Desktop.
2. Make sure **Current Branch** says `main`, then click **Fetch origin** and **Pull origin** to get the latest changes.
3. Click **Current Branch > New Branch** and name it using the pattern `role/what-you're-doing`, for example:
   - `dev/flask-skeleton`
   - `design/homepage-styling`
   - `dev/match-api`
   - `dev/match-page`

### While you work
- Make your changes on your branch, never on `main`. Check the Current Branch label before you commit.
- Commit often with short, clear messages, such as "Add text size test results".
- Click **Push origin** to back up your branch to GitHub.

### When you're done
1. Click **Create Pull Request** in GitHub Desktop (or Branch > Create Pull Request).
2. On GitHub, write one line on what you changed and why, then ask a teammate to review it.
3. The reviewer checks it, leaves comments if needed, and approves.
4. Once approved, the **author** clicks **Merge pull request**, then **Delete branch**.
5. Back in GitHub Desktop, switch to `main` and **Pull origin** so you're up to date.

### Ground rules
- Keep branches short-lived and focused on one thing.
- Pull from `main` before starting something new.
- Never commit `.env` files or API keys. Use `.env.example` instead.
- Don't edit the same file as someone else at the same time without telling them.
- Don't force-push or delete someone else's branch.

### If you committed to `main` by accident
Don't push. In GitHub Desktop, go to **Edit > Undo Commit** (or right-click the commit in History and choose **Undo**), then create a new branch and commit your work there. If you've already pushed, tell the team straight away so we can fix it together.

### Challenge and Route
Route: Implementation
Challenge: Global Health


### Dependencies
Flask 3.1.3
Jinja2 3.1.6
Supabase - https://supabase.com/docs/guides/local-development/cli/getting-started
python-dotenv Latset Ver
Python 3.15.3


### Installation Instuctions

Above dependencies need to be installed and a suitable IDE, VScode is recommended. A .env file needs to be created following the format of .env.example, the server details can be requested by emailing me @w240929398@northumbria.ac.uk. When project is made naviagate to the app folder using 'cd app' in terminal and run 'python3 app.py' to initialise the app. Follow the provided link in terminal to open the site.

Details for premade verified account:
email: benbrown118@icloud.com
password: TestPass1


