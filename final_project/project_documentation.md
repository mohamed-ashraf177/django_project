# Project Documentation: final_project

## 1. Project Overview
The `final_project` is a Django-based web application designed as an e-commerce platform. It features a product catalog categorized into various types (Electronics, Grocery, Fashion, Books, Games, Cars, Computers), user signup and authentication functionality, and an administrative interface for managing products. The application allows users to browse products, view product details, and manage their accounts.

## 2. Project Structure
The project is organized into several Django applications:
- `final_project/`: The main Django project configuration.
- `pages/`: Handles static pages like home and about, and user authentication (signup, login, logout).
- `products/`: Manages product categories, product listings, and product details.
- `photos/`: Stores user-uploaded media files (product images).
- `static/`: Contains static assets like CSS and JavaScript for the admin interface.
- `templates/`: Houses all HTML templates used across the project.

## 3. Installation and Setup
To set up and run this project:
1.  **Clone the repository:** (Assuming this project is in a Git repository)
    ```bash
    git clone <repository_url>
    cd final_project
    ```
2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    ```
3.  **Activate the virtual environment:**
    -   On Windows: `venv\Scripts\activate`
    -   On macOS/Linux: `source venv/bin/activate`
4.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    (This will install `Django`, `Pillow`, `faker`, and `django-bootstrap5`.)
5.  **Apply migrations:**
    ```bash
    python manage.py migrate
    ```
6.  **Create a superuser (for admin access):**
    ```bash
    python manage.py createsuperuser
    ```
7.  **Run the development server:**
    ```bash
    python manage.py runserver
    ```
    The application will be accessible at `http://127.0.0.1:8000/` or `http://localhost:8000/`.

## 4. Core Application: `final_project`

### `settings.py`
This file contains the main configuration for the Django project.
-   **`BASE_DIR`**: Defines the base directory of the project.
-   **`SECRET_KEY`**: A unique key for cryptographic signing.
-   **`DEBUG`**: Set to `True` for development, enabling detailed error pages.
-   **`ALLOWED_HOSTS`**: Currently empty, allowing access from any host in debug mode.
-   **`INSTALLED_APPS`**: Lists all active Django applications, including `pages`, `products`, `django_bootstrap5`, and standard Django apps.
-   **`AUTH_USER_MODEL`**: Set to `'pages.Signup'`, indicating that a custom user model defined in the `pages` app is being used for authentication.
-   **`MIDDLEWARE`**: Defines the middleware classes used for request and response processing.
-   **`ROOT_URLCONF`**: Points to the main URL configuration file (`final_project.urls`).
-   **`TEMPLATES`**: Configures Django's template engine, specifying the `templates` directory as a lookup location.
-   **`WSGI_APPLICATION`**: Specifies the WSGI application for deployment.
-   **`DATABASES`**: Configured to use SQLite3 as the database backend.
-   **`AUTH_PASSWORD_VALIDATORS`**: Defines password validation rules.
-   **`LOGIN_REDIRECT_URL`**: Specifies the URL to redirect to after a successful login (`home`).
-   **`LOGOUT_REDIRECT_URL`**: Specifies the URL to redirect to after a successful logout (`login`).
-   **`LANGUAGE_CODE`, `TIME_ZONE`, `USE_I18N`, `USE_TZ`**: Internationalization and localization settings.
-   **`STATIC_URL`, `STATIC_ROOT`, `STATICFILES_DIRS`**: Configuration for serving static files. `STATIC_ROOT` is set to `static/` in the project root, and `STATICFILES_DIRS` includes `final_project/static`.
-   **`MEDIA_URL`, `MEDIA_ROOT`**: Configuration for serving user-uploaded media files. `MEDIA_ROOT` is set to `photos/` in the project root, and `MEDIA_URL` is `/photos/`.

### `urls.py`
This is the main URL configuration for the project.
-   It includes URLs for the Django admin interface (`admin/`).
-   It includes URLs from the `pages` app (`/`).
-   It includes URLs from the `products` app (`products/`).
-   It also configures serving of media files during development using `static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)`.
-   A commented-out line for `grappelli` suggests it might have been considered or used previously.

## 5. Application: `pages`

### `models.py`
Defines the `Signup` model, which is a custom user model inheriting from Django's `AbstractUser`.
-   `username`: Inherited from `AbstractUser`.
-   `password`: Inherited from `AbstractUser`.
-   `first_name`: Inherited from `AbstractUser`, optional.
-   `last_name`: Inherited from `AbstractUser`, optional.
-   `email`: Inherited from `AbstractUser`.

### `forms.py`
Defines the `SignupForm` based on the `Signup` model, used for user registration, and `LoginForm` for user authentication.

### `views.py`
Contains the view functions for the `pages` app.
-   `home(request)`: Renders the `home.html` template, passing the username if the user is authenticated.
-   `about(request)`: Renders the `about.html` template.
-   `sign_up(request)`: Handles user registration. If the request method is POST, it validates and saves the `SignupForm` data, then logs the user in and redirects to the home page. Otherwise, it displays an empty signup form.
-   `log_in(request)`: Handles user login. If the request method is POST, it authenticates the user using `LoginForm` and logs them in, then redirects to the home page. Otherwise, it displays an empty login form.
-   `log_out(request)`: Logs out the current user and redirects to the login page.

### `urls.py`
Defines the URL patterns for the `pages` app.
-   `path('', views.home, name='home')`: Maps the root URL to the `home` view.
-   `path('about/', views.about, name='about')`: Maps `/about/` to the `about` view.
-   `path('login/', views.log_in, name='login')`: Maps `/login/` to the `log_in` view.
-   `path('logout/', views.log_out, name='logout')`: Maps `/logout/` to the `log_out` view.
-   `path('signup/', views.sign_up, name='signup')`: Maps `/signup/` to the `sign_up` view.

## 6. Application: `products`

### `models.py`
Defines an abstract `Product` model and multiple concrete product models, each representing a category: `Electronics`, `Grocery`, `Fashion`, `Books`, `Games`, `Cars`, and `Computers`. All concrete models inherit from `Product`.
-   **`Product` (Abstract Model):**
    -   `name`: `CharField` for product name.
    -   `price`: `DecimalField` for product price.
    -   `description`: `TextField` for product description (optional).
    -   `image`: `ImageField` for product image, uploaded to `photos/%Y/%m/%d/`.
    -   `quantity`: `IntegerField` for stock quantity.
    -   `active`: `BooleanField` to indicate if the product is active.
    -   `created`: `DateTimeField` with `auto_now_add=True` for creation timestamp, automatically set when the object is first created.
    -   `Meta`: `abstract = True` and `ordering = ['-created']`.

### `admin.py`
Registers the product models with the Django admin site.
-   `ProductAdmin`: A custom `ModelAdmin` class used for all product categories, providing:
    -   `list_display`: `name`, `price`, `active`.
    -   `list_display_links`: `name`, `price` (makes them clickable in the list).
    -   `list_editable`: `active` (allows direct editing from the list view).
    -   `search_fields`: `name`, `price` (enables searching by these fields).
    -   `list_filter`: `price`, `active` (enables filtering by these fields).
-   All product models (`Electronics`, `Grocery`, `Computers`, `Fashion`, `Books`, `Games`, `Cars`) are registered with `ProductAdmin`.
-   `admin.site.site_header` and `admin.site.site_title` are customized to 'A to Z shop'.

### `views.py`
Contains the view functions for the `products` app.
-   `products(request)`:
    -   Retrieves all products from various categories (`Electronics`, `Grocery`, `Fashion`, `Books`, `Games`, `Cars`, `Computers`).
    -   Supports searching products by `name` via a `name` GET parameter.
    -   Renders the `products/products.html` template, passing a dictionary where keys are category names and values are querysets of products.
-   `product(request, category, id)`:
    -   Retrieves a single product based on its `category` and `id`.
    -   Uses `get_object_or_404` to handle cases where the product is not found.
    -   Renders the `products/product.html` template with the details of the selected product.

### `urls.py`
Defines the URL patterns for the `products` app.
-   `path('', views.products, name='products')`: Maps the root of the `products` app to the `products` view, displaying all products.
-   `path('<str:category>/<int:id>/', views.product, name='product')`: Maps URLs like `/products/electronics/1/` to the `product` view, displaying details for a specific product within a category.

## 7. Templates
The project uses Django's template system.

### `base.html`
The base template for the entire project.
-   Includes `parts/navbars.html` and `parts/footer.html`.
-   Defines `{% block title %}` and `{% block content %}` for child templates to override.
-   Links to Bootstrap CSS and JS, and Google Fonts.

### `pages/home.html`
The home page template.
-   Extends `base.html`.
-   Displays a welcome message, a description of the shop, and a "Shop Now" button linking to the products page.
-   Includes a signup button.
-   Features a simple truck animation using SVG and CSS keyframes.

### `products/products.html`
Displays a list of all products, categorized.
-   Extends `base.html`.
-   Iterates through each product category (electronics, computers, fashion, grocery, books, cars, games) and displays them in a card layout.
-   Each product card shows the image, name, description, price, and stock status.
-   Provides "View Details" and "Add to Cart" buttons for each product.
-   Includes basic styling for product cards and hover effects.

## 8. Static and Media Files
-   **Static Files**: CSS, JavaScript, and images used by the application itself (e.g., admin styles). Configured to be collected into the `static/` directory in the project root.
-   **Media Files**: User-uploaded content, specifically product images. These are stored in the `photos/` directory within the project root, organized by year, month, and day.

## 9. Database
The project uses SQLite3 as its database, configured in `settings.py`. The database file `db.sqlite3` is located in the project's root directory.

## 10. Admin Interface
Django's built-in admin interface is used for managing product data.
-   Accessible at `/admin/` or `/admin`.
-   Requires a superuser account for login.
-   Provides a user-friendly interface to add, view, edit, and delete products across all defined categories.
-   The admin site header and title are customized to 'A to Z shop'.