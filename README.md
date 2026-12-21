# 📦 Product Inventory Management: CRUD with FastAPI + Streamlit

A beginner project that shows how a **frontend** (the screen you click on) talks to a **backend** (the program that handles the data).

You can **add, view, update and delete products** from a web page, using only Python.

## 📑 Contents

1. [What is this project?](#1-what-is-this-project)
2. [Why do we build it?](#2-why-do-we-build-it)
3. [Where is this used in real life?](#3-where-is-this-used-in-real-life)
4. [Folder structure](#4-folder-structure)
5. [How it works](#5-how-it-works)
6. [How to run it](#6-how-to-run-it)
7. [Backend explained: `backend.py`](#7-backend-explained-backendpy)
8. [Frontend explained: `front.py`](#8-frontend-explained-frontpy)
9. [API reference](#9-api-reference)
10. [Keywords and important terms](#10-keywords-and-important-terms)
11. [Common errors and fixes](#11-common-errors-and-fixes)
12. [Limitations](#12-limitations)
13. [Practice tasks](#13-practice-tasks)
14. [Quick revision questions](#14-quick-revision-questions)

---

## 1. What is this project?

It is a small shop inventory. Each product has an ID, a name, a category, a price and a stock count.

**CRUD** is the name for the four basic things we do with data:

| Letter | Meaning | In this project | HTTP method |
|---|---|---|---|
| **C** | Create | Add a new product | `POST` |
| **R** | Read | View products | `GET` |
| **U** | Update | Change a product | `PUT` |
| **D** | Delete | Remove a product | `DELETE` |

### Tools used

| Tool | What it does here | Why we use it |
|---|---|---|
| **FastAPI** | Builds the backend API | Little code, checks data for us, creates a test page automatically |
| **Uvicorn** | Runs the FastAPI app | FastAPI needs a server program to receive requests |
| **Pydantic** | Checks that product data is correct | Stops wrong data, such as text in the price field |
| **Streamlit** | Builds the web page | No HTML, CSS or JavaScript needed |
| **Requests** | Sends messages from frontend to backend | The simplest way to call an API in Python |

## 2. Why do we build it?

- Most apps are CRUD underneath. Learn it once and you will recognise it everywhere.
- You see how two separate programs talk to each other through an **API**.
- You learn to keep the **screen** and the **data logic** apart. You could replace Streamlit with a mobile app and the backend would not need to change.

## 3. Where is this used in real life?

| App | Create | Read | Update | Delete |
|---|---|---|---|---|
| Online shop | Add a product | Browse products | Change a price | Remove a product |
| School system | Admit a student | View a result | Edit marks | Remove a record |
| Social media | Write a post | Scroll the feed | Edit a post | Delete a post |
| Hospital | Register a patient | View history | Update details | Cancel an appointment |

## 4. Folder structure

```text
basic of crud/
├── backend.py    → FastAPI app: stores the products and has the CRUD endpoints
├── front.py      → Streamlit app: the web page with the list and forms
├── README.md     → This guide
└── .gitignore    → Tells Git which files not to upload
```

You may also see a `__pycache__/` folder after running the code. Python creates it to start faster. It is safe to delete and is not uploaded to GitHub.

## 5. How it works

Think of a restaurant:

- **Frontend** = the menu and table, where the customer makes a choice
- **API request** = the waiter, who carries the order
- **Backend** = the kitchen, which does the work
- **Database** = the store room, where things are kept

```mermaid
flowchart LR
    U[User in browser] -->|clicks a button| F["Streamlit<br/>front.py<br/>port 8501"]
    F -->|"HTTP request + JSON"| B["FastAPI<br/>backend.py<br/>port 8000"]
    B -->|read or change| D[("db<br/>Python dictionary")]
    B -->|"status code + JSON"| F
    F -->|shows the result| U
```

**Example: adding a product**

1. You fill in the form and click **Submit Product**.
2. Streamlit puts your values in a dictionary called `payload`.
3. `requests.post(...)` sends it to the backend as JSON.
4. Pydantic checks the data. FastAPI then checks that the ID is not already used.
5. The product is saved in `db`, and the backend replies with status `201`.
6. `st.rerun()` reloads the page and the new product appears in the list.

## 6. How to run it

You need **Python 3.10 or newer**.

**Step 1: Open a terminal in the project folder** (the one that contains `backend.py`).

**Step 2: Create a virtual environment** (optional, but a good habit)

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate          # Windows
source venv/bin/activate       # Mac / Linux
```

**Step 3: Install the libraries**

```bash
pip install fastapi uvicorn streamlit requests
```

**Step 4: Start the backend**

```bash
python -m uvicorn backend:app --reload --port 8000
```

| Part | Meaning |
|---|---|
| `backend` | The file `backend.py` |
| `app` | The variable `app = FastAPI(...)` inside that file |
| `--reload` | Restart automatically when the code changes |
| `--port 8000` | The port to listen on. `front.py` expects 8000 |

**Step 5: Start the frontend in a second terminal**

Keep the first terminal running. If you use a virtual environment, activate it here too.

```bash
python -m streamlit run front.py
```

**Step 6: Open the pages**

| Page | Address |
|---|---|
| The app | http://localhost:8501 |
| API test page (Swagger UI) | http://localhost:8000/docs |

> 💡 Try `/docs` first. You can test every endpoint there without using the frontend.

To stop a program, press `Ctrl + C` in its terminal.

## 7. Backend explained: `backend.py`

### The app

```python
app = FastAPI(title="CRUD Backend API")
```

This creates the application. All endpoints are attached to `app`.

### The data model

```python
class Product(BaseModel):
    name: str
    category: str
    price: float
    stock: int
```

This is the shape every product must have. Because it inherits from Pydantic's `BaseModel`, FastAPI checks incoming data against it. If the price is `"abc"`, FastAPI rejects the request with a `422` error before your function runs.

### The "database"

```python
db: Dict[int, Product] = { 1: Product(...), 2: Product(...) }
```

This is a normal Python dictionary. The **key** is the product ID and the **value** is the product. It lives in memory (RAM), so **changes are lost when the backend restarts**.

### An endpoint, line by line

```python
@app.post("/products/{product_id}", status_code=201)
def create_product(product_id: int, product: Product):
    if product_id in db:
        raise HTTPException(status_code=400, detail="Product ID already exists.")
    db[product_id] = product
    return {"message": "Product created successfully", "product": product}
```

| Code | Meaning |
|---|---|
| `@app.post(...)` | Run this function when a `POST` request arrives at this address |
| `{product_id}` | A **path parameter**: a value taken from the URL |
| `product: Product` | The **request body**: JSON checked against the model |
| `status_code=201` | On success, reply with "Created" |
| `raise HTTPException` | Stop here and send an error to the client |
| `return {...}` | FastAPI turns this dictionary into JSON |

The other endpoints follow the same pattern: check that the ID exists, do the work, return a result.

- **Read** returns `db` or `db[product_id]`
- **Update** replaces the old product with `db[product_id] = updated_product`
- **Delete** removes it with `db.pop(product_id)`

## 8. Frontend explained: `front.py`

**Important idea:** Streamlit runs the whole file again, from top to bottom, every time you click a button or change a value. This is why the list is always fetched again.

| Code | What it does |
|---|---|
| `BASE_URL` | The backend address, stored once so it is easy to change |
| `st.set_page_config(layout="wide")` | Uses the full width of the screen |
| `st.columns([3, 2])` | Two columns: the list on the left, forms on the right |
| `st.sidebar.button(...)` | The refresh button in the side panel |
| `st.selectbox(...)` | Drop-down to choose Create, Update or Delete |
| `st.text_input` / `st.number_input` | Boxes for typing text and numbers |
| `key="c_name"` | A unique name for each input |
| `st.error` / `st.success` / `st.info` | Coloured message boxes |
| `st.rerun()` | Runs the page again to show the latest data |

### Calling the backend

```python
payload = {"name": c_name, "category": c_cat, "price": c_price, "stock": c_stock}
res = requests.post(f"{BASE_URL}/{c_id}", json=payload)
```

- `payload` is the data we send.
- `json=payload` converts the dictionary to JSON.
- `res.status_code` tells us if it worked, and `res.json()` gives us the reply.

### Handling a missing backend

```python
try:
    response = requests.get(BASE_URL)
except requests.exceptions.ConnectionError:
    st.error("Cannot connect to backend server...")
```

If the backend is not running, the list area shows a friendly message instead of crashing.

## 9. API reference

Base URL: `http://localhost:8000`

| Method | Address | Action | Success | Possible errors |
|---|---|---|---|---|
| `GET` | `/products` | View all products | `200` | None |
| `GET` | `/products/{product_id}` | View one product | `200` | `404`, `422` |
| `POST` | `/products/{product_id}` | Add a product | `201` | `400`, `422` |
| `PUT` | `/products/{product_id}` | Replace a product | `200` | `404`, `422` |
| `DELETE` | `/products/{product_id}` | Remove a product | `200` | `404`, `422` |

**Example:** `POST /products/3`

Request body:

```json
{ "name": "USB Cable", "category": "Accessories", "price": 5.5, "stock": 100 }
```

Response (`201`):

```json
{
  "message": "Product created successfully",
  "product": { "name": "USB Cable", "category": "Accessories", "price": 5.5, "stock": 100 }
}
```

### Status codes used

| Code | Name | When you see it here |
|---|---|---|
| `200` | OK | Read, update or delete worked |
| `201` | Created | A product was added |
| `400` | Bad Request | That product ID already exists |
| `404` | Not Found | No product has that ID |
| `422` | Unprocessable Content | A field is missing or has the wrong type |

## 10. Keywords and important terms

### Web and API

| Term | Simple meaning |
|---|---|
| **Frontend** | The part the user sees and clicks |
| **Backend** | The part that works behind the scenes with data and rules |
| **API** | A set of rules that lets two programs talk to each other |
| **REST** | A common style for APIs: addresses name things, HTTP methods name actions |
| **Endpoint** | One method and address in an API, such as `GET /products` |
| **HTTP** | The language browsers and servers use to communicate |
| **Request / Response** | The message sent to the server / the reply |
| **Client / Server** | The one who asks / the one who answers |
| **JSON** | A text format for sending data. It looks like a Python dictionary |
| **Payload / Body** | The data carried inside a request |
| **Path parameter** | A value inside the URL, such as `3` in `/products/3` |
| **Status code** | A number that says how the request went |
| **localhost** | Your own computer |
| **Port** | A number that identifies one program's "door" on a computer |

### Python and FastAPI

| Term | Simple meaning |
|---|---|
| **Decorator** | A line starting with `@` that adds behaviour to a function |
| **Type hint** | A note about the type of a value, such as `price: float` |
| **Model** | A class that describes the shape of data |
| **Validation** | Checking that data is correct before using it |
| **Exception** | An error that Python raises. `try` / `except` handles it |
| **ASGI server** | A program such as Uvicorn that runs modern Python web apps |
| **In-memory** | Stored in RAM, so it is lost when the program stops |
| **Virtual environment** | A separate space for one project's libraries |

### Streamlit

| Term | Simple meaning |
|---|---|
| **Widget** | An interactive item, such as a button or text box |
| **Rerun** | Running the script again from the top |
| **Container** | A box that groups items together |

## 11. Common errors and fixes

| Problem | Cause | Fix |
|---|---|---|
| "Cannot connect to backend server" | The backend is not running | Do Step 4 and keep that terminal open |
| `No module named fastapi` (or `streamlit`) | Library missing, or virtual environment not active | Activate it, then repeat Step 3 |
| `Could not import module "backend"` | Terminal is in the wrong folder | `cd` into the folder that contains `backend.py` |
| Port 8000 is already in use | Another program is using it | Stop it, or change the port in the command **and** in `BASE_URL` |
| "Product ID already exists." | You reused an ID | Pick a new ID, or choose Update |
| "Product not found." | No product has that ID | Check the ID in the list |
| New products have disappeared | The backend restarted, and data is only in memory | Expected. See the next section |

## 12. Limitations

This project is kept simple for learning. A real app would need more:

- **No permanent storage.** Data resets when the backend restarts. With `--reload`, saving the code also restarts it.
- **No login.** Anyone who can reach the API can change the data.
- **Few checks.** The frontend blocks negative prices, but the API itself accepts them. Empty names are accepted too.
- **Update replaces everything.** The update form starts empty, so fill in every field or you will overwrite the old values with blanks and zeros.
- **Success messages vanish quickly.** `st.rerun()` runs straight after `st.success()`, so you may not see the message.
- **Only the list handles a missing backend.** Clicking Submit, Save or Delete while the backend is off shows a Python error.

## 13. Practice tasks

**Easy**
1. Add a new field, `description`, to the model and to both forms.
2. Show the total number of products above the list.

**Medium**

3. Reject negative prices and empty names in the backend. *Hint: Pydantic's `Field(ge=0)` and `Field(min_length=1)`.*
4. Fill the update form with the product's current values. *Hint: call `GET /products/{product_id}` first.*
5. Add `try` / `except` to the create, update and delete buttons.
6. Add a search box that filters products by name.

**Hard**

7. Save products in a SQLite database so they survive a restart.
8. Let the backend choose the product ID automatically.

## 14. Quick revision questions

Try to answer before opening each one.

<details>
<summary>1. What does CRUD stand for?</summary>

Create, Read, Update, Delete.
</details>

<details>
<summary>2. Why do we need two terminals?</summary>

The backend and frontend are two separate programs, and both must run at the same time.
</details>

<details>
<summary>3. What happens if you send a price of "abc"?</summary>

Pydantic validation fails and FastAPI returns a 422 error. The function never runs.
</details>

<details>
<summary>4. What is the difference between 400 and 404 in this project?</summary>

400 means the ID already exists when creating. 404 means the ID does not exist when reading, updating or deleting.
</details>

<details>
<summary>5. Why is the data lost after a restart?</summary>

It is stored in a Python dictionary in memory, not in a file or a real database.
</details>
