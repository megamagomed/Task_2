ERROR_NO_INGREDIENTS = {"success": False, "message": "Ingredient ids must be provided"}
ERROR_CREATE_USER_MISSING_FIELD = {"success": False, "message": "Email, password and name are required fields"}
ERROR_CREATE_USER_ALREADY_EXISTS = {"success": False, "message": "User already exists"}
ERROR_LOGIN_WRONG_PASS_OR_EMAIL = {"success": False, "message": "email or password are incorrect"}
ERROR_UPDATE_USER_INFO_WITHOUT_AUTHORIZATION = {"success": False, "message": "You should be authorised"}
ERROR_GET_USER_ORDERS_INFO_WITHOUT_AUTHORIZATION = {"success": False, "message": "You should be authorised"}


SUCCESS_RESET_EMAIL_SENT = {"success": True, "message": "Reset email sent"}
SUCCESS_RESET_PASSWORD = {"success": True, "message": "Pasword successfully reset"}
SUCCESS_LOGOUT = {"success": True, "message": "Successful logout"}
